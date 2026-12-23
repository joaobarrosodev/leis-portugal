"""Corta os diplomas das partes lidas por `ler_partes.py` e põe à parte os que têm nomes de particulares.

    python scripts/ocr/cortar_partes.py /mnt/project-files/dre-ocr /mnt/project-files/dre-ocr/final

Escreve, em `final/` (fora do git, porque os textos por rever têm nomes de pessoas):
- `prontos.jsonl`: cortados, sem particulares à vista; é o que `aplicar_lidos.py` põe no `data/`;
- `por-rever.jsonl`: cortados, com o que se achou (`achados`) ou com demasiadas palavras desconhecidas (`ocr_mau`);
- `sem-texto.jsonl`: os que não se cortaram, com o motivo.

O `sha256.json` da pasta ({url: sha256}) dá a impressão digital de cada PDF, que fica no registo.

Os nomes separam-se como no Jornal Oficial dos Açores (`services/joacores_nomes.py`). A diferença é a assinatura: depois de
«Paços do Governo» só assinam o Presidente e os ministros, por isso essa parte não conta. Precisa do extra `anonimizacao`."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import re
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from leis_portugal.cli.anonimizar import _load_nlp  # noqa: E402
from leis_portugal.services import anonimizacao as anon  # noqa: E402
from leis_portugal.services import joacores_nomes as nomes  # noqa: E402
from leis_portugal.sources.dre import corte  # noqa: E402


# «Paços do Govêrno da República, 9 de Dezembro de 1919. — António …»: a assinatura vai até ao fim do parágrafo.
_SIGNATURE = re.compile(r"(?:Pa[çc]os?\s+d[oa]|Dad[oa]\s+n[oa]s?\s+Pa[çc]o)[^\n]*(?:\n\n[^\n]{0,60}[—–-][^\n]*)?")
# Um OCR de 1910 tem muitas palavras fora do dicionário de hoje («Govêrno», «sôbre»): o limite dos Açores (0,06) não serve.
MAX_NOISE = 0.15
COMMON_ACTS = 10

_nlp = None


def _start() -> None:
    global _nlp
    anon.load_first_names(ROOT / "config" / "nomes-proprios.txt")
    anon.load_surnames(ROOT / "config" / "apelidos.txt")
    _nlp = _load_nlp(False)


def _signers(text: str) -> set[str]:
    """Quem assina a seguir a «Paços do Governo»: o Presidente e os ministros."""
    pieces = (piece.strip(" .,;*'") for match in _SIGNATURE.finditer(text) for piece in re.split(r"\s*[—–=]+\s*|\.-", match.group(0))[1:])
    return {nomes._key(piece) for piece in pieces if 2 <= len(piece.split()) <= 7 and not re.search(r"\d", piece)}


_OFFICE = re.compile(r"Ministr|Presidente|Direc?tor|Governador|Secret[áa]rio|Comiss[áa]rio|Reitor|General|Coronel|Almirante")


def _after_comma(text: str, entities: list) -> list[nomes.Finding]:
    """Os nomes a seguir a uma vírgula, sem cargo atrás: `scan` toma-os às vezes pelo nome de um lugar («… do Hospital de
    S. José e Anexos, Fulano de Tal, …»)."""
    found = []
    for name in nomes._full_names(text, entities):
        for match in re.finditer(re.escape(name), text):
            before = text[max(0, match.start() - 120) : match.start()].rstrip()
            if len(name.split()) >= 3 and before.endswith(",") and not _OFFICE.search(before):
                found.append(nomes.Finding("nome", name, match.start(), match.end()))
    return found


def _cut(record: dict, read: dict[str, str]) -> tuple[corte.Cut | None, str]:
    reason = "PDF não lido"
    for mode in ("pag", "col"):
        if mode in read:
            result, reason = corte.cut(read[mode], record["num"], record["sumario"], record["tipo"])
            if result:
                return result, ""
    return None, reason


def _one(job: tuple[dict, dict[str, str]]) -> tuple[dict, list, set[str]]:
    record, read = job
    result, reason = _cut(record, read)
    out = {key: record[key] for key in ("id", "caminho", "tipo", "num", "data", "estado", "pdf", "nivel", "sumario")}
    if result is None:
        return out | {"motivo": reason}, [], set()
    out |= {
        "texto": result.text,
        "corte": result.how,
        "parecido": result.similar,
        "paginas_omitidas": result.omitted,
        "paginas": read["paginas"],
    }
    text = nomes.joined(_SIGNATURE.sub(" ", result.text))
    entities = list(anon.person_entities(_nlp, text))
    findings, holders = nomes.scan(text, entities)
    findings += _after_comma(text, entities)
    return out | {"ruido": round(anon.ocr_noise(_nlp.vocab, result.text), 3)}, findings, holders | _signers(result.text)


def _jobs(folder: Path, only: set[str] | None):
    for path in sorted(folder.glob("lido-*.json.gz")):
        number = path.name[5:8]
        if only and number not in only:
            continue
        read = json.loads(gzip.decompress(path.read_bytes()))
        for line in (folder / f"lista-{number}.jsonl").read_text(encoding="utf-8").splitlines():
            record = json.loads(line)
            yield record, read.get(record["ficheiro"], {})


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pasta", type=Path)
    parser.add_argument("saida", type=Path)
    parser.add_argument("--partes", help="só estas partes: 000,001")
    parser.add_argument("--processos", type=int, default=os.cpu_count() or 2)
    args = parser.parse_args()
    args.saida.mkdir(parents=True, exist_ok=True)
    with Pool(args.processos, initializer=_start) as pool:
        results = list(pool.imap(_one, _jobs(args.pasta, set(args.partes.split(",")) if args.partes else None), chunksize=20))
    shas = json.loads((args.pasta / "sha256.json").read_text()) if (args.pasta / "sha256.json").exists() else {}
    holders = nomes.known_holders(names for _, _, names in results)
    # Um nome que aparece em muitos atos é de um lugar, de uma escola ou de quem governa, não de um particular.
    acts = Counter(key for _, findings, _ in results for key in {nomes._key(f.value) for f in findings if f.kind == "nome"})
    common = {name for name, number in acts.items() if number >= COMMON_ACTS and len(name.split()) >= 2}
    (args.saida / "nomes-comuns.txt").write_text("".join(f"{acts[name]}\t{name}\n" for name in sorted(common, key=lambda n: -acts[n])))
    holders |= common
    counts: Counter[str] = Counter()
    files = {name: (args.saida / f"{name}.jsonl").open("w", encoding="utf-8") for name in ("prontos", "por-rever", "sem-texto")}
    for act, findings, _ in results:
        if "texto" not in act:
            target = "sem-texto"
            counts[act["motivo"]] += 1
        else:
            private = nomes.private_only(findings, holders)
            reasons = sorted({finding.kind for finding in private}) + (["ocr_mau"] if act["ruido"] > MAX_NOISE else [])
            target = "por-rever" if reasons else "prontos"
            if reasons:
                act = act | {"motivos": reasons, "achados": sorted({(finding.kind, finding.value) for finding in private})}
                counts.update(reasons)
            counts["com páginas de quadros omitidas"] += bool(act["paginas_omitidas"])
            counts[f"corte por {act['corte']}"] += 1
        counts[target] += 1
        act = act | {"pdf_sha256": shas.get(act["pdf"])}
        files[target].write(json.dumps(act, ensure_ascii=False) + "\n")
    for handle in files.values():
        handle.close()
    digest = hashlib.sha256((args.saida / "prontos.jsonl").read_bytes()).hexdigest()
    print(json.dumps(dict(counts.most_common()), ensure_ascii=False, indent=1), f"\nsha256 de prontos.jsonl: {digest}")


if __name__ == "__main__":
    main()
