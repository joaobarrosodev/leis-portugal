"""Texto dos diplomas do Diário do Governo que o DRE só tem em PDF (digitalizações de 1910 a 1959).

O PDF de cada diploma são as páginas do Diário em que vem publicado: duas colunas, o cabeçalho do
número na 1.ª página e, quase sempre, o fim do diploma anterior e o princípio do seguinte. O OCR do
macOS (`scripts/pdftext.swift --caixas`) dá cada linha com a sua caixa; aqui:

1. as linhas de cada página põem-se por ordem de leitura: uma faixa acaba numa linha que ocupa as
   duas colunas, e dentro de cada faixa lê-se a coluna da esquerda e depois a da direita;
2. o diploma começa no título dele («Decreto-Lei n.º 38 973», sozinho na linha e com o número do
   registo) e acaba no título do diploma seguinte, sem o cabeçalho do ministério que o antecede;
3. as linhas juntam-se em parágrafos (o recuo da 1.ª linha ou a linha anterior curta) e as palavras
   partidas no fim da linha voltam a juntar-se.

Sem o título no texto, `cut` devolve None: o registo fica só com a ligação ao PDF.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass


@dataclass(frozen=True)
class Line:
    page: int
    x0: float
    y0: float
    x1: float
    y1: float
    text: str

    @property
    def center(self) -> float:
        return (self.x0 + self.x1) / 2

    @property
    def width(self) -> float:
        return self.x1 - self.x0


def parse(tsv: str) -> list[Line]:
    lines: list[Line] = []
    for raw in tsv.splitlines():
        parts = raw.split("\t", 5)
        if len(parts) != 6 or not parts[5].strip():
            continue
        try:
            page, x0, y0, x1, y1 = int(parts[0]), *(float(value) for value in parts[1:5])
        except ValueError:
            continue
        lines.append(Line(page, x0, y0, x1, y1, parts[5].strip()))
    return lines


# Uma linha que passa o meio da página com folga ocupa as duas colunas.
WIDE = 0.6
_RUNNING_HEAD = re.compile(r"S[ÉE]RIE|DI[ÁA]RIO\s+DO\s+GOV|N[ÚU]MERO|^\d{1,4}$", re.IGNORECASE)
_MASTHEAD = re.compile(r"DI[ÁA]RIO\s+D[OA]\s+(?:GOV|REP)", re.IGNORECASE)
# As caixas acabam até 0,09 da página abaixo do título (medido em números de 1921 a 1952).
MASTHEAD_BOXES = 0.088


def _column(line: Line) -> str:
    if line.width >= WIDE:
        return "w"
    return "l" if line.center < 0.5 else "r"


def reading_order(lines: list[Line]) -> list[Line]:
    """As linhas por ordem de leitura, sem os cabeçalhos corridos das páginas (série, número, página)."""
    ordered: list[Line] = []
    for page in sorted({line.page for line in lines}):
        on_page = sorted((line for line in lines if line.page == page), key=lambda line: (line.y0, line.x0))
        on_page = [line for line in on_page if not (line.y1 < 0.07 and _RUNNING_HEAD.search(line.text))]
        # O cabeçalho do número: o título «DIÁRIO DO GOVERNO» e, por baixo, as caixas do preço e das assinaturas.
        masthead = next((line for line in on_page if line.width >= WIDE and line.y1 < 0.25 and _MASTHEAD.search(line.text)), None)
        if masthead:
            limit = masthead.y1 + MASTHEAD_BOXES
            contents = next((line.y0 for line in on_page if line.y0 > masthead.y1 and _plain(line.text).startswith("sumario")), None)
            if contents is not None:
                limit = min(limit, contents)
            on_page = [line for line in on_page if line.y0 >= limit]
        band: list[Line] = []
        for line in on_page:
            if _column(line) == "w":
                ordered.extend(_columns(band))
                band = []
                ordered.append(line)
            else:
                band.append(line)
        ordered.extend(_columns(band))
    return ordered


def _columns(band: list[Line]) -> list[Line]:
    """Uma faixa: a coluna da esquerda, de cima para baixo, e depois a da direita."""
    return [
        line for column in ("l", "r")
        for line in sorted((line for line in band if _column(line) == column), key=lambda line: (line.y0, line.x0))
    ]


def _plain(text: str) -> str:
    text = unicodedata.normalize("NFKD", text.replace("°", "o").replace("º", "o"))
    return "".join(char for char in text if not unicodedata.combining(char)).lower().strip()


_TITLE = re.compile(r"^(?P<kind>[a-z][a-z -]{1,45}?)\s*n\W{0,3}[o0]?\W{0,3}(?P<number>\d[\d .:]*\d|\d)\s*\.?$")
_KINDS = (
    "lei", "creto", "portaria", "despacho", "rectifica", "retifica", "aviso", "resolu", "decis", "acord", "assento",
    "edital", "instru", "regulamento", "alvara", "carta", "parecer", "declara", "contrato", "conven", "tratado",
    # erros do OCR no título: «Deoreto-lel», «Lci»
    "reto", "lel", "lci",
)
_HEADER = re.compile(
    r"^(?:minist|direc|repart|gabinete|secretaria|subsecretariado|inspec|presid|comiss|junta|servi|administra|"
    r"conselho|instituto|tribunal|assembleia|camara|governo|comando|estado-maior|fundo|caixa|intend|agencia|"
    r"supremo|procuradoria|guarda|policia|escola|universidade|direccao|reparticao)"
)
_FOOTER = re.compile(r"imprensa nacional|preco deste numero")


def title_number(text: str) -> str | None:
    """Os algarismos do número, se a linha for o título de um diploma (tipo, «n.º» e número, nada mais)."""
    match = _TITLE.match(_plain(text))
    if not match or not any(kind in match.group("kind") for kind in _KINDS):
        return None
    return re.sub(r"\D", "", match.group("number"))


_ORNAMENT = re.compile(r"^[\W0o_=~*·.\-—–]{8,}$")


def _boundary(text: str) -> bool:
    """O título de outro diploma, o cabeçalho de um ministério em maiúsculas («PRESIDÊNCIA DO CONSELHO»)
    ou a vinheta que separa as entidades."""
    if title_number(text) or _ORNAMENT.match(text.strip()):
        return True
    letters = [char for char in text if char.isalpha()]
    return len(letters) >= 6 and sum(char.isupper() for char in letters) >= 0.8 * len(letters) and bool(_HEADER.match(_plain(text)))


def cut(lines: list[Line], official_number: str) -> list[Line] | None:
    """As linhas do diploma, sem o título: do título com o número do registo ao título seguinte."""
    wanted = re.sub(r"\D", "", official_number or "")
    if not wanted:
        return None
    start = next((index for index, line in enumerate(lines) if title_number(line.text) == wanted), None)
    if start is None:
        return None
    end = next((index for index in range(start + 1, len(lines)) if _boundary(lines[index].text)), len(lines))
    # O cabeçalho do ministério (e da direcção, repartição…, às vezes em duas linhas) é do diploma
    # seguinte: corta-se na primeira linha de cabeçalho das últimas, sem passar por uma frase acabada.
    keep = end
    for index in range(end - 1, max(start, end - 8), -1):
        text = lines[index].text.strip()
        if _HEADER.match(_plain(text)):
            keep = index
        elif text.endswith((".", ";", ":")):
            break
    end = keep
    body = lines[start + 1:end]
    while body and (_FOOTER.search(_plain(body[-1].text)) or not re.search(r"\w", body[-1].text)):
        body.pop()
    return body or None


# A 1.ª linha de um parágrafo tem recuo; a última acaba antes da margem da direita.
INDENT = 0.012
SHORT = 0.04


def paragraphs(lines: list[Line]) -> list[str]:
    bounds: dict[tuple[int, str], tuple[float, float]] = {}
    for line in lines:
        key = (line.page, _column(line))
        left, right = bounds.get(key, (1.0, 0.0))
        bounds[key] = (min(left, line.x0), max(right, line.x1))
    result: list[str] = []
    current = ""
    previous: Line | None = None
    for line in lines:
        text = line.text.replace("°", "º")
        left, right = bounds[(line.page, _column(line))]
        # Na passagem de coluna ou de página o parágrafo continua, salvo recuo ou linha anterior curta.
        same_column = previous is not None and (previous.page, _column(previous)) == (line.page, _column(line))
        new = (
            previous is None
            # recuo face à linha anterior (um bloco todo recuado, como uma citação, não parte)
            or (line.x0 - previous.x0 > INDENT if same_column else line.x0 - left > INDENT)
            or previous.x1 < bounds[(previous.page, _column(previous))][1] - SHORT
        )
        # Uma frase por acabar que continua em minúscula não muda de parágrafo.
        if new and current and not current.endswith((".", ":", ";", "!", "?")) and text[:1].islower():
            new = False
        if new and current:
            result.append(current)
            current = ""
        if not current:
            current = text
        elif current.endswith("-") and text.startswith("-"):
            current += text[1:]
        elif current.endswith("-") and text[:1].islower():
            current = current[:-1] + text
        elif current.endswith("-"):
            current += text
        else:
            current += " " + text
        previous = line
    if current:
        result.append(current)
    return [re.sub(r"\s+", " ", paragraph).strip() for paragraph in result if paragraph.strip()]


# Mais de 1 linha em 4 a ocupar a página toda: quadros, ou duas colunas que o OCR juntou (textos
# bilingues); a ordem de leitura não é de confiança.
MAX_WIDE = 0.25
MAX_SIDE_BY_SIDE = 0.15
TEXT_WIDTH = 0.15
MAX_CROSSING = 0.05


def _side_by_side(lines: list[Line]) -> int:
    """Linhas de texto com outra ao lado, na mesma coluna e à mesma altura: subcolunas (textos bilingues).
    As células curtas dos quadros não contam."""
    count = 0
    for index, line in enumerate(lines):
        for other in lines[max(0, index - 6):index + 7]:
            if (
                other is not line and other.page == line.page and _column(other) == _column(line)
                and abs(other.y0 - line.y0) < 0.004 and (other.x0 >= line.x1 or other.x1 <= line.x0)
                and min(line.width, other.width) >= TEXT_WIDTH
            ):
                count += 1
                break
    return count


def diploma_text(tsv: str, official_number: str) -> str | None:
    """O texto do diploma em parágrafos separados por uma linha em branco, ou None sem o título ou
    quando a ordem das linhas não é de confiança."""
    lines = cut(reading_order(parse(tsv)), official_number)
    if not lines or sum(_column(line) == "w" for line in lines) > MAX_WIDE * len(lines):
        return None
    if _side_by_side(lines) > MAX_SIDE_BY_SIDE * len(lines):
        return None
    # Numa página de duas colunas, uma linha que não ocupa a página não passa o meio; em três colunas
    # (anexos em três línguas), passa. Basta uma página assim para a ordem não ser de confiança.
    for page in {line.page for line in lines}:
        on_page = [line for line in lines if line.page == page]
        crossing = sum(line.x0 < 0.46 and line.x1 > 0.54 and line.width < WIDE for line in on_page)
        if len(on_page) >= 10 and crossing > MAX_CROSSING * len(on_page):
            return None
    text = "\n\n".join(paragraphs(lines))
    return text if len(re.sub(r"\W", "", text)) >= 40 else None
