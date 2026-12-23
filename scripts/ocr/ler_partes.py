"""Lê por OCR, em Linux e em várias máquinas, os PDF do DRE que só têm imagem.

Os PDF vêm em partes (`parte-NNN-K.tar`, até 420 MB cada, com `lista-NNN.jsonl` ao lado: uma linha por diploma, com `id`, `num`,
`sumario`, `pdf` e `ficheiro`). Para cada parte escreve `lido-NNN.json.gz` ({ficheiro: {"pag": tsv, "col": tsv}}), que
`scripts/ocr/cortar_partes.py` corta em diplomas.

A página lê-se inteira. Se algum diploma do PDF não se conseguir cortar, lê-se outra vez coluna a coluna com o modelo
`tessdata_best` («col»). As leis e os diplomas em vigor (nível 1 e 2) leem-se logo com o `tessdata_best`, que acerta mais
números; os outros com o modelo do Ubuntu, três vezes mais rápido e igual nas palavras (medido em 45 diplomas).

    sudo apt-get install -y tesseract-ocr tesseract-ocr-por poppler-utils
    python3 scripts/ocr/ler_partes.py /mnt/project-files/dre-ocr --maquina 0/5

Retoma onde ficou: uma parte com `lido-NNN.json.gz` não se repete, e espera pelas partes que ainda não chegaram."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time
import urllib.request
from multiprocessing import Pool
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]

from joacores_colunas import _load, bands  # noqa: E402

from leis_portugal.sources.dre import corte  # noqa: E402


FAST = Path("/usr/share/tesseract-ocr/5/tessdata")
WORK = Path(tempfile.gettempdir()) / "dre-ocr"
BEST = WORK / "best"
BEST_URL = "https://raw.githubusercontent.com/tesseract-ocr/tessdata_best/main/por.traineddata"
ENV = {**os.environ, "OMP_THREAD_LIMIT": "1"}


def _tesseract(image: Path, model: Path, psm: int) -> str:
    command = ["tesseract", str(image), "-", "--tessdata-dir", str(model), "-l", "por", "--psm", str(psm), "tsv"]
    try:
        return subprocess.run(command, capture_output=True, env=ENV, timeout=400, check=False).stdout.decode("utf-8", "replace")
    except subprocess.TimeoutExpired:
        return ""


def _rows(table: str, size: tuple[int, int], x: int = 0, y: int = 0) -> list[str]:
    """As linhas no formato de `ocr.parse`, sem a página."""
    width, height = size
    lines: dict[tuple[str, str, str], list[tuple[float, float, float, float, str]]] = {}
    for row in csv.DictReader(io.StringIO(table), delimiter="\t", quoting=csv.QUOTE_NONE):
        if row.get("level") == "5" and (row.get("text") or "").strip():
            left, top, w, h = (float(row[key]) for key in ("left", "top", "width", "height"))
            box = (left + x, top + y, left + w + x, top + h + y, row["text"])
            lines.setdefault((row["block_num"], row["par_num"], row["line_num"]), []).append(box)
    out = []
    for words in lines.values():
        words.sort()
        x0, y0 = min(word[0] for word in words) / width, min(word[1] for word in words) / height
        x1, y1 = max(word[2] for word in words) / width, max(word[3] for word in words) / height
        out.append(f"{x0:.4f}\t{y0:.4f}\t{x1:.4f}\t{y1:.4f}\t{' '.join(word[4] for word in words)}")
    return out


def _page(image: Path, mode: str, model: Path, cache: Path) -> list[str]:
    """Lê uma página. A mesma página vem em vários PDF: guarda-se pelo conteúdo da imagem."""
    key = cache / f"{hashlib.md5(image.read_bytes()).hexdigest()}-{mode}-{model.name}"
    if key.exists():
        return key.read_text(encoding="utf-8").splitlines()
    pixels = _load(image)
    height, width = pixels.shape
    rows: list[str] = []
    if mode == "pag":
        rows = _rows(_tesseract(image, model, 3), (width, height))
    else:
        for top, bottom, split in bands(pixels):
            for x0, x1 in [(0, width)] if split is None else [(0, split), (split, width)]:
                piece = pixels[top:bottom, x0:x1]
                path = image.with_suffix(".parte.pgm")
                path.write_bytes(b"P5\n%d %d\n255\n" % (piece.shape[1], piece.shape[0]) + piece.tobytes())
                rows += _rows(_tesseract(path, model, 3 if split is None else 6), (width, height), x0, top)
    partial = key.with_suffix(f".{os.getpid()}")
    partial.write_text("\n".join(rows), encoding="utf-8")
    partial.rename(key)
    return rows


def _read(job: tuple[Path, list[dict], Path]) -> tuple[str, dict[str, str]]:
    pdf, records, cache = job
    model = BEST if min(record["nivel"] for record in records) <= 2 else FAST
    result: dict[str, str] = {}
    with tempfile.TemporaryDirectory(dir=WORK) as name:
        subprocess.run(["pdftoppm", "-gray", "-r", "300", str(pdf), f"{name}/p"], check=False, capture_output=True, timeout=1800)
        images = sorted(Path(name).glob("p-*.pgm"))

        def whole(mode: str, model: Path) -> str:
            return "".join(f"{number}\t{row}\n" for number, image in enumerate(images, 1) for row in _page(image, mode, model, cache))

        result["pag"] = whole("pag", model)
        if len(images) <= 30 and any(corte.cut(result["pag"], record["num"], record["sumario"])[0] is None for record in records):
            result["col"] = whole("col", BEST)
    return pdf.name, result


def _prepare() -> None:
    WORK.mkdir(exist_ok=True)
    if not (BEST / "por.traineddata").exists():
        shutil.rmtree(BEST, ignore_errors=True)
        BEST.mkdir()
        for folder in ("configs", "tessconfigs"):
            shutil.copytree(FAST / folder, BEST / folder)
        urllib.request.urlretrieve(BEST_URL, BEST / "por.traineddata.t")
        (BEST / "por.traineddata.t").rename(BEST / "por.traineddata")


def part(folder: Path, number: str, workers: int) -> None:
    local, cache = WORK / f"pdf-{number}", WORK / f"cache-{number}"
    for path in (local, cache):
        path.mkdir(exist_ok=True)
    for piece in sorted(folder.glob(f"parte-{number}-*.tar")):
        with tarfile.open(piece) as tar:
            tar.extractall(local, filter="data")
    by_file: dict[str, list[dict]] = {}
    for line in (folder / f"lista-{number}.jsonl").read_text(encoding="utf-8").splitlines():
        record = json.loads(line)
        by_file.setdefault(record["ficheiro"], []).append(record)
    jobs = [(local / name, records, cache) for name, records in by_file.items() if (local / name).exists()]
    start, done = time.time(), {}
    with Pool(workers) as pool:
        for name, result in pool.imap_unordered(_read, jobs):
            done[name] = result
            if len(done) % 100 == 0:
                print(f"parte {number}: {len(done)}/{len(jobs)} em {(time.time() - start) / 60:.0f} min", flush=True)
    data = gzip.compress(json.dumps(done, ensure_ascii=False).encode())
    (folder / f"lido-{number}.t").write_bytes(data)
    (folder / f"lido-{number}.t").rename(folder / f"lido-{number}.json.gz")
    shutil.rmtree(local)
    shutil.rmtree(cache)
    print(f"parte {number} pronta: {len(done)} PDF em {(time.time() - start) / 60:.0f} min", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pasta", type=Path)
    parser.add_argument("--maquina", default="0/1", help="k/n: faz as partes cujo número a dividir por n dá resto k")
    parser.add_argument("--processos", type=int, default=os.cpu_count() or 2)
    args = parser.parse_args()
    machine, machines = map(int, args.maquina.split("/"))
    _prepare()
    while True:
        # `total.txt` (número de partes) só aparece quando as descargas acabam.
        total = args.pasta / "total.txt"
        parts = sorted(path.stem[6:] for path in args.pasta.glob("parte-*.ok"))
        mine = [n for n in parts if int(n) % machines == machine and not (args.pasta / f"lido-{n}.json.gz").exists()]
        if mine:
            part(args.pasta, mine[0], args.processos)
        elif total.exists() and len(parts) >= int(total.read_text()):
            print("FIM", flush=True)
            return
        else:
            time.sleep(30)


if __name__ == "__main__":
    main()
