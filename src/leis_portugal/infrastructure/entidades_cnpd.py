"""Corta o nome de quem pediu à CNPD, quando é uma pessoa singular e não uma empresa ou um serviço.

A CNPD publica cada autorização e cada registo com o nome do responsável pelo tratamento. Em milhares deles é uma pessoa: o
dono de uma loja com câmaras, um médico com fichas clínicas. A nota «Entidade: …» diz quem é, e daí o nome sai do sumário,
das notas e do texto, com a morada do estabelecimento. Fica o tratamento autorizado, que é o que interessa."""

from __future__ import annotations

import re
import unicodedata
from collections.abc import Collection
from difflib import SequenceMatcher

from leis_portugal.infrastructure.particulares import MORADA, NOME, Resultado


ENTIDADE = "Entidade: "

_LEGAL_FORM = re.compile(
    r"(?i)(?:\bld[aªº]|\bl\.da|\blt[ad]*\b|\buni?p\w*|limitad\w*|\blimited\b|\bs\.\s?[al]\.?(?=\W|$)|\bs[al]\b|sociedade|\bsoc\b|associad|filhos|irm[ãa]os?\b|&|companhia|\bcrl\b|sucessor|"
    r"\bsgps\b|\bace\b|gmbh|\binc\b|sucursal|\bspa\b|\bsarl\b|\bsroc\b|\bplc\b|\b[bn]\.\s?v\b)"
)
_ORGANISATION = re.compile(
    r"(?i)\b(?:associa\w*|cons[óo]rcio|condom\w*|c[âa]mara\s+municipal|muni?c\w*|minic\w*|junta|uni[ãa]o|freguesias?|hospital\w*|(?:poli)?[ck]l[íi]nicas?|centro|escola\w*|univers\w*|insti\w*|banco|"
    r"farm[áa]cia\w*|funda[çc]\w+|minist\w*|direc?[çc][ãa]o|inspec\w*|grupo|empresa|servi\w*|cooperativa|epe?|em|ip|ipss|miseric\w*|com[ée]rcio|constru\w*|hot[ée]\w*|restaurante\w*|clube?|"
    r"administra\w*|pol[íi]cia|guarda|sindicato|federa\w*|super\w*|transportes|caf[ée]|coffee|laborat\w*|pharma\w*|medicament|seguros|telecom\w*|imobili\w*|gest[ãa]o|jornal|r[áa]dio|agrupamento|"
    r"col[ée]gio|college|lar|igreja|par[óo]quia\w*|paroquial|f[áa]brica|autoridade|ordem|comiss[ãa]o|consult\w*|academia|parque|tribunal|varas|ju[íi]zos?|externato|jardi[mn]\w*|semin[áa]rio|confraria|"
    r"irmandade|residenc\w+|residence|pastelarias?|padaria|p[ãa]o|ourivesaria|j[óo]ias?|talho|bar|loja|bazar|motores|auto\w*|portugal|portuguesa|vermelha|gab|gabinete|santu[áa]rio|convento|congrega\w*|"
    r"prov[íi]ncia|teatro|museu|(?:mini)?mercado|papelaria|tabacaria|livraria|sport\w*|group|holding|labs?|medical|dental|health|bank|solutions|investimentos?|fundo|fund|research|embaixada|"
    r"secretari\w*|departamento|regi[ãa]o|quinta|herdade|casa|adega|vinhos|ele[c]?tr[oi]\w+|inform[áa]tica|sistemas|engenharia|arquite[c]?tura|turismo|viagens|produtos|materiais|alimentar\w*|"
    r"equipamentos|distribui\w*|ind[úu]stria\w*|t[êe]xt\w*|confec\w*|cal[çc]ado|m[óo]veis|madeiras|metal\w*|cosm[ée]tica|perfumaria|cabelei\w*|barbearia|est[ée]tica|farmac\w*|sa[úu]de|"
    r"secund[áa]ria|obra|maternidade|unidade|comunidade|patronato|edif[íi]cio|estabelecimento|estab|apartamentos|aposento|churrasqueira|cafetaria|confeitaria|taberna|boutique|frutas?|doce|paladares|"
    r"store|fashion|fish|garagem|galerias|recolhimento|ebi?|estalagem|mans[ãa]o|oficina|artesanato|sementes|hiper|infant[áa]rio|house|[áa]rea|concelho|redes|africa|identifica[çc][ãa]o|assembleia|"
    r"rep[úu]blica|n[úu]cleo|caixa|entidade|sines|ermida|gr[ée]mio|conservat[óo]rio|tapas|foods?|beach|frigideiras|espingardaria|lavandaria|erv[aâ]n[áa]ria|refúgio|sagrada|parish|moda|modern[ao]s?|"
    r"international|ibérica|europ\w*|sin[ée]rgi\w*|parapharm\w*|parafarm\w*|cart[óo]rio|c[áa]ritas|sal[úu]quia|appacdm|est[ae]belecimento|gerawatt|^guimar[ãa]es|^madalena\s+-|unilever|jer[óo]nimo\s+martins|pierre\s+fabre|vale\s+do\s+tejo|restaura[çc][ãa]o|montepio|solar|piedad|representa[çc][ãa]o|advogados)\b|\be\.\s?b\."
)
_NAMED_AFTER = re.compile(
    r"(?i)\b(?:escolas?(?!\s+de\s+condu)|secund[áa]ria|agrupamento|col[ée]gio|externato|funda[çc][ãa]o|hospital|igreja|centro|associa[çc][ãa]o|instituto|universidade|montepio|c[áa]ritas|lar|obra|biblioteca|museu)\b"
)
_TITLE = re.compile(r"(?i)^\s*(?:(?:dr|dra|prof|eng|exm[ao]|sr|sra)\b\.?[ªº]?\s*|(?:professor|doutor|doutora)\s+)+")
_ESTATE = re.compile(r"(?i)[\s,-]*(?:cabe[çc]a\s+(?:de\s+)?casal\b.*|c\.?c\.?h\.?\s+d[eo]?.*|e?\s*herdeir[oa]s\.?)$")
_ESTATE_FIRST = re.compile(
    r"(?i)^(?:cabe[çc]a\s+(?:de\s+)?casal\s+da\s+heran[çc]a\s+(?:indivisa\s+)?de|cch|herdeir[oa]s(?:\s+d[eo]|\s+do\s+sr\.)?|massa\s+insolvente(?:\s+de)?)\s+"
)
_CUT_POINT = re.compile(r"\s*[(/\"]|\s+[-–—]|[-–—]\s+|-(?=M[ÉE]DIC|CAB)|,|:")
_PLACE = re.compile(r"(?i)^(?:rua|cond\.?|admin\.?|marina\s+da\s+vila|s\.|são|sao|santa|santo|nossa|n\.|vila|rainha|elvas|ilha)\s")
_LINKS = {"de", "da", "do", "dos", "das", "e", "d", "del", "van", "der", "von"}
_SYLLABLE = r"(?:(?:zh|ch|sh|[bpmfdtnlgkhjqxrzcsyw])?(?:iang|iong|uang|ang|eng|ing|ong|iao|ian|uai|uan|ai|ei|ao|ou|an|en|in|un|ia|ie|iu|ua|uo|ui|ue|er|a|o|e|i|u|v))"
_PINYIN = re.compile(rf"{_SYLLABLE}{{1,3}}$")
_CHINESE = frozenset(
    """li wang zhang liu chen yang zhao huang zhou wu xu sun hu zhu gao lin he guo luo liang song zheng xie han tang feng yu dong xiao cheng cao yuan deng fu shen zeng peng lu su jiang cai jia ding wei
    ma xue ye yan pan du dai xia zhong tian ren fan fang shi yao tan liao zou xiong jin hao kong bai cui kang mao qiu qin gu hou shao meng long wan duan qian yin yi chang qiao lai wen pang ji ni lei nie
    ruan zhan xiang jian ou kuang tong ling ke xing bao chi pu weng ying sheng shan zhuo shu guan teng miao gong lan luan leng chu she jiao jing hua zhen""".split()
)
_SOUTH_ASIAN = frozenset(
    """md mohammad mohammed muhammad mohamed mohd singh kaur kumar hossain hossen hussain ahmed ahmad rahman khan islam miah uddin alam begum akter chowdhury ali shah patel bhandari thapa gurung
    shrestha adhikari sharma rai magar tamang iqbal malik butt haque hoque houssan hussen""".split()
)
_STREET = r"(?:R\.|Av\.|Avª|Rua|Avenida|Travessa|Trav\.|Largo|Pra[çc]a|Praceta|Estrada|Bairro|Urbaniza[çc][ãa]o|Quinta|Beco|Alameda|Cal[çc]ada|Lugar|Caminho|S[íi]tio|Rotunda|Lote|Loja|Zona|Rossio|Parque|Casais|Casa|Passeio|Gaveto|Ava|Pereiras|Edif[íi]cio|E\.?N\.?)"


_CLINIC = re.compile(r"(?i)\b(?:cl[íi]nicas?|consult[óo]rio|policl[íi]nica|lab(?:orat[óo]rio)?)\b")


def _plain(word: str) -> str:
    return "".join(char for char in unicodedata.normalize("NFD", word.casefold()) if not unicodedata.combining(char)).strip(".,'’´`\"")


def _is_person(name: str, first_names: Collection[str], surnames: Collection[str]) -> bool:
    if re.search(r"[&/\d+@!:]", name) or _LEGAL_FORM.search(name) or _ORGANISATION.search(name) or _PLACE.search(name):
        return False
    words = [word for word in map(_plain, re.split(r"[\s-]+", name)) if word and word not in _LINKS]
    known = [word for word in words if len(word) > 1]
    if not 2 <= len(words) <= 11 or not known:
        return False
    if len(known) <= 4 and all(map(_PINYIN.match, known)) and any(word in _CHINESE for word in known):
        return True
    if any(word in _SOUTH_ASIAN for word in known):
        return True
    if known[0] in first_names:
        return True
    return any(word in first_names for word in known) and sum(word in first_names or word in surnames for word in known) >= len(known) / 2


def pessoa(entidade: str, nomes_proprios: Collection[str], apelidos: Collection[str]) -> str | None:
    """O nome da pessoa singular que está na nota «Entidade: …», ou None se for uma empresa, uma associação ou um serviço."""
    first_names, surnames = _folded(nomes_proprios), _folded(apelidos)
    name = _ESTATE_FIRST.sub("", _ESTATE.sub("", _TITLE.sub("", entidade.strip())))
    name = _TITLE.sub("", name)
    if _LEGAL_FORM.search(name):
        return None
    head = _CUT_POINT.split(name)[0].strip()
    if head != name and len(head.split()) > 1 and _is_person(head, first_names, surnames):
        return head
    # «Farmácia Exemplo (Zulmira Xarepe Ventura)» e «Clínica Dentária Dr.ª Zulmira Xarepe»
    inside = re.search(r"\((?:de\s+)?([^()]{8,})", name, re.IGNORECASE)
    doctor = _CLINIC.search(name) and re.search(r"(?i)\bdr[ªaº]?\.?[ªaº]?\s+([^()]{5,60})$", name)
    for owner, least in ((inside, 3), (doctor, 2)):
        words = [word for word in map(_plain, owner[1].split()) if word not in _LINKS] if owner else []
        if len(words) >= least and words[0] in first_names and _is_person(owner[1].strip(), first_names, surnames):
            return owner[1].strip()
    # «Ourivesaria Exemplo de Zulmira Xarepe Ventura», mas não «Escola Secundária de José Exemplo»
    if _plain(name.split()[0] if name else "") in first_names and _is_person(name, first_names, surnames):
        return name
    if not _NAMED_AFTER.search(name) or re.search(r"\s[-–/]\s+(?!D\b)", name):
        for match in re.finditer(r"(?i)\s(?:de|da|[-–/]|[-–/]\s+de)\s+(?=((?:\S+\s+){1,8}\S+)$)", name):
            tail = _ESTATE.sub("", match[1])
            if _NAMED_AFTER.search(name) and not re.search(r"[-–/]\s+$", name[: match.start(1)]):
                continue
            words = [_plain(word) for word in tail.split() if _plain(word) not in _LINKS]
            if len(words) >= 3 and words[0] in first_names and _is_person(tail, first_names, surnames):
                return tail
    return name if _is_person(name, first_names, surnames) else None


_FOLDED: dict[int, frozenset[str]] = {}


def _folded(words: Collection[str]) -> frozenset[str]:
    """As palavras sem acentos, guardadas por lista: são as mesmas para todos os registos."""
    if id(words) not in _FOLDED:
        _FOLDED[id(words)] = frozenset(map(_plain, words))
    return _FOLDED[id(words)]


_VARIANTS = {"a": "aàáâãä", "e": "eèéêë", "i": "iìíîï1l", "o": "oòóôõö0", "u": "uùúûü", "c": "cç", "n": "nñ"}


def _loose(word: str) -> str:
    return "".join(f"[{_VARIANTS[char]}]" if char in _VARIANTS else re.escape(char) for char in _plain(word))


def _name_patterns(name: str) -> list[re.Pattern[str]]:
    """O nome inteiro, com ou sem acentos, e as formas curtas: o primeiro nome com um dos apelidos."""
    words = [word for word in re.split(r"[\s-]+", name) if _plain(word)]
    main = [word for word in words if _plain(word) not in _LINKS and len(_plain(word)) > 1]
    link = r"[\s.,-]+(?:(?:d[aeo]s?|e)\s+)?"
    patterns = [r"[\s.,-]+".join(map(_loose, words)), link.join(map(_loose, main))]
    if len(main) >= 2:
        first, rest = main[0], main[1:]
        patterns += [link.join(map(_loose, (first, *rest[start:]))) for start in range(1, len(rest))]
        patterns += [link.join(map(_loose, main[index:])) for index in range(1, len(main) - 1)]
        patterns += [link.join((_loose(first), _loose(word))) for word in rest]
    return [re.compile(rf"(?i)(?<!\w){pattern}(?!\w)") for pattern in dict.fromkeys(patterns)]


# Quem pede vem logo depois do número da autorização, e o reconhecimento de texto pode tê-lo estragado.
_REQUESTER = re.compile(
    r"(?i)((?:AUTORIZA[ÇC][ÃA]O\s*N[^\n]{0,8}?\d[\d\s/|]{2,14}\d|\bPedido(?:\s+de\s+autoriza[çc][ãa]o)?|\bO\s+Pedido)\s*[.:]?\s+(?:(?:O|A)\s+)?(?:(?:Dr|Dra|Sr|Sra|empresa|entidade|mestre|firma)\.?ª?\s+)?)"
    r"([^\n,]{5,90}?)(?=\s*,|\s+(?:com\s+(?:o|a)\s|que\s+se\s+dedica|titular|propriet[áa]ri|veio|vem|notificou|solicitou|requereu|submeteu|na\s+qualidade|m[ée]dic|empres[áa]ri))"
)
# «A NETSAÚDE … e a Dr.ª Fulana vieram notificar»: a pessoa pode ter outro apelido na nota.
_DOCTOR = re.compile(
    r"(?i)(\bS\.?A\.?,?\s+e\s+(?:o|a)\s+(?:Dr|Dra|Prof|Doutora?)\.?[ªº®*]?\s+(?:(?:Dr|Doutora?)\.?ª?\s+)?)([^\n,]{5,80}?)(?=\s*,?\s+(?:vieram|veio|vêm|vem)\b)"
)
# «Responsável pelo tratamento - Fulana. 2. Finalidade» e «(Módulo local) na farmácia Fulana ./O Programa».
_RESPONSIBLE = re.compile(
    r"(?i)(\bRespons[áa]vel(?:\s+(?:pel[ao]|d[ao])\s+(?:tratamento|ficheiro))?\s*[:-]\s+(?:Dr\.?ª?\s+)?|\(M[óo]dulo\s+local\)\s+na\s+farm[áa]cia\s+)"
    r"([^\n]{5,90}?)(?=\s*(?:\.?\s*\n|\.?\s+2\s*[.-]|\./))"
)
_COMPANY = re.compile(r"(?i)\b(?:l\.?d[aª]|limitada|unipessoal|s\.?a|cooperativa|associa[çc][ãa]o|sociedade)\b")
_DESIGNATION = re.compile(
    r"(?i)(\bdesigna[çc][ãa]o\s+|\bentidade\s+(?=farm)|\be\s+a\s+(?=farm)|\(|^)([^\n](?:[^\n]|\n(?!\n)){1,90}?)(?=\s+e\s+endere[çc]o|\s+e\s+lota[çc]|\s+vieram|\)|\s+—)",
    re.MULTILINE,
)
_SHOP = r"(?:farm[áa]cia|ourivesaria|relojoaria|casa|loja|posto|restaurante|caf[ée]|espingardaria|talho|padaria|pastelaria|minimercado|garagem|cl[íi]nica)"
_PREMISES = re.compile(
    r"(?i)(\bendere[çc]o\s*:?\s+)(?!de\s+(?:correio|e-?mail)|postal|eletr|electr|e-?mail|www|http|IP\b)(\S(?:[^\n]|\n(?!#)){3,230}?)(?=\s+O\s+sistema\s+(?:é|e)\b|\s+O\s+tratamento|\s+Os\s+dados|\s*\n\n|\s*$)"
)
_LOCATED = re.compile(
    rf"(?i)(\b(?:sit[oa]s?|situad[oa]s?|localizad[oa]s?|instalad[oa]s?|consult[óo]rio|cl[íi]nica|estabelecimento|farm[áa]cia|resident?e?|domic[íi]lio(?:\s+profissional)?|morada|sede|instala[çc][õo]es)\s*(?:,|:|-)?\s*(?:n[oa]s?\s+|em\s+|à\s+)?)"
    rf"((?-i:{_STREET})\s[^\n;|]{{3,150}}?)(?=\s*(?:;|\n|$|\)|,\s+(?:com|para|notific|veio|que|a\s|o\s|no\s|solicit|propriet)|\s+(?:notificou|veio|vem|solicitou|O\s+sistema|Não\s+existe|N[ãa]o\s+h[áa]|vieram|Pretende|com\s+a\s+finalidade|e\s+(?:que|com)\s)|(?<=\w\w\w)\.\s+[A-ZÀ-Þ]))"
)

# O contacto para o direito de acesso, o lugar onde se vê a informação e qualquer outra morada com código postal.
_CONTACT = re.compile(
    r"(?i)(\bendere[çc]o/contacto\s*:?\s*)(?!-\s*\n|\[morada\]\s*(?:\n|$|Comunica))(\S(?:[^\n]|\n(?!\n|#)){1,300}?)"
    r"(?=\s*(?:\bComunica[çc][ãa]o\s+d|\bao\s+respons[áa]vel\s+no|\bPor\s+solicita|\n\n|\n#|\Z))"
)
_ACCESS = re.compile(
    r"(?i)(\bsendo\s+acess[íi]vel\s+em\s+)(?!\[morada\]\s*(?:\n|$|N[ãa]o))(\S(?:[^\n]|\n(?!\n|#)){1,300}?)(?=\s*(?:\bN[ãa]o\s+h[áa]|\bH[áa]\s|\bA\s+CNPD|\n\n|\n#|\Z))"
)
_POSTAL = re.compile(
    rf"((?:\b(?i:{_STREET})(?=[\s:.,ªº°])|\[morada\]|\bE\.N\.)[^\n;]{{0,40}}(?:\n(?!\n)[^\n;]{{0,60}}|[^\n;]{{0,60}})\b\d{{4}}\s?-\s?\d{{3}}\b(?:[ ,-]{{1,3}}[A-ZÀ-Þ][\w'’-]*(?:\s(?!Categoria|Comunica|Interconex|Finalidade|Dados|Prazo)(?:d[aeo]s?\s)?[A-ZÀ-Þ][\w'’-]*){{0,3}}(?<!A)(?<!O))?)"
)
_OTHERS = re.compile(r"(?i)subcontrat|\bS\.A\.,?\s+com\s+sede|presidente\)")


def _is_authority(address: str) -> bool:
    return (
        re.search(
            r"(?i)s(?:[ãa]o|[ãa]e|20)?\.?\s+bento[,.\s]*(?:n\S*\s*)?[(\d]*48|\[nome\],?\s+148|148-3|carlos\s+i\b[^\n]{0,20}\b134|1200-?\s?(?:821|651)",
            address,
        )
        is not None
    )


def limpar_entidade(text: str, name: str) -> Resultado:
    """Corta o nome da pessoa e as moradas dela num registo da CNPD."""
    result = Resultado(text)

    def cut(kind: str, mark: str, group: int):
        def replace(match: re.Match[str]) -> str:
            if kind == "morada" and _is_authority(match[group]):
                return match[0]
            result.cortes.append((kind, match[group]))
            return match[0][: match.start(group) - match.start()] + mark

        return replace

    def requester(match: re.Match[str]) -> str:
        if NOME in match[2]:
            others = match[2].replace(NOME, "").split()
            return match[1] + NOME if all(word[0].isupper() or word in _LINKS for word in others) else match[0]
        if _COMPANY.search(match[2]):
            return match[0]
        ours, theirs = (set(re.findall(r"\w{3,}", _plain(value))) for value in (name, match[2]))
        alike = SequenceMatcher(None, _plain(match[2]), _plain(name)).ratio() >= 0.6
        if not alike and len(ours & theirs) < 2:
            return match[0]
        # O nome do estabelecimento, depois de um traço ou entre parênteses, fica.
        found = re.match(r"(.*?)(\s*;|\s+[-–—(].*)?$", match[2], re.DOTALL)
        person, rest = (found[1], found[2] or "") if found else (match[2], "")
        if len(ours & set(re.findall(r"\w{3,}", _plain(person)))) < 2:
            person, rest = match[2], ""
        result.cortes.append(("nome", person))
        return match[1] + NOME + rest

    # Primeiro quem pede, com o nome inteiro à vista: depois de cortado em parte já não se reconhece.
    text = _REQUESTER.sub(requester, text)
    text = _RESPONSIBLE.sub(requester, text)
    text = _DOCTOR.sub(cut("nome", NOME, 2), text)
    for pattern in _name_patterns(name):
        text = pattern.sub(cut("nome", NOME, 0), text)
    text = _REQUESTER.sub(requester, text)
    text = _RESPONSIBLE.sub(requester, text)
    # «Farmácia Xarepe», quando Xarepe é um dos nomes de quem pede.
    words = [_loose(word) for word in re.split(r"[\s-]+", name) if len(_plain(word)) > 3]
    if words:
        single = re.compile(rf"(?i)(?<!\w)(?:{'|'.join(words)})(?!\w)")
        text = _DESIGNATION.sub(lambda match: match[1] + single.sub(cut("nome", NOME, 0), match[2]), text)
        # Um apelido encostado a um corte, ou logo depois do género de loja.
        word = rf"(?-i:(?=[A-ZÀ-Þ]))(?:{'|'.join(words)})(?!\w)"
        text = re.sub(rf"(?i)(\[nome\](?:[ \n]+(?:(?-i:[A-ZÀ-Þ])[\w.’'-]*|d[aeo]s?|e)){{0,4}}?[ \n]+){word}", cut("nome", NOME, 0), text)
        text = re.sub(rf"(?i)(?<!\w){word}(?:[ \n]+(?:(?-i:[A-ZÀ-Þ])[\w.’'-]*|d[aeo]s?)){{0,3}}?[ \n]+\[nome\]", cut("nome", NOME, 0), text)
        text = re.sub(rf"(?i)(\b{_SHOP}\s+(?:(?:o|a|do|da)\s+)?)({word})", cut("nome", NOME, 2), text)

    def place(group: int):
        """Corta a morada, a não ser que seja a da CNPD, a de outra empresa ou uma frase sobre o direito de acesso."""
        replace = cut("morada", MORADA, group)

        def check(match: re.Match[str]) -> str:
            before = match.string[max(0, match.start(group) - 120) : match.start(group)]
            if _OTHERS.search(before) or re.search(r"(?i)direito\s+de\s+acesso|internet", match[group]):
                return match[0]
            return replace(match)

        return check

    for pattern, group in ((_PREMISES, 2), (_LOCATED, 2), (_CONTACT, 2), (_ACCESS, 2), (_POSTAL, 1)):
        text = pattern.sub(place(group), text)
    text = re.sub(r"\[nome\](?:\s+(?:d[aeo]s?\s+|e\s+)?\[nome\])+", NOME, text)
    result.texto = text
    return result
