"""Põe nos registos o texto corrigido por visão (`.cache/ocr-dre/corrida/corrigido/`), no checkout principal.

    PYTHONPATH=src python scripts/ocr/aplicar.py .cache/ocr-dre/corrida /caminho/do/checkout/principal [--ensaio]

Para cada texto corrigido: lê o registo (pelo `caminho` do manifesto), confirma que ainda só tem o PDF
(aviso «o registo liga apenas ao PDF oficial») e escreve o texto com `dre_ocr.apply_text`: nota e aviso
de OCR, conteúdo-fonte = PDF (URL e SHA-256). Um texto sem corpo, ou com marcas que não são do diploma,
fica de fora e vai para a lista dos recusados, como os ids de `excluidos.txt`. Com `--ensaio` não escreve nada, só conta.

Com `--so id1,id2,…`, só esses ids, mesmo que estejam em `excluidos.txt` (pedidos um a um: por exemplo, o
revogador de outro diploma, que é preciso ter texto para provar a revogação). A lista dos recusados não muda.
"""

from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path

from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services import dre_ocr


sys.path.insert(0, str(Path(__file__).parent))
from lotes import excluded  # noqa: E402


# Frases do modelo, e não do diploma, que não podem ir parar ao registo.
_FOREIGN = re.compile(r"\b(?:[on]o rascunho|n[aã]o consegui|nota do (?:corretor|revisor))\b|\[nota", re.I)


# Como o texto foi obtido: fica na nota e no `derived_material` de cada registo (rastreabilidade).
METHOD = (
    "OCR das páginas do PDF oficial (Tesseract; o Vision quando o Tesseract não encontra o título), corrigido por um "
    "modelo de linguagem (Claude Opus) a ler as imagens das páginas, linha a linha, sem modernizar nem completar "
    "(avaliacao/ocr-dre/CORRIGIR.md); verificação às cegas em amostras de 63 e 40 diplomas, sem números errados"
)
WARNING = (
    "Texto obtido por OCR do PDF oficial e corrigido por um modelo de linguagem a ler as páginas: pode ter erros. "
    "Faz fé o documento original."
)


def body_of(markdown: str) -> str | None:
    parts = markdown.split("\n\n", 2)
    if len(parts) < 3 or not parts[0].startswith("# ") or not parts[1].startswith("> Texto obtido por OCR"):
        return None
    text = parts[2].strip()
    return text if len(re.sub(r"\W", "", text)) >= 40 else None


def main() -> None:
    run, main_checkout = Path(sys.argv[1]), Path(sys.argv[2])
    dry = "--ensaio" in sys.argv
    only = None
    if "--so" in sys.argv:
        only = {item.strip() for item in sys.argv[sys.argv.index("--so") + 1].split(",") if item.strip()}
    acervo = Acervo(main_checkout)
    manifest = {}
    for line in (run / "manifesto.jsonl").open(encoding="utf-8"):
        entry = json.loads(line)
        manifest[entry["id"].replace(":", "_")] = entry
    today = date.today().isoformat()
    skip = excluded(run) - (only or set())
    written, refused = 0, []
    for path in sorted((run / "corrigido").glob("*.md")):
        entry = manifest.get(path.stem)
        if only is not None and (entry is None or entry["id"] not in only):
            continue
        if entry is None:
            refused.append({"ficheiro": path.name, "motivo": "não está no manifesto"})
            continue
        if entry["id"] in skip:
            refused.append({"id": entry["id"], "motivo": "excluído (excluidos.txt)"})
            continue
        text = body_of(path.read_text(encoding="utf-8"))
        if text is None or _FOREIGN.search(text):
            refused.append({"id": entry["id"], "motivo": "texto vazio ou com frases que não são do diploma"})
            continue
        record_path = main_checkout / "data" / entry["caminho"]
        record, _body = acervo.read(record_path)
        if not any(dre_ocr.PDF_ONLY_WARNING in warning for warning in record.validation.warnings):
            refused.append({"id": entry["id"], "motivo": "o registo já não está só com o PDF"})
            continue
        if not dry:
            body = dre_ocr.apply_text(record, text, pdf_url=entry["url"], pdf_sha256=entry["pdf_sha256"],
                                      pages=entry.get("paginas") or 1, today=today, method=METHOD, warning=WARNING,
                                      extraction="OCR do PDF oficial, corrigido por modelo de visão")
            acervo.write(record, body, record_path)
        written += 1
    if only is None:
        (run / "aplicar-recusados.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in refused), encoding="utf-8")
    elif refused:
        print("recusados:", json.dumps(refused, ensure_ascii=False))
    print(f"{'(ensaio) ' if dry else ''}escritos {written}, recusados {len(refused)}")


if __name__ == "__main__":
    main()
