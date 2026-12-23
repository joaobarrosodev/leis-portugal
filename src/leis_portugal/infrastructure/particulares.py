"""Corta os nomes e os números de particulares em atos do Diário da República, e deixa o resto do texto como está.

Serve para tipos de ato com uma forma fixa, em que se sabe onde vem o nome: indultos e comutações de penas, e editais
sobre a inscrição de advogados e solicitadores. O nome apanhado nesse sítio sai em todo o ato (sumário e texto). O que se
corta fica marcado com `[nome]`, `[número]` ou `[morada]`. Quem assina o ato, no exercício de um cargo, não se corta.

Um ato em que não se encontra o nome onde devia estar não é dado como limpo: fica por rever (`Resultado.por_rever`)."""

from __future__ import annotations

import re
from collections.abc import Collection
from dataclasses import dataclass, field
from itertools import chain

from leis_portugal.domain.record import LegalRecord


NOME, NUMERO, MORADA = "[nome]", "[número]", "[morada]"

_UP = "A-ZÀ-ÖØ-Þ"
_WORD = rf"(?:[{_UP}][\w'’´`-]*\.?|d['’][{_UP}][\w'’-]*)"
_LINK = r"(?:d[aeo]s?|di|del|della|van|von|der|den|el|al|ben|bin|y|e|D[AEO]S?|E)"
_NAME = rf"{_WORD}(?:\s+(?:{_LINK}\s+){{0,2}}{_WORD}){{0,11}}"
_TITLE = r"(?:(?:o|a|ao|à|os|as|aos|às|do|da|dos|das|pelo|pela)\s+)?(?:(?:[Ss]enhor(?:es|as?)?|[Ss]r\.?[ªa]?|[Ss]r\.[ºª]|[Ee]x\.?m[oa]\.?|[Ii]lustre|[Dd]outor(?:es|as?)?|D[Rr]\.?[ªºa]?s?\.?(?:\(a\))?|D\.|[Aa]dvogad[oa](?:\s+[Ee]stagi[áa]ri[oa])?|[Ss]olicitador[a]?|[Ll]ic\.|[Cc]idad(?:ão|ã)|[Aa]rguid[oa]|[Rr][ée]us?|[Rr]eclus[oa])\s*)*"
_NUMBER = r"\s*(?:n\.?\s?[º°ªo]s?\.?|n[úu]mero)?\s*"

_PARDON = [
    # «a pena … aplicada a F…», «imposta ao cidadão F…», «em que foi condenado F…», «a pena que F…, de 30 anos, se encontra a cumprir»
    rf"\b(?:aplicad[oa]s?|impost[oa]s?|decretad[oa]s?|fixad[oa]s?)(?:,?\s+(?:por\s+[^,;.]{{3,80}},|em\s+c[úu]mulo\s+jur[íi]dico,?))?\s+(?:a|à|ao|aos|às)\s+{_TITLE}(?P<n>{_NAME})",
    rf"\b(?:condenad[oa]s?|indultad[oa]s?|perdoad[oa]s?)\s+{_TITLE}(?P<n>{_NAME})(?=,|\s+(?:n[oa]|por|pel[oa]|d[eoa])\b)",
    rf"\b(?:pena|prisão|multa|expulsão|País|penas)\s+(?:em\s+)?(?:que|a\s+que)\s+(?:foi\s+condenad[oa]\s+)?{_TITLE}(?P<n>{_NAME})(?=,|\s+(?:se|foi|est[áa]|cumpre|encontra)\b)",
    rf"\b(?:indulto|comuta[çc][ãa]o|perdão)\s+(?:[^.;,]{{0,60}}\s)?(?:a|ao|à)\s+{_TITLE}(?P<n>{_NAME})",
    rf"(?:^|[\s,;:])(?P<n>{_NAME}),\s+(?:de\s+)?\d{{1,3}}\s+anos\s+de\s+idade",
]
_LAWYER = [
    rf"(?P<n>{_NAME})\s*,?\s*(?:\(\s*)?(?:(?:advogad|solicitador|portador|titular|inscrit|com|que|estagi|cédula|C\.?\s?P\.?|ced\.)[^.;()]{{0,90}}?)?(?:c[ée]dula|C\.?\s?P\.?\s*n?)",
    rf"\b(?:notificad[oa]s?|arguid[oa]s?(?:\s+[ée])?|inscri[çc][ãa]o(?:\s+como\s+\w+(?:\s+\w+)?)?(?:\s+na\s+Ordem\s+dos\s+(?:Advogados|Solicitadores[^,.;]{{0,40}}))?)\s*,?\s+(?:(?:como\s+)?advogad[oa]\s+)?{_TITLE}(?P<n>{_NAME})",
    rf"\b(?:também|que)\s+(?:usa|assina|utiliza)(?:\s+e\s+assina)?\s+(?:o\s+nome\s+(?:profissional\s+)?(?:de\s+)?)?(?P<n>{_NAME})",
    rf"\bnome\s+(?:profissional|abreviado)\s*(?:de|é|:)?\s+[«\"“]?(?P<n>{_NAME})",
    rf"\b(?:[Ss]enhor(?:a)?|[Ss]r\.?[ªa]?)?\s*\bD(?:r|R)\.?[ªºa]?\.?(?:\(a\))?\s+(?P<n>{_NAME})",
]
_SIGNATURE = re.compile(
    rf"(?:Presidente|Baston[áa]ri[oa]|Primeiro-Ministro|Ministr[oa]|Vogal|Secret[áa]ri[oa](?:-Geral)?|Relator[a]?|Vereador[a]?|Dire(?:c)?tor[a]?(?:-Geral)?|Chefe|Vice-Presidente|Conselheir[oa])\b[^.;]{{0,140}}?,\s+(?:(?:em\s+exerc[íi]cio|por\s+delega[çc][ãa]o),\s+)?(?:Dr\.?[ªa]?\s+)?(?P<n>{_NAME})"
)
_SIGNER_FIRST = re.compile(
    rf"(?P<n>{_NAME})\s*,\s+(?:[Vv]ice\s?-\s?)?(?:[Pp]resident[ea]|[Bb]aston[áa]ri[oa]|[Vv]ogal|[Ss]ecret[áa]ri[oa]|[Vv]ereador[a]?|[Dd]ire(?:c)?tor[a]?|[Cc]hefe|[Mm]inistr[oa]|[Jj]u[ií]za?|[Cc]argo)\b"
)
_NUMBERS = [
    re.compile(
        rf"(?i)(\b(?:processos?|procs?\.?(?:[º°o]s?)?|autos)(?:\s+(?:disciplinar(?:es)?|comum|comuns|sum[áa]rio|sumar[íi]ssimo|abreviado|de\s+querela|de\s+execu[çc][ãa]o|especial|correcional|de\s+transgress[ãa]o|de\s+\w+)){{0,4}}{_NUMBER})(\d[\w./()º-]*(?:\s*(?:,|e)\s*\d[\w./-]*(?:/|-)[\w./-]+)*(?:-?[A-Z]+/[A-Z]+)?)"
    ),
    re.compile(
        rf"(?i)(\b(?:c[ée]dulas?(?:\s+profissiona(?:l|is))?|C\.?\s?P\.?|portador[a]?\s+d[oa]){_NUMBER})(\d[\d. ]*\d(?:\s*-?\s*[A-Z]\b)?|\d+\s*-?\s*[A-Z]?\b)"
    ),
]
# Processos dos tribunais administrativos e apensos disciplinares, mesmo sem a palavra «processo» antes.
_CASES = re.compile(
    r"(\bn\.?\s?[º°]\s*|\be\s+(?:apensos?\s+)?|\bapensos?\s+|,\s+|\()(\d+(?:/[A-Z]{1,2}/|-[A-Z]{1,2}-)\d{2,4}(?:-?[A-Z]+/[A-Z]+)?|\d+/\d{2}\.\d[A-Z]{3,7}(?:-[A-Z])?)"
)
_ATTACHED = re.compile(r"(\b)(\d+/\d{4}-[A-Z]{1,2}/[A-Z]{1,2})\b")
_SUSPENDED = re.compile(r"(?i)(\b(?:profissional|suspensa|c[ée]dula)\s+(?:suspensa\s+)?n\.?\s?[º°ªo]\.?\s*)(\d[\d. ]*\s*-?\s*[A-Z]?\b)")
# O domicílio vai até à vírgula onde o edital continua: a pena, a cédula, os efeitos.
_ADDRESS = re.compile(
    r"(?i)(\b(?:domic[íi]lio|morada|resid[êe]ncia|escrit[óo]rio)(?:\s+(?:profissiona(?:l|is)|pessoa(?:l|is)|conhecid[oa]s?|e|atual|actual))*\s+"
    r"(?:(?:é|foi|era)\s+)?(?:(?:n[ao]s?|em|[ao]|:)\s+|(?=(?:R|Av|Rua|Avenida|Pra[çc]a|Praceta|Largo|Travessa|Urb\w*|Estrada|Alameda)\b))|\bresidente\s+(?:n[ao]s?|em|à)\s+)"
    r"(?!\[morada\])(.{4,220}?)(?=\s*(?:,|;|\)|\be\b|\s)\s*(?:a\s+pena|a\s+medida|a\s+prorroga|inid[óo]ne|as\s+penas|a\s+san[çc]|na\s+pena|na\s+san|conforme\b|nos\s+termos|com\s+(?:efeitos?|a\s+c[ée]dula|c[ée]dula|in[íi]cio)|portador|titular|inscrit|"
    r"n[oa]s?\s+(?:âmbito|termos|autos|processo|seguimento)|foi\b|foram\b|que\b|por\b|de\s+que\b|do\s+teor|advogad|pel[oa]\b|o\s+a[c]?to|a\s+qual|o\s+qual|encontra|é\s+arguid|e\s+arguid|para\b|cuja|"
    r"actualmente|atualmente|ora\b|em\s+(?:c[úu]mulo|virtude|cumprimento|raz[ãa]o)|sob\b|consta|se\s+encontra|notificad|tendo|sendo)|(?<=\w\w\w)(?<!Esq)(?<!Eng)(?<!Prof)(?<!Cons)(?<!Pct)(?<!Bloc)\.\s+(?-i:[A-ZÀ-Þ][a-zà-ÿ]{2,})\s|\.?\s*$|\n)",
    re.S,
)
# Onde começa a assinatura do ato: daí para a frente estão os titulares de cargos.
_CLOSING = re.compile(r"Assinad[oa]\s+em|Publique-se|Visto\s+e\s+aprovado|Paços\s+do\s+Governo|Promulgad[oa]\s+em")
_CLOSING_DATE = re.compile(r"\d{4}\s*\.?\s*[-–—]\s*(?:O|A|Pel[oa]|Por|Nome:)\s|\d{4}\.\s+O\s+(?:Presidente|Baston)")
_PLACE_BEFORE = re.compile(
    r"(?i)\b(?:comarcas?|concelho|freguesia|cidade|vila|distrito|c[íi]rculo|tribuna(?:l|is)|prov[íi]ncias?|rua|r\.|av\.?|avenida|pra[çc]a|praceta|largo|travessa|funda[çc][ãa]o|escola|hospital|"
    r"general)\s+(?:d[eoa]s?\s+)?$"
)
_INSTITUTION = re.compile(
    r"(?i)\b(?:tribunal|ju[íi]zo|vara|sec[çc][ãa]o|comarca|c[íi]rculo|conselho|ordem|estatuto|minist[ée]rio|rua|r|av|avenida|pra[çc]a|praceta|pct|largo|travessa|funda[çc][ãa]o|escola|hospital|"
    r"alf[âa]ndega|sociedade|lda|herdades?|associa[çc][ãa]o|agrupamento|unidade|safaris|munic[íi]pio|municipal|cruz\s+vermelha|vera\s+cruz|quinta|zona|(?:ferreira|viana)\s+do\s+alentejo|presidente|baston[áa]ri[oa]|ministro|regulamento|universidade|instituto|general|louren[çc]o\s+marques)\b"
)
_PLACE_START = re.compile(r"(?i)^(?:s\.?|são|santa|santo|vila|cruz|cabo|arquivo|esp[óo]lio|n[úu]cleo|monte)\s")


def is_place(name: str) -> bool:
    """Diz se uma sequência de palavras com maiúscula é uma entidade ou um lugar, e não uma pessoa."""
    return bool(_INSTITUTION.search(name) or _PLACE_START.search(name))


# Palavras com maiúscula que as regras apanham e que não são de uma pessoa.
_NOT_PERSON = re.compile(
    r"(?i)^(?:ordem|conselho|tribunal|estatuto|lei|decreto|regulamento|comarca|ju[íi]zo|vara|sec[çc][ãa]o|advogad\w*|solicitador\w*|"
    r"dr|dra|senhor\w*|estado|minist[ée]rio|c[âa]mara|processo|di[áa]rio|edital|faz|para|por|torna|fica|o|a|os|as|art\w*|c[óo]digo|"
    r"rep[úu]blica|presidente|constitui[çc][ãa]o|pena|prisão|portugal|lisboa|porto|coimbra|[ée]vora|faro|a[çc]ores|madeira|cp|c\.p\.?|"
    r"mais|arguid[oa]|suspens[oa]|estagi[áa]ri[oa]|advogad[oa]-estagi[áa]ri[oa]|sra?|eoa|ac[óo]rd[ãa]o|lic|deontologia|distrital|regional|geral|proc\w*|em|no|na|de|do|da|que|como|ex\w*|il\w*)\.?$"
)


# «Dr. A. [nome]»: o que ficou de um nome já cortado.
_HALF_CUT = re.compile(
    rf"(?<=Dr\. )(?:[{_UP}][\w'’-]*\.?\s+){{1,3}}\[nome\]|(?<=\bDr\.[ªº] )(?:[{_UP}][\w'’-]*\.?\s+){{1,3}}\[nome\]|\[nome\](?:\s+(?:d[aeo]s?\s+)?\[nome\])+"
)


@dataclass
class Resultado:
    texto: str
    cortes: list[tuple[str, str]] = field(default_factory=list)
    por_rever: str | None = None


def _trim(name: str) -> str:
    """Tira das pontas o que não é nome: títulos, ligações e palavras de outra frase."""
    words = name.split()
    while words and (_NOT_PERSON.match(words[0]) or not words[0][0].isupper()):
        words.pop(0)
    while words and (_NOT_PERSON.match(words[-1]) or not re.match(rf"[{_UP}]|d['’]", words[-1])):
        words.pop()
    return " ".join(words).rstrip(".,")


def _pattern(name: str) -> re.Pattern[str]:
    return re.compile(r"(?<!\w)" + r"[\s­]+".join(re.escape(word) for word in name.split()) + r"(?!\w)", re.I)


def _names(text: str, rules: list[str]) -> list[str]:
    plain = re.sub(r"\]\([^)\s]*\)", "]", text)
    signers = {_trim(m["n"]).casefold() for rule in (_SIGNATURE, _SIGNER_FIRST) for m in rule.finditer(plain)}
    found: dict[str, None] = {}
    for rule in rules:
        for match in re.finditer(rule, plain):
            name = _trim(" ".join(match["n"].split()))
            place = " " not in name and re.search(r"\bem\s+$|\bcomarca\s+d[eoa]s?\s+$", plain[: match.start("n")][-20:])
            if len(name) > 2 and not place and name.casefold() not in signers:
                found[name] = None
    return sorted(found, key=len, reverse=True)


def _left_over(text: str, first_names: Collection[str]) -> list[str]:
    """Os nomes que as regras de cada tipo não apanharam: um nome próprio conhecido, seguido de outro nome, antes da assinatura."""
    plain = re.sub(r"\]\([^)\s]*\)", "]", text)
    signers = {_trim(m["n"]).casefold() for rule in (_SIGNATURE, _SIGNER_FIRST) for m in rule.finditer(plain)}
    closing = _CLOSING.search(plain) or max(_CLOSING_DATE.finditer(plain), key=lambda match: match.start(), default=None)
    plain = plain[: closing.start()] if closing else plain
    found: dict[str, None] = {}
    for match in re.finditer(rf"(?<!\w){_NAME}", plain):
        if is_place(match[0]) or match[0].startswith("Prof") or _PLACE_BEFORE.search(plain[max(0, match.start() - 40) : match.start()]):
            continue
        name = _trim(" ".join(match[0].split()))
        words = name.split()
        if len(words) > 1 and name.casefold() not in signers and any(word.casefold() in first_names for word in words[:-1]):
            found[name] = None
    return sorted(found, key=len, reverse=True)


def limpar(texto: str, tipo: str, nomes_proprios: Collection[str] = ()) -> Resultado:
    """Corta os particulares de um texto (o sumário e o corpo juntos). `tipo` é «indulto» ou «inscricao».

    `nomes_proprios` (em minúsculas) serve para uma segunda passagem, que apanha quem não vem no sítio esperado."""
    result = Resultado(texto)

    def cut(kind: str, mark: str):
        def replace(match: re.Match[str]) -> str:
            value = match.group(2)
            result.cortes.append((kind, value))
            return match.group(1) + mark + value[len(value.rstrip(" .,")) :]

        return replace

    def cut_names(names: list[str]) -> None:
        for name in names:
            result.texto, count = _pattern(name).subn(NOME, result.texto)
            if count:
                result.cortes.append(("nome", name))

    if tipo == "inscricao":
        result.texto = _ADDRESS.sub(cut("morada", MORADA), result.texto)
    cut_names(_names(result.texto, _PARDON if tipo == "indulto" else _LAWYER))
    cut_names(_left_over(result.texto, nomes_proprios))
    result.texto = _HALF_CUT.sub(NOME, result.texto)
    for rule in (*_NUMBERS, *([_SUSPENDED, _CASES, _ATTACHED] if tipo == "inscricao" else [])):
        result.texto = rule.sub(cut("número", NUMERO), result.texto)
    if not any(kind == "nome" for kind, _ in result.cortes):
        result.por_rever = "sem nome encontrado"
    return result


_LAWYER_EDITAL = re.compile(r"(?i)c[ée]dula|suspens|inscri[çc]|disciplin")
_PROFESSION = re.compile(r"(?i)ordem dos advogados|conselho de deontologia|c[âa]mara dos solicitadores|ordem dos solicitadores")
_PARDON_ACT = re.compile(r"(?i)indult|comut\w*[^.]{0,60}\bpenas?\b|\bpenas?\b[^.]{0,60}\bcomutad")
_MAX_LENGTH = 12_000  # caracteres: um ato maior do que isto é um regulamento que fala de penas ou de inscrições


def tipo_de_ato(record: LegalRecord, body: str) -> str | None:
    """O tipo de ato que `limpar` sabe tratar, ou None."""
    kind = record.document_type
    if len(body) > _MAX_LENGTH:
        return None
    if kind == "edital" and _LAWYER_EDITAL.search(body) and _PROFESSION.search(body):
        return "inscricao"
    if kind in {"decreto", "decreto-presidente-republica"} and _PARDON_ACT.search(f"{record.summary or ''} {body}"):
        return "indulto"
    return None


_BREAK = "\n\n\x1e\n\n"


def _limpar_cnpd(text: str, notes: Collection[str], nomes_proprios: Collection[str], apelidos: Collection[str]) -> Resultado:
    from leis_portugal.infrastructure.entidades_cnpd import ENTIDADE, limpar_entidade, pessoa  # usa este módulo

    entity = next((note.removeprefix(ENTIDADE) for note in notes if note.startswith(ENTIDADE)), "")
    name = pessoa(entity, nomes_proprios, apelidos) if entity else None
    return limpar_entidade(text, name) if name else Resultado(text)


def _limpar_texto(text: str, kind: str | None, nomes_proprios: Collection[str], decisao: bool) -> Resultado:
    from leis_portugal.infrastructure.identificadores import cortar_identificadores  # usa este módulo

    result = limpar(text, kind, nomes_proprios) if kind else Resultado(text)
    more = cortar_identificadores(result.texto, nomes_proprios, decisao=decisao)
    return Resultado(more.texto, result.cortes + more.cortes, result.por_rever)


def limpar_registo(
    record: LegalRecord, body: str, nomes_proprios: Collection[str], apelidos: Collection[str] = ()
) -> tuple[str, Resultado | None]:
    """Corta os particulares do registo inteiro (título, sumário, notas e texto). Devolve None se nada houver a cortar.

    Os atos da União Europeia ficam de fora: os que identificam pessoas são sanções, que só valem com a identificação."""
    if record.jurisdiction == "european_union":
        return body, None
    kind = tipo_de_ato(record, body)
    parts = [record.title, record.summary or "", *record.notes, body]
    text = _BREAK.join(parts)
    first = _limpar_cnpd(text, record.notes, nomes_proprios, apelidos) if record.document_type.endswith("-cnpd") else Resultado(text)
    decision = record.document_type.startswith(("acordao", "decisao-sumaria", "assento"))
    result = _limpar_texto(first.texto, kind, nomes_proprios, decision)
    result.cortes[:0] = first.cortes
    if not result.cortes:
        return body, None if kind is None else result
    clean = result.texto.split(_BREAK)
    if len(clean) != len(parts):
        raise ValueError(f"{record.id}: o corte apanhou a separação entre o sumário e o texto")
    record.title, summary, *notes, body = clean
    record.summary = summary if record.summary is not None else None
    record.notes[:] = notes
    return body, result


_MARK = re.compile(r"\[(?:nome|número|morada|data)\]")
_CUT_CV = re.compile(r"(?m)^\[…\]\s*$")
_MAX_CUT = 250


def _cut_like(served: str, clean: str) -> list[tuple[str, str]] | None:
    """O que `served` tem no lugar de cada marca de `clean`, ou None se não forem o mesmo texto."""
    marks, pieces = _MARK.findall(clean), _MARK.split(clean)
    if not served.startswith(pieces[0]):
        return None
    position, values = len(pieces[0]), []
    for index, (mark, piece) in enumerate(zip(marks, pieces[1:], strict=True)):
        last = index == len(marks) - 1
        end = len(served) - len(piece) if last and served.endswith(piece) else -1 if last else served.find(piece or " ", position + 1)
        if end <= position or end - position > _MAX_CUT:
            return None
        values.append((served[position:end], mark))
        position = end + len(piece)
    return values


def repor_cortes(served: str, clean: str) -> str | None:
    """O texto que a fonte serve, com os cortes que o texto já gravado tem. None se não for possível repô-los todos.

    Cada linha com uma marca procura na fonte a linha igual a ela fora das marcas, a partir do sítio onde o texto gravado
    vai, porque há linhas iguais fora das marcas (as listas de nomes). O que lá estava no lugar da marca sai também das
    linhas novas; as que o texto gravado já tem ficam como estão. Assim não é preciso guardar em lado nenhum a lista do
    que se cortou."""
    if len(_CUT_CV.findall(clean)) > len(_CUT_CV.findall(served)):
        return None  # uma nota curricular cortada inteira: não há linha igual por onde a voltar a encontrar
    if len(_CUT_CV.findall(served)) > len(_CUT_CV.findall(clean)):
        return served  # não vem da fonte: a nota curricular foi cortada agora, com as marcas que tinha dentro
    if not _MARK.search(clean):
        return served
    if len(_MARK.findall(served)) >= len(_MARK.findall(clean)):
        return served  # não vem da fonte: é o texto já cortado, com mais cortes
    lines, clean_lines = served.split("\n"), clean.split("\n")
    where: dict[str, list[int]] = {}
    for index, line in enumerate(lines):
        where.setdefault(line, []).append(index)
    used: set[int] = set()
    removed: set[tuple[str, str]] = set()
    position = 0
    for line in clean_lines:
        if not line.strip():
            continue
        same = next((index for index in where.get(line, ()) if index >= position and index not in used), None)
        if same is not None:
            used.add(same)
            position = same + 1
            continue
        if not _MARK.search(line) or line in where:
            continue
        for index in chain(range(position, len(lines)), range(position)):
            values = None if index in used else _cut_like(lines[index], line)
            if values is not None:
                lines[index] = line
                used.add(index)
                removed.update(values)
                position = index + 1
                break
        else:
            return None
    kept = set(clean_lines)
    new = [index for index, line in enumerate(lines) if line not in kept]
    for value, mark in sorted(removed, key=lambda item: -len(item[0])):
        if new and " " in value.strip() and not _MARK.search(value):
            pattern = re.compile(rf"(?<!\w){re.escape(value.strip())}(?!\w)")
            for index in new:
                lines[index] = pattern.sub(mark, lines[index])
    return "\n".join(lines)
