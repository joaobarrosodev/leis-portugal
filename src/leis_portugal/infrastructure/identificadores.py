"""Corta, em qualquer ato, os números e as moradas que identificam uma pessoa singular, e o nome que vem com eles.

São o NIF, o bilhete de identidade ou cartão de cidadão, a data de nascimento, a morada de residência e os contactos da
nota curricular. O nome sai quando a pessoa é um particular (quem pede um loteamento, quem recebe uma zona de caça). Fica
quando ela aparece por exercer ou se candidatar a um cargo: aí saem só os números, a data e a morada.

Os números das pessoas coletivas (NIPC, começados por 5, 6 ou 9) ficam, e as moradas das entidades também."""

from __future__ import annotations

import re
from collections.abc import Collection

from leis_portugal.infrastructure.particulares import (
    _MAX_LENGTH,
    _NAME,
    _PLACE_BEFORE,
    MORADA,
    NOME,
    NUMERO,
    Resultado,
    _left_over,
    _pattern,
    _trim,
    is_place,
)


DATA = "[data]"

HINT = re.compile(
    r"(?i)contribuinte|N\.?I\.?F\b|identifica[çc][ãa]o\s+fiscal|bilhetes?\s+de\s+identidade|\bB\.\s?I\.|cart[ãa]o\s+d[eo]\s+cidad|\bC\.?\s?C\.?\s+n|passaporte|"
    r"nasc(?:id[oa]|eu)\s|nascimento|resident|resid[êe]ncia|domic[íi]li|morador|pessoa\s+cole[c]?tiva"
)
_NUMBERS = [
    re.compile(
        r"(?i)(\b(?:NIF|N\.\s?I\.\s?F\.?|contribuinte(?:\s+(?:fiscal|individual))?|identifica[çc][ãa]o\s+fiscal|pessoa\s+cole[c]?tiva)(?=\W)"
        r"[^\d;\n\[]{0,45})([1238](?:[ .]?\d){8}|45\d(?:[ .]?\d){6})(?!\d)"
    ),
    re.compile(
        r"(?i)(\b(?:B\.?\s?I\.?(?=\W)|bilhetes?\s+de\s+identidade|passaporte|cart[ãa]o\s+d[eo]\s+cidad[ãa]o|C\.?\s?C\.?)(?:\s+(?:de\s+)?(?:cidad[ãa]o\s+)?(?:nacional|estrangeiro|portugu[êe]s))?\s*(?:com\s+o\s+)?"
        r"(?:n\.?\s?[º°oª.]+|n[úu]mero|:|(?=\d{7}))\s*:?\s*)([A-Z]{0,2}\d[\d .]{4,10}\d(?:[ .-]{0,3}\d?\s?[A-Za-z]{1,2}\s?\d)?(?:[.-]\d{1,4})?)(?!\d)"
    ),
    # A validade e a emissão do documento só servem para o identificar.
    re.compile(
        r"(?i)(\[número\](?:[^.;\n\[]{0,25}?\b(?:válid[oa]\s+at[ée](?:\s+em)?|emitid[oa]\s+(?:em|a))|,?\s+de)\s+)(\d{1,2}(?:[./,-]\d{1,2}[./,-]\d{2,4}|\s+de\s+[a-zç]+\s+de\s+\d{4}))"
    ),
]
_DAY = r"\d{1,2}(?:\s?[./-]\s?\d{1,2}\s?[./-]\s?\d{2,4}|\.?º?\s+(?:de\s+)?[a-zA-Zç]+,?\s+(?:de\s+)?\d{4})"
_BIRTH_LABEL = re.compile(rf"(?i)(\bdata\s+(?:de|do)\s+nascimento\W{{0,8}})({_DAY}|\d{{4}}[-/]\d{{2}}[-/]\d{{2}})")
_BIRTH = re.compile(
    rf"(?i)((?<!do )(?<!de )\bnasc(?:ida|ido|ido\(a\)|imento|eu)(?:\s+(?:em\s+[\w\s,-]{{3,40}}?,?\s+)?(?:a|em|no\s+dia|aos)\s+|\s*:\s*|\s*[-–—]\s*))({_DAY})"
)
# Nas notas curriculares, a data vem também depois do lugar («nascido no Porto, em 4 de maio de 1960»).
_BIRTH_CV = re.compile(
    rf"(?i)(\b(?:nasc(?:id[oa]|eu)|data\s+de\s+nascimento)(?:\s*/\s*naturalidade)?\s*[:–-]?\s*(?:(?:n[oa]s?|em)?\s*(?-i:[A-ZÀ-Þ]|freguesia|concelho|cidade)[^\n:;\d]{{2,80}}?)?(?:,\s*|\s)?(?:(?:a|em|no\s+dia|aos)\s+)?)"
    rf"({_DAY}|\d{{4}}[-/]\d{{1,2}}[-/]\d{{1,2}})"
)
_STREET = r"(?:R\.|Av\.|Rua|Avenida|Travessa|Trav\.|TV|Largo|Pra[çc]a|Praceta|Pct\.|Estrada|Bairro|Urbaniza[çc][ãa]o|Quinta|Beco|Alameda|Cal[çc]ada|Lugar|Caminho|Monte|Herdade|Casal?|Granja|Campo|Praia|S[íi]tio|Vila|Rotunda|Ladeira|Loteamento|Vivenda|Apartado)"
_END = (
    r"(?=\s*(?:,|;|\)|\be\b|-|\|)?\s*(?<!\w)(?:a\s+zona|como\b|pelo\b|pela\b|revisor|professor|inconformad|atualmente|actualmente|contrato|na\s+uni[ãa]o|alert|toma\s+posse|recensead|artigos?\s+matric|(?-i:e\s+[A-ZÀ-Þ]\w+(?:\s+\w+){1,6}),?\s+residente|a\s+quem|ao?s?\s+pr[ée]dio|a\s+licen|a\s+operaç|a\s+altera|constitu[íi]d|que\b|portador|titular|NIF|N\.\s?I\.|contribuinte|com\s+[oa]\s|com\s+NIF|na\s+qualidade|"
    r"propriet|casad|solteir|divorciad|vi[úu]v|(?-i:maior)|de\s+que\b|para\b|confrontand|foi\b|vai\b|apresent|requer|pretend|concluiu|licenciad|conced|prop[ôo]s|intent|instaur|descrit|(?:a\s+)?desanex|omiss[oa]|inscrit|com\s+a\s+[áa]rea|interp[ôo]|recorr|deduz|impugn|demand|celebr|contra\b|acus|tendo\b|[ée]\s|era\b|sendo\b|notific|solicit|adiante|doravante|declar|expõe|invoc|reclam|moveu|n[ãa]o\s+se|arguid|autor|r[ée]u|ora\b|respeit|relativ|referent|correndo|"
    r"por\s|em\s+representa|e\s+(?:mulher|marido|outr|por)|formul|veio|vem|encontra-se|se\s+encontra|n[oa]s?\s+(?:processo|âmbito|termos)|cuja|cujo|sit[oa]|e\s+que|advogad|telef|tel\.|tlm|e-?mail|benefici|natural|(?:o|a)\s+(?:pr[ée]dio|lote|loteamento|pedido))|"
    r"[;\n|»”)]|(?<=\w\w\w)(?<!Esq)(?<!Dto)(?<!Eng)(?<!Prof)\.\s+(?-i:[A-ZÀ-Þ0-9])|\.?\s*$)"
)
_ADDRESS = re.compile(
    rf"(?i)((?:\b(?:residentes?|domiciliad[oa]s?|morador(?:a|es|as)?|reside\b|(?:com\s+(?:a\s+)?(?:última\s+)?|e\s+|tem\s+)(?:resid[êe]ncia|domic[íi]lio|morada)(?:\s+(?:conhecida|habitual|pessoal|fiscal))?|"
    rf"(?:resid[êe]ncia|morada|endere[çc]o)\s*(?::|\s[-–—]\s))|\[número\],?\s+(?:e\s+|com\s+)+(?:sede|resid[êe]ncia))\s*(?:habitualmente\s+)?(?:n[oa]s?\s+|em\s+|[àa]o?\s+|:\s*)*)"
    rf"((?:n[oa]\s+)?(?-i:{_STREET}|rua|avenida|travessa|largo|bairro|lugar|s[íi]tio)\s[^\n;|]{{3,170}}?|(?-i:[A-ZÀ-Þ])[^\n;|]{{2,90}}?\d{{4}}\s?-\s?\d{{3}}\b[^\n;|]{{0,60}}?){_END}"
)
# A sede de quem tem número de pessoa singular é a casa ou a exploração dela.
_SEAT = re.compile(rf"(?i)(\[número\],?\s+(?:e|com)\s+(?:a\s+)?sede\s+(?:social\s+)?(?:n[oa]s?|em)\s+)([^\n;|\[]{{3,150}}?){_END}")
_CONTACT = re.compile(r"(?i)(\b(?:telefones?|telef\.?|telem[óo]ve(?:l|is)|tlm\.?|tel\.?)\s*[:.-]?\s*)(\+?\d[\d /;()+-]{7,40}\d)")
_MAIL = re.compile(r"(?i)(\b(?:e-?mail|correio\s+eletr[óo]nico)\s*:?\s*)((?!geral)[\w.+-]+@?[\w.-]*\.(?:pt|com|net|org|eu))")
# Os outros números da nota curricular, que só ali são da pessoa.
_CONTACT_AT = re.compile(r"(?i)(\b(?:casa|escrit[óo]rio|emprego|fax)\s*[:.–-]\s*)(\d[\d ]{7,14}\d)")
# Uma morada precisa de alguém a quem pertença: sem isso é a de um serviço, ou uma regra sobre residentes.
_SERVICE = re.compile(
    r"(?i)seguintes?\s+(?:morada|endere|contac)|dirigid|enviad|remetid|correio|c[âa]mara\s+municipal|centro\s+nacional|servi[çc]os|junta\s+de\s+freguesia|denomina[çc][ãa]o"
)
_GENERIC = re.compile(
    r"(?i)(?:popula[çc][ãa]o|cad[áa]ver\w*|indiv[íi]duos?|pessoas?|mun[íi]cipes?|crian[çc]as?|alun[oa]s?|estudantes?|utentes?|jovens|jovem|fam[íi]lias?|cidad[ãa]os?|agregados?|particulares|trabalhador\w*|n[ãa]o)\W+(?:\w+\W+){0,4}$"
)
_CURRICULUM = re.compile(
    r"(?i)dados\s+(?:pessoais|biogr[áa]ficos)|notas?\s+curricular(?:es)?|notas?\s+biogr[áa]fica|curr[íi]culo|curriculum|(?:s[íi]n(?:tese|opse)|resumo|perfil)\s+curricular|habilita[çc][õo]es\s+(?:acad[ée]micas|liter[áa]rias|profissionais)"
)
# As listas de sanções internacionais só valem com a identificação de quem lá está.
_SANCTIONS = re.compile(
    r"(?i)terroris(?:ta|mo)|talib[ãa]|al[ -]qaida|medidas\s+restritivas|san[çc][õo]es\s+(?:das\s+na[çc]|internacionais)"
)
# Quem aparece por exercer, ou querer exercer, um cargo.
_OFFICE = re.compile(
    r"(?i)nomea|\bdesign(?:a|ar|ad[oa]s?|a[çc][ãa]o)\b(?!\s+por)|curricul|curr[íi]cul|\beleit[oa]|mandat[áa]ri|candidat|presidente|vereador|procurador|\bjuiz|ministro|deputad|respons[áa]vel\s+pel|representa|provimento|cargo|comiss[ãa]o\s+de\s+servi|cabeça\s+de\s+lista|partido|advogad"
)


# Um apelido que também é nome de terra («[nome] Coimbra, como entidade gestora») fica à vista se não sair com o resto.
_SURNAME_LEFT = re.compile(
    r"\[nome\]\s+(?:d[aeo]s?\s+)?[A-ZÀ-Þ][\wÀ-ÿ]+(?:\s+[A-ZÀ-Þ][\wÀ-ÿ]+)?"
    r"(?=,?\s+(?:como\s+entidade|entidade|com\s+o\s+n|fica\s|residentes?\s|e\s+marido|requerer|a\s+zona|também))"
)
_PARENT = re.compile(r"(?i)\bfilh[oa]s?\s+de\s+(?:d\.\s+)?$")
# Depois do corte do nome, a morada que vinha só com «na Rua».
_AFTER_NAME = re.compile(rf"(?i)(\[nome\],?\s+(?:sit[oa]\s+)?n[oa]\s+)((?-i:{_STREET})\s[^\n;|\[]{{3,120}}?\d[^\n;|\[]{{0,60}}?){_END}")


def _holder(text: str, start: int, first_names: Collection[str]) -> tuple[str, int] | None:
    """O nome mais próximo antes do número ou da morada, na mesma frase."""
    window = re.split(
        r"[\n|]" if re.search(r"todos\s+$|;\s*$", text[max(0, start - 20) : start]) else r"[;\n|]", text[max(0, start - 260) : start]
    )[-1]
    offset = start - len(window)
    for match in reversed(list(re.finditer(rf"(?<!\w){_NAME}", window))):
        name = _trim(" ".join(match[0].split()))
        words = name.split()
        if _PLACE_BEFORE.search(window[: match.start()][-40:]):
            continue
        if len(words) > 1 and not is_place(match[0]) and any(word.casefold() in first_names for word in words[:-1]):
            return name, offset + match.start()
    return None


def _has_owner(match: re.Match[str], holder: tuple[str, int] | None, first_names: Collection[str]) -> bool:
    before = match.string[max(0, match.start() - 200) : match.start()]
    if re.search(r"\[(?:nome|número|data)\]", before + match[1]):
        return True
    if re.search(r"(?i)c[âa]mara\s+municipal\W*$", before):
        return False
    if (
        holder is None
        and _GENERIC.search(before)
        or re.match(r"(?i)(?:\w+\s+)?(?:morada|endere)", match[1])
        and _SERVICE.search(before[-160:] + match[1])
    ):
        return False
    if holder is None:  # os nomes podem vir em linhas separadas, antes de «todos residentes em»
        holder = _holder(re.sub(r"[\n;]+", ", ", before), len(before), first_names)
    return holder is not None or re.match(r"(?i)(?:residente|domiciliad[oa]|moradora?|reside)\b", match[1]) is not None


# «Fulano de Tal - Beltrano de Tal.», numa linha só: são os membros do Governo que assinam, e ficam.
_SIGNER = r"[A-ZÀ-Þ][\wÀ-ÿ.'’]*(?:\s+(?:d[aeo]s?\s+|e\s+)?[A-ZÀ-Þ][\wÀ-ÿ.'’]*)+"
_SIGNATURES = re.compile(rf"^[ *_]*{_SIGNER}[*_]*(?:\s+[-–—]\s+[*_]*{_SIGNER}[*_]*)+[.,;* _]*$", re.MULTILINE)


def cortar_identificadores(texto: str, nomes_proprios: Collection[str], *, decisao: bool = False) -> Resultado:
    """`decisao` diz que é uma decisão de tribunal, onde a data de nascimento de quem já está por iniciais não identifica ninguém."""
    result = Resultado(texto)
    if not HINT.search(texto) or not decisao and _SANCTIONS.search(texto) and re.search(r"(?i)passaporte|ali[áa]s\b", texto):
        return result
    private: dict[str, None] = {}

    def replacer(kind: str, mark: str, named: bool):
        def replace(match: re.Match[str]) -> str:
            around = match.string[max(0, match.start() - 400) : match.end() + 300]
            if kind == "contacto" and (not re.search(r"\[(?:data|número|morada)\]", around) or re.search(r"(?i)s[ãa]o bento", around)):
                return match[0]
            if "[" in match.group(2)[:1]:
                return match[0]
            holder = _holder(match.string, match.start(), nomes_proprios)
            if kind == "número" and re.match(r"(?i)C\.?\s?C", match[1]) and len(re.sub(r"\D", "", match[2])) < 8:
                return match[0]  # contabilista certificado, código de custo
            if kind == "número" and re.match(r"(?i)B\.?\s?I", match[1]) and re.search(r"(?i)ensaio\s+cl[íi]nico", match.string):
                return match[0]  # código do protocolo de um ensaio
            if kind == "morada" and re.search(r"[-_]{4,}", match[2]):
                return match[0]  # o tribunal já a tinha apagado
            if kind == "morada" and not decisao and not _has_owner(match, holder, nomes_proprios):
                return match[0]
            if named and holder is None:
                return match[0]
            if kind == "data" and re.search(r"\b1[0-8]\d\d\b|\b190\d\b", match[2]):
                return match[0]  # uma figura histórica
            result.cortes.append((kind, match.group(2)))
            if (
                holder
                and not keep_names
                and kind in {"número", "morada"}
                and not _OFFICE.search(
                    re.split(
                        r"\.\s+(?=[A-ZÀ-Þ0-9])",
                        match.string[max(0, holder[1] - 45) : match.start()] + "  " + match.string[match.end() : match.end() + 120],
                    )[0]
                )
            ):
                private[holder[0]] = None
                child = _holder(match.string, holder[1], nomes_proprios) if _PARENT.search(match.string[: holder[1]][-30:]) else None
                if child:
                    private[child[0]] = None
            return match.group(1) + mark

        return replace

    # Nas decisões sobre eleições, quem aparece é candidato ou mandatário.
    # E na nota curricular é quem foi nomeado.
    keep_names = _CURRICULUM.search(texto) or (decisao and re.search(r"(?i)candidat|eleitora", texto))
    text = result.texto
    for rule in _NUMBERS:
        text = rule.sub(replacer("número", NUMERO, False), text)
    text = _ADDRESS.sub(replacer("morada", MORADA, False), text)
    text = _SEAT.sub(replacer("morada", MORADA, False), text)
    text = _BIRTH_LABEL.sub(replacer("data", DATA, decisao), text)
    text = _BIRTH.sub(replacer("data", DATA, not _CURRICULUM.search(text)), text)
    if _CURRICULUM.search(text):
        text = _BIRTH_CV.sub(replacer("data", DATA, False), text)
    if result.cortes:
        text = _CONTACT.sub(replacer("contacto", NUMERO, False), text)
        if _CURRICULUM.search(text):
            text = _CONTACT_AT.sub(replacer("contacto", NUMERO, False), text)
        text = _MAIL.sub(replacer("contacto", NUMERO, False), text)
    for name in sorted(private, key=len, reverse=True):
        text, count = _pattern(name).subn(NOME, text)
        result.cortes += [("nome", name)] * bool(count)
    if private and not decisao and (len(texto) < _MAX_LENGTH or len(private) > 3):
        for name in _left_over(_SIGNATURES.sub("", text), nomes_proprios):
            text, count = _pattern(name).subn(NOME, text)
            result.cortes += [("nome", name)] * bool(count)
    text = _SURNAME_LEFT.sub(NOME, text) if private else text
    result.texto = _AFTER_NAME.sub(replacer("morada", MORADA, False), text) if private else text
    return result
