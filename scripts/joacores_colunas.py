"""Segunda leitura de uma página digitalizada do Jornal Oficial dos Açores, coluna a coluna.

O Tesseract, a ler a página inteira, junta às vezes o título de um ato à linha da outra coluna («Despacho Normativo
n.º 61/83 onistas de enfermaria»). Aqui parte-se primeiro a página em faixas, pelo branco entre as duas colunas, e lê-se
cada metade à parte. Demora mais e parte tabelas ao meio, por isso só serve para os atos que a primeira leitura não deu.

Precisa do numpy."""

from __future__ import annotations

import os
import subprocess
import tempfile
from pathlib import Path

import numpy as np


INK = 140
GUTTER = 14  # largura mínima do branco entre colunas, em pontos da imagem a 200 ppp
MIN_HEIGHT = 70  # cerca de três linhas


def _load(path: Path) -> np.ndarray:
    _, size, _, data = path.read_bytes().split(b"\n", 3)
    width, height = map(int, size.split())
    return np.frombuffer(data, np.uint8, width * height).reshape(height, width)


def bands(image: np.ndarray) -> list[tuple[int, int, int | None]]:
    """Faixas (topo, fundo, separação): a separação é o x entre as colunas, ou None se a faixa vai de lado a lado."""
    height, width = image.shape
    ink = image < INK
    left, right, half = int(0.44 * width), int(0.56 * width), GUTTER // 2
    total = np.cumsum(np.pad(ink[:, left - half : right + half].astype(np.int32), ((0, 0), (1, 0))), axis=1)
    clear = total[:, 2 * half :] - total[:, : -2 * half] <= 1
    offset = int(np.argmax(clear.sum(axis=0)))
    split = left + offset
    found: list[tuple[int, int, int | None]] = []
    done, start = 0, None
    for y in range(height + 1):
        if y < height and clear[y, offset]:
            start = y if start is None else start
        elif start is not None:
            sides = ink[start:y, int(0.05 * width) : split], ink[start:y, split : int(0.95 * width)]
            if y - start >= MIN_HEIGHT and all(side.sum() > 400 for side in sides):
                if start > done:
                    found.append((done, start, None))
                found.append((start, y, split))
                done = y
            start = None
    if done < height:
        found.append((done, height, None))
    return found


def read_page(pdf: Path, page: int) -> str:
    texts = []
    with tempfile.TemporaryDirectory() as name:
        folder = Path(name)
        subprocess.run(
            ["pdftoppm", "-r", "200", "-gray", "-f", str(page), "-l", str(page), "-singlefile", str(pdf), str(folder / "p")], check=False
        )
        if not (folder / "p.pgm").exists():
            return ""
        image = _load(folder / "p.pgm")

        def read(part: np.ndarray, layout: str) -> None:
            if (part < INK).sum() < 150 or part.shape[0] < 14:
                return
            part = np.pad(part, 12, constant_values=255)
            (folder / "q.pgm").write_bytes(b"P5\n%d %d\n255\n" % (part.shape[1], part.shape[0]) + part.tobytes())
            command = ["tesseract", str(folder / "q.pgm"), "-", "-l", "por", "--psm", layout]
            output = subprocess.run(command, capture_output=True, check=False, env={**os.environ, "OMP_THREAD_LIMIT": "1"}).stdout
            texts.append(output.decode("utf-8", "replace").replace("\f", ""))

        for top, bottom, split in bands(image):
            if split is None:
                read(image[top:bottom], "6" if bottom - top < 200 else "3")
            else:
                read(image[top:bottom, :split], "4")
                read(image[top:bottom, split:], "4")
    return "\n".join(texts)
