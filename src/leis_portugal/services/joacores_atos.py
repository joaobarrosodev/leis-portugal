"""Corta um número do Jornal Oficial dos Açores (texto do PDF) nos atos que publica.

O número abre com um sumário, onde cada ato vem com dois pontos («Resolução n.º 45/2005:»), e segue com o
corpo, onde o título do ato ocupa uma linha sozinho («Resolução n.º 45/2005», ou «Resolução do Conselho do
Governo n.º 40/2014 de 6 de Março de 2014»). Um ato vai do seu título até ao título seguinte. Tiram-se os
cabeçalhos e rodapés de página e o nome do departamento que abre a secção seguinte.

O catálogo do DRE diz que atos esperar em cada número e em que página começam. Serve para reconhecer títulos
que o OCR estragou («Resoluçao n.º 6179» por «61/79») e para desconfiar do fim de um ato.

Na dúvida não se corta: um ato sem título inequívoco, ou que pode ter outro ato colado, fica de fora, com o
motivo (`Cut.problem`).
"""

from __future__ import annotations

import re
import unicodedata
from collections.abc import Iterable
from dataclasses import dataclass
from difflib import SequenceMatcher


_KINDS = (
    ("decreto-legislativo-regional", r"decreto\s+legislativo\s+regional"),
    ("decreto-regulamentar-regional", r"decreto\s+regulamentar\s+regional"),
    ("decreto-regional", r"decreto\s+regional"),
    ("declaracao-retificacao", r"declara[cç][aã]o\s+de\s+rec?tifica[cç][aã]o|rec?tifica[cç][aã]o"),
    ("despacho-normativo", r"despacho\s+normativo"),
    ("resolucao", r"resolu[cç][aã]o"),
    ("portaria", r"portaria"),
    ("declaracao", r"declara[cç][aã]o"),
    ("despacho", r"despacho(?:\s+conjunto)?"),
    ("regulamento", r"regulamento"),
    ("deliberacao", r"delibera[cç][aã]o"),
    ("edital", r"edital"),
    ("aviso", r"aviso"),
    ("acordo-coletivo-trabalho", r"(?:acordo|conven[cç][aã]o)(?:\s+colec?tiv[oa])?(?:\s+de\s+trabalho)?"),
)
_MONTH = r"(?:janeiro|fevereiro|mar[cç]o|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)"
_TITLE = re.compile(
    r"^\W{0,3}(?P<tipo>" + "|".join(f"(?:{pattern})" for _, pattern in _KINDS) + r")"
    r"(?P<orgao>\s+(?:do|da|conjunt[oa])\b[^\d:;,]{0,60}?)?"
    r"\s+n\W{0,3}[º°o0ªe.\"'*?]{0,3}\W{0,3}(?P<numero>\d+(?:\s*-\s*[A-Z]{1,2}\d?)?)\s*/\s*(?P<ano>(?:19|20)?\d{2})(?P<sufixo>\s*[/%7.,]{1,2}\s*A)?"
    r"(?:(?P<data>\s+de\s+\d{1,2}[º°.]?\s+de\s+" + _MONTH + r"\s+de\s+\d{4})|\s*,?\s*(?:de\s+)?\d{1,2}[º°.]?\s+de\s+" + _MONTH + r"(?:\s+de\s+\d{4})?)?\s*[.\-–]?\s*$",
    re.I,
)
_FURNITURE = re.compile(
    r"^\W*(?:"
    r"I{1,2}\s+S[ÉE]RIE\s*[-–—]?\s*(?:N\W{0,3}[º°o]?|N[ÚU]MERO)\s*\d.*"
    r"|JORNAL\s+OFICIAL|REGI[ÃA]O\s+AUT[ÓO]NOMA\s+DOS\s+A[ÇC]ORES|P[áa]gina\s+\d+|\d{1,2}/\d{1,2}/\d{4}|\d{1,5}(?:\s*-?\s*\(\d+\))?"
    r"|I{1,2}\s+S[ÉE]RIE|N\.?[º°]\s*\d{1,3}|N[ÚU]MERO\s+\d{1,3}|[ÍI]NDICE:?"
    r"|PRESID[ÊE]NCIA\s+DO\s+GOVERNO\s+REGIONAL\s+DOS\s+A[ÇC]ORES(?:\s+GABINETE\s+DE\s+EDI.*)?|GABINETE\s+DE\s+EDI[ÇC][ÃA]O\s+DO\s+JORNAL\s+OFICIAL"
    r"|Endere[çc]o\s+ele[c]?tr[óo]nico:.*|Correio\s+ele[c]?tr[óo]nico:.*|http://jo\.azores\.gov\.pt"
    r"|(?:SEGUNDA|TER[ÇC]A|QUARTA|QUINTA|SEXTA)\s*-?\s*FEIRA\s*,.*|S[ÁA]BADO\s*,.*|(?:\d\.?[º°]?\s*)?SUPLEMENTO"
    r")\W*$",
    re.I,
)
_DEPARTMENT = re.compile(r"^(?:Presid[êe]ncia|Vice-Presid[êe]ncia|Secretarias?|Subsecret|Assembleia|Dire[cç]?[cç][ãa]o)\b[^.;:]*$")
MIN_BODY = 150


@dataclass(frozen=True)
class Title:
    line: int
    kind: str
    number: str  # «195-A/98»
    trusted: bool  # tem a data por extenso, ou a linha antes acaba uma frase ou é o nome de um departamento


@dataclass(frozen=True)
class Cut:
    text: str | None
    problem: str | None = None


def normalize_number(number: str) -> str:
    """«40/2014», «40/14», «049-A/2001» -> «40/14», «49-A/01»."""
    match = re.match(r"\s*0*(\d+)\s*(?:-\s*([A-Za-z]{1,2}\d?))?\s*/\s*(?:\d{2})?(\d{2})", number or "")
    if not match:
        return re.sub(r"\s+", "", number or "").upper()
    letter = f"-{match.group(2).upper()}" if match.group(2) else ""
    return f"{match.group(1)}{letter}/{match.group(3)}"


def _kind(text: str) -> str:
    return next(name for name, pattern in _KINDS if re.fullmatch(pattern, text.strip(), re.I))


def _is_heading(line: str) -> bool:
    letters = [char for char in line if char.isalpha()]
    return len(letters) > 3 and sum(char.isupper() for char in letters) / len(letters) > 0.85


# A ficha do jornal na última página (assinaturas, preços, gráfica) não é de nenhum ato.
_COLOPHON = re.compile(
    r"^\W*(?:JORNAL\s+OFICIAL\s*\n\W*)?(?:ASSINATURAS\W*$|Toda\s+\S\s+correspond[êe]ncia|O\s+prazo\s+de\s+reclama[çc]|PRE[ÇC]O\s+DESTE\s+N[ÚU]MERO|"
    r"Pre[çc]o\s+por\s+(?:p[áa]gina|linha)|Os\s+pre[çc]os\s+indicados\s+incluem|O\s+pre[çc]o\s+dos\s+an[úu]ncios|Dep[óo]sito\s+legal\s+\d|"
    r"Informa[çc][õo]es\s+imediatas\s+est[ãa]o|Composi[çc][ãa]o,\s+Montagem)",
    re.I | re.M,
)
COLOPHON_TAIL = 3000


def without_colophon(text: str) -> str:
    start = max(0, len(text) - COLOPHON_TAIL)
    match = _COLOPHON.search(text, start)
    return text[: match.start()] if match else text


def clean_lines(text: str) -> list[str]:
    text = without_colophon(text.rstrip())
    lines = [re.sub(r"[ \t\u00a0]+", " ", line).strip() for line in text.replace("\f", "\n").splitlines()]
    return [line for line in lines if not (line and _FURNITURE.match(line))]


@dataclass(frozen=True)
class Expected:
    """Um ato que o catálogo do DRE dá como publicado neste número."""

    kind: str
    number: str
    page: int | None = None


def _compact(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", text)


def _damaged_title(line: str, expected: Expected) -> bool:
    """«Resoluçao n.º 6179», «Despacho Norrnativo Nº 3786»: os algarismos certos e o tipo quase igual."""
    if len(line) > 60 or line.rstrip().endswith((":", ",")):
        return False
    line = re.sub(r"\s*,?\s*(?:de\s+)?\d{1,2}[º°.]?\s+de\s+[A-Za-zç]+(?:\s+de\s+\d{4})?\W*$", "", line)
    match = re.fullmatch(r"([a-z]+?)([0-9]+[a-z]?[0-9]*)a?", _compact(line))
    if not match:
        return False
    number, _, year = normalize_number(expected.number).partition("/")
    if not number:
        return False
    wanted = _compact(number)
    if match.group(2) not in {wanted + year, wanted + "19" + year, wanted + "20" + year}:
        return False
    kind = expected.kind.replace("-", "") + "n"
    return SequenceMatcher(None, match.group(1), kind).ratio() >= 0.8


def titles(lines: list[str], year: int, expected: Iterable[Expected] = ()) -> list[Title]:
    """Os títulos de ato do corpo, com o ano do número ou o anterior (um ato de dezembro sai em janeiro)."""
    wanted = {(item.kind, normalize_number(item.number)): item for item in expected}
    found: list[Title] = []
    previous = ""
    for position, line in enumerate(lines):
        if not line:
            continue
        match = _TITLE.match(line)
        if match and int(match.group("ano")) % 100 in {year % 100, (year - 1) % 100}:
            kind, number = _kind(match.group("tipo")), normalize_number(f"{match.group('numero')}/{match.group('ano')}")
            trusted = (
                (kind, number) in wanted
                or bool(match.group("data"))
                or not previous
                or _is_heading(previous)
                or bool(_DEPARTMENT.match(previous))
                or bool(re.search(r"[.!?»:)\]\"”]\W*$", previous))
            )
            found.append(Title(position, kind, number, trusted))
        elif not match:
            item = next((item for item in wanted.values() if _damaged_title(line, item)), None)
            if item:
                found.append(Title(position, item.kind, normalize_number(item.number), True))
        previous = line
    return found


# Uma linha curta que começa como um título e não se leu como tal: pode ser o princípio de outro ato.
_LOST_TITLE = re.compile(
    r"^\W{0,3}(?:Decreto\s+(?:Leg|Reg)\w*(?:\s+Reg\w*)?|Despacho\s+Nor\w*|Resolu\w*|Portaria|Declara\w*\s+de\s+Rec\w*)\s+(?:\D{0,40}\s)?N\W{0,5}\S{1,14}(?:\s*/\s*A)?\W*$",
    re.I,
)


def cut_issue(text: str, year: int, expected: list[Expected]) -> list[Cut]:
    """O corte de cada ato esperado, pela mesma ordem."""
    lines = clean_lines(text)
    found = titles(lines, year, expected)
    cuts = [cut(lines, found, item.kind, item.number) for item in expected]
    absent = [item.page for item, result in zip(expected, cuts, strict=True) if result.problem == "titulo_nao_encontrado"]
    pages = sorted({item.page for item, result in zip(expected, cuts, strict=True) if result.text and item.page is not None})
    checked = []
    for item, result in zip(expected, cuts, strict=True):
        if result.text and absent:
            # Falta o título de outro ato: se pode começar entre este e o seguinte, está talvez colado a este.
            following = next((page for page in pages if item.page is not None and page > item.page), None)
            if item.page is None or any(page is None or (page >= item.page and (following is None or page <= following)) for page in absent):
                result = Cut(None, "pode_ter_outro_ato")
        checked.append(result)
    return checked


def cut(lines: list[str], found: list[Title], kind: str, number: str) -> Cut:
    """O texto do ato, do título ao título seguinte, ou o motivo por que não se cortou."""
    number = normalize_number(number)
    same = [title for title in found if title.number == number and title.kind == kind]
    if not same:
        return Cut(None, "titulo_nao_encontrado")
    trusted = [title for title in same if title.trusted]
    if not trusted:
        return Cut(None, "titulo_duvidoso")
    candidates = []
    for title in trusted:
        end = next((other.line for other in found if other.line > title.line and other.trusted), len(lines))
        body = _trim(lines[title.line : end])
        if len(re.sub(r"\W", "", "".join(body[1:]))) >= MIN_BODY:
            candidates.append(body)
    if not candidates:
        return Cut(None, "corpo_curto")
    # O sumário (que nos números recentes também traz a data por extenso) vem antes do corpo: conta o último,
    # se for também o mais comprido.
    last = candidates[-1]
    if any(len(body) > len(last) for body in candidates[:-1]):
        return Cut(None, "titulo_repetido")
    if any(_LOST_TITLE.match(line) for line in last[1:]):
        return Cut(None, "pode_ter_outro_ato")
    return Cut("\n".join(last).strip())


def _trim(body: list[str]) -> list[str]:
    """Tira do fim as linhas vazias e o nome do departamento da secção seguinte."""
    end = len(body)
    while end > 1 and (not body[end - 1] or _is_heading(body[end - 1])):
        end -= 1
    # Nos números recentes o departamento vem em minúsculas, em uma a quatro linhas sem ponto final.
    for start in range(max(1, end - 4), end):
        if _DEPARTMENT.match(body[start]) and all(line and not re.search(r"[.;:]\W*$", line) for line in body[start:end]):
            return _trim(body[:start])
    return body[:end]


def words(text: str) -> list[str]:
    """Palavras para comparar dois textos: sem acentos, maiúsculas, hífenes de fim de linha nem pontuação."""
    text = re.sub(r"-\s*\n\s*", "", text)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.findall(r"[a-z0-9]+", text)
