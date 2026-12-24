"""Lê por OCR, em Linux e em várias máquinas, os PDF do DRE que só têm imagem.

Os PDF vêm em partes (`parte-NNN-K.tar`, até 420 MB cada, com `lista-NNN.jsonl` ao lado: uma linha por diploma, com `id`, `num`,
`sumario`, `pdf` e `ficheiro`). Para cada parte escreve `lido-NNN.json.gz` ({ficheiro: {"pag": tsv, "col": tsv}}), que
`scripts/ocr/cortar_partes.py` corta em diplomas.

Até dezembro de 1913 a página parte-se pelos fios das três colunas (`tres_colunas.py`). Daí em diante lê-se inteira e, se
algum diploma do PDF não se conseguir cortar, lê-se outra vez coluna a coluna («col»). As leis e os diplomas em vigor
(nível 1 e 2) leem-se com o modelo `tessdata_best`, que acerta mais números; os outros, e os PDF com mais de 10 páginas, com
o modelo do Ubuntu, três vezes mais rápido e igual nas palavras (medido em 45 diplomas).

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
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts"), str(ROOT / "scripts" / "ocr")]

import tres_colunas  # noqa: E402
from joacores_colunas import _load, bands  # noqa: E402

from leis_portugal.sources.dre import corte  # noqa: E402


FAST = Path("/usr/share/tesseract-ocr/5/tessdata")
WORK = Path(tempfile.gettempdir()) / "dre-ocr"
BEST = WORK / "best"
BEST_URL = "https://raw.githubusercontent.com/tesseract-ocr/tessdata_best/main/por.traineddata"
# O Diário passou de três para duas colunas a 1 de janeiro de 1914 (os nomes dos ficheiros começam pela data).
THREE_COLUMNS_UNTIL = "1914_01"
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


def _write(image: Path, pixels) -> Path:
    path = image.with_suffix(".parte.pgm")
    path.write_bytes(b"P5\n%d %d\n255\n" % (pixels.shape[1], pixels.shape[0]) + pixels.tobytes())
    return path


def _three_columns(image: Path, pixels, model: Path) -> list[list[str]]:
    """Uma lista de linhas por célula. Uma coluna fica com a largura de meia página, para o corte a tratar como coluna."""
    height, width = pixels.shape
    out = []
    for cell in tres_colunas.cells(pixels):
        piece = tres_colunas.cut_cell(pixels, cell)
        full = piece.shape[1] > 0.8 * width
        rows = _rows(_tesseract(_write(image, piece), model, 3 if full else 4), (piece.shape[1], height), 0, cell[0])
        if not full:
            split = [row.split("\t", 4) for row in rows]
            rows = [f"{0.03 + 0.46 * float(x0):.4f}\t{y0}\t{0.03 + 0.46 * float(x1):.4f}\t{y1}\t{text}" for x0, y0, x1, y1, text in split]
        out.append(rows)
    return out


def _page(image: Path, mode: str, model: Path, cache: Path) -> list[list[str]]:
    """Lê uma página, dividida em células (uma só, menos nas de três colunas). A mesma página vem em vários PDF: guarda-se
    pelo conteúdo da imagem."""
    key = cache / f"{hashlib.md5(image.read_bytes()).hexdigest()}-{mode}-{model.name}.json"
    if key.exists():
        return json.loads(key.read_text(encoding="utf-8"))
    pixels = _load(image)
    height, width = pixels.shape
    rows: list[str] = []
    if mode == "tres":
        result = _three_columns(image, pixels, model)
    elif mode == "pag":
        result = [_rows(_tesseract(image, model, 3), (width, height))]
    else:
        for top, bottom, split in bands(pixels):
            for x0, x1 in [(0, width)] if split is None else [(0, split), (split, width)]:
                path = _write(image, pixels[top:bottom, x0:x1])
                rows += _rows(_tesseract(path, model, 3 if split is None else 6), (width, height), x0, top)
        result = [rows]
    partial = key.with_suffix(f".{os.getpid()}")
    partial.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
    partial.rename(key)
    return result


def _read(job: tuple[Path, list[dict], Path]) -> tuple[str, dict]:
    pdf, records, cache = job
    result: dict = {}
    with tempfile.TemporaryDirectory(dir=WORK) as name:
        subprocess.run(["pdftoppm", "-gray", "-r", "300", str(pdf), f"{name}/p"], check=False, capture_output=True, timeout=1800)
        images = sorted(Path(name).glob("p-*.pgm"))
        result["paginas"] = len(images)

        def whole(mode: str, model: Path) -> str:
            blocks = [rows for image in images for rows in _page(image, mode, model, cache)]
            return "".join(f"{number}\t{row}\n" for number, rows in enumerate(blocks, 1) for row in rows)

        if pdf.name < THREE_COLUMNS_UNTIL:
            result["pag"] = whole("tres", FAST)
            return pdf.name, result
        important = min(record["nivel"] for record in records) <= 2 and len(images) <= 10
        result["pag"] = whole("pag", BEST if important else FAST)
        if len(images) <= 10 and any(corte.cut(result["pag"], record["num"], record["sumario"])[0] is None for record in records):
            result["col"] = whole("col", FAST)
    return pdf.name, result


def _safe_read(job: tuple[Path, list[dict], Path]) -> tuple[str, dict]:
    """Um PDF que falha fica registado com o erro e não pára a parte."""
    try:
        return _read(job)
    except (OSError, ValueError, IndexError, KeyError, subprocess.SubprocessError) as exc:
        print(f"falha: {job[0].name}: {type(exc).__name__}: {str(exc)[:150]}", flush=True)
        return job[0].name, {"erro": f"{type(exc).__name__}: {str(exc)[:150]}"}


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
        for name, result in pool.imap_unordered(_safe_read, jobs):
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
    parser.add_argument("--ajuda", help="k/n: máquina a mais; faz as partes pela ordem contrária, sem as que outra já começou")
    parser.add_argument("--processos", type=int, default=os.cpu_count() or 2)
    args = parser.parse_args()
    machine, machines = map(int, args.maquina.split("/"))
    _prepare()
    while True:
        # `total.txt` (número de partes) só aparece quando as descargas acabam.
        total = args.pasta / "total.txt"
        parts = sorted(path.stem[6:] for path in args.pasta.glob("parte-*.ok"))
        mine = [n for n in parts if int(n) % machines == machine and not (args.pasta / f"lido-{n}.json.gz").exists()]
        started = {path.name[6:] for path in args.pasta.glob("a-ler-*")}
        # Uma parte que outra máquina começou não se repete (se essa máquina morrer, apaga-se o `a-ler-NNN`); a que esta
        # deixou a meio tem a cache no disco. Acabadas as suas, a máquina ajuda as outras.
        mine = [n for n in mine if n not in started or (WORK / f"cache-{n}").exists()]
        if args.ajuda or (not mine and total.exists()):
            helper, helpers = map(int, (args.ajuda or "0/1").split("/"))
            missing = [n for n in reversed(parts) if not (args.pasta / f"lido-{n}.json.gz").exists()]
            missing = [n for n in missing if not (args.pasta / f"a-ler-{n}").exists()]
            mine = [n for n in missing if int(n) // 6 % helpers == helper] or missing[helper:]
        if mine:
            (args.pasta / f"a-ler-{mine[0]}").touch()
            part(args.pasta, mine[0], args.processos)
        elif total.exists() and len(parts) >= int(total.read_text()):
            print("FIM", flush=True)
            return
        else:
            time.sleep(30)


if __name__ == "__main__":
    main()
