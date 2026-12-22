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
    r"bairro|instituto|centro|navio)"
)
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


def _full_names(text: str, entities: Iterable[tuple[int, int, str]]) -> set[str]:
    """Nomes com um nome próprio conhecido e pelo menos outra palavra.

    Juntam-se quatro leituras, porque a da limpeza geral salta de propósito as assinaturas, os autores citados e os
    juízes: aqui é o contexto (`scan`) que decide quem é particular."""
    entities = list(entities)
    names = set(anon.find_names(text, [*entities, *anon.list_entities(text)], anon.PublicNames()))
    names |= {match["name"] for match in anon._UPPER_NAME.finditer(text)}
    names |= {match.group(0) for match in _CAPITALIZED.finditer(text)}
    names |= {raw for _, _, raw in entities}
    return {part for name in names for part in _person_parts(name)}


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
                known = {piece.strip(".,;:()").capitalize() for piece in part[1:]}
                if len(part) >= 2 and known & (anon.SURNAMES | anon.FIRST_NAMES):
                    yield " ".join(part).rstrip(".,;:")
            start = None
        elif start is None and anon.is_first_name(plain) and word[:1].isupper():
            start = index


def _key(name: str) -> str:
    return " ".join(word.lower() for word in anon._words(name))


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
