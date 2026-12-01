"""Rascunhos para a correção por visão das leis do DRE só com PDF (decisão de 1/12, `PENDENTE.md`).

Para cada registo da lista: descarrega o PDF oficial, faz OCR com o Tesseract (o Vision só quando o
Tesseract não encontra o título), corta o diploma (`leis_portugal.sources.dre.ocr`) e grava o rascunho.
Retoma onde ficou: o que já está no manifesto não se repete.

Corre fora do sandbox (o Vision e a rede precisam), no checkout do worktree:
    swiftc -O scripts/ocr/paginas.swift -o scripts/ocr/paginas
    swiftc -O scripts/pdftext.swift -o .cache/pdftext
    PYTHONPATH=src python scripts/ocr/preparar.py lista.txt /caminho/do/checkout/principal .cache/ocr-dre

`lista.txt` tem um caminho de registo por linha, relativo a `data/`. No destino ficam `pdf/`, `rascunho/`
e `manifesto.jsonl` (uma linha por registo: aceite com o rascunho, ou rejeitado com o motivo).
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import os
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.dre_ocr import boxes
from leis_portugal.sources.dre import ocr


HERE = Path(__file__).parent
PAGINAS = HERE / "paginas"
WORKERS = int(os.environ.get("OCR_WORKERS", "8"))
_lock = threading.Lock()
_last_request = [0.0]


def _download(url: str, target: Path) -> bytes:
    if target.exists() and target.stat().st_size:
        return target.read_bytes()
    for attempt in range(4):
        with _lock:  # no máximo 4 pedidos por segundo ao DRE
            wait = _last_request[0] + 0.25 - time.time()
            if wait > 0:
                time.sleep(wait)
            _last_request[0] = time.time()
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "leis-portugal (OCR de diplomas antigos)"})
            with urllib.request.urlopen(request, timeout=120) as response:
                data = response.read()
            if data.startswith(b"%PDF"):
                target.write_bytes(data)
                return data
        except OSError:
            pass
        time.sleep(5 * (attempt + 1))
    raise OSError(f"não foi possível descarregar {url}")


def tesseract_tsv(pdf: Path, workdir: Path) -> str:
    rows = []
    with tempfile.TemporaryDirectory(dir=workdir) as tmp:
        subprocess.run([str(PAGINAS), str(pdf), tmp, "300"], check=True, timeout=900)
        for png in sorted(Path(tmp).glob("*.png")):
            res = subprocess.run(["tesseract", str(png), "-", "-l", "por", "--psm", "3", "tsv"],
                                 capture_output=True, timeout=600, check=False, env={**os.environ, "OMP_THREAD_LIMIT": "1"})
            table = list(csv.DictReader(io.StringIO(res.stdout.decode("utf-8", "replace")), delimiter="\t", quoting=csv.QUOTE_NONE))
            size = next((r for r in table if r["level"] == "1"), None)
            if not size:
                continue
            width, height = float(size["width"]), float(size["height"])
            lines: dict[tuple[str, str, str], list[tuple[float, float, float, float, str]]] = {}
            for r in table:
                if r["level"] == "5" and r["text"].strip():
                    x, y, w, h = (float(r[k]) for k in ("left", "top", "width", "height"))
                    lines.setdefault((r["block_num"], r["par_num"], r["line_num"]), []).append((x, y, x + w, y + h, r["text"]))
            for words in lines.values():
                words.sort()
                x0, y0 = min(w[0] for w in words) / width, min(w[1] for w in words) / height
                x1, y1 = max(w[2] for w in words) / width, max(w[3] for w in words) / height
                text = " ".join(w[4] for w in words).replace("\t", " ")
                rows.append(f"{int(png.stem)}\t{x0:.4f}\t{y0:.4f}\t{x1:.4f}\t{y1:.4f}\t{text}\n")
    return "".join(rows)


def safe(record_id: str) -> str:
    return record_id.replace(":", "_")


def one(acervo: Acervo, data_root: Path, rel: str, out: Path, pdftext: str) -> dict:
    record, _body = acervo.read(data_root / rel)
    url = record.publication.pdf_url if record.publication else None
    entry = {"id": record.id, "caminho": rel, "titulo": record.title, "numero": record.official_number or "", "url": url}
    if not url or not entry["numero"]:
        return {**entry, "rejeitado": "sem PDF ou sem número oficial"}
    pdf_path = out / "pdf" / f"{safe(record.id)}.pdf"
    data = _download(url, pdf_path)
    entry["pdf"] = str(pdf_path.resolve())
    entry["pdf_sha256"] = hashlib.sha256(data).hexdigest()
    tsv = tesseract_tsv(pdf_path, out)
    entry["paginas"] = len({line.split("\t", 1)[0] for line in tsv.splitlines() if line.strip()})
    text, motor = ocr.diploma_text(tsv, entry["numero"]), "tesseract"
    if text is None:
        text, motor = ocr.diploma_text(boxes(data, pdftext), entry["numero"]), "vision"
    if text is None:
        return {**entry, "rejeitado": "título não encontrado ou ordem das linhas sem confiança"}
    draft = out / "rascunho" / f"{safe(record.id)}.md"
    draft.write_text(
        f"# {record.title}\n\n> Texto obtido por OCR do PDF oficial: pode ter erros de reconhecimento. "
        f"[Ver documento original]({url})\n\n{text}\n", encoding="utf-8"
    )
    return {**entry, "motor": motor, "rascunho": str(draft.resolve())}


def main() -> None:
    lista, main_checkout, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    pdftext = os.environ.get("LEIS_PORTUGAL_PDFTEXT", ".cache/pdftext")
    for sub in ("pdf", "rascunho"):
        (out / sub).mkdir(parents=True, exist_ok=True)
    manifest = out / "manifesto.jsonl"
    done = set()
    if manifest.exists():
        done = {json.loads(line)["caminho"] for line in manifest.read_text(encoding="utf-8").splitlines() if line.strip()}
    todo = [line.strip() for line in lista.read_text().splitlines() if line.strip() and line.strip() not in done]
    acervo, data_root = Acervo(main_checkout), main_checkout / "data"
    print(f"{len(done)} feitos, {len(todo)} por fazer", flush=True)
    start, count = time.time(), 0
    with ThreadPoolExecutor(max_workers=WORKERS) as pool, manifest.open("a", encoding="utf-8") as handle:
        futures = {pool.submit(one, acervo, data_root, rel, out, pdftext): rel for rel in todo}
        for future in as_completed(futures):
            rel = futures[future]
            try:
                entry = future.result()
            except Exception as exc:  # noqa: BLE001 - uma falha não pára a corrida; fica no manifesto para repetir
                print(f"falha: {rel}: {type(exc).__name__}: {str(exc)[:150]}", flush=True)
                continue
            with _lock:
                handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
                handle.flush()
            count += 1
            if count % 25 == 0:
                rate = count / (time.time() - start)
                print(f"[{len(done) + count}/{len(done) + len(todo)}] {rate * 3600:.0f}/h", flush=True)
    print("FIM-PREPARAR", time.strftime("%d/%m %H:%M"), flush=True)


if __name__ == "__main__":
    main()
