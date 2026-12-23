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

import csv
import io
import re
import unicodedata
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from difflib import SequenceMatcher
from statistics import median


_KINDS = (
    ("decreto-legislativo-regional", r"decreto\s+legislativo\s+regional"),
    ("decreto-regulamentar-regional", r"decreto\s+regulamentar\s+regional"),
    ("decreto-regional", r"decreto\s+regional"),
    ("declaracao-retificacao", r"declara[cç][aã]o\s+de\s+rec?tifica[cç][aã]o|rec?tifica[cç][aã]o"),
    ("despacho-normativo", r"despacho\s+normativo"),
    ("resolucao", r"resolu[cç][aã]o"),
    ("portaria", r"portarias?\s+de\s+extens[aã]o|portaria"),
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
    r"\s*n\W{0,3}(?:[º°o0ªe.\"'*?]{0,3}|(?<=[.,])[gsq9])\W{0,3}(?P<numero>\d+(?:\s*-\s*[A-Z]{1,2}\d?)?)\s*/\s*(?P<ano>(?:19|20)?\d{2})(?P<sufixo>\s*[/%7.,]{1,2}\s*A)?"
    r"(?:(?P<data>\s+de\s+\d{1,2}[º°.]?\s+de\s+"
    + _MONTH
    + r"\s+de\s+\d{4})|\s*,?\s*(?:de\s+)?\d{1,2}[º°.]?\s+de\s+"
    + _MONTH
    + r"(?:\s+de\s+\d{4})?)?\s*[.\-–]?\s*$",
    re.I,
)
_FURNITURE = re.compile(
    r"^\W*(?:"
    r"I{1,2}\s+S[ÉE]RIE\s*[-–—]?\s*(?:N\W{0,3}[º°o]?|N[ÚU]MERO)\s*\d.*"
    r"|JORNAL\s+OFICIAL|REGI[ÃA]O\s+AUT[ÓO]NOMA\s+DOS\s+A[ÇC]ORES|P[áa]gina\s+\d+|\d{1,2}/\d{1,2}/\d{4}|\d{1,5}(?:\s*-?\s*\(\d+\))?"
    r"|I{1,2}\s+S[ÉE]RIE|N\.?[º°]\s*\d{1,3}|N[ÚU]MERO\s+\d{1,3}|[ÍI]NDICE:?"
    r"|PRESID[ÊE]NCIA\s+DO\s+GOVERNO\s+REGIONAL\s+DOS\s+A[ÇC]ORES(?:\s+GABINETE\s+DE\s+EDI.*)?|GABINETE\s+DE\s+EDI[ÇC][ÃA]O\s+DO\s+JORNAL\s+OFICIAL"
    r"|(?:\d{1,5}\s*(?:[-:]?\s*\(\d+\))?\s*)?[I1l|\[]{1,2}\s*S[ÉE]RIE\b.{0,25}"
    r"|\d{1,2}\s*(?:-\s*\d{1,2}\s*-\s*\d{4}|DE\s+(?-i:[A-ZÇ]{4,9})\s+DE\s+\d{4})(?:\s+\d{1,5}\s*[-:]?\s*(?:\(\d+\))?)?"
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


def interrupted_by_colophon(text: str) -> bool:
    """A ficha está a meio da última página e o último ato continua depois dela: o corte perdia-lhe o fim."""
    text = text.rstrip()
    rest = text[len(without_colophon(text)) :]
    return bool(
        re.search(r"^\W{0,3}(?:[a-z]\)|\d{1,2}\s*[-–—.]\s*[A-ZÀ-Ü][a-zà-ÿ]+\s+[a-zà-ÿ]+)", rest, re.M)
        or _SIGNATURE.search(re.sub(r"-?\s*\n\s*", " ", rest))
    )


def clean_lines(text: str) -> list[str]:
    text = without_colophon(text.rstrip())
    # O nome do jornal, em itálico, sai do PDF na linha a seguir: «II Série do , declara-se / Jornal Oficial».
    text = re.sub(r"\bdo (,[^\n]*)\n(Jornal Oficial)(?=\n)", r"do \2\1", text)
    lines = [re.sub(r"[ \t\u00a0]+", " ", line).strip() for line in text.replace("\f", "\n").splitlines()]
    return [line for line in lines if not (line and _FURNITURE.match(line))]


@dataclass(frozen=True)
class Expected:
    """Um ato que o catálogo do DRE dá como publicado neste número."""

    kind: str
    number: str
    page: int | None = None
    summary: str = ""


def _mentions(summary: str, text: str) -> bool:
    """Os diplomas que o sumário do catálogo cita («Rectifica o DC 24/77») têm de estar no texto."""
    cited = re.findall(r"\b(\d{1,4})/(\d{2,4})\b", summary)
    found = {(number, year[-2:]) for number, year in re.findall(r"(\d{1,4})\s*[/.,:]?\s*(\d{2,4})\b", text)}
    return not cited or any((number, year[-2:]) in found for number, year in cited)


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
        if not match and line.endswith(",") and position + 1 < len(lines) and re.match(r"de \d{1,2}[º°]? de ", lines[position + 1]):
            match = _TITLE.match(line.rstrip(","))  # «Despacho Normativo n.º 48/2005,» e a data na linha seguinte
            if match and (_kind(match["tipo"]), normalize_number(f"{match['numero']}/{match['ano']}")) not in wanted:
                match = None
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


_ANY_TITLE = re.compile(
    r"^\W{0,3}(?P<tipo>[A-Za-zÀ-ÿ]+(?:\s+(?!n\b)[A-Za-zÀ-ÿ]+){0,2}?)\s+(?:conjunt[oa]\s+)?(?:N\W{0,3}[º°oªe]?\W{0,3})?(?P<numero>\d[\dA-Za-z]{0,3}\W{0,3}[\dA-Za-z]{0,4}|\S{2,8})\W*$",
    re.I,
)


def _kind_of_damaged(line: str) -> tuple[str, str] | None:
    """O tipo e os algarismos de uma linha com ar de título («Resolução n.” 53 84»), sem confiar no número."""
    match = _ANY_TITLE.match(line) if len(line) <= 45 and not line.rstrip().endswith(",") else None
    if not match or not line[:1].isupper() and not line[1:3].strip()[:1].isupper():
        return None
    compact = _compact(match["tipo"])
    kind = next((name for name, _ in _KINDS if SequenceMatcher(None, compact, name.replace("-", "")).ratio() >= 0.88), None)
    return (kind, re.sub(r"\D", "", match["numero"])) if kind else None


def summary_end(lines: list[str], found: list[Title]) -> int | None:
    """A última linha do sumário com um título: antes do primeiro que se repete, ou o último com dois pontos antes do
    corpo. None se não se consegue separar o sumário do corpo."""
    repeated = body_start(found)
    colon = [line for line, text in enumerate(lines) if text.rstrip(" .").endswith(":") and _kind_of_damaged(text)]
    first = next((title.line for title in found if not colon or title.line > colon[0]), len(lines))
    ends = [line for line in colon if line < max(first, repeated)]
    if repeated:
        ends += [title.line for title in found if title.line < repeated]
    return max(ends, default=None)


def recover_titles(lines: list[str], found: list[Title], expected: list[Expected]) -> list[Title]:
    """Junta os títulos do corpo cujo número o OCR trocou («Resolução n.º 127/19», «53 84» por «53/80»).

    Os números de cada tipo seguem-se no jornal: entre os títulos do anterior e do seguinte, uma única linha com ar de
    título do mesmo tipo só pode ser a do que falta. Sem os dois vizinhos, exige-se que o número esteja certo."""
    summary = summary_end(lines, found)
    if summary is None:
        return found
    read = {title.line for title in found if title.line > summary}
    lost = [(line, *item) for line, text in enumerate(lines) if line > summary and line not in read and (item := _kind_of_damaged(text))]
    recovered = list(found)
    keys = [(item.kind, normalize_number(item.number)) for item in expected]
    for kind in {item.kind for item in expected}:
        numbers = sorted(
            {key[1] for key in keys if key[0] == kind and re.match(r"\d+/", key[1])}, key=lambda value: int(value.split("/")[0])
        )
        places = {
            number: [title.line for title in found if title.line > summary and (title.kind, title.number) == (kind, number)]
            for number in numbers
        }
        for number in numbers:
            if places[number]:
                continue
            value = int(re.match(r"\d+", number).group())
            # Só os vizinhos de número seguido: o catálogo pode não ter o ato que está pelo meio.
            before = places.get(f"{value - 1}/{number.split('/')[1]}", [])
            after = places.get(f"{value + 1}/{number.split('/')[1]}", [])
            low, high = before[-1] if before else None, after[-1] if after else None
            digits = number.split("/")[0]
            options = [
                line
                for line, lost_kind, value in lost
                if lost_kind == kind
                and (low is None or line > low)
                and (high is None or line < high)
                and ((low is not None and high is not None) or value.startswith(digits) and len(value) <= len(digits) + 4)
            ]
            if len(options) == 1 and (low is not None or high is not None or len(digits) > 1):
                recovered.append(Title(options[0], kind, number, True))
                places[number].append(options[0])
    return sorted(recovered, key=lambda title: title.line)


_BARE_TITLE = re.compile(r"^\W{0,3}(?:(?P<ret>declara[cç][aã]o\s+de\s+rec?tifica[cç][aã]o|rec?tifica[cç][aã]o)|declara[cç][aã]o)\W*$", re.I)


def unnumbered_titles(lines: list[str], found: list[Title], expected: list[Expected]) -> list[Title]:
    """As declarações saíam sem número: atribui-se pela ordem, se houver no corpo tantas como as que o catálogo espera."""
    start = body_start(found)
    added: list[Title] = []
    for kind in ("declaracao", "declaracao-retificacao"):
        missing = [
            item
            for item in expected
            if item.kind == kind and normalize_number(item.number) not in {title.number for title in found if title.kind == kind}
        ]
        bare = [
            line
            for line, text in enumerate(lines)
            if line >= start and (match := _BARE_TITLE.match(text)) and bool(match["ret"]) == (kind == "declaracao-retificacao")
        ]
        if missing and len(missing) == len(bare) and all(re.match(r"\s*\d", item.number) for item in missing):
            order = sorted(missing, key=lambda item: int(re.search(r"\d+", item.number).group()))
            added += [Title(line, kind, normalize_number(item.number), True) for line, item in zip(bare, order, strict=True)]
    return sorted(found + added, key=lambda title: title.line)


def body_start(found: list[Title]) -> int:
    """A linha onde acaba o sumário: a do primeiro título que já tinha aparecido (0 se nenhum se repete)."""
    seen: set[tuple[str, str]] = set()
    for title in found:
        if (title.kind, title.number) in seen:
            return title.line
        seen.add((title.kind, title.number))
    return 0


_TITLE_PREFIX = re.compile(
    r"^\W{0,3}(?P<tipo>resolu[cç][aã]o|portaria|despacho\s+normativo)\s+(?-i:N)?n?\W{0,3}[º°oª]?\W{0,3}(?P<numero>\d{1,3}\s*/\s*\d{2,4})\b",
    re.I | re.M,
)


def _starts_another(text: str, others: set[tuple[str, str]]) -> bool:
    """Uma linha a meio que começa pelo título de outro ato deste número, colado ao texto da outra coluna."""
    return any(
        (_kind(match["tipo"]), normalize_number(match["numero"])) in others for match in _TITLE_PREFIX.finditer(text.partition("\n")[2])
    )


_SIGNATURE = re.compile(
    r"(?:19|20)?[\dlIO]{2}\s*[.,]?\s*[-–—.]{0,3}\s*[OA]s?\s+(?:Vice-?\s*)?(?:Presid|Secret|Chefe|Direc?tor|Subsecret|Coordenad)"
)


def is_single_act(text: str) -> bool:
    """Uma só assinatura datada, e no fim: não há outro ato colado («…1980. — O Secretário Regional, …»)."""
    joined = re.sub(r"-?\s*\n\s*", " ", text)
    signatures = [match.start() for match in _SIGNATURE.finditer(joined)]
    return len(signatures) == 1 and len(joined) - signatures[0] <= 350


def cut_issue(text: str, year: int, expected: list[Expected], *, second_series: bool = False) -> list[Cut]:
    """O corte de cada ato esperado, pela mesma ordem."""
    lines = clean_lines(text)
    found = recover_titles(lines, titles(lines, year, expected), expected)
    numbered, found = found, unnumbered_titles(lines, found, expected)
    guessed = {(title.kind, title.number) for title in found} - {(title.kind, title.number) for title in numbered}
    numbers = {(item.kind, normalize_number(item.number)) for item in expected}
    cuts = [cut(lines, found, item.kind, item.number, second_series=second_series) for item in expected]
    cuts = [
        Cut(None, "pode_ter_outro_ato")
        if result.text and _starts_another(result.text, numbers - {(item.kind, normalize_number(item.number))})
        else result
        for item, result in zip(expected, cuts, strict=True)
    ]
    if second_series:
        cuts = [Cut(None, "pode_ter_outro_ato") if result.text and has_loose_acts(result.text) else result for result in cuts]
    if interrupted_by_colophon(text):
        last = max((title for title in found if title.trusted), key=lambda title: title.line, default=None)
        cuts = [
            Cut(None, "fim_duvidoso")
            if last and result.text and (item.kind, normalize_number(item.number)) == (last.kind, last.number)
            else result
            for item, result in zip(expected, cuts, strict=True)
        ]
    absent = [item.page for item, result in zip(expected, cuts, strict=True) if result.problem == "titulo_nao_encontrado"]
    pages = sorted({item.page for item, result in zip(expected, cuts, strict=True) if result.text and item.page is not None})
    checked = []
    for item, result in zip(expected, cuts, strict=True):
        if result.text and (item.kind, normalize_number(item.number)) in guessed and not _mentions(item.summary, result.text):
            result = Cut(None, "titulo_duvidoso")
        if result.text and absent and not is_single_act(result.text):
            # Falta o título de outro ato: se pode começar entre este e o seguinte, está talvez colado a este.
            following = next((page for page in pages if item.page is not None and page > item.page), None)
            if item.page is None or any(
                page is None or (page >= item.page and (following is None or page <= following)) for page in absent
            ):
                result = Cut(None, "pode_ter_outro_ato")
        checked.append(result)
    return checked


# Na II Série há atos que o catálogo não conhece (extratos, contratos, anúncios), com o título e a data numa linha.
_OTHER_ACT = re.compile(
    r"^(?:Extrac?to|An[úu]ncio|Contrato|Despacho|Aditamento|Aviso|Acordo|Conven[çc][ãa]o|[ÉE]dito|Edital|Protocolo|Adenda|Listagem|"
    r"Anula[çc][ãa]o|Louvor|Estatutos|Parecer|Constitui[çc][ãa]o|Convocat[óo]ria|Portaria|Regulamento|Delibera[çc][ãa]o|Rec?tifica[çc][ãa]o|"
    r"Declara[çc][ãa]o|Resolu[çc][ãa]o|Regimento|Comiss(?:ão|ões))\b[^.;:,]{0,80}\sn\.?[º°]\s*[\w-]+/\d{4}(?:/A)? de \d{1,2} de "
    + _MONTH
    + r" de \d{4}$",
    re.I,
)
# Os que não têm número só fazem desconfiar.
_LOOSE_ACT = re.compile(r"^(?:Em\s+(?:despacho|portaria)\s+de\s+\d.*|Extrac?to\s+de\s+despachos?|Avisos?:?)$", re.I | re.M)
_DATED_SIGNATURE = re.compile(r"\b\d{1,2}\s+de\s+[A-Za-zç]+\s+(?:de\s+)?\d{4}\.?\s?[-–—]+\s?[AO]\s")


def _next_act(lines: list[str]) -> int:
    """A linha onde começa outro ato com título e data por extenso (que pode passar para a linha seguinte)."""
    for index in range(1, len(lines)):
        following = lines[index + 1] if index + 1 < len(lines) else ""
        if lines[index][:1].isupper() and (_OTHER_ACT.match(lines[index]) or _OTHER_ACT.match(f"{lines[index]} {following}")):
            return index
    return len(lines)


def has_loose_acts(text: str) -> bool:
    """Um ato da II Série com mais de uma assinatura datada, ou com o começo de um extrato, pode trazer outros colados."""
    return bool(_LOOSE_ACT.search(text)) or len(_DATED_SIGNATURE.findall(text)) > 1


def cut(lines: list[str], found: list[Title], kind: str, number: str, *, second_series: bool = False) -> Cut:
    """O texto do ato, do título ao título seguinte, ou o motivo por que não se cortou."""
    number = normalize_number(number)
    same = [title for title in found if title.number == number and title.kind == kind]
    if not same:
        return Cut(None, "titulo_nao_encontrado")
    trusted = [title for title in same if title.trusted]
    if not trusted:
        return Cut(None, "titulo_duvidoso")
    start = body_start(found)
    if trusted[-1].line >= start:  # a do sumário não conta, se houver a do corpo
        trusted = [title for title in trusted if title.line >= start]
    candidates = []
    for title in trusted:
        end = next((other.line for other in found if other.line > title.line and other.trusted), len(lines))
        body = lines[title.line : end]
        body = _trim(body[: _next_act(body)] if second_series else body)
        if len(re.sub(r"\W", "", "".join(body[1:]))) >= MIN_BODY:
            candidates.append(body)
    if not candidates:
        return Cut(None, "corpo_curto")
    # O sumário (que nos números recentes também traz a data por extenso) vem antes do corpo: conta o último,
    # se for também o mais comprido.
    last = candidates[-1]
    if any(len(body) > len(last) for body in candidates[:-1]):
        return Cut(None, "titulo_repetido")
    if any(_LOST_TITLE.match(line) or line.rstrip(" .").endswith(":") and _kind_of_damaged(line) for line in last[1:]):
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


def ocr_page(tsv: str) -> str:
    """O texto de uma página a partir do TSV do Tesseract, desfazendo as linhas que juntam as duas colunas.

    Num parágrafo curto a duas colunas, o Tesseract lê às vezes a linha de ponta a ponta («… do Governo n.º 23/77/A, …»).
    Uma linha com um só espaço largo, a meio da página, parte-se aí; num grupo de linhas seguidas assim, lê-se primeiro
    a coluna da esquerda e depois a da direita. As tabelas têm mais do que um espaço largo e ficam como estão."""
    lines: dict[tuple[str, str, str], list[tuple[int, int, int, str]]] = {}
    width = 0
    for row in csv.DictReader(io.StringIO(tsv), delimiter="\t", quoting=csv.QUOTE_NONE):
        if row["level"] == "1":
            width = int(row["width"])
        elif row["level"] == "5" and (row["text"] or "").strip():
            left = int(row["left"])
            box = (left, left + int(row["width"]), int(row["height"]), row["text"])
            lines.setdefault((row["block_num"], row["par_num"], row["line_num"]), []).append(box)

    out: list[str] = []
    pending: list[tuple[str, str]] = []

    def flush() -> None:
        if len(pending) > 1:
            out.extend([left for left, _ in pending] + [right for _, right in pending])
        else:
            out.extend(f"{left} {right}" for left, right in pending)
        pending.clear()

    paragraph = None
    for key, boxes in lines.items():
        split = _gutter(boxes, width)
        if split is None:
            flush()
        if paragraph not in (None, key[:2]) and not pending:
            out.append("")
        paragraph = key[:2]
        texts = [box[3] for box in boxes]
        if split is None:
            out.append(" ".join(texts))
        else:
            pending.append((" ".join(texts[:split]), " ".join(texts[split:])))
    flush()
    return "\n".join(out)


def _gutter(boxes: list[tuple[int, int, int, str]], width: int) -> int | None:
    """A posição da primeira palavra da coluna da direita, se a linha juntar as duas colunas."""
    height = median(box[2] for box in boxes)
    wide = [index for index in range(1, len(boxes)) if boxes[index][0] - boxes[index - 1][1] > 1.1 * height]
    if len(wide) != 1 or wide[0] < 2 or len(boxes) - wide[0] < 2:
        return None
    middle = (boxes[wide[0] - 1][1] + boxes[wide[0]][0]) / 2
    return wide[0] if 0.42 * width < middle < 0.58 * width else None


def words(text: str) -> list[str]:
    """Palavras para comparar dois textos: sem acentos, maiúsculas, hífenes de fim de linha nem pontuação."""
    text = re.sub(r"-\s*\n\s*", "", text)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.findall(r"[a-z0-9]+", text)


def other_subject(acts: list[tuple[str, str | None]], *, minimum: float = 0.35) -> set[int]:
    """Os atos cujo texto não tem as palavras do sumário do catálogo: ou o corte lhes deu o texto de outro, ou o
    catálogo trocou o sumário. Só contam as palavras que não são de muitos sumários, e só se houver três."""

    def stems(text: str) -> set[str]:
        return {word[:7] for word in words(text) if len(word) >= 5}

    summaries = [stems(summary) for summary, _ in acts]
    common = Counter(stem for summary in summaries for stem in summary)
    limit = max(5, 0.05 * len(acts))
    found = set()
    for position, (summary, (_, text)) in enumerate(zip(summaries, acts, strict=True)):
        rare = {stem for stem in summary if common[stem] < limit}
        if text and len(rare) >= 3 and len(rare & stems(text)) / len(rare) < minimum:
            found.add(position)
    return found


_SIGNER = re.compile(
    r"(?:\d{2}\W{0,6}|[-–—.,;:]\W{0,3})[O0A]?s?\s*(?:Pel'?\s*[OA]\s*)?(?:Vice\W{0,2})?"
    r"(?:Pr[eê]s\w{3,}|S[eé]?cr\w{4,}|Subs\w{5,}|Chefe|Adjunto|Direc?tora?)"
)


def is_signed(text: str) -> bool:
    """Há, depois do título, um cargo a seguir a uma data ou a um travessão, com os erros habituais do OCR?

    Nos digitalizados, a falta da assinatura quer quase sempre dizer que se perdeu o fim do ato."""
    text = re.sub(r"\s+", " ", re.sub(r"(?<=\w)-\s*\n\s*", "", text))
    return bool(_SIGNER.search(text[60:]))
