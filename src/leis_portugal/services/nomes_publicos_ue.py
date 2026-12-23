"""Segunda passagem nas traduções dos tribunais da UE: corta-se todo o nome que não se prove ser público.

A primeira passagem (`anonimizacao_tjue`) corta o que reconhece como pessoa. Esta faz a pergunta ao contrário: cada palavra com
maiúscula tem de se provar pública (palavra comum, membro do tribunal, instituição, firma, país, terra ou nome revisto em
config/nomes-publicos-ue.txt). A que não se prova fica reduzida à inicial. Na dúvida corta-se: alguns nomes públicos perdem-se.
"""

from __future__ import annotations

import re
from bisect import bisect_right
from collections.abc import Collection, Iterable, Mapping

from leis_portugal.services import anonimizacao_tjue as base


_ANY, _HY = base._ANY, base._HY
_WORD = re.compile(rf"(?<![\w.]){_ANY}(?!\.\.\.)")
_BREAK = re.compile(r"[,;()\[\]\n«»“”\"/–—:]|(?<=[a-zà-ÿ\d])\. | (?:contra|v|c\.) ")
_LEGAL_FORM = re.compile(
    r"(?<!\w)(?:S\.?A\.?S?|S\.?p\.?A|S\.?[rR]\.?[lL]|S\.a\.s|s\.?n\.?c|S\.?N\.?C|GmbH|mbH|Ltd|Limited|Inc|Corp|Corporation|AG|KG|KGaA|OHG|plc|PLC|BV|NV|N\.V|B\.V|VOF|SARL|Sàrl|SPRL|BVBA|"
    r"ASBL|Lda|Co|Cie|A/S|ApS|AB|Oyj?|LLC|LLP|SL|S\.L|SE|e\.V|eV|EOOD|OOD|EAD|AD|AE|d\.o\.o|d\.d|s\.\s?r\.\s?o|a\.s|sp\.|z o\.o|Kft|Zrt|Nyrt|UAB|SIA|OÜ|GIE|GbR|eG)(?!\w)|&"
)
# Palavras de instituição que podem estar na mesma frase que uma pessoa: só provam que é firma as outras de `_ORG`.
_INSTITUTION = re.compile(
    r"(?i)(?:comiss|conselh|parlament|tribuna|estad|rep[uú]b|reino|minist|governo|uni[aã]o|grão|secret|direc|direz|servi|instit|procur|produ|import|export|industr|p[uú]blic|provin|regi|agr|"
    r"administra|autori|autor|energ|electr|internac|comuni|departam|univers|land$|kingdom|council|commission|state|court|cour$|hof$|line$|schule$|sons$|partid|parti|party|bund$|casa$|"
    r"hospital|inspe|farm|office|europ|ordem|sport|centro|center|air$|club)"
)
_FIRM_BEFORE = re.compile(r"&|(?:^|\W)(?:[Ff]irma|sociedade|Société|empresa|navio|marca|grupo|produto|medicamento|programa|projeto)\W*(?:[\w.'’-]+ ){0,3}$")
_PLACE_BEFORE = re.compile(
    r"\b(?:com sede(?: social)?(?: estatutária)? (?:em|no|na)|sediad[ao]s? em|[Ee]m|[Nn][ao]s?|(?:munic[ií]pios?|cidades?|comunas?|regi(?:ão|ões)|províncias?|distritos?|portos?|"
    r"aglomeraç(?:ão|ões)|aterros?|ilhas?|localidades?|lagos?|rios?|baías?|estuários?|tribuna(?:l|is)|foro|aeroportos?|universidades?|bacias?|zonas?|vales?|parques?|estaç(?:ão|ões)|sítios?|"
    r"águas|concelhos?|costa|departamentos?|condados?|Land|refinaria|central|fábrica|círculo|serviço|estância|alfândega)(?: \([^)]*\))?(?: \w+)? d[aeo]s?) (?:\w+ )?$"
)
_FOREIGN_WORD = re.compile(
    r"\w{4,}(?:gesetz(?:es|buch)?|ordnung|gerichts?(?:hof|hofs|hofes)?|besluit|wetboek|steuer|produkten|wet|abgaben?|monopol|versicherung|kasse|rechte?|schaft|ung|ungen|heit|keit|raad|"
    r"rechtbank|commissie|regeling|verordening|voorziening|verzekering|domstol|styrelsen|loven|lagen|laki|asetus|oikeus|törvény|bíróság)"
)
_AFTER_INITIAL = re.compile(rf"(?<!\w)[{base._U}]\.\.\.{base._GAP}$")
# Duas iniciais, uma só numa enumeração de nomes, ou «M.» («Monsieur»). As alíneas («A. Tapetes») não contam.
_AFTER_INITIALS = re.compile(
    rf"(?:(?:^|[,;(\n]{base._GAP}?|\be{base._GAP})[{base._U}]\.{base._GAP}?[{base._U}]\.|(?:,|\b(?:e|et|and|Dr\.)){base._GAP}(?![IVX]\.)[{base._U}]\.|(?<![\w.])M\.){base._GAP}$"
)
_AFTER_TITLE = re.compile(
    rf"\b(?:[SD]r(?:\.ª|\.as|a\.|as\.|s\.|\.)|Prof\.|[Ss]enhora?|[Pp]rofessora?|[Vv]iúva|[Tt]estemunha|Barão|Baronesa|Monsieur|Madame|M(?:lle|me|rs?|iss|s)\.?|Herrn?|Frau|Sir|Lady)\s+"
    rf"(?:{base._PART}\s+)*$"
)
# «o gerente Fulano Beltrano», mesmo que Beltrano também seja uma firma.
_ROLE = re.compile(
    rf"\b(?:gerente|diretora?|administradora?|sóci[oa]|empregad[oa]|funcionári[oa]|agente|perito|inspetora?|engenheir[oa]|mandatári[oa]|proprietári[oa]|médic[oa]|trabalhadora?)\s+({base._ANY})\s+$"
)
_TRADE = re.compile(r"\b(?:grossista|retalhista|comerciante|revendedora?|agricultora?)(?: \w+ad[oa])?\s+$")
_HOME_AFTER_CUT = re.compile(r"\b(?:residentes?|domiciliad[oa]s?) (?:em|no|na) \.\.\., $")
_NOT_A_PLACE = {"Estado", "Estados", "Estado-Membro", "Estados-Membros", "Comunidade", "União", "Direito", "Tribunal", "Comissão", "Inglaterra", "Escócia"}
# «nasceu em 1922 em Fulanópolis», «vivia com a mãe em Fulanópolis»: a terra onde alguém nasceu ou vive sai; o país fica.
_LIVED = re.compile(
    rf"(?P<label>\b(?:nasceu|nascid[oa]s?|resid(?:em?|iam?|iu|iram)|viv(?:em?|iam?|eu|eram)|moravam?)(?: (?!entrada )(?:[{base._L}]+|\d{{4}})){{0,5}}? em (?!vigor )(?:[{base._L}]+ d[aeo] )?)"
    rf"(?!(?:Janeiro|Fevereiro|Março|Abril|Maio|Junho|Julho|Agosto|Setembro|Outubro|Novembro|Dezembro)\b|[{base._U}]{{4}})"
    rf"(?P<place>(?:Ste?\. ?)?{_ANY}(?:[ \-‑/](?:(?:{base._PART}|sur|am|an|bei|lez|lès)[ \-‑])*{_ANY})*)"
)
# «no escritório de A... B..., 84, Grand-Rue»: a morada do escritório de um advogado sai, mesmo quando a rua é um nome público.
_LAWYERS_OFFICE = re.compile(
    r"(?P<label>\b(?:[Ee]scritórios?|[Gg]abinete|[Dd]omicílio escolhido|[Aa]dvogad[oa]s?|avocat[\w-]*)\b(?!-geral)[^;\n]{0,130}?[ ,])"
    r"(?P<place>(?:\d{1,3}(?:[ /]?(?:bis|IV|[A-Za-z]|\d)\b)*,? )?"
    r"(?:Centre Louvigny|[Gg]rande?[-‑ '’]*[Rr]ue|[Cc][oô]te[-‑ ]d['’ ]*Eich|Val[-‑ ](?:Sainte|Ste)[-‑ ]Croix|(?:rue|bd\.|[Bb]oulevard|[Aa]venue|place|allée|viale|cours|quai|route)(?= (?:d[aeu]s? (?:la |l['’] ?)?|[dl]['’])?[A-ZÀ-Þ\d]))"
    r"(?:(?! ou )[^,;:()\n]){0,45}+)(?! ou )"
)
_SURNAME_PART = re.compile(rf"{base._GAP}(?:d[aei]l(?:la|lo)?|v[ao]n|de la){base._GAP}")
# O nome de um processo citado: «Fulano v Beltrano», «processo 12/75, Fulano», «Fulano/Hauptzollamt».
_CASE_BEFORE = re.compile(
    rf"(?:\sv\s+|\b(?:[Pp]rocessos?|[Aa]córdãos?|[Dd]espachos?)\s+|\b[Pp]rocessos?\s(?:[^\n.;()«»/]{{0,20}}\s)?(?:[CTF][-‑])?\d{{1,4}}/\d\d(?:\d\d)?\s?(?:P\s?)?[,(:]\s?)(?:{base._PART}\s+)*$"
)
_CASE_AFTER = re.compile(r",?\sv\s+[A-Z]|/(?:Hauptzollamt|Finanzamt|Bundes|Landes|Inspecteur|Minist|Procureur|Hoofdproduktschap|Produktschap)")
_OFFICE = re.compile(r"(?i:ju[ií]z|advogad[oa][-‑]geral|president|relator|secretári|escrivã|chanceler)")
_INITIAL = re.compile(rf"(?<!\w)([{base._U}])[{base._L}]{{0,2}}\.(?:[ \-‑]?[{base._U}][{base._L}]{{0,2}}\.)*{base._GAP}?(?:{base._PART}{base._GAP})*$")
# «as conclusões do advogado-geral Kokottin», e o cabeçalho das conclusões, com o nome na linha a seguir.
_ADVOCATE = re.compile(
    rf"(?i:advogad[oa]s?[\s#]*[-‑–]?[\s#]*gera(?:l|is))[\s#]*(?:(?i:sir|sr\.|sra\.|sr\.ª)[\s#]*)?(?:(?:{base._ANY}|{base._PART}|[{base._U}]\.)[\s]+){{0,3}}$"
)
_VERB = re.compile(r"\w{3,}(?:[aei](?:rei|reis|remos|ríamos)|[aei]stes|[áéí]mos|[aeo]mos)(?:-\w+)*|\w{3,}-(?:me|nos|vos|lhes?|l?[oa]s?|se)")
_CASE_AGAINST = re.compile(r"/(?:Comissão|Conselho|Parlamento|Tribunal|Alta Autoridade|IHMI|EUIPO|BCE|SEAE)")


class PublicNames:
    """O que prova que uma palavra com maiúscula é pública."""

    def __init__(
        self, lexicon: base.Lexicon, reviewed: Iterable[str], places: Collection[str], lowercase: Mapping[str, int], private: Mapping[str, Collection[str]] | None = None
    ) -> None:
        reviewed = set(reviewed)
        self.private = private or {}
        self.lexicon, self.lowercase = lexicon, lowercase
        self.reviewed = {name for name in reviewed if re.fullmatch(r"[\w\-‑'’]+", name)}
        phrases = sorted(reviewed - self.reviewed, key=len, reverse=True)
        self.phrases = re.compile(rf"(?<!\w)(?:{'|'.join(map(re.escape, phrases))})(?!\w)") if phrases else None
        self.places = set(places)
        self.surnames = lexicon.known_surnames | lexicon.surnames
        self.firms = {word for name in lexicon.company_names for word in name.split()} | lexicon.company_leads
        self.officers: dict[str, set[str]] = {}
        for name, letters in lexicon.officers.items():
            for word in [name, *name.split()]:
                if letters:
                    self.officers.setdefault(word, set()).update(letters)
        self._memo: dict[str, str] = {}

    def is_surname(self, word: str) -> bool:
        return any(base.key(part) in self.surnames for part in (word, *re.split(rf"[{_HY}]", word)) if len(part) > 2)

    def proof(self, word: str) -> str:
        """Porque é que a palavra, sozinha, é pública; vazio se nada o prova."""
        if word not in self._memo:
            self._memo[word] = self._proof(word)
        return self._memo[word]

    def _proof(self, word: str) -> str:
        if word in self.reviewed or word.isupper() and len(word) <= 5:
            return "revisto"
        plain = word.capitalize() if word.isupper() else word
        if plain in base._COUNTRIES or plain in base._CITIES or re.match(rf"{base._STATES}\w*$", plain):
            return "país"
        # Uma palavra pouco usada que também é apelido só passa por comum se estiver na lista revista.
        rare_surname = base.key(plain) in self.surnames and self.lowercase.get(plain.lower(), 0) < 100
        if not rare_surname and (self.lexicon.common(plain) or self.lowercase.get(plain.lower(), 0) >= 2):
            return "comum"
        if base.key(plain) in self.officers:
            return "membro"
        if base._ORG.fullmatch(plain) or plain in base._PROFESSIONS or _FOREIGN_WORD.fullmatch(plain):
            return "instituição"
        if not self.is_surname(plain):
            if _VERB.fullmatch(plain):
                return "comum"
            if plain in self.places:
                return "terra"
            if base.key(plain) in self.firms:
                return "firma"
            if self.lexicon.vocabulary.get(plain.lower(), 0) >= 3:
                return "comum"
        parts = re.split(rf"[{_HY}]", plain)
        if len(parts) > 1 and all(len(part) < 3 or part.islower() or self.proof(part) not in ("", "membro") for part in parts):
            return "composta"
        return ""

    def _officer_here(self, text: str, match: re.Match[str]) -> bool:
        """Se o apelido de um membro do tribunal está aqui como tal, e não a dar nome a um processo."""
        if _CASE_AGAINST.match(text, match.end()):
            return False
        before = _INITIAL.search(text[max(0, match.start() - 40) : match.start()])
        if before and before.group(1) in self.officers[base.key(match.group(0))]:
            return True
        if _OFFICE.search(text[max(0, match.start() - 90) : match.end() + 40]):
            return True
        # As assinaturas são apelidos seguidos («Kokottin\n\nvon Lenaertsen»): ao lado deste está o de outro membro, ou a leitura em audiência.
        before, after = text[max(0, match.start() - 50) : match.start()], text[match.end() : match.end() + 90]
        near = [re.search(rf"({_ANY})\s+(?:{base._PART}\s+)*$", before), re.match(rf"\s+(?:{base._PART}\s+)*({_ANY})", after)]
        return "\nProferido em audiência" in after or any(found and base.key(found.group(1)) in self.officers for found in near)

    def _context(self, text: str, match: re.Match[str], parts: list[tuple[int, int]], index: int) -> str:
        start, end = parts[index]
        part = text[start:end]
        if text[max(0, start - 1) : start] in ("«", "“", '"') and len(part) < 80:
            return "aspas"
        after = text[match.end() : min(end + 18, match.end() + 90)]
        if (legal := _LEGAL_FORM.search(after)) and not re.search(r"\n| e |\.\.\.", after[: legal.start()]):
            return "firma"
        if _FIRM_BEFORE.search(text[max(0, match.start() - 60) : match.start()]):
            return "firma"
        if "..." not in part and any(not _INSTITUTION.match(word) and not re.fullmatch(r"[\d/]", word) for word in base._ORG.findall(part)):
            return "firma"
        if _PLACE_BEFORE.search(text[max(0, match.start() - 60) : match.start()]):
            return "terra"
        if len(part) < 45 and "..." not in part and self._in_place_list(text, parts, index):
            return "terra"
        return ""

    def _in_place_list(self, text: str, parts: list[tuple[int, int]], index: int) -> bool:
        def places(first: int, last: int) -> tuple[int, int, bool]:
            around = [text[slice(*parts[i])] for i in range(max(0, first), min(len(parts), last + 1)) if i != index]
            return sum(any(word in self.places for word in re.findall(_ANY, part)) for part in around), len(around), all(len(part) < 60 for part in around)

        if places(index - 3, index + 3)[0] >= 2:
            return True
        count, total, short = places(index - 10, index + 10)
        return total >= 14 and short and count >= 5

    def unproven(self, text: str, celex: str) -> list[tuple[int, int]]:
        """Onde estão os nomes que nada prova serem públicos."""
        breaks = list(_BREAK.finditer(text))
        starts = [0, *(found.end() for found in breaks)]
        parts = list(zip(starts, [*(found.start() for found in breaks), len(text)], strict=True))
        kept = [found.span() for found in self.phrases.finditer(text)] if self.phrases else []
        case = base.case_key(celex)
        own_firms = {word for name in self.lexicon.companies.get(case, ()) for word in base._tokens(name)} if case else set()
        weak, elsewhere = [], set()
        named: set[str] = set()  # apelidos que também são palavras, vistos a seguir a um nome próprio ou a uma inicial cortada
        for match in _WORD.finditer(text):
            word = match.group(0)
            if len(word) < 3 or word in ("Del", "Los", "Las", "Van", "Von", "Der") or any(start <= match.start() < end for start, end in kept):
                continue
            if _ADVOCATE.search(text[max(0, match.start() - 70) : match.start()]):
                continue
            proof = self.proof(word)
            # Depois de uma inicial cortada («A... Schule»), uma palavra que também é apelido não se prova pela lista.
            before = text[max(0, match.start() - 60) : match.start()]
            rare = self.lowercase.get(word.lower(), 0) < 100
            role = _ROLE.search(before)
            # Mesmo uma palavra da lista revista é apelido depois de uma inicial cortada, e «Luxemburgo-Vilalonga» é uma morada.
            follows = (
                proof == "revisto" and self.is_surname(word) and rare and not word.isupper() and bool(_AFTER_INITIAL.search(before))
                or role is not None and self.is_surname(word)
                or proof == "composta" and bool(_HOME_AFTER_CUT.search(before))
                or proof not in ("", "país", "instituição") and rare and bool(weak) and weak[-1][1] and _SURNAME_PART.fullmatch(text[weak[-1][0].end() : match.start()]) is not None
            ) or proof not in ("", "revisto", "país", "instituição") and (
                self.is_surname(word) and bool(_AFTER_INITIAL.search(before))
                or proof == "comum" and rare and base.key(word) not in self.officers and bool(_AFTER_INITIALS.search(before[-12:]))
                or rare and bool(_AFTER_TITLE.search(before[-25:]))
                or proof != "firma" and rare and bool(_TRADE.search(before))
                or proof in ("comum", "terra")
                and rare
                and bool(_CASE_BEFORE.search(before) or _CASE_AFTER.match(text, match.end()))
                or bool(weak) and re.fullmatch(base._GAP, text[weak[-1][0].end() : match.start()]) is not None and self.lexicon.is_first(weak[-1][0].group(0))
            )
            if proof == "membro":
                if self._officer_here(text, match):
                    continue
            elif not follows and (proof or word in own_firms):
                continue
            context = self._context(text, match, parts, bisect_right(starts, match.start()) - 1)
            if follows and context != "firma":
                context = ""
            if context == "firma" or context and not self.is_surname(word):
                elsewhere.add(word)
            if not context:
                weak.append((match, follows))
                if follows:
                    named.add(word)
        spans = {match.span() for match, follows in weak if follows or match.group(0) not in elsewhere}
        return sorted(spans | {match.span() for match in _WORD.finditer(text) if match.group(0) in named})

    def read_as_private(self, text: str, celex: str) -> list[tuple[int, int]]:
        """Onde estão os particulares encontrados à mão, que se cortam sem olhar a provas."""
        names = {*self.private.get("*", ()), *self.private.get(celex, ())}
        return [match.span() for match in _WORD.finditer(text) if match.group(0) in names]

    def clean(self, text: str, celex: str) -> tuple[str, list[base.Change]]:
        changes, pieces, last = [], [], 0
        for start, end in sorted({*self.unproven(text, celex), *self.read_as_private(text, celex)}):
            change = base.Change("por provar", text[start:end], base.initials(text[start:end]))
            changes.append(change)
            pieces += [text[last:start], change.replacement]
            last = end

        def home(match: re.Match[str]) -> str:
            place = match.group("place")
            if base._is_country(place) or not set(base._tokens(place)).isdisjoint(_NOT_A_PLACE):
                return match.group(0)
            changes.append(base.Change("residência", place, "..."))
            return match.group("label") + "..."

        def office(match: re.Match[str]) -> str:
            changes.append(base.Change("morada", match.group("place"), "..."))
            return match.group("label") + "..."

        text = _LIVED.sub(home, "".join([*pieces, text[last:]]))
        while (cut := _LAWYERS_OFFICE.sub(office, text)) != text:  # a mesma morada pode ter duas partes: «Centre Louvigny, rue Philippe-II»
            text = cut
        return text, changes


def read_private(text: str) -> dict[str, set[str]]:
    """Lista de particulares, uma linha «celex<tab>palavra»; com «*» em vez do celex, a palavra corta-se em todos os documentos."""
    found: dict[str, set[str]] = {}
    for line in text.splitlines():
        if line.strip() and not line.startswith("#"):
            celex, _, word = line.strip().partition("\t")
            if not word:
                raise ValueError("Lista de particulares: cada linha tem de ser «celex<tab>palavra».")
            found.setdefault(celex, set()).add(word)
    return found


def read_list(text: str) -> set[str]:
    return {line.strip() for line in text.splitlines() if line.strip() and not line.startswith("#")}
