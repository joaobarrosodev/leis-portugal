"""Põe nos registos dos Açores o texto cortado dos números completos do Jornal Oficial.

Só mexe nos registos que o DRE deixou sem texto nem PDF. A lista vem de `scripts/joacores_preparar.py`, já sem os
atos em que apareça algum particular. O texto fica com um aviso de onde veio e, nos digitalizados, de que é OCR e pode
ter erros; o conteúdo-fonte passa a ser o PDF do número (URL e SHA-256). Uma recolha posterior do DRE que continue sem
texto não o apaga (`keep_ocr_text`), e uma que traga o texto substitui-o.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from collections.abc import Iterable
from pathlib import Path
from statistics import quantiles

from leis_portugal.domain.record import SOURCE_GAP_PREFIX, LegalRecord, utc_now
from leis_portugal.domain.structure import article_structure
from leis_portugal.infrastructure.repository import (
    ISSUE_NOTE_PREFIX,
    ISSUE_WARNING,
    NO_TEXT_WARNING,
    OCR_NOTE_PREFIX,
    OCR_WARNING,
    Acervo,
)
from leis_portugal.sources.joacores import SITE_URL


_REQUIRED = ("id", "registo", "jornal", "origem", "texto", "pdf_sha256")
_ARTICLE = re.compile(r"^Art(?:igo|\.[º°o]?)\s*(\d+(?:\s*[.,]?\s*[º°ª.]*)?(?:-[A-Z])?|[ÚU]nico)\s*$", re.I)
_MARKER = re.compile(
    r"^(?:\d{1,3}(?:\.\d{1,2})*\s?[-–—.)º°]|[a-zA-Z]{1,2}\)|[ivxIVX]{1,5}\s?[-–—)]|[-–—•]\s|Art(?:igo|\.)\s*\d|Artigo\s+[ÚU]nico|"
    r"ANEXO|Anexo\b|CAP[ÍI]TULO|Cap[íi]tulo\b|SEC[ÇC][ÃA]O|Sec[çc][ãa]o\s+[IVX]|Considerando\b|Assim,|Aprovad[ao] em\b|Assinad[ao] )"
)
_DATE_LINE = re.compile(r"^\W*,?\s*(?:de\s+)?\d{1,2}[º°.]?\s+de\s+[A-Za-zç]+(?:\s+de\s+\d{4})?\W*$")


def paragraphs(text: str) -> list[str]:
    """As linhas do jornal juntas em parágrafos: uma linha continua a anterior se esta enche a coluna ou acaba com uma
    palavra partida. As linhas curtas (quadros, assinaturas, títulos) ficam como estão."""
    lines = [re.sub(r"[ \t\u00a0]+", " ", line).strip() for line in text.splitlines()]
    lengths = [len(line) for line in lines if line]
    full = 0.75 * quantiles(lengths, n=10)[7] if len(lengths) > 1 else 0
    result: list[str] = []
    previous, gap = "", False
    for line in lines:
        if not line:
            gap = True
            continue
        broken = bool(re.search(r"[^\W\d_]-$", previous)) and line[:1].islower()
        continues = previous and not gap and len(previous) >= full and not _MARKER.match(line) and not _ends(previous, line)
        if broken:
            result[-1] = result[-1][:-1] + line
        elif continues:
            result[-1] += line if re.search(r"\w[-/]$", previous) else f" {line}"
        else:
            result.append(line)
        previous, gap = line, False
    return result


def _ends(previous: str, line: str) -> bool:
    return bool(re.search(r"[.;:!?][»”\")]?$", previous)) and not line[:1].islower()


def body_text(text: str, *, ocr: bool = False) -> str:
    """O texto em Markdown, sem o título (é o do registo) e com os artigos em cabeçalhos, como nos registos do DRE.

    O OCR lê muitas vezes o «º» como um algarismo («Artigo 162» é o 16.º): tira-se quando o número que fica é o do artigo
    a seguir ao anterior."""
    lines = text.strip().split("\n")[1:]
    while lines and (not lines[0].strip() or _DATE_LINE.match(lines[0].strip())):
        lines.pop(0)
    items = paragraphs("\n".join(lines))
    quoted = _quoted(items)
    output: list[str] = []
    index = last = 0
    while index < len(items):
        item = items[index]
        match = None if index in quoted else _ARTICLE.match(item)
        if match:
            number = re.sub(r"[\s.,]+", "", match.group(1)).replace("°", "º")
            number = re.sub(r"^(\d+)º?", r"\1.º", number)
            if digits := re.fullmatch(r"(\d+)\.º", number):
                last = int(digits[1][:-1]) if ocr and digits[1][:-1] == str(last + 1) else int(digits[1])
                number = f"{last}.º"
            heading = f"###### Artigo {number}"
            following = items[index + 1] if index + 1 < len(items) else ""
            if _is_epigraph(following) and index + 2 < len(items):
                heading += f" — {following.strip('()')}"
                index += 1
            output.append(heading)
        else:
            output.append(_escape(item))
        index += 1
    return "\n\n".join(output)


def _quoted(items: list[str]) -> set[int]:
    """Os parágrafos entre aspas: os artigos de outro diploma, citados numa alteração, não são artigos deste. Se as aspas
    nunca fecham, a citação vai até ao artigo que continua a numeração de antes."""
    result: set[int] = set()
    last = index = 0
    while index < len(items):
        if match := _ARTICLE.match(items[index]):
            last = _number(match) or last
        if re.match(r"[«“\"]", items[index]):
            end = next((i for i in range(index, len(items)) if re.search(r"[»”“\"]\W*$", items[i][1:])), None)
            if end is None:
                articles = ((i, _ARTICLE.match(items[i])) for i in range(index + 1, len(items)))
                end = next((i for i, match in articles if match and _number(match) == last + 1), len(items)) - 1
            result.update(range(index, end + 1))
            index = end
        index += 1
    return result


def _number(match: re.Match[str]) -> int | None:
    digits = re.match(r"\d+", match.group(1))
    return int(digits[0]) if digits else None


def _is_epigraph(line: str) -> bool:
    return len(line) <= 90 and line.lstrip("(")[:1].isupper() and not re.search(r"[.;:,]$", line) and not _MARKER.match(line)


def _escape(text: str) -> str:
    """O OCR dos quadros deixa sinais que o Markdown lia como títulos, citações, realces ou HTML."""
    text = re.sub(r"([*_`<\\])", r"\\\1", text)
    return re.sub(r"^([#>+=]|~{3})", r"\\\1", text)


def apply_issue_text(record: LegalRecord, entry: dict, *, today: str) -> str:
    """Põe no registo a nota, o aviso e o conteúdo-fonte, e devolve o corpo a gravar."""
    url = f"{SITE_URL}/pdf/jornais/{entry['jornal']}.pdf"
    ocr = entry["origem"].startswith("ocr")
    if ocr:
        how = "OCR (Tesseract, português) do número digitalizado, sem correção"
        banner = "Texto obtido por OCR do número digitalizado do Jornal Oficial: pode ter erros, linhas trocadas ou partes em falta."
        prefix, warning, method = OCR_NOTE_PREFIX, OCR_WARNING, "OCR do PDF oficial"
    else:
        how = "texto do próprio PDF"
        banner = "Texto tirado do PDF do número completo do Jornal Oficial: os quadros podem estar desformatados."
        prefix, warning, method = ISSUE_NOTE_PREFIX, ISSUE_WARNING, "Texto do PDF oficial"
    body = f"# {record.title}\n\n> {banner} Faz fé o documento original. [Ver o número do jornal]({url})\n\n{body_text(entry['texto'], ocr=ocr)}\n"
    record.notes = [note for note in record.notes if not note.startswith((OCR_NOTE_PREFIX, ISSUE_NOTE_PREFIX, SOURCE_GAP_PREFIX))] + [
        f"{prefix} ({url}, {today}): {how}; cortado do título do ato ao título seguinte. O DRE só tem os metadados. Faz fé o PDF."
    ]
    record.publication.pdf_url = url
    record.source.content_url = url
    record.integrity.source_sha256 = entry["pdf_sha256"]
    record.derived_material.notes = (
        f"Texto do número completo do Jornal Oficial dos Açores ({how}), cortado por regra; o conteúdo-fonte é o PDF desse número, "
        "identificado pelo URL e SHA-256."
    )
    record.validation.warnings = [item for item in record.validation.warnings if NO_TEXT_WARNING not in item and item != warning] + [
        warning
    ]
    record.validation.checked_at = utc_now()
    record.article_structure = article_structure(body, method=method)
    return body


def load_entries(path: Path) -> list[dict]:
    entries = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    for number, entry in enumerate(entries, start=1):
        missing = [name for name in _REQUIRED if not entry.get(name)]
        if missing or not re.fullmatch(r"I{1,2}-\d{4}-\d{3}-S\d+", entry["jornal"]):
            raise ValueError(f"{path}:{number}: entrada mal formada ({', '.join(missing) or 'jornal'})")
    return entries


def apply_entries(repository: Acervo, entries: Iterable[dict], *, today: str) -> Counter[str]:
    """Grava o texto nos registos que continuam sem ele. Correr outra vez não muda nada."""
    outcome: Counter[str] = Counter()
    for entry in entries:
        path = repository.root / entry["registo"]
        if not path.exists():
            outcome["sem registo"] += 1
            continue
        record, _ = repository.read(path)
        if record.id != entry["id"]:
            outcome["id diferente"] += 1
        elif not any(NO_TEXT_WARNING in warning for warning in record.validation.warnings):
            outcome["já tem texto"] += 1
        else:
            body = apply_issue_text(record, entry, today=today)
            repository.write(record, body, path)
            outcome["gravados"] += 1
    return outcome
