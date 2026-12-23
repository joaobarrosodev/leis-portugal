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
import pickle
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
# Cinco palavras seguidas em minúsculas, ou cinco num segundo parágrafo, já não são a assinatura: é o OCR a colar-lhe o diploma seguinte, que pode ter nomes.
_PROSE = r"(?!(?:[a-zà-ÿ]+\W{1,2}){5})"
_SIGNATURE = re.compile(
    rf"(?:Pa[çc]os?\s+d[oa]|Dad[oa]\s+n[oa]s?\s+Pa[çc]o)(?:{_PROSE}[^\n])*(?:\n\n(?=[^\n]{{0,60}}[—–-])(?!(?:[^\n]*?(?<![\w-])[a-zà-ÿ]{{4,}}){{5}})[^\n]*)?"
)
# Um OCR de 1910 tem muitas palavras fora do dicionário de hoje («Govêrno», «sôbre»): o limite dos Açores (0,06) não serve.
MAX_NOISE = 0.15
COMMON_ACTS = 25
# Um nome feito só destes («João José da Silva») é de muita gente: nunca passa por ser o de um governante de outro ato.
_GENERIC = set(
    """silva santos pereira ferreira costa oliveira rodrigues martins sousa fernandes gonçalves gomes lopes marques alves almeida
    ribeiro pinto carvalho teixeira moreira correia reis nunes mendes vieira monteiro cardoso rocha neves coelho cruz cunha pires
    ramos machado castro barbosa tavares lima campos dias antunes henriques fonseca morais araújo figueiredo azevedo barros matos
    simões freitas melo guerreiro borges andrade batista baptista brito leal
    joão josé antónio manuel joaquim francisco luís luis carlos pedro paulo augusto alfredo artur eduardo fernando jorge júlio mário
    miguel rui henrique alberto armando américo domingos jaime raul maria ana rosa joana emília júnior filho""".split()
)

_nlp = None


def _words(name: str) -> set[str]:
    lines = (ROOT / "config" / name).read_text(encoding="utf-8").splitlines()
    return {line.strip().lower() for line in lines if len(line.strip()) > 2 and not line.startswith("#")}


_first_names, _surnames = _words("nomes-proprios.txt") | {"jodo", "antônio"}, _words("apelidos.txt")


def _start() -> None:
    global _nlp
    anon.load_first_names(ROOT / "config" / "nomes-proprios.txt")
    anon.load_surnames(ROOT / "config" / "apelidos.txt")
    _nlp = _load_nlp(False)


def _signers(text: str) -> set[str]:
    """Quem assina a seguir a «Paços do Governo»: o Presidente e os ministros."""
    pieces = (piece.strip(" .,;*'") for match in _SIGNATURE.finditer(text) for piece in re.split(r"\s*[—–=]+\s*|\.-", match.group(0))[1:])
    return {nomes._key(piece) for piece in pieces if 2 <= len(piece.split()) <= 7 and not re.search(r"\d", piece)}


def _private(findings: list[nomes.Finding], holders: set[str], own: set[str]) -> list[nomes.Finding]:
    """Os achados que não são de quem governa. Um nome vulgar só passa se for de quem tem o cargo ou assina neste ato."""
    generic = [f for f in findings if f.kind == "nome" and set(nomes._key(f.value).split()) <= _GENERIC]
    rest = [f for f in findings if f not in generic]
    return nomes.private_only(rest, holders) + nomes.private_only(generic, own)


# Segunda passagem, só pela forma: um nome próprio e um apelido que não estão numa assinatura nem no nome de um lugar.
_SEQUENCE = re.compile(r"\b[A-ZÀ-Ü][A-Za-zà-ÿÀ-Ü]+(?:\s+(?:(?:d[aeo]s?|e)\s+)?[A-ZÀ-Ü][A-Za-zà-ÿÀ-Ü]+)+")
_SIGNED = re.compile(
    r"1\s?[89]\s?\d\s?\d[\"”“]?\s*[.,]*\s*(?:[—–=\-]+|(?=[^\w\s]*\s*(?:O|0|Pel[oa])\b))[^\n]{0,110}$"
    r"|(?:nist?ro|cret[áa]rio|Ch.{1,3}e|Dir\w+|Inspector|Presidente|Governador|Administrador|Mor|Comiss[áa]rio)\b[^.;\n]{0,70}[,;:.—–-]+[^\w]*$"
    r"|(?:[Bb]oletim|se cont[ée]m|se publique)[^\n]{0,160}$"
)
_NAMED_PLACE = re.compile(
    r"(?i)(?P<lugar>escolas?|liceus?|hospita(?:l|is)|asilos?|museu|avenida|rua|pra[çc]a|largo|navio|vapor|canhoneira|instituto|sanat[óo]rio|bairro"
    r"|dispens[áa]rio|biblioteca|teatro|concelho|freguesia|vila|imprensa|capela|igreja|irmandade|confraria|ordem|convento|mosteiro"
    r"|col[ée]gio|funda[çc][ãa]o|pr[ée]mio|casa|doca|aqu[áa]rio|jardim|creche|companhia|paquete|observat[óo]rio|cruzador|aviso|est[áa]tua"
    r"|busto|monumento|s[ée]rie|chapa|s[êe]los?|est[áa]dio|parque|ponte|barragem|central|forte|farol|lugar|comarca|distrito|cidade"
    r"|c[íi]rculo|miseric[óo]rdia|recolhimento|associa[çc][ãa]o|sindicato|banco|S\.|Santo|Santa|São)(?:(?:\s+(?!a\b)[\w.ºª]+){0,3}\s+(?:d[aeo]s?|Dr\.|D\.|S\.))?\s*[«\"]?\s*$"
)
_HOLY = re.compile(r"(?:\b[S8]\.|\bSão|\bNossa|\bD\.)\s*$")
# Um filete ou uma mancha lidos como letras: três maiúsculas seguidas.
_NOISE = re.compile(r"[A-ZÀ-Ü]{3}")
_TITLE = re.compile(
    r"(?:doutora?|visconde(?:ssa)?|(?:con|mar)?quesa?|marquês|conde(?:ssa)?|barão|baronesa|monsenhor|padre|cónego|senhora?|dona)$"
)
# Palavras de quem é particular: aqui o nome conta mesmo que o apelido não esteja na lista ou haja um lugar por perto.
_PRIVATE_WORD = re.compile(
    r"(?i)testament|testador|propriet[áa]ri[oa]|vi[úu]va|herdeir|legad[oa]|legou|doador|doa[çc][ãa]o|doad[oa]|falecid|requer[ei]|adjudica|arremat"
    r"|arrend|senhori[oa]|pens[ãa]o|benem[ée]rit|natural de|morador|residente|filh[oa]s? d|casad[oa] com|expropria|concession[áa]ri|r[ée]u\b"
)
_PLACE_WORD = re.compile(
    r"(?:sant[oaí]|paços|praia|vila|buenos|castelo|aquário|instituto|escolas?|liceu|museu|hospital|rua|travessa|avenida|capela|cruzador"
    r"|biblioteca|portos?|calhau|palácio|serra|monte|quinta|penha|ilha|costa|igreja|irmandade|confraria|companhia|câmara|junta|conselho"
    r"|comissão|supremo|administração|delegação|hospitais|asilo|misericórdia|associação|sociedade|federação|colónia|aeroporto|centro"
    r"|ribeira|largo|alto|aldeia|casal|posto|pôsto|estação|director|concelho|seminário|cooperativa|provedoria|província|mapa|artigo)\w*$"
)
_NOT_PEOPLE = re.compile(
    r"rio ave|armada|\bpia\b|\bnossa\b|\bnorte\b|infante|estados unidos|cruz guerra|ponta delgada|patrão lopes|\bhorta\b|ferreira (?:alentejo|zêzere)|figueira castelo|angra|pinheiro cruz"
    r"|vieira minho|sobreira formosa|\bhei\b|salvador correia|gonçalo velho|almirante reis|veiga beirão|morais soares|saraiva carvalho"
    r"|lourenço marques|vasco gama|afonso albuquerque|tomé|gil (?:vicente|eanes)|passos manuel|joão deus|sousa martins|ricardo jorge"
    r"|martins sarmento|alexandre herculano|camilo castelo branco|marquês pombal|afonso (?:henriques|domingues)|machado castro"
    r"|marco canaveses|cruz vermelha|maria amália vaz carvalho|minist[ée]rio|direcção|capítulo"
)


def _leftovers(text: str, known: list[set[str]]) -> list[nomes.Finding]:
    """Nomes de pessoa que a primeira passagem deixou por serem iguais a um nome público, por estarem perto de um cargo ou
    por terem um apelido mal lido. Na dúvida, o diploma fica por rever."""
    found = [nomes.Finding("nome", m[0], m.start(), m.end()) for m in re.finditer(r"[A-ZÀ-Ü][a-zà-ÿ]+ O['’][A-Z][a-z]+", text)]
    for match in _SEQUENCE.finditer(text):
        words = [word for word in nomes._key(match[0]).split() if len(word) > 2]
        if len(words) < 2 or _NOISE.search(match[0]) or _PLACE_WORD.match(words[0]) or _NOT_PEOPLE.search(" ".join(words)):
            continue
        if _TITLE.match(words[0]):
            words = words[1:]
        listed = sum(word in _first_names or word in _surnames for word in words)
        if listed < 2 and not (words and words[0] in _first_names):
            continue
        before = re.sub(r"\s+", " ", text[max(0, match.start() - 130) : match.start()])
        if _SIGNED.search(before) or _HOLY.search(before):
            continue
        if not _PRIVATE_WORD.search(before[-90:]):
            if _NAMED_PLACE.search(before[-60:]):
                continue
            if re.search(r"[—–=-]\s*$", before) and any(set(words) <= name for name in known):
                continue
        found.append(nomes.Finding("nome", match[0], match.start(), match.end()))
    return found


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


# Linhas que o OCR tira de um filete ou de uma mancha («SSSSSSSSSSUSSSSOE!»), sem nenhuma palavra.
_SMUDGE = re.compile(r"(?m)^[^\S\n]*(?=\S*([A-Za-z])\1{5})\S{8,}[^\S\n]*$\n?")


def _jobs(path: Path):
    read = json.loads(gzip.decompress(path.read_bytes()))
    for line in (path.parent / f"lista-{path.name[5:8]}.jsonl").read_text(encoding="utf-8").splitlines():
        record = json.loads(line)
        yield record, read.get(record["ficheiro"], {})


def _part(pool, path: Path, out: Path) -> list:
    """Uma parte cortada. Fica guardada em `cortado-NNN.pkl`, para retomar ou mudar só a separação dos nomes."""
    saved = out / f"cortado-{path.name[5:8]}.pkl"
    if saved.exists():
        return pickle.loads(saved.read_bytes())
    results = list(pool.imap(_one, _jobs(path), chunksize=10))
    partial = saved.with_suffix(".tmp")
    partial.write_bytes(pickle.dumps(results))
    partial.rename(saved)
    print(f"parte {path.name[5:8]}: {len(results)} diplomas", flush=True)
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pasta", type=Path)
    parser.add_argument("saida", type=Path)
    parser.add_argument("--partes", help="só estas partes: 000,001")
    parser.add_argument("--processos", type=int, default=os.cpu_count() or 2)
    args = parser.parse_args()
    args.saida.mkdir(parents=True, exist_ok=True)
    with Pool(args.processos, initializer=_start) as pool:
        only = set(args.partes.split(",")) if args.partes else None
        paths = [path for path in sorted(args.pasta.glob("lido-*.json.gz")) if not only or path.name[5:8] in only]
        results = [result for path in paths for result in _part(pool, path, args.saida)]
    shas = json.loads((args.pasta / "sha256.json").read_text()) if (args.pasta / "sha256.json").exists() else {}
    holders = nomes.known_holders(names for _, _, names in results)
    # Um nome que aparece em muitos atos é de um lugar, de uma escola ou de quem governa, não de um particular.
    acts = Counter(key for _, findings, _ in results for key in {nomes._key(f.value) for f in findings if f.kind == "nome"})
    common = {
        name for name, number in acts.items() if number >= COMMON_ACTS and len(name.split()) >= 2 and not set(name.split()) <= _GENERIC
    }
    (args.saida / "nomes-comuns.txt").write_text("".join(f"{acts[name]}\t{name}\n" for name in sorted(common, key=lambda n: -acts[n])))
    holders |= common
    known = [set(name.split()) for name in common]
    counts: Counter[str] = Counter()
    files = {name: (args.saida / f"{name}.jsonl").open("w", encoding="utf-8") for name in ("prontos", "por-rever", "sem-texto")}
    for act, findings, own in results:
        if "texto" not in act:
            target = "sem-texto"
            counts[act["motivo"]] += 1
        else:
            act = act | {"texto": _SMUDGE.sub("", act["texto"]).strip()}
            private = _private(findings, holders, own)
            if not private:
                plain = nomes.joined(_SIGNATURE.sub(" ", act["texto"]))
                private = _leftovers(plain, known + [set(name.split()) for name in own])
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
