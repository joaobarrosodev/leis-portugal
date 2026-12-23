"""Contagens escritas no site, no README e no COMUNICACAO.md, acertadas pelo `reports/coverage.json`.

Uma contagem só muda quando se afasta uma unidade inteira do seu arredondamento, para o texto não andar para trás e
para a frente com poucos registos. A imagem de partilha tem os números desenhados e só se refaz à mão
(`.github/social-preview.py`)."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path


COVERAGE = Path("reports") / "coverage.json"
README = "README.md"
COMMUNICATION = "COMUNICACAO.md"
_SCALES = {"mil": 1_000, "milhão": 1_000_000, "milhões": 1_000_000}


@dataclass(frozen=True)
class Mention:
    """Onde está uma contagem (o primeiro grupo de `pattern`), o que conta e como se arredonda."""

    file: str
    key: str
    pattern: str
    step: int | None = None  # por omissão, a última casa do número escrito
    floor: bool = False  # «mais de N» não pode passar do número real


MENTIONS = (
    Mention(README, "total", r"\| Registos \| ~(\d+ mil):", step=10_000),
    Mention(README, "portugal", r"~(\d+ mil) da legislação nacional"),
    Mention(README, "regional", r"~(\d+ mil) regionais"),
    Mention(README, "uniao-europeia", r"(?:~|cerca de )(\d+ mil) atos(?: da UE|, )"),
    Mention(README, "com-texto", r"~(\d+ mil) com texto pesquisável"),
    Mention(README, "so-pdf", r"~(\d+ mil) só com o PDF oficial"),
    Mention(README, "so-metadados", r"~(\d+ mil) só com metadados"),
    Mention(README, "relacoes", r"~(\d+(?:,\d+)? milhões) de relações"),
    Mention(README, "vigencia-desconhecida", r"`unknown` em cerca de (\d+ mil) dos \d+ mil registos"),
    Mention(README, "total", r"`unknown` em cerca de \d+ mil dos (\d+ mil) registos"),
    Mention(COMMUNICATION, "total", r"[Mm]ais de (\d+ mil) (?:diplomas e atos|registos)", step=10_000, floor=True),
    Mention(COMMUNICATION, "total", r"more than (\d+),000 records", step=10_000, floor=True),
    Mention(COMMUNICATION, "so-pdf", r"[Cc]erca de (\d+ mil) diplomas (?:antigos )?que só existem em PDF"),
    Mention(COMMUNICATION, "uniao-europeia", r"[Cc]erca de (\d+ mil) atos da (?:UE|União Europeia)"),
    Mention(COMMUNICATION, "relacoes", r"[Cc]erca de (\d+(?:,\d+)? milhões) de relações"),
)
_SITE = r'data-conta="([^"]+)">([^<]+)<'


def load_counts(root: Path) -> dict[str, int]:
    coverage = json.loads((root / COVERAGE).read_text(encoding="utf-8"))
    quality, jurisdiction = coverage["by_text_quality"], coverage["by_jurisdiction"]
    return {
        "total": coverage["totals"]["documents"],
        "portugal": jurisdiction["portugal"],
        "uniao-europeia": jurisdiction["european_union"],
        "regional": jurisdiction["regional"],
        "com-texto": quality["texto"],
        "so-pdf": quality["pdf"],
        "so-metadados": quality["metadados"],
        "vigencia-desconhecida": coverage["by_legal_status"]["unknown"],
        "relacoes": sum(coverage["relationships_by_type"].values()),
    }


def rounded(written: str, actual: int, *, step: int | None = None, floor: bool = False) -> str:
    """O texto da contagem para o número real, com a palavra e as casas que já tinha: «364 mil» → «378 mil»."""
    number, _, word = written.strip().partition(" ")
    scale = _SCALES[word] if word else 1_000  # «460,000 records»: só se apanham os milhares
    decimals = len(number.partition(",")[2])
    unit = scale // 10**decimals
    value = round(float(number.replace(",", ".")) * scale)
    step = step or unit
    if (0 <= actual - value < step) if floor else (abs(actual - value) < step):
        return written
    new = (actual // step if floor else round(actual / step)) * step
    return f"{new / scale:.{decimals}f}".replace(".", ",") + (f" {word}" if word else "")


def update_public_counts(root: Path) -> list[str]:
    """Acerta as contagens nos ficheiros e devolve o que mudou, uma linha por contagem."""
    counts = load_counts(root)
    changes: list[str] = []

    def replace(text: str, file: str, mention: Mention) -> str:
        def substitute(match: re.Match[str]) -> str:
            new = rounded(match[1], counts[mention.key], step=mention.step, floor=mention.floor)
            if new == match[1]:
                return match[0]
            changes.append(f"{file} ({mention.key}): {match[1]} → {new}")
            start, end = match.start(1) - match.start(), match.end(1) - match.start()
            return match[0][:start] + new + match[0][end:]

        return re.sub(mention.pattern, substitute, text)

    pages = [path.relative_to(root).as_posix() for path in sorted((root / "pages").rglob("*.html"))]
    for file in (README, COMMUNICATION, *pages):
        path = root / file
        before = path.read_text(encoding="utf-8")
        if file in pages:
            keys = sorted({key for key, _ in re.findall(_SITE, before)})
            mentions = [Mention(file, key, rf'data-conta="{re.escape(key)}">([^<]+)<') for key in keys]
        else:
            mentions = [mention for mention in MENTIONS if mention.file == file]
        after = before
        for mention in mentions:
            after = replace(after, file, mention)
        if after != before:
            path.write_text(after, encoding="utf-8")
    return changes
