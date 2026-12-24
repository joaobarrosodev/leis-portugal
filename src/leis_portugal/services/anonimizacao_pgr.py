"""Limpeza dos pareceres da PGR (`collect pgr`): corta os particulares e deixa a doutrina citada.

A limpeza comum (`anonimizacao.py`) foi desenhada para decisões dos tribunais, em que quase todos os nomes são de partes.
Nos pareceres é ao contrário: a PGR já corta quase todos os particulares com «(...)», e o que sobra são autores citados,
deputados em debates e magistrados. No piloto de 24/12/2026 (50 textos integrais) a limpeza comum fez 1.470 cortes, quase
nenhum de um particular, e deixou passar um apelido a seguir a um posto militar.

Aqui um nome só fica se houver prova de que é público, e corta-se na dúvida:

- é relator ou votante de algum parecer (campos próprios da fonte);
- está numa citação (seguido da obra, da página, do editor; ou ligado a outro autor citado), ou é citado assim noutros
  pareceres;
- vem com o cargo de quem fala em nome de um órgão (ministro, conselheiro, relator) ou é um deputado com o partido.

Um nome a seguir a um papel de particular («exequente», «Lic.», «soldado») corta-se sempre, a não ser que seja de um
magistrado da casa. No lugar do nome fica «(...)», como a própria PGR faz. Só se mexe nas conclusões e no texto.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, field

from leis_portugal.services import anonimizacao as comum


CUT = "(...)"
_COUNTRY_MARK = "\ue000"

_UP = "A-ZÀ-ÖØ-Ý"
_LOW = "a-zà-öø-ÿ"
# Uma letra que a fonte estragou no meio da palavra («Jos\ufffd», «AntÛnio») não pode esconder o nome.
_BAD = rf"[{_UP}\ufffd?¿¡´`¨~^§£¢¤](?=[{_LOW}])|[\ufffdÈÉÛÙÌ]"
_WORD = rf"(?:[{_UP}](?:[{_LOW}]|{_BAD})*[{_LOW}](?:{_BAD})?(?:-[{_UP}][{_LOW}]+)?|[{_UP}]{{2,}}|[{_UP}]\.)"
_LINK = r"(?:d[aeo]s?|D[AEO]S?|e|E|del|von|van|di|y)"
# Duas ou mais palavras de nome, com o espaço ou a mudança de linha entre elas («J. J. Gomes Canotilho», «PIRES DE LIMA»).
_SEQUENCE = re.compile(rf"(?<![\w.]){_WORD}(?:\s*(?<=[.\s])(?:{_LINK}\s+)?{_WORD})+(?=\d{{0,3}}(?!\w))")

_RANK = (
    r"soldados?|(?:1\.?[ºo]|2\.?[ºo]|primeiro|segundo|ex-1\.?[ºo])?\s*(?:cabo|sarg(?:ento|\.)?|furriel)|furriel|alferes|tenente(?:-coronel)?|"
    r"capit[ãa]o(?:[- ]tenente)?|major|coronel|subchefe|marinheiro|grumete"
)
_PRIVATE_ROLE = (
    r"requerentes?|requerid[oa]s?|recorrentes?|recorrid[oa]s?|reclamantes?|exequentes?|executad[oa]s?|exponentes?|arguid[oa]s?|"
    r"r[ée]us?|autor(?:a|es|as)?\s+(?:da\s+ac[çt]?[ãa]o)|denunciantes?|participantes?|queixos[oa]s?|v[íi]timas?|sinistrad[oa]s?|falecid[oa]s?|"
    r"vi[úu]v[oa]|filh[oa]s?|herdeir[oa]s?|c[ôo]njuge|marido|mulher|trabalhador(?:a|es|as)?|funcion[áa]ri[oa]s?|candidat[oa]s?|"
    r"credor(?:a|es)?|devedor(?:a|es)?|cidad[ãa]o?s?|lic\.?|licenciad[oa]s?|mestre|eng\.?[ºªoa]?|engenheir[oa]s?|enfermeir[oa]s?|m[ée]dic[oa]s?|"
    r"pessoa\s+singular|de\s+nome|chamad[oa]|interessad[oa]s?|menor(?:es)?|agentes?|guardas?|professor(?:a|es)?\s+(?:do\s+ensino|efectiv|contratad)\w*"
)
_PRIVATE_BEFORE = re.compile(rf"\b(?:{_PRIVATE_ROLE}|{_RANK})(?:\s*\([^)]{{0,12}}\))?\s*[,:–-]?\s*(?:d[eo]\s+[{_UP}]\w+[.ªº]*\s+)?(?:[oa]\s+)?$", re.I)
_CITED_AFTER = re.compile(
    r"^\s*(?:\(?(?:coord|org|dir)\w*\.?\)?)?\s*[,:;.(\[]*\s*(?:in\b|ob\.|obra|op\.|loc\.|est\.|apud|ibidem|idem|“|«|\"|''|_|"
    r"\(?(?:1[6-9]|20)\d{2}\)?|p[áa]gs?\b|pp?\.\s*\d|vol|tomo|cit)",
    re.I,
)
# Mais longe, a seguir ao título da obra: o editor, a página ou a edição.
_WORK_AFTER = re.compile(
    r"^\s*(?:\((?:coord|org|dir)\w*\.?\))?\s*(?:[,:;–-]|/|\be\b|Direito|O\s|A\s|Os\s|As\s|Da\s|Do\s)[^\n]{0,260}?"
    r"(?:\bp[áa]gs?\b|\bpp?\.\s*\d|p[áa]ginas?\s+\d|Almedina|Coimbra\s+Editora|\bEd(?:it)?\b|edi[çc][ãa]o|\bcit\b|\bvol(?:ume)?\b|\btomo\b|Revista|"
    r"\bBMJ\b|\bRLJ\b|\bROA\b|Boletim|Estudos|(?:Coimbra|Lisboa|Porto|Paris|Madrid|Milano|Barcelona),\s*(?:1[89]|20)\d{2})",
    re.I,
)
_CITED_BEFORE = re.compile(
    r"(?:\b(?:cfr|cf|vide|v|apud|por\s+todos|veja-se|vejam-se|"
    # «o referido Fulano» não é uma citação: só contam os verbos no presente e no pretérito.
    r"ensinam?|ensinou|escrevem?|escreveu|referem?|referiu|afirmam?|afirmou|sustentam?|sustentou|defendem?|defendeu|entendem?|"
    r"salientam?|sublinham?|observam?|acentuam?|"
    r"(?:li[çc][ãa]o|opini[ãa]o|ensinamento|palavras|express[ãa]o|dizer|tese|posi[çc][ãa]o|autoria|tradu[çc][ãa]o|anota[çc][ãa]o|pensamento|"
    r"f[óo]rmula|constru[çc][ãa]o|doutrina|obra|homenagem\s+a[o]?)(?:\s+d[eoa])?)\b\.?|\bcfr\.?,?|\[\d+\]\)?|\(\d+\)|\bProf(?:essor)?(?:a|es)?\.?(?:\s+Doutor[a]?)?)\s*[:,;]?\s*$",
    re.I,
)
_NOTE = re.compile(r"\s*[\[(]?\s*x?\d{1,3}\s*[\])]*\s*[).–-]?\s*\D")
_BIBLIOGRAPHY = re.compile(r"\bp[áa]gs?\b|p[áa]ginas?\s+\d|\bpp?\.\s*\d|Almedina|Editor|\bed\.|\bcit\.|\bvol\.|Coimbra,\s*(?:19|20)\d\d|Revista|Boletim", re.I)
_OFFICE_BEFORE = re.compile(
    r"\b(?:Ministr[oa]|Secret[áa]ri[oa](?:\s+de\s+Estado)?|Conselheir[oa]|Juiz(?:a)?|Desembargador(?:a)?|Relator(?:a)?|"
    r"Procurador(?:a)?(?:-Geral)?(?:[- ]Adjunt[oa])?|Colegas?(?:\s+Dr\.?ª?)?|Baston[áa]ri[oa]|VOTOS?|Presidente\s+d[ao]\s+Rep[úu]blica)\s*[,:]?\s*(?:\(|Dr\.?ª?\s*|Doutor[a]?\s*)?$"
)
_MP_AFTER = re.compile(r"^\s*[\[(](?:PS|PSD|PPD|CDS|PCP|PRD|MDP|UDP|BE|PEV|Os Verdes|ID|ASDI|UEDS|PPM|Indep)\b")
_SIGNATURE_AFTER = re.compile(r"^\s*(?:\((?:Relator|vencid|com\s|voto|votei|tem\s+voto)|\)\s*[-–:]\s*(?:vot|vencid|com\s))", re.I)
# O que tem forma de nome e não é uma pessoa: ruas, escolas, terras, fundações.
_THING_BEFORE = re.compile(
    r"\b(?:Rua|Avenida|Av\.|Largo|Praça|Hospital(?:\s+d[eo])?|Escola|Liceu|Fundação|Instituto|Universidade|Colégio|Aeroporto|Livraria|Editora|Santa|Santo|São|S\.|"
    r"Vila|Quinta|Porto|Ponte|Palácio|Casa|Sociedade|Empresa|Companhia|Banco|Estádio|Teatro|Concelho|Freguesia|Lei|Código)\s+(?:d[aeo]s?\s+)?$"
)
_THING = re.compile(r"(?:V\.\s*Ex|S\.\s+[A-Z]|Santa\s|Santo\s|São\s|Quinta\s|Igreja\s|Os\s|As\s|Ao\s)")
_OFFICE_AFTER = re.compile(
    r"^\s*[,(–-]\s*(?:(?:então|à\s+data|actual|atual|antigo|ex-?)\s+)?(?:Ministr[oa]|Secret[áa]ri[oa]\s+de\s+Estado|Procurador(?:a)?(?:-|\s)Geral|"
    r"(?:Juiz(?:a)?\s+)?Conselheir[oa]|(?:Juiz(?:a)?\s+)?Desembargador(?:a)?|Presidente\s+d[ao]\s+(?:Rep[úu]blica|Assembleia\s+da|Governo|Supremo|Tribunal)|"
    r"Provedor(?:a)?\s+de\s+Justi[çc]a|Deputad[oa])"
)
_COMPANY_AFTER = re.compile(r"^\s*(?:,?\s*(?:&|S\.?\s?A\b|S\.?A\.?R\.?L|L\.?da|Limitada|Unipessoal|Filhos|Irm[ãa]os|E\.?\s?P\.?))")
_RANK_SURNAME = re.compile(
    rf"\b(?P<rank>(?i:{_RANK}))\s+(?:(?:de|do)\s+[{_UP}][{_LOW}]{{2,}}[.ªº]*\s+)?(?P<name>[{_UP}](?:[{_LOW}]{{2,}}|[{_UP}]{{3,}}))(?!\w)"
)
_RANK_INITIALS = re.compile(rf"\b(?i:{_RANK})\s+(?P<name>[A-Z]{{2,4}}|(?:[A-Z]\.\s?){{2,4}})(?=\s*[,;)]|\s+\(\.\.\.\))")
_MILITARY_ACRONYMS = {"NM", "NIM", "SAR", "SAS", "INF", "ART", "CAV", "ENG", "PSP", "GNR", "QP", "QC", "PQ", "PILAV", "RD", "MMA", "OPC", "FZ", "FZE", "GF"}
# O número de um guarda ou soldado identifica-o tanto como o nome.
_RANK_NUMBER = re.compile(rf"\b(?i:guardas?|agentes?|{_RANK})(?:\s+(?i:principal|provis[óo]rio|\(\.\.\.\)))?,?\s+(?i:n\.?\s?[ºo°]\.?|NM|NIM|NIP)\s*(?P<name>\d[\d./-]*\d)")
# O apelido que sobra ao lado de um corte da própria PGR: «(...) Mendonça», «Mendonça (...)».
_BESIDE_CUT = re.compile(
    rf"\(\.\.\.\)\s+(?:d[aeo]s?\s+|e\s+)?(?P<after>[{_UP}](?:[{_LOW}]{{2,}}|[{_UP}]{{3,}}))(?!\w)|(?<!\w)(?P<before>[{_UP}](?:[{_LOW}]{{2,}}|[{_UP}]{{3,}}))\s+(?:d[aeo]s?\s+)?\(\.\.\.\)"
)
_STREET = re.compile(rf"(?:^|\b(?:Rua|Avenida|Av\.|Travessa|Largo|Praceta|Beco|Bairro|Urbaniza[çc][ãa]o|Quinta|Lugar|S[íi]tio)\s+)(?:d[aeo]s?\s+)?(?P<name>[{_UP}][\w.]+(?:\s+(?:d[aeo]s?\s+|e\s+)?[{_UP}][\w.]+)*)")
_RANK_WORD = re.compile(rf"(?:{_RANK}|p[áa]ra\w*|comando|inf\w*|art\w*|cav\w*|eng\w*|general|miliciano|graduado)$", re.I)
_TREATMENT = r"(?:Sr\.?ª?|Dr\.?ª?|Dra\.?|Eng\.?[ºª]?|Senhora?|Lic\.?)\s+"
_NEXT_WORD = re.compile(rf"\s+(?:d[aeo]s?\s+)?((?:[{_UP}][{_LOW}]+|[{_UP}]{{3,}}))(?!\w)")


def _title(word: str) -> str:
    return "-".join(part[:1].upper() + part[1:].lower() for part in word.split("-"))


def _content(name: str) -> list[str]:
    """As palavras de um nome sem partículas nem iniciais, com a maiúscula só no início."""
    return [_title(word) for word in name.split() if len(word.rstrip(".")) > 1 and not re.fullmatch(_LINK, word)]


def key(name: str) -> str:
    return " ".join(_content(re.sub(r"(?<=\.)(?=\S)", " ", name)))


@dataclass
class Vocabulary:
    """Palavras que não são nomes de pessoas (`config/palavras-*.txt`), para não cortar «Assembleia Municipal».

    `words` são as que se escrevem com minúscula; `places`, as que só aparecem com maiúscula (siglas, terras, marcas).
    Uma destas não começa um nome, mas pode acabá-lo: há apelidos raros entre elas."""

    words: set[str] = field(default_factory=set)
    places: set[str] = field(default_factory=set)

    @classmethod
    def load(cls, words, places) -> Vocabulary:
        def read(path) -> set[str]:
            return {line.strip().lower() for line in path.read_text(encoding="utf-8").splitlines() if line.strip() and line[0] != "#"}

        return cls(read(words), read(places))

    def is_name(self, word: str) -> bool:
        return comum.is_first_name(word) or word in comum.SURNAMES

    def is_plain(self, word: str, *, first: bool = False) -> bool:
        if word in comum._NOT_NAME or any(part in comum._NOT_NAME for part in word.split("-")):
            return True
        return not self.is_name(word) and (word.lower() in self.words or (first and word.lower() in self.places))


@dataclass(frozen=True)
class Mention:
    start: int
    end: int
    name: str


def mentions(text: str, vocabulary: Vocabulary, entities: Iterable[tuple[int, int, str]] = ()) -> list[Mention]:
    """As sequências com forma de nome de pessoa. Com `entities` (spaCy), também os nomes que não estão nas listas."""
    spans = [(start, end) for start, end, _ in entities]
    found = []
    listed = -1  # onde acaba o último nome de uma lista de particulares («os guardas Fulano e Sicrano»)
    for match in _SEQUENCE.finditer(text):
        words = [(m.start() + match.start(), m.end() + match.start(), m.group(0)) for m in re.finditer(r"[^\s.]+\.?", match.group(0))]
        words = [item for item in words if item[2] != "."]
        # Parte-se a sequência nas palavras que não são de nome («Senhor Deputado Fulano de Tal», «Fulano Vem») e no «e»
        # que junta duas pessoas («Pires de Lima e Antunes Varela»).
        group: list[tuple[int, int, str]] = []
        for i, item in enumerate([*words, None]):
            size = sum(1 for _, _, word in group if not re.fullmatch(_LINK, word))
            if item is not None:
                word, link = item[2], bool(re.fullmatch(_LINK, item[2]))
                rest = [w for _, _, w in words[i + 1 :] if not re.fullmatch(_LINK, w)]
                two_people = word in ("e", "E") and size >= 2 and len(rest) >= 2
                # «Maria Manuela Flores Ferreira»: uma palavra comum no meio de um nome é um apelido.
                inside = size >= 1 and bool(rest) and vocabulary.is_name(_title(rest[0])) and _title(word) not in comum._NOT_NAME
                if not two_people and (group if link else inside or not vocabulary.is_plain(_title(word), first=not group)):
                    group.append(item)
                    continue
            while group and re.fullmatch(_LINK, group[-1][2]):
                group.pop()
            content = [_title(word) for _, _, word in group if len(word.rstrip(".")) > 1 and not re.fullmatch(_LINK, word)]
            if content and size >= 2:
                start, end = group[0][0], group[-1][1]
                known = any(vocabulary.is_name(word) for word in content)
                seen = any(s < end and e > start for s, e in spans)
                # «Adoeceu Joaquim Mendonça»: o verbo do início da frase não é do nome.
                if size >= 3 and re.search(r"(?:^|[.!?:;»”\"\n])\s*$", text[max(0, start - 5) : start]):
                    if not vocabulary.is_name(content[0]) and len(content) > 1 and content[1] in comum.FIRST_NAMES:
                        start = group[1][0]
                role = _PRIVATE_BEFORE.search(text[max(0, start - 60) : start])
                role = role or (0 <= listed < start and re.fullmatch(r"\s*(?:[,;]|\be\b)\s*(?:\be\s+)?", text[listed:start]))
                listed = end if role else listed
                if (known or seen or role) and not all(comum._PSEUDO.fullmatch(word) for _, _, word in group):
                    found.append(Mention(start, end, text[start:end]))
            group = []
    return found


def _in_bibliography(text: str, mention: Mention) -> bool:
    """Se o nome está numa nota de rodapé que cita obras («[12] Cfr. FULANO, Título, Almedina, 1999, pág. 3»)."""
    start = text.rfind("\n", 0, mention.start) + 1
    end = text.find("\n", mention.end)
    line = text[start : end if end >= 0 else len(text)]
    return bool(_NOTE.match(line) and _BIBLIOGRAPHY.search(line))


def _context(text: str, mention: Mention) -> str:
    """«privado», «publico» ou «» (sem prova) para uma ocorrência."""
    before, after = text[max(0, mention.start - 60) : mention.start], re.sub(r"^\d{1,3}(?=\W)", "", text[mention.end : mention.end + 320])
    if _THING.match(mention.name) or _THING_BEFORE.search(before) or _COMPANY_AFTER.search(after):
        return "coisa"
    if _PRIVATE_BEFORE.search(before):
        return "privado"
    if _OFFICE_BEFORE.search(before) or _OFFICE_AFTER.match(after) or _MP_AFTER.search(after) or _SIGNATURE_AFTER.search(after):
        return "publico"
    if _CITED_AFTER.search(after) or _WORK_AFTER.search(after) or _CITED_BEFORE.search(before) or _in_bibliography(text, mention):
        return "publico"
    return ""


def _contexts(text: str, found: list[Mention]) -> list[str]:
    contexts = [_context(text, mention) for mention in found]
    # «FULANO e SICRANO, Direito…», «Fulano/Sicrano»: o coautor de um autor citado também é citado.
    for order in (range(len(found) - 1), range(len(found) - 2, -1, -1)):
        for i in order:
            joined = re.fullmatch(r"\s*(?:/|,|;|\be\b|&|et|[-–])\s*", text[found[i].end : found[i + 1].start])
            if joined and "publico" in (contexts[i], contexts[i + 1]):
                for j in (i, i + 1):
                    contexts[j] = contexts[j] or "publico"
    # «os guardas Fulano e Sicrano», «requerentes: Fulano; Sicrano; ...»: o papel é de todos os da lista.
    for i in range(len(found) - 1):
        if contexts[i] == "privado" and not contexts[i + 1]:
            if re.fullmatch(r"[\s\d,;.ºª)(–-]*(?:\be\b)?\s*", text[found[i].end : found[i + 1].start]):
                contexts[i + 1] = "privado"
    return contexts


def cited_names(text: str, found: list[Mention]) -> tuple[set[str], set[str]]:
    """Os nomes com prova de serem públicos neste texto e os que aparecem com um papel de particular."""
    contexts = _contexts(text, found)
    # O nome de uma rua ou de uma empresa («coisa») fica onde está, mas não prova que a pessoa seja pública.
    public = {key(m.name) for m, c in zip(found, contexts, strict=True) if c == "publico"}
    private = {key(m.name) for m, c in zip(found, contexts, strict=True) if c == "privado"}
    return public, private


def _is_surname_of(short: str, full: str) -> bool:
    """O nome inteiro, ou só os apelidos do fim: «Gomes Canotilho», mas não «José Canotilho», que pode ser outra pessoa."""
    a, b = short.split(), full.split()
    return a == b or (len(a) >= 2 and b[-len(a) :] == a and a[0] not in comum.FIRST_NAMES)


def officials_of(record: dict) -> set[str]:
    """O relator e os votantes de um parecer. `votantes` alterna o nome com a linha «Votou em conformidade»."""
    lines = [record.get("relator") or "", *(record.get("votantes") or "").split("\n")]
    names = {key(line) for line in lines if not re.match(r"\s*(?:vot|declar|vencid)", line, re.I)}
    return {name for name in names if len(name.split()) >= 2}


def _same_person(short: str, full: str) -> bool:
    """«Gomes Canotilho» e «Canotilho» são de «José Joaquim Gomes Canotilho»: acabam no mesmo apelido e cabem nele."""
    a, b = short.split(), full.split()
    return bool(a) and bool(b) and a[-1] == b[-1] and set(a) <= set(b)


def public_across(documents: Iterable[tuple[set[str], set[str]]], officials: set[str], *, minimum: int = 2) -> set[str]:
    """Os nomes citados em `minimum` pareceres ou mais, e os relatores e votantes. `documents` vem de `cited_names`."""
    counts: Counter[str] = Counter()
    for public, private in documents:
        counts.update(public - private)
    names = {name for name, count in counts.items() if count >= minimum and len(name.split()) >= 2}
    return names | officials


def _whole_name(text: str, end: int) -> int:
    while (more := _NEXT_WORD.match(text, end)) and _title(more.group(1)) not in comum._NOT_NAME:
        end = more.end()
    return end


def clean(
    text: str | None,
    *,
    vocabulary: Vocabulary,
    public: set[str],
    officials: set[str],
    entities: Iterable[tuple[int, int, str]] = (),
    signers: set[str] = frozenset(),
) -> tuple[str | None, list[tuple[str, str]]]:
    """O texto sem os particulares e a lista (tipo, o que se tirou). `signers` são os magistrados deste parecer."""
    if not text:
        return text, []
    found = mentions(text, vocabulary, entities)
    contexts = _contexts(text, found)
    here, private = cited_names(text, found)
    elsewhere: dict[str, list[str]] = {}
    for name in public | officials:
        elsewhere.setdefault(name.split()[-1], []).append(name)

    def is_public(name: str) -> bool:
        if not name:
            return False
        if name in officials or any(_same_person(name, other) for other in signers):
            return True
        if any(_same_person(name, other) or _same_person(other, name) for other in private):
            return False
        # Neste texto basta parecer-se com um nome citado; de outros pareceres tem de ser o mesmo nome.
        if any(_same_person(name, other) or (len(other.split()) >= 2 and _same_person(other, name)) for other in here):
            return True
        return any(_is_surname_of(name, other) for other in elsewhere.get(name.split()[-1], []))

    cuts: list[tuple[int, int, str]] = []
    people: list[tuple[list[str], bool]] = []  # o nome e se vinha com um papel de particular
    kept_words: set[str] = set()
    for mention, context in zip(found, contexts, strict=True):
        name = key(mention.name)
        if context == "coisa":
            continue
        if is_public(name):
            kept_words.update(name.split())
        else:
            # O que vem colado a seguir e tem maiúscula é ainda do nome («João António Temporão Pais»).
            end = mention.end
            end = _whole_name(text, end)
            cuts.append((mention.start, end, "nome"))
            people.append((key(text[mention.start : end]).split(), name in private))
    for match in _RANK_SURNAME.finditer(text):
        word = _title(match.group("name"))
        if _RANK_WORD.match(word):
            continue
        if vocabulary.is_name(word) or (not vocabulary.is_plain(word) and word.lower() not in text):
            end = _whole_name(text, match.end("name"))
            cuts.append((match.start("name"), end, "posto"))
            people.append((key(text[match.start("name") : end]).split(), True))
    for match in _RANK_INITIALS.finditer(text):
        if re.sub(r"\W", "", match.group("name")) not in _MILITARY_ACRONYMS:
            cuts.append((*match.span("name"), "iniciais"))
    cuts.extend((*match.span("name"), "numero") for match in _RANK_NUMBER.finditer(text))
    for match in _BESIDE_CUT.finditer(text):
        group = "after" if match.group("after") else "before"
        word = _title(match.group(group))
        if vocabulary.is_name(word) and not vocabulary.is_plain(word) and word.lower() not in vocabulary.words | vocabulary.places and word not in kept_words:
            cuts.append((*match.span(group), "resto"))
    # O apelido solto de quem se cortou («o Vitorino», «Nóbrega»), se não for também o de um autor citado no texto.
    # Sem um papel de particular, só a seguir a um tratamento: «Costa» também é a do Estoril.
    for surname in {person[-1] for person, _ in people if person} - kept_words:
        if vocabulary.is_plain(surname) or (surname.lower() in vocabulary.words and surname.lower() in text):
            continue
        before = "" if any(certain and person and person[-1] == surname for person, certain in people) else _TREATMENT
        pattern = rf"(?<!\w){before}(?P<name>{surname}|{surname.upper()})(?!\w)"
        cuts.extend((*match.span("name"), "apelido") for match in re.finditer(pattern, text))
    pieces, removed, position = [], [], 0
    for start, end, kind in sorted(cuts, key=lambda cut: (cut[0], -cut[1])):
        if start < position:
            continue
        pieces += [text[position:start], CUT]
        removed.append((kind, text[start:end]))
        position = end
    text = "".join([*pieces, text[position:]])
    # «residente no País» é uma condição da lei, não uma morada.
    text, identifiers = comum.remove_identifiers(re.sub(r"\bPaís\b", _COUNTRY_MARK, text))
    # Uma morada que se cortou não pode ficar escrita de outra forma mais à frente.
    streets = {m.group("name") for kind, value in identifiers if kind in ("morada", "residencia") for m in [_STREET.search(value)] if m}
    for street in streets:
        text, count = re.subn(rf"\b{re.escape(street)}(?!\w)(?:,?\s*(?:n\.?\s?[ºo°]\.?\s*)?\d+[\w.ºª-]*)?", CUT, text)
        identifiers += [("morada", street)] * count
    return text.replace(_COUNTRY_MARK, "País"), removed + [(kind, value.replace(_COUNTRY_MARK, "País")) for kind, value in identifiers]
