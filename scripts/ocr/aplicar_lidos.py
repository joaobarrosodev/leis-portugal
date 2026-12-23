"""Põe nos registos os textos prontos de `cortar_partes.py`, no checkout principal.

    PYTHONPATH=src python scripts/ocr/aplicar_lidos.py prontos.jsonl[.gz] [--ensaio]

Só escreve num registo que ainda diz que só tem o PDF: um texto corrigido ou trazido pelo DRE nunca se perde. A nota e o
aviso dizem que o texto é OCR sem revisão. O PDF não se descarrega outra vez: o SHA-256 vem na lista (`pdf_sha256`)."""

from __future__ import annotations

import argparse
import gzip
import json
from collections import Counter
from datetime import date
from pathlib import Path

from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services import dre_ocr


METHOD = (
    "OCR automático (Tesseract) das páginas do PDF oficial, sem revisão humana nem de um modelo de linguagem; "
    "medido em avaliacao/ocr-dre/README.md"
)
WARNING = "Texto obtido por OCR automático do PDF oficial, sem revisão: tem erros de reconhecimento, também em números. Faz fé o PDF."


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("lista", type=Path)
    parser.add_argument("--raiz", type=Path, default=Path("."))
    parser.add_argument("--ensaio", action="store_true")
    args = parser.parse_args()
    acervo, today, counts = Acervo(args.raiz), date.today().isoformat(), Counter()
    with (gzip.open if args.lista.suffix == ".gz" else open)(args.lista, "rt", encoding="utf-8") as handle:
        for line in handle:
            act = json.loads(line)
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
                    today=today, method=METHOD, warning=WARNING, extraction="OCR automático do PDF oficial, sem revisão",
                )  # fmt: skip
                if not args.ensaio:
                    acervo.write(record, body, path)
                counts["gravados"] += 1
    print(("(ensaio) " if args.ensaio else "") + ", ".join(f"{name}: {number}" for name, number in counts.items()))


if __name__ == "__main__":
    main()
