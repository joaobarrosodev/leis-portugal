"""Loteamentos e obras em nome de um particular: o que, sem o nome, ainda leva a quem pediu.

Um aviso de discussão pública de um loteamento diz o lote, o sítio, o artigo da matriz, a descrição predial e o número do
processo. Com o nome já cortado, qualquer um deles chega para saber de quem é o lote. Quando quem pede é uma empresa ou uma
entidade, ficam. A freguesia e o concelho ficam sempre: não identificam ninguém.

Recebe o texto de `atos_com_pessoas`, com cada nome de particular trocado por `NAME`, e devolve posições nesse texto."""

from __future__ import annotations

import re
from collections.abc import Iterable


NAME = "\ue000"
_LONG = 8000  # daqui para cima o ato trata de mais coisas, e só se corta na linha de quem pede

_WORKS = re.compile(
    r"(?i)\bloteament|\bobras?\s+(?:de\s+)?(?:particular|edifica|constru|amplia|altera|demoli|urbaniza|legaliza)|informa[çc][ãa]o\s+pr[ée]via|processo\s+de\s+obras|"
    r"licen(?:[çc]a|ciamento)\s+(?:de|da|para)\s+(?:obra|constru|opera|edifica|loteam|utiliza)|opera[çc][ãa]o\s+urban[íi]stica|"
    r"alvar[áa]\s+de\s+(?:licen|constru|obras|utiliza)|reserva\s+agr[íi]cola"
)
_NOT_WORKS = re.compile(r"(?i)expropria|servid[ãa]o\s+administrativa")

# O que faz de um nome o de uma empresa: «Xarepe & Filhos, Lda.», «Xarepe - Construções, S. A.».
COMPANY_AFTER = re.compile(
    r"\s*(?:,\s*)?(?:&|(?:[Ee]|e)\s+(?:Filh[oa]s?|Irm[ãa]os?|Companhia|C\.ª)\b|[-–—]?\s*\(?(?:(?i:l\.?da|ltda|limitada|unipessoal|sgps|crl)\b|S\.\s?A\b|SA\b|C\.\s?R\.\s?L|E\.\s?M\b|S\.\s?G\.\s?P\.\s?S)|"
    r"[-–—―,]?\s*(?i:socied|constru[çc]|imobili|empreend|investim|com[ée]rcio|ind[úu]stri|f[áa]brica|empresa|sociedade\s+unipessoal|gest[ãa]o\s+de|promo[çc][ãa]o\s+imob|turismo|hotel|urbaniza[çc][õo]es)\w*)"
)
_COMPANY_BEFORE = re.compile(
    r"(?i)\b(?:firma|sociedades?|empresas?|construtora|construções|imobili[áa]ria|cooperativa|associa[çc][ãa]o|funda[çc][ãa]o|munic[íi]pio|c[âa]mara|gerente|representad[oa]|comiss[ãa]o)\b"
)
_ROLE = re.compile(
    rf"(?i:\b(?:requerid[oa]s?|requerentes?|requereu|requereram|em\s+nome\s+d[eoa]s?|titular(?:es)?|propriet[áa]ri[oa]s?|interessad[oa]s?|propriedade\s+d[eoa]s?|pertenc\w+|"
    rf"(?:apresentad|formulad|solicitad|promovid|pedid|efetuad|efectuad)[oa]s?\s+(?:por|pel[oa]s?)|promotor(?:es|a)?|a\s+pedido\s+d[eoa]s?|notifica\w*|loteador(?:es|a)?|herdeiros\s+de|heran[çc]a)\b)"
    rf"(?P<between>(?:[^.;\n{NAME}]|(?<=\b\w)\.|(?<=\b\w\w)\.|(?<=\b\w\w\w)\.|(?<=\.[ªºa])\.?){{0,80}}?)(?P<name>{NAME}+)"
)
_AND_A_PERSON = re.compile(r"(?:(?i:lda|unipessoal)|S\.\s?A)\.?,?\s+e\s+(?:(?:por|d[eoa])\s+)?$")  # «Construções Tal, Lda., e Ana Costa»
_FOR_A_COMPANY = re.compile(
    r"[^.;\n]{0,90}?\b(?i:em\s+representa[çc][ãa]o\s+d|(?:s[óo]ci[oa][- ]?|na\s+qualidade\s+de\s+|como\s+)(?:gerente|administrador))"
)

_N = r"(?:n\.?\s?[ºo°]s?\.?|n\.os|n[úu]meros?)"
_LOT_ID = r"(?:\d{1,4}(?:[-./]?[A-Z]\b|\s[B-DF-NP-Z]\b(?!\.))?|[A-Z]{1,2}[-.]?\d{0,4}\b)(?![\w²]|\s?m2|\s?m²|,\d{2}\b(?!\s*(?:,|e)\s*\d))"
_LOT = re.compile(
    rf"\b(?i:lotes?)\b(?:\s+(?i:de\s+terreno|designad[oa]s?\s+(?:por|com)|identificad[oa]s?\s+(?:com|por|pel[oa]s?)|com\s+[oa]s?))*\s*(?:(?i:{_N}|letras?)\s*)?(?P<v>{_LOT_ID}(?:\s*(?:,|e|a|ao|/|-|–)\s*(?:(?i:lotes?)\s+)?{_LOT_ID})*)"
)
_FILE_NUMBER = r"(?:[A-Za-z]{1,6}[-/.]?\s?)?\d{1,6}(?:\s?[./-]\s?[\dA-Z]{1,6}){0,4}"
_PROCESS = re.compile(
    rf"\b(?i:processos?(?:\s+(?:camar[áa]rios?|administrativos?|municipal|n[ao]\s+c[âa]mara|de\s+(?:obras|loteamento|licenciamento|licen[çc]a|constru[çc][ãa]o))(?:\s+particulares)?)*|proc\.|"
    rf"alvar[áa]s?(?:\s+de\s+(?:loteamento|obras|constru[çc][ãa]o|licen[çc]a|utiliza[çc][ãa]o)(?:\s+de\s+\w+)?)?|loteamentos?|requerimento|licen[çc]a(?:\s+de\s+\w+)?|sob\s+o|registad[oa]\s+(?:com|sob)\s+o)"
    rf"\s*(?:(?i:{_N})\s*)?(?P<v>(?<=[ºo°.\s])(?:{_FILE_NUMBER})(?!\w|\s*(?:dias|horas|m2)))(?:\s*(?:,|e)\s*(?P<v2>\d{{1,6}}/\d{{2,4}}))?"
)
# «do Lot-12/79», «processo n.º 12L.79», «processo n.º 1212/07 927/04»: os números que cada câmara dá aos seus processos.
_ODD_NUMBER = re.compile(
    r"\b(?i:lot)(?:[-.]|\.\s)\s?(?P<v>\d{1,5}/\d{2,4})|\b(?i:processos?|alvar[áa]s?)\s+(?i:n\.?\s?[ºo°]\s*)?(?P<v2>(?:[\d\ue002][\w./\ue002-]*)(?:\s\d{1,5}/\d{2,4})?)(?=[\s,;.)]|$)(?!\s*(?:dias|horas|m2))"
    r"|\b(?i:lotes?)\s[^;\n]{0,40}?(?P<v3>[A-Z]?\d{1,3}\.\d{1,3}(?:\s*(?:,|e)\s*[A-Z]?\d{1,3}\.\d{1,3})+)(?!\s?m)"
)
_STOP = (
    r"(?=\s*,?\s*(?:\b(?i:freguesias?|concelho|munic[íi]pio|uni[ãa]o\s+d|em\s+que|d[eao]\s+que|a\s+que|ao\s+qual|[àa]\s+qual|que|cuj[oa]s?|dest[ae]|(?:d[ao]|n[ao])\s+(?:respe[c]?tiva|freguesia|concelho|mesma)|descrit|inscrit|em\s+nome|"
    r"com\s+[oa]s?|confront|requerid|requerente|pertenc|propriedade|titulad|do\s+qual|relativ|e\s+(?:descrit|inscrit|a\s+que|que|em)|para\s+(?:constru|efeito)|nos\s+termos|consist|durante|foi|tem|t[êe]m|vai|e\s+o)\b)"
    rf"|\s*[;\n(]|(?<!\b\w)(?<!\b\w\w)(?<!\b\w\w\w)\.(?:\s|$)|\s*{NAME}|\s*$)"
)
_PLACE = re.compile(
    r"(?:\b(?i:sit[oa]s?|situad[oa]s?|localizad[oa]s?)\s+(?i:tamb[ée]m\s+)?(?i:em|n[oa]s?|[àa]o?|junto\s+(?:[àa]o?)|entre)\s+"
    r"|\b(?i:lugar|s[íi]tio)\s+(?i:d[eoa]s?\s+)|\b(?i:denominad|designad|conhecid)[oa]s?\s+(?i:por\s+|de\s+|como\s+)?(?=[«\"“A-ZÀ-Þ\ue002])"
    rf"|\b(?i:loteamento|pr[ée]dio|terreno)\s+(?i:d[oa]s?\s+)(?=(?:Quinta|Rua|Lugar|Monte|Herdade|Urbaniza|Bairro)\b))(?P<v>[^;\n{NAME}]{{2,170}}?){_STOP}"
)
_STREET = re.compile(
    rf"(?P<v>\b(?:[Rr]ua|[Aa]v(?:enida|\.)|[Tt]ravessa|[Ll]argo|[Pp]raceta|[Pp]ra[çc]a|[Uu]rbaniza[çc][ãa]o|[Qq]uinta|[Bb]airro|[Cc]aminho|[Ee]strada|[Bb]eco|[Aa]lameda|[Hh]erdade|[Mm]onte)\s+(?:d[eoa]s?\s+)?(?=[A-ZÀ-Þ\d\ue002]|xx)[^;\n{NAME}]{{2,120}}?){_STOP}"
)
# «alteração ao lote 91, em Fontinha, freguesia de…», «ao lote 91 na Encosta do Texugo»: nos sumários, o sítio vem sem mais palavras.
_AFTER_LOT = re.compile(
    rf"\b(?i:lotes?)\s[^.;:\n{NAME}]{{1,60}}?,?\s(?i:em|n[oa]s?)\s+(?P<v>(?=[A-ZÀ-Þ\ue002]|xx)[^;\n{NAME}]{{2,90}}?){_STOP}"
)
_PROPERTY = re.compile(
    r"(?i)\b(?:pr[ée]dios?|terrenos?|lotes?|loteamentos?|im[óo]ve(?:l|is)|parcelas?|propriedade|moradias?|habita\w+|obras?|edifica\w+|constru\w+|alvar[áa]s?|herdades?|quintas?|hotel|empreendimentos?|estabelecimentos?|fra[çc]\w+|munic[íi]pio\s+de\s+\w+\s+sit)\b"
)
_SERVICE = re.compile(
    r"(?i)\b(?:edif[íi]cio|pa[çc]os|departamentos?|divis[ãa]o|sec[çc][ãa]o|c[âa]mara|servi[çc]os?|gabinete|balc[ãa]o|consult\w+|atendimento|junta|sede|instala[çc][õo]es|expediente|reparti[çc][ãa]o)\b"
)
_SERVICE_NAME = re.compile(
    r"(?i)\b(divis[ãa]o|departamento|sec[çc][ãa]o|se[c]?tor|gabinete|dire[cç]+[ãa]o|servi[çc]os?|unidade|reparti[çc][ãa]o)(\s+(?:t[ée]cnic\w+\s+|administrativ\w+\s+)?d[aeo]s?\s+[^,.;(]{0,90})"
)
_ARTICLE = re.compile(
    rf"\b(?i:artigos?|arts?\.)\s*(?:(?i:matricia\w*|urban\w*|r[úu]stic\w*|predia\w*|provis[óo]ri\w*)\s*)*(?:(?i:{_N})\s*)?(?P<v>[PRUB]?-?\s?\d{{1,6}}(?:[-/][A-Z0-9]+)?(?:\s*\((?i:urban|r[úu]stic)\w*\))?(?:\s*(?:,|e)\s*(?:(?i:artigo\s+)?(?i:urban|r[úu]stic)\w*\s+(?:(?i:{_N})\s*)?)?[PRU]?-?\d{{1,6}}(?!\d|\s?[.]?\s?[ºo°ª]))*)"
    r"(?!\d|\s?[.]?\s?[ºo°ª]|\s*,?\s*(?:n\.?\s?[ºo°]|al[íi]nea|d[oa]s?\s+(?:[Dd]ec|[Dd]\.|[Ll]ei|[Cc][óo]digo|C\.|RJ|[Rr]egulamento|PDM|PU|PP|[Pp]lano|mesm|citad)))"
)
_LAND_REGISTER = re.compile(r"(?i)matriz|matricia|conservat[óo]ria|registo\s+predial|descrit|inscrit|pr[ée]dio")
_DESCRIPTION = re.compile(
    rf"\b(?i:fichas?|descri[çc][ãa]o|descrit[oa]s?|registad[oa]s?|inscri[çc][ãa]o)\b(?:[^.;\n]|(?<=\b\w)\.|(?<=\b\w\w)\.){{0,110}}?(?i:{_N})\s*(?P<v>\d[\d./-]*(?:-?[A-Z]\b)?)|\b(?i:livro|fls?\.|folhas)\s+(?P<v2>[A-Z]?-?\d+)"
)
_COLUMN = re.compile(
    r"(?i)\b(?:local|localiza|lote|processo|proc|artigo|matriz|matricia|descri[çc][ãa]o\s+predial|registo\s+predial|alvar|rua|s[íi]tio)"
)
_PEOPLE_COLUMN = re.compile(r"(?i)\b(?:requerente|titular|propriet|nome|interessad|promotor)")


def _applicants(text: str) -> list[int]:
    """Onde está cada particular em nome de quem corre o pedido."""
    found, at = [], 0
    # Recomeça logo a seguir a cada palavra: «em nome da Empresa Tal e requerido por Ana Costa» tem dois papéis para um nome.
    while match := _ROLE.search(text, at):
        at = match.start() + 1
        company = _COMPANY_BEFORE.search(match["between"]) and not _AND_A_PERSON.search(match["between"])
        if not company and not COMPANY_AFTER.match(text, match.end()) and not _FOR_A_COMPANY.match(text, match.end()):
            found.append(match.start("name"))
    return found


def is_private(text: str) -> bool:
    return bool(_WORKS.search(text)) and (not _NOT_WORKS.search(text) or "oteament" in text) and bool(_applicants(text))


def _of_the_property(text: str, start: int) -> bool:
    """O sítio do prédio, e não o do serviço onde se consulta o processo: conta a palavra mais próxima."""
    before = text[max(0, start - 170) : start]
    before = before[before.rfind("\n") + 1 :]
    before = _SERVICE_NAME.sub(
        lambda match: match[1] + " " * len(match[2]), before
    )  # «Divisão de Obras Particulares» é um serviço, não uma obra
    last = {
        kind: max((match.start() for match in pattern.finditer(before)), default=-1)
        for kind, pattern in (("p", _PROPERTY), ("s", _SERVICE))
    }
    return last["p"] > last["s"]


def _in(text: str, begin: int, end: int, *, forced: bool) -> Iterable[tuple[int, int, str]]:
    for pattern in (_ODD_NUMBER, _LOT, _PROCESS, _DESCRIPTION):
        for match in pattern.finditer(text, begin, end):
            for group in ("v", "v2", "v3"):
                if group in match.groupdict() and match[group]:
                    yield *match.span(group), "número do prédio"
    for match in _ARTICLE.finditer(text, begin, end):
        if _LAND_REGISTER.search(text[max(begin, match.start() - 260) : match.start()]):
            yield *match.span("v"), "número do prédio"
    for pattern in (_PLACE, _STREET, _AFTER_LOT):
        for match in pattern.finditer(text, begin, end):
            value = match["v"].strip()
            if (
                re.search(r"[A-ZÀ-Þ\d]|xx", value)  # «lugar de xxxx»: a terra já vem tapada
                and not _SERVICE.match(value)
                and not re.match(r"(?i)(?:freguesia|concelho|munic[íi]pio|per[íi]odo|prazo|site|s[íi]tio\s+da\s+internet)\b", value)
                and (
                    _of_the_property(text, match.start())
                    or forced
                    and not _SERVICE.search(text[max(0, match.start() - 170) : match.start()])
                )
            ):
                yield match.start("v"), match.start("v") + len(match["v"].rstrip(" ,-–")), "morada"


def _tables(text: str) -> Iterable[tuple[int, int, str]]:
    """As listas de processos: nas linhas em que quem pede é um particular, o sítio e os números."""
    columns: dict[int, bool] = {}
    for line in re.finditer(r"(?m)^[ \t]*\|.*\|[ \t]*$|^(?![ \t]*\|).*$", text):
        if "|" not in line.group(0)[:3]:
            columns = columns if not line.group(0).strip() else {}
            continue
        cells = list(re.finditer(r"\|([^|\n]*)(?=\|)", line.group(0)))
        if NAME not in line.group(0) and any(_PEOPLE_COLUMN.search(cell[1]) for cell in cells):
            columns = {index: bool(_COLUMN.search(cell[1])) for index, cell in enumerate(cells)}
        elif any(set(cell[1].strip()) == {NAME} for cell in cells):
            for index, cell in enumerate(cells):
                if columns.get(index) and re.search(r"\w", cell[1]) and NAME not in cell[1]:
                    value = cell[1].strip()
                    begin = line.start() + cell.start(1) + cell[1].index(value)
                    yield begin, begin + len(value), "morada" if re.search(r"[^\W\d_]{4}", value) else "número do prédio"


def cuts(text: str, *, forced: bool = False) -> Iterable[tuple[int, int, str]]:
    """O que sai. `forced` é para o título e o sumário, que não dizem quem pede mas são do mesmo ato."""
    if forced:
        yield from _in(text, 0, len(text), forced=True)
        return
    if not is_private(text):
        return
    yield from _tables(text)
    if len(text) <= _LONG:
        yield from _in(text, 0, len(text), forced=False)
        return
    lines = {(text.rfind("\n", 0, at) + 1, text.find("\n", at) if "\n" in text[at:] else len(text)) for at in _applicants(text)}
    for begin, end in sorted(lines):
        yield from _in(text, begin, end, forced=False)
