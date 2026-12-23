"""Passa os PDF do Jornal Oficial dos Açores (`collect joacores`) a atos em JSONL, para a limpeza de nomes.

    python scripts/joacores_atos.py --pdf recolhas/acores/pdf --saida recolhas/acores/atos [--anos 2002-2025] [--processos 4]

- texto do PDF com o `pdftotext`: a ordem do `-raw`, que lê bem as páginas a duas colunas, e os espaços do modo normal;
- sem texto no PDF, OCR do Tesseract a 200 ppp, em português (a 300 lê o mesmo, em 5 atos conferidos, e demora mais);
- corte dos atos que o acervo não tem em texto (`services/joacores_atos.py`).

Com `--segunda-leitura`, os números digitalizados onde falhou algum ato leem-se outra vez coluna a coluna
(`joacores_colunas.py`, precisa do numpy), e aproveitam-se daí só os atos que a primeira leitura não deu.

Grava `atos.jsonl` (cortados) e `por_cortar.jsonl` (com o motivo). Guarda o texto de cada número em
`<pdf>/../texto/`, para retomar. Tudo fora do git: tem nomes de pessoas.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from leis_portugal.services.joacores_atos import (  # noqa: E402
    Cut,
    Expected,
    clean_lines,
    cut_issue,
    is_signed,
    normalize_number,
    ocr_page,
    other_subject,
    titles,
)
from leis_portugal.sources.joacores import GAZETTE, NO_TEXT, parse_reference  # noqa: E402


def _run(*command: str) -> str:
    environment = {**os.environ, "OMP_THREAD_LIMIT": "1"}
    return subprocess.run(command, capture_output=True, check=False, env=environment).stdout.decode("utf-8", "replace")


def electronic_text(pdf: Path) -> str:
    """O texto do PDF, com a ordem do modo `-raw` e os espaços do modo normal.

    Nas páginas a duas colunas só o `-raw` respeita a ordem, mas em muitos números de 2001 a 2007 cola palavras
    («vivosaplicáveisaoexercício»). Troca-se cada linha pela do modo normal que tenha as mesmas letras."""

    def key(line: str) -> str:
        return re.sub(r"\s+", "", line)

    spaced: dict[str, str] = {}
    for line in _run("pdftotext", str(pdf), "-").splitlines():
        if len(line.split()) > len(spaced.get(key(line), "").split()):
            spaced[key(line)] = line.strip()
    lines = []
    for line in _run("pdftotext", "-raw", str(pdf), "-").split("\n"):
        better = spaced.get(key(line), "")
        lines.append(better if len(better.split()) > len(line.split()) else line)
    return "\n".join(lines)


def pdf_text(job: tuple[Path, Path]) -> str:
    """Escreve o texto do PDF em `target`; a primeira linha diz se veio do PDF ou do OCR."""
    pdf, target = job
    if target.exists():
        return pdf.stem
    text, origin = electronic_text(pdf), "pdf"
    pages = int((re.search(r"Pages:\s+(\d+)", _run("pdfinfo", str(pdf))) or [0, 0])[1])
    if len(re.sub(r"\W", "", text)) < 100 * max(pages, 1):
        origin, read = "ocr", []
        with tempfile.TemporaryDirectory() as folder:
            for page in range(1, pages + 1):
                _run("pdftoppm", "-r", "200", "-gray", "-f", str(page), "-l", str(page), "-singlefile", str(pdf), f"{folder}/p")
                read.append(ocr_page(_run("tesseract", f"{folder}/p.pgm", "-", "-l", "por", "tsv")))
        text = "\f".join(read)
    partial = target.with_suffix(".parte")
    partial.write_text(f"%%{origin}\n{text}", encoding="utf-8")
    partial.rename(target)
    return pdf.stem


def second_text(job: tuple[Path, Path]) -> str:
    """O mesmo, lido coluna a coluna."""
    from joacores_colunas import read_page

    pdf, target = job
    if not target.exists():
        pages = int((re.search(r"Pages:\s+(\d+)", _run("pdfinfo", str(pdf))) or [0, 0])[1])
        text = "\f".join(read_page(pdf, page) for page in range(1, pages + 1))
        partial = target.with_suffix(".parte")
        partial.write_text(f"%%ocr\n{text}", encoding="utf-8")
        partial.rename(target)
    return pdf.stem


def cut_text(path: Path, acts: list[dict], known: set[tuple[str, str]]) -> tuple[str, list[Cut]]:
    origin, text = path.read_text(encoding="utf-8").split("\n", 1)
    year = int(path.stem.split("-")[1])
    expected = [Expected(act["tipo"], act["numero"], act["pagina"], act["sumario"]) for act in acts]
    also = {(title.kind, title.number) for title in titles(clean_lines(text), year)} & known
    listed = expected + [Expected(kind, number, 0) for kind, number in sorted(also)]
    cuts = cut_issue(text, year, listed, second_series=path.stem.startswith("II-"))
    return origin.strip("%"), cuts[: len(acts)]


def catalogue() -> tuple[dict[str, list[dict]], set[tuple[str, str]]]:
    """Os atos de cada número segundo o DRE, e os decretos regionais publicados no DR (que o Jornal Oficial repete)."""
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    issues: dict[str, list[dict]] = defaultdict(list)
    decrees: set[tuple[str, str]] = set()
    for path in sorted((ROOT / "data" / "regional" / "acores").rglob("*.md")):
        record = yaml.load(path.read_text(encoding="utf-8")[4:].split("\n---\n", 1)[0], Loader=loader)
        publication = record.get("publication") or {}
        number = str(record.get("official_number") or "")
        if publication.get("gazette") != GAZETTE:
            if record["document_type"].startswith("decreto") and number:
                decrees.add((record["document_type"], number))
            continue
        issue = parse_reference(publication.get("reference"))
        if issue is None:
            continue
        page = re.match(r"\d+", str(publication.get("pages") or ""))
        issues[issue.key].append(
            {
                "id": record["id"],
                "registo": str(path.relative_to(ROOT)),
                "tipo": record["document_type"],
                "numero": number,
                "pagina": int(page.group()) if page else None,
                "sumario": (record.get("summary") or "").replace("\0", "").strip(),
                "falta": any(NO_TEXT in str(item) for item in record["validation"]["warnings"]),
            }
        )
    return issues, decrees


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--saida", type=Path, required=True)
    parser.add_argument("--anos", default="1900-2100")
    parser.add_argument("--processos", type=int, default=4)
    parser.add_argument("--so-texto", action="store_true", help="Só passar os PDF a texto, sem cortar.")
    parser.add_argument("--segunda-leitura", action="store_true", help="Ler outra vez, coluna a coluna, os números onde falhou algum ato.")
    args = parser.parse_args()
    first, last = (int(year) for year in (args.anos.split("-") * 2)[:2])
    texts = args.pdf.parent / "texto"
    texts.mkdir(exist_ok=True)
    pdfs = [path for path in sorted(args.pdf.glob("*.pdf")) if first <= int(path.stem.split("-")[1]) <= last]
    with Pool(args.processos) as pool:
        for count, _ in enumerate(pool.imap_unordered(pdf_text, [(path, texts / f"{path.stem}.txt") for path in pdfs]), 1):
            if count % 100 == 0:
                print(f"{count} de {len(pdfs)} números em texto", flush=True)
    if args.so_texto:
        return 0

    issues, decrees = catalogue()
    known = {(kind, normalize_number(number)) for kind, number in decrees}
    args.saida.mkdir(parents=True, exist_ok=True)
    with Pool(args.processos) as pool:
        jobs = [(texts / f"{path.stem}.txt", issues.get(path.stem, []), known) for path in pdfs]
        results = dict(zip((path.stem for path in pdfs), pool.starmap(cut_text, jobs, chunksize=4), strict=True))
    texts2 = args.pdf.parent / "texto2"
    if args.segunda_leitura:
        texts2.mkdir(exist_ok=True)
        failed = [
            path
            for path in pdfs
            if results[path.stem][0] == "ocr"
            and any(act["falta"] and not cut.text for act, cut in zip(issues.get(path.stem, []), results[path.stem][1], strict=True))
        ]
        with Pool(args.processos) as pool:
            for count, _ in enumerate(pool.imap_unordered(second_text, [(path, texts2 / f"{path.stem}.txt") for path in failed]), 1):
                if count % 50 == 0:
                    print(f"segunda leitura: {count} de {len(failed)}", flush=True)
    again = [path for path in pdfs if (texts2 / f"{path.stem}.txt").exists()]
    with Pool(args.processos) as pool:
        jobs = [(texts2 / f"{path.stem}.txt", issues.get(path.stem, []), known) for path in again]
        seconds = dict(zip((path.stem for path in again), pool.starmap(cut_text, jobs, chunksize=4), strict=True))
    entries: list[tuple[dict, Cut]] = []
    for path in pdfs:
        origin, cuts = results[path.stem]
        others = seconds[path.stem][1] if path.stem in seconds else cuts
        for act, first, second in zip(issues.get(path.stem, []), cuts, others, strict=True):
            if act["falta"]:
                entry = {key: act[key] for key in ("id", "registo", "tipo", "numero", "sumario")}
                use_second = bool(second.text and not first.text)
                entries.append((entry | {"jornal": path.stem, "origem": origin + "2" * use_second}, second if use_second else first))
    different = other_subject([(entry["sumario"], cut.text) for entry, cut in entries])
    outcome: Counter[tuple[str, str]] = Counter()
    with (
        (args.saida / "atos.jsonl").open("w", encoding="utf-8") as good,
        (args.saida / "por_cortar.jsonl").open("w", encoding="utf-8") as bad,
    ):
        for position, (entry, result) in enumerate(entries):
            problem = "sumario_diferente" if position in different else result.problem
            if not problem and entry["origem"].startswith("ocr") and not is_signed(result.text):
                problem = "sem_assinatura"
            outcome[entry["origem"], problem or "cortado"] += 1
            if problem:
                bad.write(json.dumps(entry | {"motivo": problem}, ensure_ascii=False) + "\n")
            else:
                good.write(json.dumps(entry | {"texto": result.text}, ensure_ascii=False) + "\n")
    for (origin, status), count in sorted(outcome.items()):
        print(f"{origin}\t{status}\t{count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
