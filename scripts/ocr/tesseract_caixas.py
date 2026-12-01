"""Experiência de 1/12: OCR com o Tesseract, no formato de `pdftext --caixas` (uma linha por linha reconhecida),
para medir contra a amostra de `avaliacao/ocr-dre/`. Não faz parte da recolha.

Precisa do Tesseract com o modelo de português (`brew install tesseract` e `por.traineddata` do tessdata_best
em /opt/homebrew/share/tessdata) e de `paginas` compilado ao lado deste ficheiro:
    swiftc -O scripts/ocr/paginas.swift -o scripts/ocr/paginas
Uso: tesseract_caixas.py pasta-com-pdf/ nome-da-saida [psm] [parte/partes]
(lê pasta/pdf/*.pdf e escreve pasta/<saida>/NNN.tsv; `parte/partes` divide os PDF por vários processos)"""
import csv
import io
import subprocess
import sys
import tempfile
import time
from pathlib import Path


C, OUT = Path(sys.argv[1]), sys.argv[2]
PSM = sys.argv[3] if len(sys.argv) > 3 else "3"
SHARD, SHARDS = (int(x) for x in (sys.argv[4] if len(sys.argv) > 4 else "0/1").split("/"))
HERE = Path(__file__).parent
(C / OUT).mkdir(exist_ok=True)
for index, pdf in enumerate(sorted((C / "pdf").glob("*.pdf"))):
    if index % SHARDS != SHARD:
        continue
    out = C / OUT / (pdf.stem + ".tsv")
    if out.exists() and out.stat().st_size:
        continue
    start = time.time()
    rows = []
    with tempfile.TemporaryDirectory(dir=C) as tmp:
        subprocess.run([str(HERE / "paginas"), str(pdf), tmp, "300"], check=True, timeout=600)
        if not list(Path(tmp).glob("*.png")):
            print("  sem páginas", flush=True)
        for png in sorted(Path(tmp).glob("*.png")):
            page = int(png.stem)
            res = subprocess.run(["tesseract", str(png), "-", "-l", "por", "--psm", PSM, "tsv"],
                                 capture_output=True, timeout=600, check=False)
            table = list(csv.DictReader(io.StringIO(res.stdout.decode("utf-8", "replace")), delimiter="\t", quoting=csv.QUOTE_NONE))
            size = next((r for r in table if r["level"] == "1"), None)
            if not size:
                print("  tesseract:", res.returncode, res.stderr.decode("utf-8", "replace")[:300], flush=True)
            if not size:
                continue
            W, H = float(size["width"]), float(size["height"])
            lines = {}
            for r in table:
                if r["level"] != "5" or not r["text"].strip():
                    continue
                key = (r["block_num"], r["par_num"], r["line_num"])
                x, y, w, h = (float(r[k]) for k in ("left", "top", "width", "height"))
                lines.setdefault(key, []).append((x, y, x + w, y + h, r["text"]))
            for words in lines.values():
                words.sort()
                x0 = min(w[0] for w in words) / W; y0 = min(w[1] for w in words) / H
                x1 = max(w[2] for w in words) / W; y1 = max(w[3] for w in words) / H
                text = " ".join(w[4] for w in words).replace("\t", " ")
                rows.append(f"{page}\t{x0:.4f}\t{y0:.4f}\t{x1:.4f}\t{y1:.4f}\t{text}\n")
    out.write_text("".join(rows))
    print(pdf.stem, f"{time.time() - start:.0f} s", flush=True)
print("FIM-TESS-OCR", time.strftime("%H:%M"), flush=True)
