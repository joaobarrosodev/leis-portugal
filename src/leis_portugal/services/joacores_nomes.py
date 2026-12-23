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
from collections.abc import Callable, Iterable, Mapping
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


# Num ato com particulares saem também os números e as moradas que a separação deixa passar por serem comuns em quadros.
_KEPT_NUMBERS = {"cartao", "codigo_postal", "ip"}
_RESIDENCE = re.compile(r"(?i:\b(?:residente|morador[a]?|domiciliad[oa])s?\s+(?:em|n[ao]s?|[àa])\s+)([^,;.\n]{3,80})")
# Onde vive alguém: a rua da casa, mesmo sem «residente», e as moradas de emigrantes.
_DWELLING = re.compile(
    r"(?i:\b(?:habita[çc][ãa]o|moradia|casa|fogo|apartamento)\b[^.;:]{0,60}?\b(?:sit[oa]|situad[oa]|localizad[oa])\s+(?:em|n[ao]|[àa]|ao)\s+)"
    r"((?i:rua|avenida|travessa|largo|canada|caminho|estrada|bairro|beco|urbaniza[çc][ãa]o|loteamento|lugar)\b[^,;.\n]{0,70}"
    r"(?:,?\s*n\.?\s?[º°o.]*\s*\d+[-\w]*)?)"
)
_FOREIGN_ADDRESS = re.compile(
    r"\b(\d{1,5}[\s,]+(?:[A-Z][\w.'-]*\s+){1,4}(?:St|Street|Ave|Avenue|Rd|Road|Dr|Drive|Ln|Lane|Ct|Court|Blvd|Way|Place|Crescent|Cres)\b[^;\n]{0,45})"
)
# Mapas de proprietários, moradas de emigrantes e texto com as letras espaçadas («J o ã o»): a regra não os lê bem.
_OWNERS_TABLE = re.compile(
    r"(?i)\btitular(?:es)?\s+inscrit|\b(?:mapa|planta|lista|rela[çc][ãa]o|identifica[çc][ãa]o)\s+(?:\w+\s+){0,4}(?:expropria|propriet[áa]ri|interessad|parcelas)"
    r"|\bmoradas?\s*(?::|d[aeo]s?\s+propriet)|\bpropriet[áa]ri[oa]s?\s*(?:/|e|ou)\s*(?:outros\s+)?(?:titular|interessad|usufrut)"
)
_ABROAD = re.compile(
    r"\b(?i:street|avenue|road|ontario|ont[áa]rio|toronto|mississauga|calif[óo]rnia|massachusetts|rhode\s+island|bermuda)\b"
    r"|\b[A-Z]{2}\.?\s*\d{5}\b|\d\s+[A-Z][\w ]+\bAV\."
)
_SPACED = re.compile(r"(?:\b[^\W\d_] ){4,}|\b[B-DF-NP-Z] [a-zà-ÿ]{3,}")
_RESIDENCE_LEFT = re.compile(
    r"(?i)resid(?:ente|ência|encia)s?\s+(?:em|n[ao])\s+(?!\.\.\.|regi[ãa]o|a[çc]ores|ilha|território|concelho|freguesia|país)"
)
# «Norte – …; Sul – Zulmo xarepe Zambujo»: quem está a seguir ao ponto cardeal é um vizinho, escrito como estiver.
_NEIGHBOUR = re.compile(r"\b(?i:norte|sul|nascente|poente|leste|oeste)\s*[-–—:;,]\s*(?:com\s+)?([A-ZÀ-Ü][a-zà-ÿ]{2,}[^;,.:\n]{2,60})")
MAX_PASSES = 4


def exact_holders(counts: Mapping[str, int]) -> set[str]:
    """Titulares que ficam nos atos com particulares: só o nome completo, com três palavras ou mais. Aqui, na dúvida, corta-se."""
    return {name for name, acts in counts.items() if acts >= HOLDER_ACTS and len(name.split()) >= 3}


_PAIR = re.compile(r"(?<![\w.])([^\W\d_][\w'’-]+)[\s.]+(?:(?:d[aeo]s?|e|D[AEO]S?|E)\s+)?([^\W\d_][\w'’-]+)")
_BESIDE_INITIALS = re.compile(
    r"(?:(?<=[A-ZÀ-Ü]\.\.\.)[\s.,]{1,3}(?:(?:[a-zà-ÿ]{1,4}|D[AEO]S?|E)\s+){0,3}([A-ZÀ-Ü][\wÀ-ÿ'’-]{2,})"
    r"|(?<!\w)([A-ZÀ-Ü][\wÀ-ÿ'’-]{2,})(?=\s+(?:(?i:d[aeo]s?|e)\s+)?[A-ZÀ-Ü]\.\.\.))"
)
KNOWN_PAIR_ACTS = 5
# Um currículo identifica a pessoa mesmo sem o nome; e uma firma «Zulmo Xarepe & Herdeiros» é o nome de alguém.
_CURRICULUM = re.compile(
    r"(?i)\bestado\s+civil\s*:|\bdata\s+de\s+nascimento\s*:|\bcurr[íi]cul(?:um|o)\s+vit(?:ae|[æ])|\b(?:nota|s[íi]ntese)\s+curricular\b"
)
_HEIRS = re.compile(r"((?:[A-ZÀ-Ü][\wÀ-ÿ'’-]+\s+(?:d[aeo]s?\s+)?){2,6})(?=(?:&|e)\s*,?\s*(?:Her|Suc|Irm|Viúva))")


def capital_pairs(text: str) -> set[tuple[str, str]]:
    """Os pares de palavras seguidas com maiúscula: «Vila Franca», «Mota Amaral»."""
    words = [(match.start(), match.end(), match.group(0)) for match in re.finditer(r"[^\W\d_][\w'’-]+", text)]
    words = [item for item in words if item[2].lower() not in {"da", "de", "do", "das", "dos"}]
    return {
        (first[2].lower(), second[2].lower())
        for first, second in zip(words, words[1:], strict=False)
        if first[2][0].isupper()
        and second[2][0].isupper()
        and second[0] - first[1] <= 6
        and not re.search(r"[,;:()\d]", text[first[1] : second[0]])
    }


def _is_listed(word: str) -> bool:
    return word.capitalize() in anon.SURNAMES or _is_first_name(word.capitalize())


def _cut_unknown_pairs(text: str, known: set[tuple[str, str]]) -> tuple[str, int]:
    """Segunda rede, para os nomes que o OCR estragou: «Zulrno Xarepe» não começa por um nome próprio da lista.

    Corta os pares com maiúscula em que uma palavra é um apelido ou um nome da lista e que não aparecem nos atos sem
    particulares, e os apelidos encostados a iniciais. Também corta alguns lugares e firmas pouco falados."""
    unknown = {
        pair
        for pair in capital_pairs(text)
        if pair not in known and any(map(_is_listed, pair)) and not _BREAK & {w.capitalize() for w in pair}
    }
    total = 0
    for first, second in sorted(unknown):
        pattern = rf"(?<!\w)({re.escape(first)})([\s.]+(?:d[aeo]s?\s+)?)({re.escape(second)})(?!\w)"

        def cut(match: re.Match[str]) -> str:
            if not (match[1][0].isupper() and match[3][0].isupper()) or _COMPANY.search(match.string[match.end() : match.end() + 60]):
                return match[0]
            return f"{match[1][0]}...{match[2]}{match[3][0]}..."

        changed = re.sub(pattern, cut, text, flags=re.I)
        total += changed != text
        text = changed

    def cut_beside(match: re.Match[str]) -> str:
        word = match[1] or match[2]
        if not _is_listed(word) or word.capitalize() in _BREAK | _NOT_PERSON:
            return match[0]
        return match[0][: -len(word)] + word[0] + "..."

    for _ in range(MAX_PASSES):  # «J... Xarepe do Zambujo»: cada volta corta mais um
        changed = _BESIDE_INITIALS.sub(cut_beside, text)
        if changed == text:
            break
        total, text = total + 1, changed
    return re.sub(r"(\.\.\.\s+)[A-ZÀ-Ü][\w'’-]+(,?\s+n\.?\s?[º°o]\s*)\d+", r"\1...\2...", text), total


def clean(
    text: str, entities_of: Callable[[str], list[tuple[int, int, str]]], holders: set[str], known_pairs: set[tuple[str, str]]
) -> tuple[str | None, int]:
    """O texto sem os particulares (nomes em iniciais, números e moradas em reticências) e quantos cortes levou.

    Repete até uma leitura nova não encontrar ninguém. Devolve `None` se ainda sobrar alguém, se o ato disser onde
    fica a casa de uma pessoa ou se trouxer um currículo ou um mapa de
    proprietários: esses não se limpam por regra."""
    text, cuts = joined(text), 0
    if any(pattern.search(text) for pattern in (_CURRICULUM, _OWNERS_TABLE, _ABROAD)) or len(_SPACED.findall(text)) >= 3:
        return None, cuts
    text, cuts = _HEIRS.subn(lambda match: anon.initials(match[1].strip()) + " ", text)
    for _ in range(MAX_PASSES):
        entities = entities_of(text)
        findings, _ = scan(text, entities)
        if any(
            finding.kind == "residencia" and finding.value.lower().startswith(("atribu", "dr", "eng", "prof", "sr")) for finding in findings
        ):
            return None, cuts
        names = {finding.value for finding in findings if finding.kind == "nome" and _key(finding.value) not in holders}
        if not names:
            text, more = _cut_unknown_pairs(text, known_pairs)
            return (None if _numbers_left(text) or _RESIDENCE_LEFT.search(text) else text), cuts + more
        for name in sorted(names, key=len, reverse=True):
            pattern = r"(?<!\w)" + r"\s+".join(map(re.escape, name.split())) + r"(?!\w)"
            text, count = re.subn(pattern, anon.initials(name).replace("\\", r"\\"), text)
            cuts += count
        replaced: list[anon.Replacement] = []
        text = anon._replace_after_initials(text, replaced)
        text = anon._replace_loose_surnames(text, dict.fromkeys(names, "papel"), entities_of(text), replaced)
        text, numbers = _cut_numbers(text)
        cuts += len(replaced) + numbers
    return None, cuts


def _cut_neighbour(match: re.Match[str]) -> str:
    words = match[1].split()
    if not _is_first_name(words[0]) or _NOT_PERSON & set(words):
        return match[0]
    return match[0][: -len(match[1])] + "..."


def _cut_numbers(text: str) -> tuple[str, int]:
    total = 0
    text = _NEIGHBOUR.sub(_cut_neighbour, text)
    own = [("morada", _FOREIGN_ADDRESS), ("residencia", _RESIDENCE), ("casa", _DWELLING)]
    patterns = own + [(kind, pattern) for kind, pattern in anon._IDENTIFIERS if kind not in _KEPT_NUMBERS]
    for kind, pattern in patterns:

        def cut(match: re.Match[str], kind: str = kind) -> str:
            nonlocal total
            group = 1 if match.lastindex else 0
            if not _is_private(kind, match.group(group), match.string[max(0, match.start() - 60) : match.start()]):
                return match.group(0)
            total += 1
            start, end = match.start(group) - match.start(), match.end(group) - match.start()
            return match.group(0)[:start] + "..." + match.group(0)[end:]

        text = pattern.sub(cut, text)
    return text, total


def _numbers_left(text: str) -> bool:
    """Um número de identificação que a regra não cortou («titular do bilhete … emitido … 1234567»)."""
    return any(
        re.search(r"\d[\d .]{5,}\d", text[match.end() : match.end() + 80])
        for kind, pattern in _PERSONAL_DATA
        if kind == "identificacao"
        for match in pattern.finditer(text)
    )
