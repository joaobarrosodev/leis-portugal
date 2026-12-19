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
_RUNNING_HEAD = re.compile(r"S[ÉE]RIE|DI[ÁA]RIO\s+DO\s+GOV|N[ÚU]MERO|^\d{1,4}$|^\d{1,2}\s+DE\s+[A-ZÇ]{3,}\s+DE\s+\S{2,4}$", re.IGNORECASE)
_PRINTER = re.compile(r"IMPRENSA\s+NACIONAL", re.IGNORECASE)
# Os pedaços de uma linha têm o centro a menos de 0,45 da altura de uma linha.
ROW = 0.45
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
        on_page = [
            line
            for line in on_page
            if not (line.y1 < 0.07 and _RUNNING_HEAD.search(line.text)) and not (line.y0 > 0.9 and _PRINTER.search(line.text))
        ]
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
    return [line for column in ("l", "r") for line in _rows([line for line in band if _column(line) == column])]


def _rows(lines: list[Line]) -> list[Line]:
    """As linhas de uma coluna de cima para baixo. O OCR parte às vezes uma linha em pedaços com o topo
    a alturas um pouco diferentes («para entrega das declarações a que» | «se refere a lei»): os pedaços
    com o centro à mesma altura e lado a lado juntam-se numa linha, da esquerda para a direita."""
    if not lines:
        return []
    heights = sorted(line.y1 - line.y0 for line in lines)
    tolerance = ROW * heights[len(heights) // 2]
    rows: list[list[Line]] = []
    for line in sorted(lines, key=lambda line: ((line.y0 + line.y1) / 2, line.x0)):
        middle = (line.y0 + line.y1) / 2
        row = rows[-1] if rows else None
        if (
            row
            and abs(middle - sum((item.y0 + item.y1) / 2 for item in row) / len(row)) < tolerance
            and all(line.x0 >= item.x1 - 0.005 or line.x1 <= item.x0 + 0.005 for item in row)
        ):
            row.append(line)
        else:
            rows.append([line])
    merged: list[Line] = []
    for row in rows:
        row.sort(key=lambda line: line.x0)
        merged.append(
            Line(
                row[0].page,
                min(item.x0 for item in row),
                min(item.y0 for item in row),
                max(item.x1 for item in row),
                max(item.y1 for item in row),
                " ".join(item.text for item in row),
            )
        )
    return merged


def _plain(text: str) -> str:
    text = unicodedata.normalize("NFKD", text.replace("°", "o").replace("º", "o"))
    return "".join(char for char in text if not unicodedata.combining(char)).lower().strip()


_TITLE = re.compile(r"^(?P<kind>[a-z][a-z! -]{1,45}?)\s*n\W{0,3}[o0]?\W{0,3}(?P<number>\d[\d .:]*\d|\d)\s*\.?$")
_KINDS = (
    "lei",
    "creto",
    "portaria",
    "despacho",
    "rectifica",
    "retifica",
    "aviso",
    "resolu",
    "decis",
    "acord",
    "assento",
    "edital",
    "instru",
    "regulamento",
    "alvara",
    "carta",
    "parecer",
    "declara",
    "contrato",
    "conven",
    "tratado",
    # erros do OCR no título: «Deoreto-lel», «Lci», «Ler», «Le!»
    "reto",
    "lel",
    "lci",
    "ler",
    "le!",
)
_HEADER = re.compile(
    r"^(?:minist|direc|repart|gabinete|secretaria|subsecretariado|inspec|presid|comiss|junta|servi|administra|"
    r"conselho|instituto|tribunal|assembleia|camara|governo|comando|estado-maior|fundo|caixa|intend|agencia|"
    r"supremo|procuradoria|guarda|policia|escola|universidade|direccao|reparticao)"
)
_FOOTER = re.compile(r"(?:imp)?rensa\W*nacional|preco deste numero")


def title_number(text: str) -> str | None:
    """Os algarismos do número, se a linha for o título de um diploma (o tipo logo no início, «n.º» e o
    número, nada mais: «do decreto n.º 5:524» no fim de uma linha do texto não é título)."""
    # Restos do OCR à volta: «" Portaria n.º 1:635», «Lei n.º 1:767 -».
    match = _TITLE.match(re.sub(r"[\s\-—–.]+$", "", re.sub(r"^[^\w]+", "", _plain(text))))
    if not match:
        return None
    first = match.group("kind").split()[0]
    if not any(kind in first for kind in _KINDS):
        return None
    return re.sub(r"\D", "", match.group("number"))


_ORNAMENT = re.compile(r"^[\W0o_=~*·.\-—–]{8,}$")


_ORDINAL = re.compile(r"^\W*(?:\d{1,2}\W{0,3}a?\W{0,2}\s*)?")


def _bounds(lines: list[Line]) -> dict[tuple[int, str], tuple[float, float]]:
    """A margem da esquerda e a da direita de cada coluna de cada página: o percentil 20 dos inícios e o 80
    dos fins das linhas, porque a maior parte das linhas é justificada, e uma linha fora do sítio
    («SUPLEMENTO», um pedaço de quadro) não pode mudar as margens."""
    starts: dict[tuple[int, str], list[float]] = {}
    ends: dict[tuple[int, str], list[float]] = {}
    for line in lines:
        key = (line.page, _column(line))
        starts.setdefault(key, []).append(line.x0)
        ends.setdefault(key, []).append(line.x1)
    return {key: (sorted(starts[key])[len(starts[key]) // 5], sorted(ends[key])[(4 * len(ends[key])) // 5]) for key in starts}


def _centered(line: Line, bounds: dict[tuple[int, str], tuple[float, float]]) -> bool:
    """Ao centro da coluna, com margem dos dois lados: como os títulos e os cabeçalhos."""
    if _column(line) == "w":
        return abs(line.center - 0.5) < 0.05
    left, right = bounds[(line.page, _column(line))]
    margin_left, margin_right = line.x0 - left, right - line.x1
    return margin_left > 0.02 and margin_right > 0.02 and abs(margin_left - margin_right) < 0.05


def _header(text: str) -> bool:
    return bool(_HEADER.match(_ORDINAL.sub("", _plain(text))))


_CLOSING = re.compile(r"pacos do gov|para ser (?:publicad|presente)|publique-se|cumpra-se")
_ANNEX = re.compile(r"(?:tabela|mapa|anexo|quadro|modelo)\b")


def _capitals(text: str) -> bool:
    letters = [char for char in text if char.isalpha()]
    return len(letters) >= 6 and sum(char.isupper() for char in letters) >= 0.8 * len(letters)


def _boundary(line: Line, bounds: dict[tuple[int, str], tuple[float, float]], before: list[Line]) -> bool:
    """O título de outro diploma ou o cabeçalho de uma entidade, ao centro da coluna, ou a vinheta que
    separa as entidades. Em maiúsculas («PRESIDÊNCIA DO CONSELHO») o cabeçalho fecha sempre; em minúsculas
    («10.ª Repartição da Direcção Geral da Contabilidade Pública») só depois do fecho do diploma («Paços do
    Governo…», «Publique-se…», «Para ser publicado…»), porque dentro dos diplomas há subtítulos ao centro
    como «Secretaria Geral» ou «Fundo de maneio cambial»."""
    if _ORNAMENT.match(line.text.strip()):
        return True
    if not _centered(line, bounds):
        return False
    if title_number(line.text):
        return True
    if not _header(line.text):
        return False
    if _capitals(line.text):
        return True
    # Depois do fecho vêm às vezes os anexos («Tabela n.º 1», «Mapa…»), com cabeçalhos seus ao centro.
    recent = [_plain(previous.text) for previous in before[-15:]]
    closing = max((index for index, text in enumerate(recent) if _CLOSING.search(text)), default=None)
    return closing is not None and not any(_ANNEX.match(text) for text in recent[closing:])


def cut(lines: list[Line], official_number: str) -> list[Line] | None:
    """As linhas do diploma, sem o título: do título com o número do registo, ao centro da coluna, ao
    título ou cabeçalho seguinte."""
    wanted = re.sub(r"\D", "", official_number or "")
    if not wanted:
        return None
    bounds = _bounds(lines)
    start = next((index for index, line in enumerate(lines) if title_number(line.text) == wanted and _centered(line, bounds)), None)
    if start is None:
        return None
    end = next((index for index in range(start + 1, len(lines)) if _boundary(lines[index], bounds, lines[start + 1 : index])), len(lines))
    # O cabeçalho do ministério (e da direcção, repartição…, às vezes em duas linhas) é do diploma
    # seguinte: corta-se na primeira linha de cabeçalho das últimas, sem passar por uma frase acabada.
    keep = end
    for index in range(end - 1, max(start, end - 8), -1):
        text = lines[index].text.strip()
        # Só um cabeçalho ao centro: «Ministério das Colónias ou ao Govêrno…» a abrir uma linha do texto não é.
        if _header(text) and _centered(lines[index], bounds):
            keep = index
        elif text.endswith((".", ";", ":")) or _CLOSING.search(_plain(text)):
            break
    end = keep
    body = lines[start + 1 : end]
    # No fim, o rodapé e os restos da vinheta («coccico», «DEC»): linhas curtas sem uma palavra com vogal e consoante.
    while body and (
        _FOOTER.search(_plain(body[-1].text))
        or not re.search(r"\w", body[-1].text)
        or (len(body[-1].text.strip()) <= 10 and not re.search(r"[A-Za-zÀ-ÿ]{2,}[.;:]$", body[-1].text.strip()))
    ):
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
        for other in lines[max(0, index - 6) : index + 7]:
            if (
                other is not line
                and other.page == line.page
                and _column(other) == _column(line)
                and abs(other.y0 - line.y0) < 0.004
                and (other.x0 >= line.x1 or other.x1 <= line.x0)
                and min(line.width, other.width) >= TEXT_WIDTH
            ):
                count += 1
                break
    return count


# O cifrão dos escudos («30.000$») sai do OCR como 8, 5, S, % ou ». Nesta época os grupos depois de «.» ou
# «:» têm sempre 3 algarismos; um último grupo de 4 que acaba num destes caracteres só pode ser o cifrão.
# «1008» sem separadores fica como está: não há maneira de saber.
# O cifrão do escudo lido como outro sinal, logo a seguir a um valor com os milhares separados: depois de
# um grupo de três algarismos não pode vir um quarto («10.0000», «57.6005»), e o euro e o baht não existiam
# nestes diplomas («5.000€», «7.908฿», «78:665.470₩»). Os centavos ficam («1.044500» -> «1.044$00»). Sem separadores
# («1008») não se toca: pode ser um número a sério.
_ESCUDO = re.compile(r"(?<![\d.:])(\d{1,3}(?:[.:]\d{3})*[.:]\d{3})(?:[\dS%»€฿₩#&]|\.\$)(\d{2})?(?=[^\w]|$)")


def fix_escudos(text: str) -> str:
    return _ESCUDO.sub(r"\1$\2", text)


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
    text = fix_escudos("\n\n".join(paragraphs(lines)))
    return text if len(re.sub(r"\W", "", text)) >= 40 else None
