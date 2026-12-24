"""Parte em células as páginas do Diário do Governo de 1910 a 1913, impressas a três colunas com um fio ao meio.

O Tesseract, a ler a página inteira, junta as linhas de colunas vizinhas. Aqui procuram-se os dois fios verticais, tira-se a
inclinação da digitalização e recorta-se cada coluna. As células vêm por ordem de leitura. Precisa do numpy."""

from __future__ import annotations

import numpy as np


INK = 150
STRIP = 60  # altura, em pontos a 300 ppp, em que se decide se há fio
MIN_RUN = 4  # tiras seguidas para se aceitar um fio (cerca de 2 cm)


def _rule(ink: np.ndarray, low: float, high: float) -> dict[int, int]:
    """{tira: x} do fio vertical entre as frações `low` e `high` da largura."""
    height, width = ink.shape
    left, right = int(low * width), int(high * width)
    window = ink[:, left:right]
    # O fio tem 2 a 5 pontos de largura e pode fugir um ponto para o lado: conta-se a tinta em 3 colunas vizinhas.
    near = window.copy()
    near[:, 1:] |= window[:, :-1]
    near[:, :-1] |= window[:, 1:]
    found: dict[int, int] = {}
    for strip in range(height // STRIP):
        rows = slice(strip * STRIP, (strip + 1) * STRIP)
        filled = near[rows].mean(axis=0)
        best = int(np.argmax(filled))
        if filled[best] >= 0.85:
            run = np.flatnonzero(filled >= 0.85)
            x = int(np.median(run[np.abs(run - best) < 12]))
            # Dos dois lados do fio há branco: um traço de letra ou a margem de um quadro cheio não passa.
            sides = ink[rows, max(0, left + x - 14) : left + x - 5].mean() + ink[rows, left + x + 6 : left + x + 15].mean()
            if sides < 0.35:
                found[strip] = left + x
    if len(found) < MIN_RUN:
        return {}
    # O fio é uma reta: fora dela, é outra coisa.
    strips, xs = np.array(list(found)), np.array(list(found.values()))
    slope = np.median([(b - a) / (t - s) for s, a in found.items() for t, b in found.items() if t - s >= 3] or [0.0])
    base = np.median(xs - slope * strips)
    good = [strip for strip, x in found.items() if abs(x - base - slope * strip) < 12]
    if not good:
        return {}
    # Falhas curtas (o fio partido) preenchem-se.
    line: dict[int, int] = {}
    for a, b in zip(good, [*good[1:], None], strict=True):
        for strip in range(a, b if b is not None and b - a <= 6 else a + 1):
            line[strip] = int(base + slope * strip)
    return line


def _runs(strips: list[int]) -> list[tuple[int, int]]:
    runs: list[list[int]] = []
    for strip in strips:
        if runs and strip == runs[-1][1]:
            runs[-1][1] = strip + 1
        else:
            runs.append([strip, strip + 1])
    return [(a, b) for a, b in runs if b - a >= MIN_RUN]


def _at(rule: dict[int, int], strip: int) -> int:
    return rule[strip] if strip in rule else rule[min(rule, key=lambda known: abs(known - strip))]


def _mean(rule: dict[int, int]) -> float:
    return sum(rule.values()) / max(1, len(rule))


def cells(image: np.ndarray) -> list[tuple[int, int, np.ndarray, np.ndarray]]:
    """(topo, fundo, x da esquerda, x da direita) de cada célula, por ordem de leitura; os x são um por tira."""
    height, width = image.shape
    ink = image < INK
    rules = [_rule(ink, 0.27, 0.42), _rule(ink, 0.58, 0.72)]
    count = -(-height // STRIP)
    zero, full = np.zeros(count, int), np.full(count, width)
    out: list[tuple[int, int, np.ndarray, np.ndarray]] = []

    def split(top: int, bottom: int, left: np.ndarray, right: np.ndarray, pending: list[dict[int, int]]) -> None:
        runs = [(b - a, a, b, rule) for rule in pending for a, b in _runs([s for s in sorted(rule) if top <= s < bottom])]
        if not runs:
            if bottom > top:
                out.append((top * STRIP, min(height, bottom * STRIP), left, right))
            return
        _, a, b, rule = max(runs, key=lambda run: run[0])
        # O fio acaba às vezes um pouco antes do texto.
        a, b = (top if a - top <= 2 else a), (bottom if bottom - b <= 5 else b)
        middle = np.array([_at(rule, strip) for strip in range(count)])
        split(top, a, left, right, pending)
        split(a, b, left, middle, [other for other in pending if other is not rule and _mean(other) < _mean(rule)])
        split(a, b, middle, right, [other for other in pending if other is not rule and _mean(other) > _mean(rule)])
        split(b, bottom, left, right, pending)

    split(0, count, zero, full, rules)
    return out


def cut_cell(image: np.ndarray, cell: tuple[int, int, np.ndarray, np.ndarray]) -> np.ndarray:
    """A célula endireitada, sem os fios."""
    top, bottom, left, right = cell
    width = int(np.median((right - left)[top // STRIP : max(top // STRIP + 1, bottom // STRIP)]))
    piece = np.full((bottom - top, width), 255, np.uint8)
    for strip in range(top // STRIP, -(-bottom // STRIP)):
        y0, y1 = max(top, strip * STRIP), min(bottom, (strip + 1) * STRIP)
        x0, x1 = left[strip] + (5 if left[strip] else 0), right[strip] - (5 if right[strip] < image.shape[1] else 0)
        part = image[y0:y1, x0:x1][:, :width]
        piece[y0 - top : y1 - top, : part.shape[1]] = part
    return piece
