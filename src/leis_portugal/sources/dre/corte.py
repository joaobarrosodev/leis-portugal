"""Corta um diploma das páginas do Diário do Governo lidas pelo Tesseract, sem ninguém a rever.

O `ocr.cut` pede o título com o número certo e ao centro. Sem correção à mão isso perde metade dos
diplomas, porque o Tesseract lê mal justamente o título («Le: n.º 476», «Lei n.º 1:2900 |»). Aqui o
título pode vir estragado, e o que decide é o sumário oficial do registo:

- com o número certo, o corte aceita-se se houver um só título assim; havendo vários, fica o que mais
  se parece com o sumário;
- com um ou dois algarismos trocados, ou num diploma sem número, só se aceita o corte se o texto tiver
  a maior parte das palavras do sumário e mais do que qualquer outro diploma das mesmas páginas.

Sem isso devolve None e o motivo: um diploma trocado é pior do que um diploma sem texto.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from leis_portugal.sources.dre import ocr
from leis_portugal.sources.dre.ocr import Line


_LOOSE = re.compile(
    r"^\W*(?:\w{1,2}\W+)?(?P<kind>[a-z][a-z!:.,']{1,13}(?:\W{1,3}l\w{1,3})?)\W{0,3}\s*[nx]\W{0,4}[o0]?\W{0,4}"
    r"(?P<number>\d[\d .:,]*\d|\d)(?:\W{0,3}[a-z])?\W*(?:\w{1,2}\W*)?$"
)
_BARE = re.compile(r"^\W*(?:declaracao|declaracoes|decreto|portaria|rectificacao|rectificacoes|edital|aviso|lei|despacho|acordao)\W*$")
# «Lei» lê-se «Le:», «Ler», «Lrr.», «Lrer», «Lu:»…
_LAW = re.compile(r"l[a-z!1]{1,3}$")
_OPENING = re.compile(
    r"^\W*(?:em nome da nacao|usando da faculdade|manda o govern|hei por bem|sob proposta d|atendendo a|tendo em |"
    r"considerando |para os devidos e?\w?\w?eitos|d\w+lara-se |sendo |convindo |nos termos )"
)
# «8.ª Repartição» lida «8.2 Repartição», e o risco ondulado entre dois diplomas lido «BOQCDICOLDOSSDLD<XI».
_OFFICE = re.compile(r"^\W*\d{1,2}\W{0,3}\w?\W*\s*(?:repart|secc|divis|direc)")
_WAVE = re.compile(r"^(?=.*[<>|\[\]])(?!.*[a-zà-ÿ]{3})(?=(?:.*?[A-ZÀ-Ü]){14}).{20,}$")
_PRICE = re.compile(r"preco d\w{1,4} numero|preco dos anuncios|assinaturas|as 3 series")
# O cabeçalho do número acaba, no máximo, isto abaixo da linha do preço (fração da altura da página).
MASTHEAD_BELOW = 0.088
_KINDS = (
    "decreto",
    "decreto-lei",
    "portaria",
    "despacho",
    "rectificacao",
    "declaracao",
    "aviso",
    "edital",
    "resolucao",
    "assento",
    "acordao",
)
_WORD = re.compile(r"[^\W\d_]{5,}")
MIN_LEFT = 0.03
MAX_TITLE = 0.36
MIN_SIMILAR = 0.55
# Como acaba um diploma: «Paços do Govêrno, …», «Publique-se», «… 5 de Maio de 1935. — O Ministro …».
_SIGNED = re.compile(r"pacos do|publique-se|cumpra-se|para ser publicad|\d{1,2} de [a-z]+ de 1\W?9\W?\d\W?\d\W")
_DATED = re.compile(r"\bem \d{1,2} d[eo] [a-z]+ d[eo] 1\W?9\W?\d\W?\d\W")
MARGIN = 0.12
MAX_REPEATED = 0.6
MAX_TABLES = 0.5
TABLE_NOTE = "[Página com quadros ou várias colunas, que a leitura automática não põe por ordem: ver o PDF.]"


@dataclass(frozen=True)
class Cut:
    text: str
    how: str  # «número», «número parecido» ou «sumário»
    similar: float  # parte das palavras do sumário que o texto tem
    omitted: int = 0  # páginas de quadros que ficaram de fora


def distance(a: str, b: str) -> int:
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        previous, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            previous, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, previous + (x != y))
    return row[-1]


def other_kind(text: str, document_type: str | None) -> bool:
    """O título é claramente de outro tipo («Lei n.º 5» para a Portaria n.º 5)? A 1.ª letra chega para os três principais."""
    match = _LOOSE.match(ocr._plain(text))
    if not match or not document_type:
        return False
    title, record = match.group("kind")[0], document_type[0]
    return title != record and title in "ldp" and record in "ldp"


def loose_title(text: str) -> str | None:
    """Os algarismos do número, se a linha parecer o título de um diploma, mesmo mal lido."""
    match = _LOOSE.match(ocr._plain(text))
    if not match:
        return None
    kind = re.sub(r"[:.,']", "", match.group("kind")).strip()
    if not _LAW.match(kind) and min(distance(kind, known) for known in _KINDS) > 2:
        return None
    return re.sub(r"\D", "", match.group("number"))


def _stems(text: str) -> set[str]:
    return {word[:6] for word in _WORD.findall(ocr._plain(text))}


def _plain_summary(summary: str) -> str:
    """Sem o «Decreto n.º 2609-F,» ou «Lei de 9 de Maio,» do princípio."""
    return re.sub(r"^\W*\w[\w-]* (?:n\W*º [\d:.]+[\w-]*|(?:com for\w+ de lei )?de \d+\W* de \w+(?: de \d+)?),?", "", summary)


def similarity(summary: str, text: str) -> float:
    """A parte das palavras do sumário (com 5 letras ou mais, pelas 6 primeiras) que está no texto."""
    wanted = _stems(_plain_summary(summary))
    return len(wanted & _stems(text)) / len(wanted) if len(wanted) >= 3 else 0.0


def _is_contents(summary: str, text: str) -> bool:
    """É o «SUMÁRIO» da 1.ª página, que repete o sumário do registo quase letra a letra, e não o diploma?"""
    if _SIGNED.search(ocr._plain(text)[-500:]):
        return False
    wanted, own = (re.findall(r"\w+", ocr._plain(value)) for value in (_plain_summary(summary), text))
    triples = {tuple(wanted[i : i + 3]) for i in range(len(wanted) - 2)}
    return len(triples) >= 4 and len(triples & {tuple(own[i : i + 3]) for i in range(len(own) - 2)}) > MAX_REPEATED * len(triples)


def _stands_out(summary: str, text: str, others: list[str]) -> bool:
    """O texto parece-se com o sumário claramente mais do que os outros? As palavras que quase todos têm («Câmara
    Municipal», «autorizada») contam pouco: o que distingue dois diplomas vizinhos é «Elvas» ou «Aljezur»."""
    if not others:
        return True
    wanted, own, rest = _stems(_plain_summary(summary)), _stems(text), [_stems(other) for other in others]
    weight = {word: 1 / (1 + sum(word in other for other in rest)) for word in wanted}
    score = sum(weight[word] for word in wanted & own)
    return score > 0 and all(score - sum(weight[word] for word in wanted & other) >= MARGIN * sum(weight.values()) for other in rest)


def _page_trusted(lines: list[Line]) -> bool:
    """Numa página, a ordem de leitura é de confiança (os limites de `ocr.diploma_text`)?"""
    if len(lines) < 10:
        return True
    crossing = sum(line.x0 < 0.46 and line.x1 > 0.54 and line.width < ocr.WIDE for line in lines)
    wide = sum(ocr._column(line) == "w" for line in lines)
    side = ocr._side_by_side(lines)
    return wide <= ocr.MAX_WIDE * len(lines) and side <= ocr.MAX_SIDE_BY_SIDE * len(lines) and crossing <= ocr.MAX_CROSSING * len(lines)


def _without_tables(lines: list[Line]) -> list[Line] | None:
    """Sem as páginas de quadros, que ficam só com um aviso; None se o princípio ou mais de metade não for de confiança."""
    pages = sorted({line.page for line in lines})
    bad = {page for page in pages if not _page_trusted([line for line in lines if line.page == page])}
    if not bad:
        return lines
    if pages[0] in bad or len(bad) > MAX_TABLES * len(pages):
        return None
    kept: list[Line] = []
    for page in pages:
        on_page = [line for line in lines if line.page == page]
        # O aviso acaba com ponto e ocupa uma linha recuada, para ficar num parágrafo só dele.
        kept.extend([Line(page, 0.09, 0.1, 0.3, 0.11, TABLE_NOTE)] if page in bad else on_page)
    return kept


def _is_title(line: Line, bounds: dict[tuple[int, str], tuple[float, float]]) -> bool:
    left = bounds[(line.page, ocr._column(line))][0]
    return line.width <= MAX_TITLE and line.x0 - left > MIN_LEFT


def _without_masthead(lines: list[Line]) -> list[Line]:
    """Sem o cabeçalho do número (título do jornal, preço e assinaturas), mesmo quando o título não se leu."""
    kept: list[Line] = []
    for page in sorted({line.page for line in lines}):
        on_page = [line for line in lines if line.page == page]
        prices = [line for line in on_page if line.y0 < 0.25 and _PRICE.search(ocr._plain(line.text))]
        if prices:
            limit = min(line.y1 for line in prices) + MASTHEAD_BELOW
            contents = min(
                (line.y0 for line in on_page if line.y0 > prices[0].y0 and ocr._plain(line.text).startswith("sumario")), default=limit
            )
            on_page = [line for line in on_page if line.y0 >= min(limit, contents)]
        kept.extend(line for line in on_page if not _noise(line))
    return kept


def _noise(line: Line) -> bool:
    """Um risco, uma vinheta ou uma sujidade da digitalização: nem uma palavra de 3 letras nem um algarismo."""
    return not re.search(r"\d|[^\W\d_]{3,}", line.text) and not re.search(r"\b(?:de|da|do|a|o|e|os|as)\b", line.text)


def _closed(lines: list[Line]) -> bool:
    """Há aqui o fecho de um diploma, ou a data e a assinatura de um despacho?"""
    return any(ocr._CLOSING.search(text) or _DATED.search(text) for text in (ocr._plain(line.text) for line in lines))


def _body(lines: list[Line], start: int, bounds: dict[tuple[int, str], tuple[float, float]]) -> list[Line]:
    """Da linha a seguir a `start` ao título ou cabeçalho seguinte, sem o cabeçalho do ministério que o antecede."""
    end = len(lines)
    for index in range(start + 1, len(lines)):
        line = lines[index]
        if (
            ocr._boundary(line, bounds, lines[start + 1 : index])
            or _WAVE.match(line.text)
            or (_is_title(line, bounds) and (loose_title(line.text) or _OFFICE.match(ocr._plain(line.text))))
        ):
            end = index
            break
        # Depois da assinatura, a abertura de outro diploma com o título ilegível.
        if _OPENING.match(ocr._plain(line.text)) and _closed(lines[max(start + 1, index - 12) : index]):
            end = index - 1 if lines[index - 1].width < MAX_TITLE and re.search(r"\d", lines[index - 1].text) else index
            break
    keep = end
    for index in range(end - 1, max(start, end - 8), -1):
        text = lines[index].text.strip()
        if ocr._header(text) and ocr._centered(lines[index], bounds):
            keep = index
        elif text.endswith((".", ";", ":")) or ocr._CLOSING.search(ocr._plain(text)):
            break
    body = lines[start + 1 : keep]
    while body and (
        ocr._FOOTER.search(ocr._plain(body[-1].text))
        or not re.search(r"\w", body[-1].text)
        or (len(body[-1].text.strip()) <= 10 and not re.search(r"[A-Za-zÀ-ÿ]{2,}[.;:]$", body[-1].text.strip()))
    ):
        body.pop()
    return body


def _text(lines: list[Line]) -> str:
    text = ocr.fix_escudos("\n\n".join(ocr.paragraphs(lines)))
    # O «§» lê-se quase sempre «$»; o cifrão dos escudos vem depois de um algarismo.
    text = re.sub(r"(?<![\d$])\$ ?(?=único\b|\d{1,2}\.º)", "§ ", text)
    text = re.sub(r"\s*" + re.escape(TABLE_NOTE) + r"\s*", f"\n\n{TABLE_NOTE}\n\n", text).strip()
    # A fórmula final é um parágrafo; o OCR cola-a às vezes ao último artigo.
    return re.sub(r"(?<=contrário\.) (?=Os? (?:Ministro|Presidente))", "\n\n", text)


def cut(tsv: str, number: str | None, summary: str, document_type: str | None = None) -> tuple[Cut | None, str]:
    """O corte e o motivo quando não há corte."""
    lines = ocr.reading_order(_without_masthead(ocr.parse(tsv)))
    if not lines:
        return None, "páginas sem texto"
    bounds = ocr._bounds(lines)
    wanted = re.sub(r"\D", "", number or "")
    starts: list[tuple[int, int]] = []  # (linha, algarismos trocados; 99 sem número)
    for index, line in enumerate(lines):
        # Em 1910-1913 muitos diplomas não têm título: um risco e logo «Em nome da Nação…» ou «Atendendo a…».
        if _OPENING.match(ocr._plain(line.text)) and _closed(lines[max(0, index - 8) : index]):
            starts.append((index - 1, 99))
        if not _is_title(line, bounds):
            continue
        digits = loose_title(line.text)
        if digits is not None:
            starts.append((index, distance(digits, wanted) if wanted and not other_kind(line.text, document_type) else 99))
        elif (
            _BARE.match(ocr._plain(line.text))
            or _OFFICE.match(ocr._plain(line.text))
            or ocr._header(line.text)
            and ocr._centered(line, bounds)
        ):
            starts.append((index, 99))
    options = []
    for index, wrong in starts:
        body = _body(lines, index, bounds)
        if body:
            text = _text(body)
            if len(re.sub(r"\W", "", text)) >= 40:
                options.append((wrong, similarity(summary, text), text, body))
    exact = [option for option in options if option[0] == 0] if wanted else []
    if exact:
        chosen, how = max(exact, key=lambda option: option[1]), "número"
    else:
        ranked = sorted(
            (option for option in options if not _is_contents(summary, option[2])), key=lambda option: (-option[1], -len(option[2]))
        )
        if not ranked:
            return None, "título não encontrado"
        allowed = (1 if len(wanted) < 4 else 2) if wanted else 99
        chosen, how = ranked[0], "número parecido" if wanted else "sumário"
        others = [option for option in ranked[1:] if option[2] not in chosen[2] and chosen[2] not in option[2]]
        if chosen[0] > allowed:
            return None, "título não encontrado"
        if chosen[1] < MIN_SIMILAR or not _stands_out(summary, chosen[2], [option[2] for option in others]):
            return None, "título mal lido e o sumário não o confirma"
    lines = _without_tables(chosen[3])
    if lines is None:
        return None, "ordem das linhas sem confiança"
    omitted = sum(line.text == TABLE_NOTE for line in lines)
    return Cut(_text(lines) if omitted else chosen[2], how, round(chosen[1], 2), omitted), ""
