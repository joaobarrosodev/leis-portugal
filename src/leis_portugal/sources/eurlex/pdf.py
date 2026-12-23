"""Texto de um ato a partir das linhas do PDF do Jornal Oficial (`eurlex_lote.pdf_lines`), sem rede.

As páginas trazem duas colunas, cabeçalhos do jornal e, muitas vezes, o fim do ato anterior ou o início do
seguinte. Aqui refaz-se a ordem de leitura e corta-se o ato pelo título. O texto vem do reconhecimento feito
pela fonte e tem erros; não se corrige, a não ser «n?» por «n.º», que é sempre o mesmo engano.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass
from typing import Any


Line = list[Any]  # [x0, y0, x1, y1, texto]

_KIND = r"(?:REGULAMENTO|DECIS[ÃA]O|DIRE[C]?TIVA|REGULATION|DECISION|DIRECTIVE|R[ÈE]GLEMENT|D[ÉE]CISION|RECOMENDA[ÇC][ÃA]O|RECOMMENDATION|RECOMMANDATION)"
# Um título de ato: uma linha em maiúsculas com o tipo («COMMISSION REGULATION», «SEGUNDA DECISÃO»).
_HEADING = re.compile(rf"^[^a-zà-ý|]{{0,40}}\b{_KIND}\b[^a-zà-ý|]{{0,90}}$")
# «ADOPTOU O PRESENTE REGULAMENTO», «HAS ADOPTED THIS REGULATION»: a fórmula do próprio ato, não um título.
_FORMULA = re.compile(r"PRESENTE|\bTHIS\b|PR[ÉE]SENT|ADO[P]?T|ARR[ÊE]T", re.I)
# «N. o», «No», «N9», «N?»: o reconhecimento lê o «º» de muitas maneiras.
_NUMBER_WORD = re.compile(r"\bN\s?\.?\s?(?:[oº°9?!]|\. ?[oº])(?=\W|$)", re.I)
_HEADER = re.compile(r"Jornal Oficial d|JORNAL OFICIAL D|Official Journal of|Journal officiel des|JOURNAL OFFICIEL|Amtsblatt|^N\W{0,3}\s?L\s?\d+\s?/|^L\s?\d+\s?/\s?\d+$|^PT$|^EN$|^FR$|^\d{1,2}\s?\.\s?\d{1,2}\s?\.\s?\d{2,4}$", re.I)


@dataclass(frozen=True)
class CutText:
    lines: list[str]
    start_found: bool  # o título do ato foi encontrado, pelo número ou por ser o único do PDF
    next_act_cut: bool  # cortou-se o ato seguinte


def _rows(lines: list[Line]) -> list[list[Line]]:
    """Linhas à mesma altura, da esquerda para a direita."""
    rows: list[list[Line]] = []
    for line in sorted(lines, key=lambda item: (item[1], item[0])):
        middle = (line[1] + line[3]) / 2
        if rows and rows[-1][0][1] <= middle <= rows[-1][0][3]:
            rows[-1].append(line)
        else:
            rows.append([line])
    return [sorted(row, key=lambda item: item[0]) for row in rows]


def _right_column(lines: list[Line], width: int) -> float:
    """Onde começa a coluna da direita: a margem mais comum das linhas com a largura de uma coluna.

    A página nem sempre está centrada, e a última linha de um parágrafo («tante.») é curta: com o meio da
    página ia parar à coluna errada."""
    starts = sorted(line[0] for line in lines if line[0] > width * 0.4 and line[2] - line[0] > width * 0.3)
    return starts[len(starts) // 2] - width * 0.02 if len(starts) >= 3 else width / 2


def page_text(page: dict[str, Any]) -> list[str]:
    """As linhas da página pela ordem de leitura. Um quadro fica com uma linha por fila, com ` | ` entre células."""
    top, slack = page["height"] * 0.12, page["width"] * 0.02
    # O cabeçalho do jornal e o que está acima dele (número da página, fascículo da edição especial).
    header = max((line[3] for line in page["lines"] if line[1] < top and _HEADER.search(line[4].strip())), default=0)
    lines = [line for line in page["lines"] if line[4].strip() and (line[1] + line[3]) / 2 > header]
    split = _right_column(lines, page["width"])
    out: list[str] = []
    left: list[Line] = []
    right: list[Line] = []

    def flush() -> None:
        out.extend(line[4].strip() for column in (left, right) for line in sorted(column, key=lambda item: item[1]))
        left.clear()
        right.clear()

    for row in _rows(lines):
        crosses = any(line[0] < split - slack / 2 and line[2] > split + 2 * slack for line in row)
        if crosses or len(row) > 2:
            flush()
            out.append(" | ".join(line[4].strip() for line in row))
            continue
        for line in row:
            (right if line[0] >= split else left).append(line)
    flush()
    return out


def _digits(text: str) -> str:
    return re.sub(r"\s+", "", _NUMBER_WORD.sub("N", text))


def _number_patterns(year: int, number: int) -> tuple[re.Pattern[str], re.Pattern[str]]:
    years = rf"(?:19|20)?{year % 100:02}"
    return re.compile(rf"(?<!\d)0*{number}/{years}(?!\d)"), re.compile(rf"(?<!\d){years}/0*{number}(?!\d)")


_TITLE_START = re.compile(rf"^\W*(?:(?:COMMISSION|COUNCIL)\s)?{_KIND}\b", re.I)
_TITLE_NUMBER = re.compile(r"^\D{0,60}?\bn\W{0,3}[o0]?\W{0,2}(\d+)", re.I)
_WORD = re.compile(r"\d+|[^\W\d_]{4,}")


def _is_heading(line: str) -> bool:
    return bool(_HEADING.match(_NUMBER_WORD.sub("N", line)))


def _words(text: str) -> set[str]:
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return set(_WORD.findall(plain))


def _cut_by_title(lines: list[str], title: str) -> CutText:
    """O ato cujo título, no PDF, tem as palavras do título oficial. Serve os atos mais antigos, que não trazem o
    número como os outros («RÈGLEMENT N0 52», «DÉCISION N° 18-57», «DECISION | DE | LA | COMMISSION»)."""
    flat = [line.replace(" | ", " ") for line in lines]
    wanted = _words(title)
    number = _TITLE_NUMBER.match(title)
    scores: list[tuple[float, int]] = []
    for index, line in enumerate(flat):
        # Um título começa por maiúscula; «décision de la Commission du 9 octobre» é uma citação.
        if not _TITLE_START.match(line) or line.lstrip()[:1].islower() or _FORMULA.search(line):
            continue
        if number and not re.search(rf"(?<!\d)0*{number.group(1)}(?!\d)", " ".join(flat[index : index + 2])):
            continue
        scores.append((len(wanted & _words(" ".join(flat[index : index + 10]))) / max(len(wanted), 1), index))
    scores.sort(key=lambda item: (-item[0], item[1]))
    # Dois títulos quase iguais no mesmo PDF (a mesma decisão para dois países): não se adivinha.
    if len(wanted) < 4 or not scores or scores[0][0] < 0.7 or (len(scores) > 1 and scores[0][0] - scores[1][0] < 0.1):
        return CutText(lines, False, False)
    start = scores[0][1]
    capitals = _is_heading(flat[start])
    end = next(
        (
            index
            for index in range(start + 13, len(flat))
            if not _FORMULA.search(flat[index])
            and (_is_heading(flat[index]) or (not capitals and _TITLE_START.match(flat[index]) and flat[index].lstrip()[:1].isupper()))
        ),
        None,
    )
    return CutText(lines[start:end], True, end is not None)


def cut_act(lines: list[str], *, year: int, number: int, title: str = "") -> CutText:
    """O ato `number` do ano `year`: do seu título até ao título do ato seguinte."""
    patterns = _number_patterns(year, number)

    def mentions(index: int, span: int) -> bool:
        return any(pattern.search(_digits(line)) for line in lines[index : index + span] for pattern in patterns)

    headings = [index for index, line in enumerate(lines) if _is_heading(line) and not _FORMULA.search(line)]
    # Os regulamentos trazem o número no título; as decisões, entre parênteses, até umas linhas abaixo.
    start = next((index for index in headings if mentions(index, 2)), None)
    if start is None:
        for position, index in enumerate(headings):
            limit = headings[position + 1] if position + 1 < len(headings) else len(lines)
            if mentions(index, min(14, limit - index)):
                start = index
                break
    if start is None and len(headings) == 1:
        start = headings[0]
    if start is None:
        return _cut_by_title(lines, title)
    # O ato seguinte só começa depois de haver texto deste (um título em várias linhas não conta).
    end = next((index for index in headings if index > start + 12 and not mentions(index, 2)), None)
    return CutText(lines[start:end], True, end is not None)


_NUMBER_SIGN = re.compile(r"\b([nN])\s?[?!](?=\s?[\dL])")


def act_text(pages: list[dict[str, Any]], *, year: int, number: int, title: str = "") -> CutText:
    lines = [_NUMBER_SIGN.sub(r"\1.º", line) for page in pages for line in page_text(page)]
    return cut_act(lines, year=year, number=number, title=title)


# ------------------------------------------------------------------------------- Markdown

_ARTICLE = re.compile(r"^(Artigo|Article|ARTIGO|ARTICLE)\s+(\d{1,3}|1er|premier|único)\s?(?:[?!°º.]|\.\s?[oº])?$", re.I)
_PARAGRAPH_START = re.compile(
    r"^(?:[—–-]\s|\(?[a-z\d]{1,3}\s?\)|\d{1,2}\s?\.\s|Tendo em conta|Considerando|Having regard|Whereas|vu\b|consid[ée]rant|"
    r"Feito em|Done at|Fait [àa]|Pel[ao]\s|For the|Par la|Pour l|O presente|A presente|This |Le pr[ée]sent|ANEXO|ANNEX)",
    re.I,
)
_SOFT_HYPHEN = re.compile(r"\s?\u00ad$")


def _table(rows: list[str]) -> list[str]:
    cells = [row.split(" | ") for row in rows]
    width = max(len(row) for row in cells)
    padded = ["| " + " | ".join([*row, *[""] * (width - len(row))]) + " |" for row in cells]
    return ["\n".join([padded[0], "|" + " --- |" * width, *padded[1:]])]


def to_markdown(lines: list[str]) -> tuple[str, int]:
    """Parágrafos, quadros e artigos em Markdown, e o número de artigos. Junta as palavras partidas no fim da linha."""
    blocks: list[str] = []
    rows: list[str] = []
    paragraph = ""
    articles = 0

    def close() -> None:
        nonlocal paragraph
        if paragraph:
            blocks.append(_SOFT_HYPHEN.sub("", paragraph))
            paragraph = ""
        if rows:
            blocks.extend(_table(rows) if len(rows) > 1 else [rows[0]])
            rows.clear()

    for line in lines:
        article = _ARTICLE.match(line)
        if " | " in line:
            if paragraph:
                close()
            rows.append(line)
            continue
        if article:
            close()
            articles += 1
            number = article.group(2)
            suffix = ".º" if article.group(1).lower() == "artigo" and number.isdigit() else ""
            blocks.append(f"###### {article.group(1).capitalize()} {number}{suffix}")
            continue
        if rows or (paragraph and (paragraph.endswith((".", ";", ":")) or _PARAGRAPH_START.match(line) or line.isupper())):
            close()
        if _SOFT_HYPHEN.search(paragraph) and re.match(r"[a-zà-ÿ-]", line):
            paragraph = _SOFT_HYPHEN.sub("", paragraph) + line
        else:
            paragraph = f"{paragraph} {line}".strip()
    close()
    return "\n\n".join(blocks), articles
