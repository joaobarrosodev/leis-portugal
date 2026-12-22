"""Separa os atos do Jornal Oficial dos Açores que podem ficar inteiros dos que têm dados de particulares.

A limpeza geral (`anonimizacao`) foi feita para acórdãos: num ato normativo corta também quem o assina, as escolas com
nome de pessoa e os números das tabelas, e estraga o texto legal. Aqui não se corta nada: um ato com alguma coisa que
pareça um particular fica por rever, e só os outros ficam prontos.

Não contam como particulares:
- quem exerce um cargo público e aparece logo a seguir ao cargo («O Presidente do Governo Regional, …»), ou que o faça
  em pelo menos `HOLDER_ACTS` atos;
- os nomes de ruas, escolas, hospitais, prémios e empresas («Escola Antero de Quental», «… & Filhos, Lda.»)."""

from __future__ import annotations

import re
import unicodedata
from collections import Counter
from collections.abc import Iterable
from typing import NamedTuple

from . import anonimizacao as anon


HOLDER_ACTS = 3
MAX_NOISE = 0.06

# Entre o cargo e o nome só pode haver palavras com maiúscula, ligações e pontuação: «o Governo resolve conceder a …»
# não é um cargo.
_LINK = re.compile(r"(?:d[aeo]s?|e|em|para|[ao]s?|substitui[çc][ãa]o|exerc[íi]cio|[A-ZÀ-Ü].*|\W+)[,.;:)]*")
_OFFICE = re.compile(
    r"(?:Vice-)?(?:[Pp]resident[ea]|(?:Sub)?[Ss]ecret[áa]ri[oa](?:-[Gg]eral)?|Direc?tora?|Ministr[oa]|Representante|Chefe|"
    r"Governo|Governador|Provedora?|Inspec?tora?|Vogal)"
)
# Também há presidentes, vogais e diretores de associações, sindicatos e empresas: só contam os de órgãos públicos.
_ANY_BODY = re.compile(r"(?:Vice-)?[Pp]resident[ea]|Vogal|Secret[áa]ri[oa]-[Gg]eral|Direc?tora?")
_PUBLIC_BODY = re.compile(r"Governo|Regional|C[âa]mara|Assembleia|Junta|Rep[úu]blica|Municipal|Tribunal")
_PLACE = re.compile(
    r"(?i:rua|r\.|avenida|av\.|largo|pra[çc]a|praceta|travessa|escola|b[áa]sica|secund[áa]ria|integrada|ES|EBS|EBI|ESG/B|hospital|"
    r"jardim|infante|funda[çc][ãa]o|pr[ée]mio|museu|biblioteca|arquivo|teatro|edif[íi]cio|pal[áa]cio|aeroporto|est[áa]dio|"
    r"bairro|instituto|centro|navio|caminho|capela|via)"
)
# Quem assina por uma associação ou empresa a seguir ao governante não tem o cargo dele.
_OTHER_SIDE = {"Pela", "Pelo", "Associação", "Associações", "Sindicato", "Sindicatos", "Sindical", "Sindicais", "Empresa", "Sociedade"}
OFFICE_REACH, PLACE_REACH = 22, 6  # palavras entre o cargo, ou o lugar, e o nome


def _follows(before: str, opening: re.Pattern[str], reach: int) -> bool:
    """O nome vem a seguir a uma palavra de `opening`, só com ligações pelo meio?"""
    if re.search(r"\b(?:Santa|Santo|São|Sta\.|Sto\.|S\.)\s*$", before):  # «Santa Maria», «S. João de Deus»
        return opening is _PLACE
    before = re.sub(r"-\s*\n\s*", "", before)  # «Secretá-/rio»
    between: list[str] = []
    for word in reversed(before.split()[-reach:]):
        plain = word.strip('«»"(),.;:–—-')
        if opening.fullmatch(word) or opening.fullmatch(plain):
            if opening is _PLACE or not _ANY_BODY.fullmatch(plain) or any(_PUBLIC_BODY.match(item) for item in between):
                return True
        if opening is _OFFICE and plain in _OTHER_SIDE:
            return False
        between.append(plain)
        if not _LINK.fullmatch(word):
            return False
    return False


_COMPANY = re.compile(
    r"^[^.;:\n]{0,30}?(?:,?\s*(?:\bLda\b|\bLd\.ª|\bL\.da\b|\bS\.?\s?A\b\.?|\bSARL\b|&|\be\s+Filhos\b|\bUnipessoal\b|\bLimitada\b))"
)

_CAPITALIZED = re.compile(r"\b[A-ZÀ-Ü][a-zà-ÿ]+(?:(?:\s+(?:d[aeo]s?|e))?[\s-]+[A-ZÀ-Ü][a-zà-ÿ]+)+")
_BREAK = set(
    """Rua Avenida Largo Praça Travessa Escola Regional Governo Secretaria Secretário Secretária Direcção Direção Região Autónoma
    Açores Ilha Anexo Artigo Portaria Resolução Regulamento Presidente Diretor Director Hospital Cargo Endereço Naturalidade
    Número Nome Morada Nacional Municipal Heroísmo Heroismo São Santa Santo Ponta Graciosa Grau Portuguesa Portugal""".split()
)
# Dados de identificação e casas de quem até pode ter um cargo: a limpeza geral só vê os que trazem o número a seguir.
_PERSONAL_DATA = (
    (
        "identificacao",
        re.compile(r"(?i)\b(?:titular|portadora?)\s+d[oa]\s+(?:seu\s+)?(?:bilhete|cart[ãa]o\s+d[eo]\s+cidad|B\.?\s?I\b|passaporte)"),
    ),
    (
        "residencia",
        re.compile(
            r"\b(?:Dra?|Eng|Prof|Sra?|Doutora?)\b[.ªºa]*\s[^.;:]{5,90},\s+a\s+(?:habita[çc][ãa]o|moradia|casa)\s+(?:sita|situada|localizada)"
        ),
    ),
    (
        "residencia",
        re.compile(
            r"(?i)\batribu\w+\s+(?:[aà]|ao)\s+(?:dra?|eng|lic|sra?|prof|doutora?|arq)[^.;:]*?[.ªº]*\s[^.;:]{5,120}?"
            r"\b(?:apartamento|habita[çc][ãa]o|moradia|casa|fogo)\b"
        ),
    ),
)
# Os que só dizem respeito a pessoas; dos outros vê-se o valor (`_is_private`).
_IGNORED = {"codigo_postal", "cartao", "artigo_matricial", "descricao_predial", "beneficiario", "morada", "conta", "iban", "ip"}
_FREE_MAIL = re.compile(r"(?i)@(?:gmail|hotmail|outlook|live|yahoo|sapo|iol|clix|msn|netcabo|mail\.telepac)\.")


class Finding(NamedTuple):
    kind: str
    value: str
    start: int
    end: int


def _is_private(kind: str, value: str, before: str) -> bool:
    if kind == "email":
        return bool(_FREE_MAIL.search(value))
    if kind == "telefone":  # os fixos são de serviços; os outros números de nove algarismos são de tabelas
        digits = re.sub(r"\D", "", value)[-9:]
        return digits.startswith("9") and bool(re.search(r"(?i)\b(?:tel|fax|contac?t|m[óo]vel)", before[-60:]))
    if kind == "nif":  # os das pessoas singulares começam por 1, 2, 3 ou 45
        return re.sub(r"\D", "", value)[:1] in {"1", "2", "3", "4"}
    if kind == "residencia":
        return not re.match(r"(?i)regi[ãa]o|a[çc]ores|portugal|territ[óo]rio|ilhas?\b|estados?\b|concelhos?\b|freguesias?\b", value.strip())
    return True


# Quem é dono, vizinho ou tratado por senhor é um particular mesmo que nenhuma lista lhe conheça o nome.
_PRIVATE_ROLE = re.compile(
    r"\b(?i:propriedade\s+d[eao]|propriet[áa]ri[oa]s?,?|pertencente\s+a|pertence\s+a|herdeiros\s+de|vi[úu]va\s+de|casad[oa]\s+com|"
    r"(?:norte|sul|nascente|poente),?\s+com|confronta\w*\s+com|residente,?|senhora?|sra?\.ª?)\s+(?:[oa]\s+)?"
    r"([A-ZÀ-Ü][a-zà-ÿ]{2,}(?:\s+(?:(?:d[aeo]s?|e)\s+)?[A-ZÀ-Ü][a-zà-ÿ]{2,})+)"
)
_NOT_PERSON = set(
    """Região Regiao Rua Caminho Canada Estrada Grota Ribeira Mar Oceano Governo Câmara Junta Freguesia Município Estado Santa Santo São
    Cristo Bom Nosso Nossa Jesus Universidade Instituto Sociedade Empresa Associação Cooperativa Fábrica Igreja Diocese Fundo
    Serviço Serviços Direcção Direção Secretaria Secretário Secretária Presidente Vice Subsecretário Ministro Deputado Director
    Diretor Regional Fazenda Casa Banco Caixa Companhia Clube Grupo Avenida Largo Travessa Praça Serra Pico Ponta Porto Terreno
    Prédio Zona Escola Hospital Misericórdia Fundação Irmandade Autoridade Administração Conselho Comissão""".split()
)


def _role_names(text: str) -> Iterable[str]:
    for match in _PRIVATE_ROLE.finditer(text):
        if not _NOT_PERSON & set(match.group(1).split()):
            yield match.group(1)


# Nomes próprios que nestes textos são quase sempre outra coisa («Domingos de Dezembro», «Marina de Angra»).
_ALSO_WORDS = {"Domingos", "Marina", "Vitória", "Horta", "Coelho", "Pico", "Flores", "Angra"}


def _is_plain_name(part: list[str]) -> bool:
    """Sem apelido da lista («António Xarepe do Zambujo»), só vale um nome próprio seguro, e nada em maiúsculas."""
    first, rest = part[0].strip(".,;:()"), [piece.strip(".,;:()") for piece in part[1:]]
    return (
        first not in _ALSO_WORDS
        and anon.is_first_name(first)
        and any(len(piece) >= 3 and piece[0].isupper() and piece[1:].islower() for piece in rest)
    )


def _is_first_name(word: str) -> bool:
    """A lista traz muitos nomes sem acento."""
    plain = "".join(char for char in unicodedata.normalize("NFD", word) if not unicodedata.combining(char))
    return anon.is_first_name(word) or anon.is_first_name(plain)


def _full_names(text: str, entities: Iterable[tuple[int, int, str]]) -> set[str]:
    """Nomes com um nome próprio conhecido e pelo menos outra palavra.

    Juntam-se quatro leituras, porque a da limpeza geral salta de propósito as assinaturas, os autores citados e os
    juízes: aqui é o contexto (`scan`) que decide quem é particular."""
    entities = list(entities)
    names = set(anon.find_names(text, [*entities, *anon.list_entities(text)], anon.PublicNames()))
    names |= {match["name"] for match in anon._UPPER_NAME.finditer(text)}
    names |= {match.group(0) for match in _CAPITALIZED.finditer(text)}
    names |= {raw for _, _, raw in entities}
    return {part for name in names for part in _person_parts(name)} | set(_role_names(text))


def _person_parts(name: str) -> Iterable[str]:
    """Do primeiro nome próprio em diante, cortando nas palavras que não são de nomes («… Medeiros Neves Rua Direita»)."""
    words = name.split()
    start = None
    for index, word in enumerate([*words, "Rua"]):
        plain = word.strip('.,;:()«»"').capitalize()
        if plain in _BREAK or plain in anon._NOT_NAME and word[:1].isupper():
            if start is not None:
                part = words[start:index]
                while part and part[-1].lower() in {"da", "de", "do", "das", "dos", "e"}:
                    part.pop()
                known = {piece.strip(".,;:()").capitalize() for piece in part[1:]} & (anon.SURNAMES | anon.FIRST_NAMES)
                if len(part) >= 2 and (known or _is_plain_name(part)):
                    yield " ".join(part).rstrip(".,;:")
            start = None
        elif start is None and word[:1].isupper() and _is_first_name(plain):
            start = index


def _key(name: str) -> str:
    return " ".join(word.lower() for word in anon._words(name))


def joined(text: str) -> str:
    """Junta as palavras partidas no fim da linha: «Antó-/nio Xarepe» também é um nome."""
    return re.sub(r"(?<=[^\W\d_])-[ \t]*\n\s*(?=[a-zà-ÿ])", "", text)


def scan(text: str, entities: Iterable[tuple[int, int, str]]) -> tuple[list[Finding], set[str]]:
    """O que parece ser de particulares e, à parte, os nomes que aparecem a seguir a um cargo público."""
    findings: list[Finding] = []
    holders: set[str] = set()
    for name in _full_names(text, entities):
        for match in re.finditer(r"\s+".join(map(re.escape, name.split())), text):
            before, after = text[max(0, match.start() - 200) : match.start()], text[match.end() : match.end() + 60]
            if _follows(before, _OFFICE, OFFICE_REACH):
                holders.add(_key(name))
            elif not _follows(before, _PLACE, PLACE_REACH) and not _COMPANY.search(after):
                findings.append(Finding("nome", name, match.start(), match.end()))
    for kind, pattern in anon._IDENTIFIERS:
        if kind in _IGNORED:
            continue
        for match in pattern.finditer(text):
            value = match.group(1) if match.lastindex else match.group(0)
            if _is_private(kind, value, text[max(0, match.start() - 60) : match.start()]):
                findings.append(Finding(kind, value, match.start(), match.end()))
    for kind, pattern in _PERSONAL_DATA:
        findings.extend(Finding(kind, match.group(0), match.start(), match.end()) for match in pattern.finditer(text))
    return findings, holders


def known_holders(per_act: Iterable[set[str]]) -> set[str]:
    counts = Counter(name for names in per_act for name in names)
    return {name for name, acts in counts.items() if acts >= HOLDER_ACTS}


def private_only(findings: Iterable[Finding], holders: set[str]) -> list[Finding]:
    """Tira os nomes de quem se sabe que tem cargo público, mesmo só com parte do nome."""
    known = [set(name.split()) for name in holders]

    def is_holder(finding: Finding) -> bool:
        words = set(_key(finding.value).split())
        return finding.kind == "nome" and any(words <= name and len(words) >= 2 for name in known)

    return [finding for finding in findings if not is_holder(finding)]
