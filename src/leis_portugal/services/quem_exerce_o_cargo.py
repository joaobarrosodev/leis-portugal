"""Quem assina um ato ou exerce um cargo: o nome fica, porque age pela entidade e não por si.

As outras regras (`atos_com_pessoas`) leem o texto que `without_office_holders` devolve, com esses nomes tapados. Em caso de dúvida
o nome não se tapa, e portanto corta-se: quem é nomeado, exonerado ou aposentado ainda não exerce, ou já não exerce."""

from __future__ import annotations

import re


_CAP = r"(?:[A-ZÀ-Þd]['’])?[A-ZÀ-ÖØ-Þ][a-zß-öø-ÿ]+(?:[A-ZÀ-ÖØ-Þ][a-zß-öø-ÿ]+)*(?:['’-][A-Za-zÀ-ÿ]+)*"
_UP = r"(?:[DN]['’][ ]?)?[A-ZÀ-ÖØ-Þ]{2,}(?:['’-][A-ZÀ-Þ]+)*"
_LINK = r"(?:d[aeo]s?|del|della|di|e|y|van|von|der|la|el|D[AEO]S?|E|Y)"

# --- quem assina -----------------------------------------------------------------------------------------------------

_OFFICE = (
    r"(?:Vice[- ]|Sub|Pr[óo][- ]|Co|[Pp]rimeir[oa][- ]|[Ss]egund[oa][- ]|[12]\.[ºª]\s)?(?:[Pp]resident[ea]|[Dd]iret?c?tora?|[Dd]irec[çt][ãa]o|[Ss]ecret[áa]ri[oa]|[Mm]inistr[oa]|[Rr]eitora?|[Cc]hefe|"
    r"[Vv]ereadora?|[Vv]ogal|[Vv]ogais|[Aa]dministradora?|[Cc]onselh(?:o|eir[oa])|[Cc]oordenadora?|[Cc]omandante|[Ii]nspet?c?tora?|"
    r"[Pp]rovedora?|[Pp]rocuradora?|[Gg]overnadora?|[Rr]epresentante|[Bb]aston[áa]ri[oa]|[Ss]uperintendente|[Ss]ubdiretora?|[Dd]ecan[oa]|Almirante\s+(?:Autoridade|Chefe)|General\s+Chefe)"
)
_DATE = r"(?:\d{1,2}(?:\.?[ºo°])?\s+de\s+[A-Za-zçÇ]+\s+de\s+\d{4}|\d{1,2}[-/.]\d{1,2}[-/.]\d{4}|\d{4}[-/.]\d{1,2}[-/.]\d{1,2})"
_SIGNER = re.compile(
    rf"[-–—―]\s*(?:(?:Por|Em)\s[^,.]{{3,60}},\s*)?(?:Pel)?(?:[OA]s?|[oa]s?)\s+{_OFFICE}\b(?:[^.;:«»|]|\b[A-Z]\.)*?,\s*(?:em\s+(?:substitui[çc][ãa]o|suplência|regime\s+de\s+substitui[çc][ãa]o),?\s*)?"
    rf"\(?(?:(?:Dra?|Eng|Prof|Doutora?|Professora?|Arq|Lic)\.?[ªºa]?\s+)*(?P<name>(?:[A-ZÀ-Þ]\.\s+)?{_CAP}(?:\s+(?:{_LINK}\s+)?(?:{_CAP}|[A-ZÀ-Þ]\.))*)"
    r"(?=\s*(?:\.|,\s*(?:(?:Tenente-|Major-|Brigadeiro-|Vice-|Contra-)?(?:General|[Aa]lmirante)|Coronel|Comodoro)\.|,\s*(?:Dra?|Eng|Prof|Arq|Lic)\.?|,\s*[A-Z]{3,5}(?:\s[A-Z]{2,5})?\.|,\s*[a-z][^.;:«»|]{0,80}\.|\)|\(|$|\s[-–—]\s))"
)
_SIGNATURE_LINE = re.compile(rf"^\W{{0,3}}(?:[A-ZÀ-Þ][\w\s]{{2,40}},\s*)?(?:Assinad[oa]\s+em\s+|Em\s+)?{_DATE}\s*\.?\s*[-–—―]")

# A data e o cargo a meio de uma linha comprida, no fim do ato: «… 6 de maio de 2004. - O Presidente, Ana Costa.»
_SIGNATURE_INSIDE = re.compile(rf"{_DATE}\s*\.?\s*[-–—―]\s*(?:(?:Por|Em)\s[^,.]{{3,60}},\s*)?(?:Pel)?[OA]s?\s")
# «- O Conselho de Administração: Ana Costa, presidente - Rui Faria, vogal.»
_BOARD_MEMBER = re.compile(
    rf"(?P<name>{_CAP}(?:\s+(?:{_LINK}\s+)?(?:{_CAP}|[A-ZÀ-Þ]\.))+)(?=,\s+(?:vice-)?(?:presidente|vogal|vogais|secret[áa]ri[oa]|administradora?)\b)"
)

_FULL_NAME = rf"{_CAP}(?:[ \t]+(?:{_LINK}[ \t]+)?(?:{_CAP}|[A-ZÀ-Þ]\.))+"
_PUBLISHES = r"(?=[^\n]{0,900}?\b(?i:tornam?|faz(?:em)?|manda|determina|declara|certifica|informa|notifica|submete|publica|avisa|dá|aprov(?:a|ou))\b)"
# Quem abre o ato: «Ana Costa, Presidente da Câmara Municipal de Faro, torna público», «O Presidente da Junta de Faro, Ana Costa, faz saber».
_AUTHOR = re.compile(
    rf"(?m)^\W{{0,3}}(?:Eu,\s+)?(?:(?:Dra?|Eng|Prof|Doutora?|Arq|Lic)\.?[ªºa]?\s+)*(?P<first>{_FULL_NAME}),\s+(?:(?:na\s+)?qualidade\s+de\s+|(?:[Mm]estre|[Ll]icenciad[oa]|[Ee]ngenheir[oa]|[Dd]outora?),\s+)?(?:[oa]\s+)?{_OFFICE}\b{_PUBLISHES}"
    rf"|^\W{{0,3}}[OA]\s+{_OFFICE}\b[^\n.;:]{{0,120}}?,\s+(?:(?:Dra?|Eng|Prof|Doutora?|Arq|Lic)\.?[ªºa]?\s+)*(?P<second>{_FULL_NAME})(?=[,:]){_PUBLISHES}"
)

_COURTESY = r"(?:(?:Dra?|Eng|Prof|Doutora?|Professora?|Arq|Lic|[Ee]ngenheir[oa]|[Ll]icenciad[oa])\.?[ªºa]?\s+)*"
# Os cargos públicos cujo titular fica, mesmo a meio do texto: quem os exerce age pela entidade.
_PUBLIC_OFFICE = (
    r"(?:Vice[- ])?(?:[Pp]resident[ea]\s+d[aeo]s?\s+(?:C[âa]mara|Junta|Freguesia|Uni[ãa]o|Assembleia|Rep[úu]blica|Governo|Conselho|Instituto|Tribunal|Autoridade|Comiss[ãa]o\s+de\s+Coordena[çc][ãa]o)"
    r"|[Rr]eitora?\b|(?:Primeir[oa][- ])?[Mm]inistr[oa]\b|[Ss]ecret[áa]ri[oa]\s+(?:de\s+Estado|Regional)|[Vv]ereadora?\b|[Dd]iret?c?tora?[- ][Gg]eral|[Bb]aston[áa]ri[oa]|[Pp]rovedora?\s+d[aeo]\s)"
)
_NOT_IN_OFFICE = r"(?!,?\s+(?:residente|contribuinte|casad|solteir|divorciad|vi[úu]v|portador|titular|trabalhador|t[ée]cnic|assistente|funcion[áa]ri|na\s+qualidade\s+de\s+(?:requerente|propriet)))"
_HOLDER = re.compile(
    rf"(?P<first>{_FULL_NAME}),\s+(?:na\s+qualidade\s+de\s+)?(?:[oa]\s+)?{_PUBLIC_OFFICE}"
    rf"|(?<!delegação )(?<!delegação d[ao] )(?<!ordem d[ao] )(?<!nome d[ao] ){_PUBLIC_OFFICE}[^\n,.;:()|]{{0,90}},\s+{_COURTESY}(?P<second>{_FULL_NAME})(?![\w-]){_NOT_IN_OFFICE}"
)

# Cargos com uma unidade à frente («Diretora do Departamento de Obras», «Vogal do Conselho Diretivo»), e os que só por si o são.
_UNIT_OFFICE = (
    r"(?:[Vv]oga(?:l|is)\s+d[aeo]s?\s+(?:Conselho|Comiss[ãa]o|Dire[cç])|"
    r"(?:[Ss]ub-?|[Vv]ice-)?[Dd]iret?c?tora?(?:[- ](?:[Rr]egional|[Cc]l[íi]nic[oa]|[Ee]xecutiv[oa]|[Mm]unicipal|[Gg]eral|[Aa]djunt[oa]|d[aeo]\s+(?:[Dd]epartamento|[Ss]ervi[çc]os?)))?\s+d[aeo]s?\s+(?:[A-ZÀ-Þ]|departamento|servi[çc]os?)|"
    r"[Dd]iret?c?tora?\s+(?:[Rr]egional|[Mm]unicipal|[Cc]l[íi]nic[oa]|[Ee]xecutiv[oa])\b|"
    r"[Cc]hefe\s+d[aeo]s?\s+(?:[Dd]ivis|[Gg]abinete|[Rr]eparti|[Ss]ec[çc]|[Ss]ervi(?!\w*\s+(?:de\s+)?(?:[Mm]edicin|[Cc]irurg|[Cc]l[íi]nica\s+[Gg]eral|[Hh]ospitalar|[A-ZÀ-Þa-zà-ÿ-]+(?:logia|iatria|terapia|tr[íi]cia)))|[Uu]nidade|[Ee]stado|[Ee]quipa|[Nn][úu]cleo|[Dd]epartamento)\w*|"
    r"[Cc]omandante\s+d[aeo]s?\s+[A-ZÀ-Þ]|[Cc]oordenadora?\s+d[aeo]s?\s+[A-ZÀ-Þ]|[Nn]ot[áa]ri[oa]\b|(?:[Vv]ice-)?[Pp]rocuradora?[- ][Gg]eral|[Ss]ecret[áa]ri[oa][- ][Gg]eral|"
    r"[Dd]elegad[oa]\s+(?:[Rr]egional|de\s+[Ss]a[úu]de)|[Ii]nspet?c?tora?[- ][Gg]eral|[Aa]dministradora?\s+d[aeo]s?\s+[A-ZÀ-Þ]|[Pp]resident[ea]\s+d[aeo]s?\s+[A-ZÀ-Þ])"
)
# «Nomeio Ana Costa, diretora do departamento», «antigo chefe de divisão»: ainda não exerce, já não exerce ou não é isso que o ato diz.
_NOT_THE_HOLDER = re.compile(
    r"(?i)\b(?:nome(?:io?|a|ar|ando|ado|ada|a[çc][ãa]o)|design\w+|exoner\w+|cess\w+|ex-|antig\w+|aposent\w+|reform\w+|requer\w*|recorr\w+|candidat\w*|falec\w+|renov\w+|louv\w+|contrat\w+|"
    r"licen[çc]a|mobilidade|acumula\w*|redu[çc][ãa]o|hor[áa]rio|equipara\w+|bolseir\w+|transi\w+|concurso|provid\w+|arguid\w+|disciplinar\w*|avalia\w+|substitu\w+|posicionad\w+|escal[ãa]o|[íi]ndice\s+\d+|(?:posi[çc][ãa]o|n[íi]vel)\s+remunerat\w+|progress[ãa]o|reclassific\w+|por\s+delega[çc][ãa]o|delega[çc][ãa]o\s+d[ao]|ordem\s+d[ao])\b"
)
_ITEM = rf"{_COURTESY}{_FULL_NAME}"
_UNIT_HOLDER = re.compile(
    rf"(?P<first>{_FULL_NAME}),\s+(?:na\s+qualidade\s+de\s+)?(?:[oa]\s+)?{_UNIT_OFFICE}"
    rf"|{_UNIT_OFFICE}[^\n,.;:()|]{{0,110}}(?:,\s+I\.\s?P\.)?,\s+{_COURTESY}(?P<second>{_FULL_NAME})(?![\w-]){_NOT_IN_OFFICE}"
)
_ELECTED = re.compile(
    rf"\b(?:[Vv]ereadora?|[Cc]onselheir[oa]|[Mm]inistr[oa]|[Dd]eputad[oa]|[Ss]ecret[áa]ri[oa]\s+de\s+Estado)\s+(?P<one>{_ITEM})"
    rf"|\b(?:[Vv]ereador[ea]s|[Cc]onselheir[oa]s|[Dd]eputad[oa]s|[Mm]inistr[oa]s)(?:\s+[a-zà-ÿ][^\n.;:,]{{0,50}}?)?\s*[:,]?\s+(?P<many>{_ITEM}(?:(?:,|;|\s+e|\s+[-–])\s+{_ITEM})*)"
)

# «… 6 de maio de 2004. - A Notária, Ana Costa.», «- O Conselho Diretivo: Ana Costa, presidente - Rui Faria, vogal.», «- Ana Costa - Rui Faria.»
_NOT_SIGNING_FOR_AN_ENTITY = re.compile(
    r"(?i)(?:trabalhador|requerente|candidat|declarante|interessad|(?:primeir|segund|terceir)[oa]s?\s+outorgante|outorgante|propriet|alun|bolseir|particular|arguid|recorrente|titular|senhori|inquilin|contratad)"
)
_SIGNED_NAME = rf"(?:[A-ZÀ-Þ]\.[ \t]+)*{_CAP}(?:[ \t]+(?:{_LINK}[ \t]+)?(?:{_CAP}|[A-ZÀ-Þ]\.))+"
_SIGNED_ITEM = re.compile(
    rf"\s*(?:(?P<role>(?:(?:Por|Em)\s[^,.\n]{{3,80}},\s*)?(?:Pel)?[OAoa]s?\s+(?P<word>[\dA-ZÀ-Þ][^\n«»|]{{2,220}}?))\s*[,:/.]\s*)?{_COURTESY}(?:Cat\.\s+)?(?P<name>{_SIGNED_NAME})"
    r"(?:\s*,\s*(?=[a-zà-ÿ\d]|[A-ZÀ-Þ]{2}|(?:Dr|Eng|Prof|Arq|Lic|Mestre|Doutor|Tenente|Major|Coronel|Capit|General|Brigadeiro|Almirante|Contra|Vice|Comodoro|Cor|Cap|Maj|Ten)\w*\b)[^\n;«»|]{0,90}?|\s*\([^)\n]{0,120}\)|\s*/[^/\n]{0,60}/?){0,2}?(?=\s*(?:\.(?!\w)|$|[»\"”;]|\s[-–—]\s))"
)
_SIGNATURE_START = re.compile(rf"{_DATE}\s*\.?\s*[-–—―]\s*")
_LINE_END = re.compile(r"[\s.»\"”)]*(?:\d{6,15})?[\s.]*$")

# Num ato que delega competências, quem as recebe está no cargo: «delega na Diretora do DXZ, Prof.ª Ana Costa, …».
_DELEGATES = re.compile(
    r"(?i)\b(?:sub)?deleg(?:a[çc](?:ão|ões)|ar|am?|ou|ado|ada)\b[^.\n]{0,60}\b(?:compet[êe]ncias?|poderes)|\bcompet[êe]ncias\s+(?:sub)?delegadas"
)
_TITLED = r"(?:(?:Senhora?|Sr\.?ª?|Sra\.|Dra?|Eng|Prof|Doutora?|Professora?|Arq|Lic|Mestre|Enf|[Ee]nfermeir[oa]|[Ee]ngenheir[oa]|[Ll]icenciad[oa])\.?[ªºa]?\s+)*"
_DELEGATE = re.compile(
    rf"\b(?:(?:[Vv]ice-|[Ss]ub-?)?(?:[Pp]resident[ea]|[Gg]overnadora?|[Dd]iret?c?tora?|[Dd]irec?tora?)(?:-[Aa]djunt[oa]|-[Gg]eral)?|[Vv]oga(?:l|is)|[Aa]dministradora?|[Cc]hefe|[Cc]oordenadora?|[Ee]nfermeir[oa]\s+[Dd]iret?c?tora?|[Dd]iret?c?tora?\s+[Cc]l[íi]nic[oa])\b"
    rf"(?P<between>[^\n;:.()\d]{{0,130}}?(?:\bI\.\s?P\.)?)(?:,|\s)\s*(?P<titled>{_TITLED})(?P<name>{_FULL_NAME})(?![\w-]){_NOT_IN_OFFICE}"
)

# «Autor da retificação do anúncio: Ana Costa (Presidente)», «IDENTIFICAÇÃO DO AUTOR DO ANÚNCIO Nome: Ana Costa Cargo: Diretora»: quem assina um anúncio.
_NOTICE_AUTHOR = re.compile(
    rf"\bAutor(?:es)?\s+d[ao]\s+re[c]?tifica[çc][ãa]o\s+do\s+an[úu]ncio\s*:\s*{_COURTESY}(?P<first>{_FULL_NAME})"
    rf"|\bAUTOR(?:\(?ES\)?)?\s+DO\s+AN[ÚU]NCIO\s+Nome\s*:\s*{_COURTESY}(?P<second>{_FULL_NAME})(?=\s+Cargo\s*:)"
)
# Quando os pelouros ou as competências se repartem: «a) Dr. Rui Faria, Vogal: Direção Financeira».
_BOARD_ITEM = re.compile(
    rf"(?P<name>{_FULL_NAME}),\s+(?:(?:Vice-)?Presidente|Vogal|Diretora?\s+Cl[íi]nic[oa]|Enfermeir[oa][- ]Diretora?)\b"
)


def _signers(line: str) -> list[tuple[int, int]]:
    """Os nomes de quem assina, quando a data, o cargo e os nomes vão até ao fim da linha. Um nome sem cargo só conta com outro ao lado."""
    for start in _SIGNATURE_START.finditer(line):
        if len(line) - start.end() > 1500:
            continue
        at, names, private, roles = start.end(), [], False, 0
        while item := _SIGNED_ITEM.match(line, at):
            names.append(item.span("name"))
            roles += bool(item["role"])
            private = private or bool(item["word"] and _NOT_SIGNING_FOR_AN_ENTITY.match(item["word"]))
            at = item.end()
            if separator := re.compile(r"\s*(?:[.;]\s*)?[-–—]\s*|\s*;\s*").match(line, at):
                at = separator.end()
            else:
                break
        if names and not private and (roles or len(names) > 1) and _LINE_END.match(line, at):
            return names
    return []


def _blank_signers(line: str) -> str:
    for start, end in _signers(line):
        line = line[:start] + "x" * (end - start) + line[end:]
    return line


def _office_holders(text: str) -> set[str]:
    names = {match["first"] or match["second"] for pattern in (_AUTHOR, _HOLDER, _NOTICE_AUTHOR) for match in pattern.finditer(text)}
    for match in _UNIT_HOLDER.finditer(text):
        before = re.split(r"[\n;]", text[max(0, match.start() - 90) : match.start()])[-1]
        after = re.split(r"[\n;]", text[match.end() : match.end() + 90])[0]
        # «Nomeio Ana Costa, Diretora…»: no princípio da frase, o verbo também tem maiúscula e vem com o nome.
        if not any(map(_NOT_THE_HOLDER.search, (before, after, (match["first"] or "").split(" ")[0]))):
            names.add(match["first"] or match["second"])
    for match in _ELECTED.finditer(text):
        before = text[max(0, match.start() - 40) : match.start()]
        if not re.search(r"(?i)\b(?:ex-|antig\w+|candidat\w+)\s*(?:a\s+)?$", before):
            names.update(re.findall(_FULL_NAME, match["one"] or match["many"]))
    if _DELEGATES.search(text[:3000]) or re.search(r"(?i)\bpelouros?\b", text[:3000]):
        names.update(match["name"] for match in _BOARD_ITEM.finditer(text))
        for match in _DELEGATE.finditer(text):
            before = re.split(r"[\n;]|\.\s", text[max(0, match.start() - 60) : match.start()])[-1]
            comma = match["between"].rstrip().endswith(",") or text[match.end("between")] == ","
            if (comma or match["titled"]) and not re.search(
                r"(?i)\b(?:nomei\w*|nomea\w+|design\w+|exoner\w+|cess\w+|ex-|antig\w+|aposent\w+|requer\w*|candidat\w*|contrat\w+|concurso|t[ée]cnic\w+|assistentes?|trabalhador\w*)\b",
                f"{before} {match['between']}",
            ):
                names.add(match["name"])
    # «Pelo Diretor-Geral, a Chefe de Secção, …»: o cargo de quem delega não é um nome.
    return {name for name in names if not re.match(rf"(?:Pel[oa]s?|Por|Em)\s|{_OFFICE}", name)}


def without_office_holders(text: str) -> str:
    """Tapa o nome de quem assina, o de quem abre o ato e o de quem o texto cita no cargo que exerce."""
    holders = _office_holders(text)
    text = "\n".join(_blank_signers(line) for line in text.split("\n"))
    for name in sorted(holders, key=len, reverse=True):
        text = re.sub(rf"(?<![\w-]){re.escape(name)}(?![\w-])(?![ \t]+(?:{_LINK}[ \t]+)?{_CAP})", "x" * len(name), text)

    def blank(line: str) -> str:
        begin = 0 if len(line) <= 1200 and _SIGNATURE_LINE.match(line) else None
        if begin is None:
            begin = next((match.start() for match in _SIGNATURE_INSIDE.finditer(line)), None)
        if begin is None:
            return line
        for pattern in (_SIGNER, _BOARD_MEMBER):
            line = line[:begin] + pattern.sub(
                lambda match: (
                    match.group(0)[: match.start("name") - match.start()]
                    + "x" * len(match["name"])
                    + match.group(0)[match.end("name") - match.start() :]
                ),
                line[begin:],
            )
        return line

    return "\n".join(blank(line) for line in text.split("\n"))
