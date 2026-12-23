"""Põe nos registos os textos de `cortar_nomes.py`, já sem dados de particulares, no checkout principal.

    PYTHONPATH=src python scripts/ocr/aplicar_lidos.py prontos-limpos.jsonl[.gz] [--ensaio]

Só escreve num registo que ainda diz que só tem o PDF: um texto corrigido ou trazido pelo DRE nunca se perde. A nota e o
aviso dizem que o texto é OCR sem revisão e, se for o caso, que se cortaram dados de particulares. Um sumário com esses dados
vai para `reports/sumarios-sem-particulares.jsonl`, que o `Acervo` aplica. O PDF não se descarrega outra vez: o SHA-256 vem na lista (`pdf_sha256`)."""

from __future__ import annotations

import argparse
import gzip
import json
import re
from collections import Counter
from datetime import date
from pathlib import Path

from leis_portugal.infrastructure.clean_summaries import CLEAN_SUMMARIES_FILE, load_clean_summaries
from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services import dre_ocr


METHOD = (
    "OCR automático (Tesseract) das páginas do PDF oficial, sem revisão humana nem de um modelo de linguagem; "
    "medido em avaliacao/ocr-dre/README.md"
)
WARNING = "Texto obtido por OCR automático do PDF oficial, sem revisão: tem erros de reconhecimento, também em números. Faz fé o PDF."
CUT_METHOD = "; os nomes e outros dados de particulares foram cortados (nomes em iniciais)"
CUT_WARNING = " Os nomes de particulares estão em iniciais, e as moradas e os números de identificação foram cortados."
_INITIALS = re.compile(r"(?:\b[A-ZÀ-Ü]\.\.\.\s*(?:(?:d[aeo]s?|e)\s+(?=[A-ZÀ-Ü]\.\.\.))?)+")


def add_summaries(root: Path, acts: list[dict]) -> int:
    """Junta à lista de sumários limpos os que tinham particulares, com `[nome]` no lugar das iniciais."""
    known = load_clean_summaries(root)
    lines = []
    for act in acts:
        if "sumario_limpo" in act and act["id"] not in known:
            summary = _INITIALS.sub(lambda found: "[nome]" + found[0][len(found[0].rstrip()) :], act["sumario_limpo"])
            lines.append(json.dumps({"id": act["id"], "sumario": summary}, ensure_ascii=False) + "\n")
    if lines:
        with (root / CLEAN_SUMMARIES_FILE).open("a", encoding="utf-8") as handle:
            handle.writelines(lines)
    return len(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("lista", type=Path)
    parser.add_argument("--raiz", type=Path, default=Path("."))
    parser.add_argument("--ensaio", action="store_true")
    args = parser.parse_args()
    with (gzip.open if args.lista.suffix == ".gz" else open)(args.lista, "rt", encoding="utf-8") as handle:
        acts = [json.loads(line) for line in handle]
    if any("cortes" not in act for act in acts):
        parser.error("esta lista não passou por cortar_nomes.py: pode ter nomes de particulares")
    if not args.ensaio:
        add_summaries(args.raiz, acts)
    acervo, today, counts = Acervo(args.raiz), date.today().isoformat(), Counter()
    for act in acts:
        path = args.raiz / act["caminho"]
        if not path.exists():
            counts["sem registo"] += 1
            continue
        record, _body = acervo.read(path)
        if record.id != act["id"]:
            counts["id diferente"] += 1
        elif not any(dre_ocr.PDF_ONLY_WARNING in warning for warning in record.validation.warnings):
            counts["já tem texto"] += 1
        else:
            body = dre_ocr.apply_text(
                record, act["texto"], pdf_url=act["pdf"], pdf_sha256=act["pdf_sha256"], pages=act["paginas"],
                today=today, method=METHOD + (CUT_METHOD if act["cortes"] else ""), warning=WARNING + (CUT_WARNING if act["cortes"] else ""),
                extraction="OCR automático do PDF oficial, sem revisão",
            )  # fmt: skip
            if not args.ensaio:
                acervo.write(record, body, path)
            counts["gravados"] += 1
    print(("(ensaio) " if args.ensaio else "") + ", ".join(f"{name}: {number}" for name, number in counts.items()))


if __name__ == "__main__":
    main()
