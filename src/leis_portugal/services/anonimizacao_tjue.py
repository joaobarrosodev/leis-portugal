"""Limpeza de nomes de pessoas na jurisprudência da UE (`collect tjue`).

A limpeza das decisões portuguesas (`anonimizacao.py`) parte de textos já pseudonimizados e escritos em
português. Aqui os textos vêm em mais de vinte línguas e, até 2018, com os nomes das partes por extenso. Em
troca, dizem quase sempre quem é quem: o título traz as partes, a abertura traz os advogados e os agentes, e a
composição do tribunal traz os juízes.

O que sai: as partes que são pessoas, os advogados e os agentes, as testemunhas e os funcionários referidos, os
nomes de particulares nos títulos e nas citações de outros processos («acórdão Fulano, C-1/90»), e os contactos,
moradas e datas de nascimento. Cada nome fica pelas iniciais («J... V...»).

O que fica: os juízes, advogados-gerais e secretários (lidos da composição do tribunal em toda a recolha), as
empresas e instituições, e os autores de doutrina, quando o texto os cita com a obra.

Na dúvida, retira-se. O resultado não é uma garantia: mede-se numa amostra lida antes de publicar.
"""

from __future__ import annotations

import re
import sys
import unicodedata
from collections import Counter, defaultdict
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, field


def _letters(kind: str) -> str:
    """Uma classe de caracteres com as maiúsculas («u») ou minúsculas («l») latinas, gregas e cirílicas."""
    test = str.isupper if kind == "u" else str.islower
    codes = [code for code in (*range(0x41, 0x530), *range(0x1E00, 0x2000)) if test(chr(code))]
    ranges, start = [], codes[0]
    for before, code in zip(codes, codes[1:] + [sys.maxunicode], strict=True):
        if code != before + 1:
            ranges.append(chr(start) if start == before else f"{chr(start)}-{chr(before)}")
            start = code
    return "".join(ranges)


_U, _L = _letters("u"), _letters("l")
_HY = "\\-\u2010\u2011"
_AP = "'’´`"
# Uma palavra de nome: «Schmid», «López‑Real», «O'Keeffe», «McDonald», «d'Ambrosio» (sem a partícula).
_NW = rf"(?:[{_U}](?:[{_AP}][{_U}])?|D[{_AP}](?=[{_L}]{{4}}))[{_L}]+(?:[{_AP}{_HY}][{_U}]?[{_L}]+|[{_U}][{_L}]+)*"
_UW = rf"[{_U}]{{2,}}(?:[{_AP}{_HY}][{_U}]{{2,}})*"  # «GARCÍA»
_ANY = rf"(?:{_NW}|{_UW})"
_PART = (
    r"(?:de la|de las|de los|de|da|do|dos|das|del|della|dello|dei|degli|di|d[’']|du|des|von der|von dem|von den|von|vom|van der|van den|"
    r"van de|van 't|[Ii]n [’'´`]t|van|zu|zur|zum|auf der|in 't|in de|der|den|ten|ter|te|af|av|la|le|el|y|i|Van der|Van den|Van de|Van|Von|De la|De|Del|"
    r"Della|Di|Da|Dal|dal|Du|La|Le|Ten|Ter|Den|Mac|Mc|bin|ben|al|El|Al)"
)
_GAP = r"[ \u00a0]"
_SUR = rf"(?:{_PART}{_GAP}?(?:(?<=[{_AP}])|(?<={_GAP}))){{0,2}}{_ANY}"
_SURS = rf"{_SUR}(?:{_GAP}{_SUR}){{0,3}}"
_INIT = rf"(?:(?:[{_U}]|[{_U}][{_L}]{{1,2}})\.(?:{_GAP}?[{_HY}]?(?:[{_U}]|[{_U}][{_L}])\.)*)"

_INITIAL_NAME = re.compile(rf"(?:(?<![\w.{_HY}/])|(?<=Mme)|(?<=Mlle))(?P<first>{_INIT}){_GAP}?(?P<sur>{_SURS})(?![\w])")
_FULL_NAME = re.compile(rf"(?<![\w.{_HY}/])(?P<first>{_NW})(?:{_GAP}[{_U}]\.)*{_GAP}(?P<sur>{_SUR}(?:{_GAP}(?:{_SUR}|[{_U}]\.)){{0,5}})(?![\w])")
_TITLES = (
    r"Mr\.?|Mrs\.?|Ms\.?|Miss|MM\.|M\.(?=[ \u00a0])|M\.lle|Mme|Mmes|M\.me|Mlle|Mlles|Mes|Me|Ma[îi]tre|Madame|Monsieur|Herrn?|Frau|Dr\.?|Dott\.?|Dott\.ssa|"
    r"Sig\.?ra|Sig\.ri|Sigg\.?|Sig\.?|[Ss]ignor[ae]?|[Ss]ignori|[Aa]vv\.?|Sr\.ª|Sr\.a|Sras?\.?|Srs?\.?|S\.ra|S\.r|D\.ª|D\.|Don|Doña|[Ss]eñor(?:a|es|as)?|[Ss]enhor(?:a|es|as)?|"
    r"[Pp]an(?:a|u|em|i|ią|ią)?|[Pp]án|[Pp]aní|de heer|De heer|[Mm]evrouw|dhr\.|mevr\.|[Hh]erra|[Rr]ouva|[Dd]omnul|[Dd]oamna|κ\.|[Гг][-‑]н|[Гг][-‑]жа|[Гг]оспожа|[Гг]осподин|"
    r"Prof\.?|Professor|professor|Sir|Lord|Lady|Baron|Hr\.|Fru|M[ \u00a0](?:mes?|lles?|e)(?=[ \u00a0])|[Dd]octeur|[Dd]outora?|[Dd]ottor(?:e|essa)|[Aa]dvogad[oa]|[Aa]vocat|[Aa]vvocato|[Aa]bogad[oa]|"
    r"(?:(?:de|em) solteira|nascid[oa]|née?|geb\.|geborene)"
)
_TITLED = re.compile(rf"(?<![\w.])(?P<title>{_TITLES})\]?{_GAP}+(?:(?:{_TITLES}){_GAP}+)?(?P<name>(?:{_INIT}{_GAP}?)?{_SURS})(?![\w])")

# «De Koster», «Van der Fulano»: uma partícula com maiúscula e um nome.
_PARTICLE_NAME = re.compile(rf"(?<![\w.{_HY}/])(?:De|Del|Della|Di|D[’'](?=\w)|Van|Van de[rn]?|Van den|Von|Von der|Vander|Mc){_GAP}?(?P<name>{_NW})(?![\w])")

# «MM. Fulano, Beltrano et Sicrano»: o tratamento no plural vale para a lista toda.
_TITLED_LIST = re.compile(
    rf"(?<![\w.])(?:MM\.|M{_GAP}?mes|Messrs\.?|Srs\.|[Ss]enhor(?:e|a)s|[Ss]eñor(?:e|a)s|Sigg\.|Sig\.ri|[Ss]ignori|Herren|de heren|[Dd]outor(?:e|a)s|[Pp]rofessores|Rechtsanw(?:ä|ae)lte|escritório de|gabinete de|[Aa]dvogados|[Aa]vocats|[Aa]vvocati|[Ll]awyers){_GAP}(?P<names>(?:{_INIT}{_GAP}?)?{_SURS}"
    rf"(?:(?:,{_GAP}|,?{_GAP}(?:e|et|and|und|y|en|ed){_GAP})(?:{_INIT}{_GAP}?)?{_SURS})*)"
)
# «representada por Fulana Beltrano, Equal Opportunities Commission», «e por Sicrano na fase oral»: mesmo sem a profissão.
_BY = re.compile(
    rf"(?<!\w)(?:por|by|par|durch|door){_GAP}(?P<name>{_NW}(?:{_GAP}[{_U}]\.)?{_GAP}{_SURS}(?=,)|{_SURS}(?={_GAP}(?:na{_GAP}fase|na{_GAP}audiência|at{_GAP}the{_GAP}(?:hearing|oral)|à{_GAP}l[’']audience)))"
)

_REPRESENT = re.compile(
    r"(?i:\b(?:represent|représent|rappresent|vertreten|vertegenwoordig|reprezent|zastęp|zastoup|zastúp|képvisel|εκπροσωπ|представля|edust|företräd|repræsenter|"
    r"atstov|pārstāv|zastopa|zastupa|esinda|assist|unterstützt|abogad|avocat|advogad|Bevollmächt|Prozessbevoll|pełnomocni)\w*)"
)
# Quem representa ou assiste alguém: «representada por A. Fulano, Beltrano e Sicrano, do foro de Lille, com domicílio escolhido…».
_COUNSEL = re.compile(
    r"(?i:\b(?:representad|assistid|patrocinad)[oa]s?\b|\bem representação d)[^\n;]{0,500}?(?=\n|;|$|,? com (?:domicílio|escritório)|, (?:recorrent|recorrid|demandant|demandad|intervenient)| contra )"
)
_COUNSEL_NAME = re.compile(
    rf"(?:(?<=por )|(?<=, )|(?<= e )|(?<=\be por )|(?<=advogados ))(?P<name>(?:{_INIT}{_GAP}?|[{_U}]{_GAP})?{_SURS})(?=,|;|\.?$|\n|\){_GAP}?|{_GAP}(?:e|na|no|do|da|com|em){_GAP})"
)
# Edifícios das instituições: «edifício Jean Monnet, Kirchberg» não é a morada de ninguém.
_LANDMARK = re.compile(rf"(?:Jean{_GAP}Monnet|Robert{_GAP}Schuman|Konrad{_GAP}Adenauer)(?!\w)")
_PROFESSIONS = set("Rechtsanwalt Rechtsanwälte Rechtsanwältin Rechtsanwältinnen Solicitor Solicitors Barrister Barristers Counsel Queen's King's Avocat Avvocato Abogado Advocaat Advokat Steuerberater Professor".split())
_STREET = r"(?:chemin|rue|avenue|boulevard|place|square|route|allée|via|viale|calle|clos|val|quai|impasse|cité|drève|rua|avenida)"
_PLACE = rf"(?:\d{{1,5}}(?:{_GAP}?[a-zA-Z](?!\w))?,?{_GAP})?(?:(?i:{_STREET}){_GAP}(?:{_PART}{_GAP}?|l[{_AP}])*)?(?:Ste?\.?{_GAP}?)?(?:{_NW}|[{_U}]\.\.\.|\d{{4,5}})(?:[/{_GAP[1:-1]}{_HY}](?:(?:{_PART}|sur|am|an|bei|lez|lès){_GAP}?)*(?:{_NW}|[{_U}]\.\.\.|\d{{1,5}}))*"
# «residente em 8 chemin de…, Fulanópolis (província de …), Bélgica»: sai o sítio todo e fica o país.
_HOME = re.compile(
    rf"(?P<label>(?i:\b(?:residentes?|domiciliad[oa]s?|moradora?|com{_GAP}domicílio)){_GAP}(?:em|no|na|nos|nas){_GAP}(?:(?:município|distrito|comuna){_GAP}de{_GAP})?)"
    rf"(?P<place>(?:{_PLACE}|\.\.\.(?:/{_PLACE}|{_GAP}(?:sur|am|an|bei|lez|lès){_GAP}{_PLACE})?)(?:(?:,{_GAP}(?:em{_GAP}|na{_GAP}|no{_GAP})?|{_GAP}?\((?:província{_GAP}d[aeo]s?{_GAP})?){_PLACE}\)?(?![\w]|{_GAP}[{_L}]{{4}}))*)"
)
_ADDRESS = re.compile(
    rf"(?<![\w/])(?:\d{{1,4}}[ \-]?[a-zA-Z]?,?{_GAP}(?:bis{_GAP})?(?i:rue|boulevard|bd|avenue|place|allée|route|côte|square|quai|chaussée|via|piazza|calle|street|road|rua)\b{_GAP}(?:{_PART}{_GAP}?)*{_ANY}(?:[{_GAP[1:-1]}{_HY}](?:{_PART}{_GAP}?)*{_ANY}){{0,4}}"
    rf"|(?i:rue|boulevard|avenue|place|route|chaussée|via|piazza|calle|rua|avenida){_GAP}(?:{_PART}{_GAP}?)*{_ANY}(?:{_GAP}(?:{_PART}{_GAP}?)*{_ANY}){{0,4}},?{_GAP}(?:n\.?[º°o]\.?{_GAP}?)?\d{{1,4}}\b"
    rf"|[{_U}][{_L}{_HY}]*(?:straße|strasse|str\.|weg|platz|allee|gasse|straat|laan|plein|gracht){_GAP}\d{{1,4}}[a-z]?\b)"
)
_RESIDENCE = re.compile(
    r"(?P<label>(?i:\b(?:residentes?|domiciliad[oa]s?|moradora?|residing|resident|living|demeurant|domiciliée?s?|résidant|wohnhaft|residenti?|domiciliat[oaie]|"
    r"con domicilio|wonende|wonend|zamieszkał[aye]))\s+(?i:em|no|na|nos|nas|in|at|à|au|en|a|te|w|we)\s+)"
    rf"(?P<place>{_ANY}(?:[ \u00a0\-‑](?:{_PART}{_GAP}?)*{_ANY}){{0,4}})"
)
_EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b")
_IBAN = re.compile(r"\b[A-Z]{2}\d{2}(?:\s?[\dA-Z]{4}){4,7}(?:\s?[\dA-Z]{1,3})?\b")
_PHONE = re.compile(r"(?i:\b(?:tel|telef|telefone|telephone|téléphone|fax|telefax)\b[^\d\n]{0,15})(\+?\d[\d ()./-]{5,18}\d)")
_BIRTH = re.compile(
    r"(?i:\b(?:nascid[oa]s?|born|née?s?|geboren(?:e|er|en)?|nat[oaie]|nacid[oa]s?|urodzon[ya])\b[^.;\n\d]{0,25}?)"
    r"(\d{1,2}(?:\.?º|\.|er)?\s+(?:de\s+)?[^\W\d_]{3,12}\s+(?:de\s+)?(?:19|20)\d{2}|\d{1,2}[./-]\d{1,2}[./-](?:19|20)\d{2})"
)

# Uma firma ou instituição: o nome que traz uma destas palavras não é o de uma pessoa.
_ORG = re.compile(
    r"(?<![\w])(?:S\.?A\.?S?|S\.?p\.?A\.?|S\.?r\.?l\.?s?|S\.?R\.?L\.?|GmbH|mbH|G\.m\.b\.H\.?|AG|KG|KGaA|OHG|eG|e\.V\.?|eV|SE|NV|N\.V\.?|BV|B\.V\.?|VOF|BVBA|SPRL|ASBL|VZW|Ltd\.?|"
    r"Limited|plc|PLC|LLC|LLP|Inc\.?|Corp\.?|Corporation|Co\.?|Company|Cie\.?|Lda\.?|Ldª|SL|S\.L\.?|SARL|Sàrl|SCA|SNC|SCS|A/S|ApS|AB|ASA|AS|Oy|Oyj|AE|A\.E\.?|EPE|OOD|EOOD|AD|SRO|"
    r"s\.r\.o\.?|a\.s\.?|sp\.|z o\.o\.?|sp\.j\.|Kft\.?|Zrt\.?|Nyrt\.?|Bt\.?|d\.o\.o\.?|d\.d\.?|UAB|SIA|OÜ|SC|GIE|GEIE|EEIG|"
    r"Association|Associação|Associazione|Asociación|Verband|Verein|Vereinigung|Bund|Bundes\w*|Landes\w*|Haupt\w*|Finanz\w*|Zoll\w*|Oberfinanz\w*|Ober(?:kreis|bürger|landes|staats|verwaltungs|bank|öster)\w*|Oberster?|Staat\w*|Stadt\w*|"
    r"Gemeente|Gemeinde|Municipality|Município|Municipio|Commune|Comune|Ayuntamiento|Ministère|Ministero|Ministério|Ministre|Ministra|Minister\w*|Ministro|Minist\w*|Staatssecretaris|"
    r"Secretary|State|Office|Officer|Institut\w*|Instituto|Istituto|Caisse|Cassa|Caixa|Bank(?:en|a|\w{4,})?|Banco|Banca|Banque|Miasto|Gmina|Forges|Aciéries|Usines|Société|Sociedade|Società|Sociedad|Soc\.?|Gesellschaft|"
    r"Compagnie|Companhia|Compagnia|Compañía|Établissements|Etablissements|Ets\.?|Fratelli|Gebr\.?|Gebrüder|Frères|Söhne|Sons|Figli|Commission|Comissão|Commissioners?|Council|"
    r"Conselho|Conseil|Consejo|Consiglio|Parlamento|Parliament|Parlement|República|Republic\w*|Reino|Royaume|Kingdom|Grão-Ducado|Estado|État|Tribunal\w*|Court|Cour|(?<!De )(?<!de )Corte|Hof|"
    r"Autoridade|Authority|Autorité|Autorità|Agência|Agency|Agence|Agenzia|Agencia|Direc\w*|Direz\w*|Direkt\w*|Union|União|Unione|Unión|Union\w*|Fédération|Federação|Federazione|"
    r"Federación|Federation|Confédération|Confederação|Confederazione|Syndicat|Sindicato|Sindacato|Comité|Comitato|Committee|Fundação|Fondation|Fondazione|Fundación|Foundation|"
    r"Stichting|Stiftung|Universi\w*|Università|Hospital|Krankenhaus|Krankenkasse\w*|Clin\w*|Kliniken|School|Schule|Center|Centre|Centro|Group|Gruppe|Groupe|Gruppo|Grupo|Holding\w*|"
    r"International|Internacional|Internationale?|Industr\w*|Energ\w*|Electr\w*|Elektr\w*|Werke?|\w*werke?|Stahl(?!schmid|hut|berg|mann)\w*|Handels\w*|Import\w*|Export\w*|Transport\w*|Spedition\w*|"
    r"Air|Airlines|Aero\w*|Aviation|Line|Lines(?=,?[ \u00a0](?:Ltd|Limited|Inc|SA|plc|GmbH|AG|BV))|Shipping|Media|Verlag\w*|Editora?|Music\w*|Films?|Pharma\w*|Chemi\w*|Farm\w*|Agr[aioíáó]\w*|Foods?|Alimentar\w*|Products?|Produ\w*|Trading|"
    r"Travel|Reisen|Hotel\w*|Restaurant\w*|Services?|Servi\w*|Systems?|Technolog\w*|Tecno\w*|Telecom\w*|Motors?|Auto\w*|Marine|Marít\w*|Marit\w*|Sport\w*|Club\w*|Casino\w*|Design|Fashion|Textil\w*|"
    r"Inspec\w*|Inspek\w*|Administra\w*|Amt|\w*amt|\w*kasse|\w*anstalt|Rechtsanwaltskammer|Kammer|\w*kammer|Ordre|Ordem|Ordine|Colegio|Consorzio|Consórcio|Consortium|Coop\w*|Fonds?|"
    r"Fundo|Fondo|Regione|Região|Région|Região|Provincia|Província|Province|Provincie|Land|Freistaat|Freie|Governo|Government|Gouvernement|Public|Público|Pública|Ligue|League|Procur\w*|"
    r"Pubblico|Openbaar|Prefe[ic]\w*|Préfe\w*|Prefettura|Questura|Receveur|Rijks\w*|Raad|College|Bestuur|Belasting\w*|Skatte\w*|Skatt\w*|Sozial\w*|Versicherung\w*|Assicura\w*|Assur\w*|Insurance|"
    r"Seguros|Erste|Deutsche[rs]?|European|Européen\w*|Europe\w*|Europ[ae]\w*|British|Société|Italian\w*|Français\w*|Nederlands\w*|Magyar\w*|Polsk\w*|Česk\w*|Slovensk\w*|"
    r"Österreich\w*|Dansk\w*|Svensk\w*|Sverige\w*|Suomen|Norsk\w*|Schweizer\w*|Bayer\w*isch\w*|Hellas|Helleni\w*|Elliniki|Romania|România|Krajow\w*|(?<!de )Rada|Rady|Sąd\w*|Prokurat\w*|Rzeczni\w*|"
    r"Mitnits\w*|Direktor\w*|Nachalnik|Natsional\w*|Ypourg\w*|Dimosio|Ethnik\w*|Techniki|Tekniki|Bezirks\w*|Landkreis|Magistrat\w*|Berufs\w*|Hivatal|Vállalat\w*|Verwaltung\w*|Vlaams\w*|"
    r"Ferriere|Acciaieri\w*|Calzaturificio|Conceria|Groupement|Gemeenschap\w*|Unternehmer\w*|Zweigniederlassung|Volksbank\w*|Landesbank\w*|Raiffeisen\w*|Sparkasse\w*|Shipping|Tobacco|"
    r"Laborator\w*|Kabushiki|Kaisha|Technik|Maschinen\w*|Parlament\w*|Crown|Éditions|Editions|Ediciones|Edizioni|Budvar|Republika|Republikas?|Républika|Commissar\w*|Commisioners?|"
    r"[Kk]ft|[Zz]rt|[Ss]rl|[Ll]td|Ltda|ry|vof|vzw|Aktiebolag|\w*aktiebolag|Firma|Ver[e]{1,2}niging|Cidade|Stad|Casa|Gerencia|Generalitat|Conselleria|Consejer[ií]a|Juntas?|Obshtina|Občina|Obec|Region|"
    r"Ufficio|Uffici|Questore|Hijos|Hermanos|Bodegas|Fund|Funds|Investment\w*|Indústrias?|Construç\w*|Comercial|Comercio|Treasury|Partido|Partito|Parti|Party|Territorio|Territorial|Representantes|Departamento|"
    r"Groothandel|Laboratoire|Teatrul|Comunidad|Caja|Museo|Foreningen|Dyrektor|Izb[ay]|Vám\w*|Cofrad\w*|Promociones|Marcas|Brasserie|Hamas|Prefetto|Caseificio|Danmark|Societatea|Agrupació|Respublikos|Republike|Fundusz|Maison|Radio|Scheepsbouw|Parking|Tennis|Registry|Afdeling|Gemeinschaft|Allianz|Zentrale|Jobcenter|\w+(?:kreis|ministeriet|ministeerium|minister|ministerium|styrelsen|verket|virasto|hallitus|"
    r"hivatal\w*|hivatala|forbundet|gro(?:ß|ss)handlung|fabriek|direktion|unternehmungen|nævnet|nämnden|rådet|myndighe\w+|autoriteit|inspektionen|advokaten|ombudsman\w*|behörde|laitos|asiamies|(?<=\w{3})amet|agentur|gesellschaft|verband|verein|banken?|bank))(?![\w])|[&\d/]"
)
_PSEUDO = re.compile(rf"(?:[{_U}]\.?){{1,3}}|[{_U}]\.\.\.")

# Palavras com maiúscula que nunca são nomes de pessoas, além das que o vocabulário da recolha mostra.
_STOP = set(
    """Mr Mrs Ms Miss MM Mme Mmes Mlle Mes Herr Frau Sir Lord Lady Baron The In On At By Of For And An If It Is As To He She They This That These Those However Moreover Since When Where
    Case Cases Court Courts Commission Council Parliament Union Community Communities European Europe State States Member Members Article Articles Regulation Directive Decision Treaty Treaties
    Judge Judges President Rapporteur Registrar Advocate Advocates General Agent Agents Chamber Government Kingdom Republic Federal Grand First Second Third Fourth Fifth Sixth Civil Service
    Tribunal Tribunais Processo Processos Artigo Artigos Regulamento Directiva Diretiva Decisão Tratado Tratados Comissão Conselho Parlamento União Europeia Europeu Comunidade Comunidades Estado
    Estados Membro Membros Governo Reino República Juiz Juízes Presidente Advogado Advogada Advogados Secretário Secretaria Secção Grande Primeira Segunda Terceira Quarta Quinta Sexta Sétima Oitava
    Nona Décima Acórdão Acórdãos Despacho Despachos Conclusões Colectânea Coletânea Colect Colet Jornal Oficial Lei Leis Código Decreto Constituição Carta Convenção Protocolo Estatuto Anexo Parte
    Affaire Affaires Cour Conseil Parlement Communauté Communautés Européenne Européen Européennes Règlement Décision Traité États État Gouvernement Royaume République Juge Avocat Greffier Chambre
    Rechtssache Gerichtshof Gericht Kommission Rat Verordnung Richtlinie Entscheidung Vertrag Mitgliedstaat Regierung Königreich Bundesrepublik Republik Präsident Generalanwalt Kanzler Kammer Große Erste
    Causa Corte Commissione Consiglio Parlamento Regolamento Direttiva Decisione Trattato Governo Repubblica Regno Presidente Avvocato Cancelliere Sezione Comunità Asunto Consejo Comisión Reglamento
    Decisión Tratado Gobierno Unión Sala Secretario Abogado Zaak Hof Gerecht Commissie Raad Verordening Richtlijn Besluit Verdrag Regering Koninkrijk Kamer Griffier
    January February March April May June July August September October November December Janeiro Fevereiro Março Abril Maio Junho Julho Agosto Setembro Outubro Novembro Dezembro
    Bélgica Alemanha França Itália Luxemburgo Holanda Países Baixos Dinamarca Irlanda Grécia Portugal Espanha Áustria Finlândia Suécia Polónia Hungria Chéquia Eslováquia Eslovénia Estónia Letónia
    Lituânia Malta Chipre Bulgária Roménia Croácia Suíça Turquia Noruega Belgium Germany France Italy Luxembourg Netherlands Denmark Ireland Greece Spain Austria Finland Sweden Poland Hungary
    Bruxelas Brussels Bruxelles Paris Londres London Roma Rome Milão Milan Milano Lisboa Porto Madrid Barcelona Berlim Berlin Hamburg Hamburgo München Munique Köln Colónia Frankfurt Wien Viena Atenas
    Dublin Haia Amsterdam Rotterdam Copenhaga Estocolmo Helsínquia Varsóvia Praga Budapeste Strasbourg Estrasburgo Genebra Lugano Schengen Maastricht Amesterdão Nice Marrakech Montreal Viena Oviedo
    Ver Cfr Cf Vide Ibidem Idem Assim Quanto Por Com Para Em De Do Da Que Se No Na Nos Nas Os As Um Uma Este Esta Estes Estas Esse Essa Tal Também Ora Deste Desta Nesta Neste Nestas Com Sem Sobre
    Segundo Além Aliás Contudo Todavia Porém Pelo Pela Não São É Além Vistos Visto Ouvidas Assinaturas Signatures Unterschriften Firme Firmas Podpisy Le La Les Un Une Il Elle En Dans Par Pour Sur
    Der Die Das Den Dem Ein Eine Im Am Zu Nach Von Lo Gli Una Con Per El Los Las Het Een Op Ltd GmbH AG SA NV BV Santa Santo San São Saint Sainte St""".split()
)
_NOT_INITIAL = {"St", "Ste", "Sta", "Art", "No", "Nr", "Cf", "Op", "Al", "Ed", "Vol", "Reg", "Co", "Ltd", "Lt", "Par", "Pp", "Jur", "Rec", "Col", "Rs", "Slg", "Abs", "Az", "Bl", "Cir", "Civ", "Cap",
                "Fig", "Hf", "Inc", "Jr", "Sr", "Tit", "Sec", "Nos", "Ex", "Ac", "Ap", "Dec", "Des", "Doc", "Dir", "Eg", "Ie", "Lit", "Let", "Loc", "Lda", "Ley", "Ord", "Ibi", "Prof", "Dr", "Mr", "Ms",
                "Mme", "MM", "Sig", "Sra", "Min", "Max", "Mod", "Num", "Pt", "Pta", "Cit", "Cass", "Tel", "Rev", "Cad", "Vgl", "Ziff", "Bd", "Hrsg", "Pag", "Pág", "Sez", "Sent", "Gaz", "Bull", "Giur"}

_CITATION = re.compile(rf"(?<![\w/])(?:(?P<court>[CTF]){_GAP}?[{_HY}–]{_GAP}?)?(?P<num>\d{{1,4}})[/{_HY}](?P<year>\d{{2}})(?![\d/]|{_GAP}?(?:/|\(?(?:CEE|CE|UE|EEC|EC|EU|EWG|EG|CECA|Euratom)))")
# O autor de uma obra citada: «Roth, H., «Remise au parquet…»», «T. Tridimas, The General Principles…», «op. cit.».
_WORK_AFTER = re.compile(
    rf"^(?:,?{_GAP}(?:e|and|et|und|y){_GAP}(?:{_INIT}{_GAP}?)?{_SURS})?(?:,?{_GAP}(?:[{_U}]\.[{_U}. {_HY}]*))?(?:{_GAP}\((?:ed|eds|dir|coord|org|Hrsg|dirs)\.?\))?[,:]?{_GAP}*(?:[«“„\"‘](?=[^\W\d_])|(?:in|em){_GAP}[«“„\"]|op\.|ob\.|loc\.|ibid|\(?(?:19|20)\d{{2}}\)?,{_GAP}p)"
)

# O nome por que se cita um processo: «Fulano, C‑1/04», «Fulano/Conseil», «Fulano (C‑1/12».
_INSTITUTION = (
    r"(?:Comissão|Conselho|Parlamento|Tribunal|Commission|Conseil|Council|Parlement|Parliament|Kommission|Rat|Commissione|Consiglio|Comisión|Consejo|Commissie|Raad|Komisja|Cour|Court|"
    r"Επιτροπής|Συμβουλίου|Κοινοβουλίου|Δικαστηρίου|Комисия|CES|CESE|SEAE|EEAS|BCE|ECB|BEI|EIB|Frontex|Europol|Eurojust|ETF|EMA|EMEA|OLAF)"
)
_CASE_NAME = re.compile(
    rf"(?<![\w.{_HY}/])(?P<name>{_SURS})(?:{_GAP}(?:e\.{_GAP}?[ao]\.|u\.{_GAP}?a\.|y{_GAP}otros|en{_GAP}anderen|(?:e|et|and|u\.|κ\.λπ\.){_GAP}?(?:o(?:utros|\.)?|a\.|others|Others|autres|altri|a\.)?))?(?:(?:/|{_GAP}(?:v\.?|c\.|κατά|contro|contre|gegen|contra|przeciwko|срещу){_GAP})"
    rf"(?:the{_GAP}|la{_GAP})?{_INSTITUTION}\b|(?=,?{_GAP}?(?:n\.?[º°]{_GAP}?\d+,{_GAP})?\(?(?:processo{_GAP}|affaire{_GAP}|Case{_GAP}|aff\.{_GAP})?(?:[CTF]{_GAP}?[{_HY}–]{_GAP}?)?\d{{1,4}}[/{_HY}]\d{{2}}(?!\d)))"
)
# Palavras de `_STOP` que também fazem parte de nomes: «Maria May Fulano», «Maria Lo Fulano», «Ana Saint Fulano».
_STOP_IN_NAMES = set(
    "May March April August Abril Maio Março Der Den Lo Las Los Das Do Da De La Le El Ben In San Santa Santo São Saint Sainte St Sala Paris Berlin Wien Roma Porto Lisboa Madrid Milano Colónia França France "
    "Portugal Holanda Irlanda Prado Costa Roman".split()
)
# Nomes próprios que também são palavras e que as listas não trazem: só contam quando o que vem a seguir é claramente um apelido.
_DOUBTFUL_FIRST_NAMES = set("Una Ali Rosa Clara Marco Primo Pilar Amparo Socorro Ida Ugo Sante Mossa Bahia Saada Consuelo".split())
_PLACES = set("Zagreb Munich Nuremberg Utrecht Tilburg Plovdiv Saarland Ivrea Chivasso Itzehoe Winterswijk Possenhofen Elgin Hambourg Düsseldorf Tehran Belfast Hoboken Bruxelas Moscou Moscovo Moskau Kiew Kiev Kyiv Lyon Liège Bonn Linz Brescia Bolzano Napoli Venezia Antwerpen Magdeburg Lübeck Nizza Justicia Justiça Regina Primeira Instância Açores Madeira Kosovo Sardegna Sardenha Gales Jaén Bruxelles București Bucureşti Greenpeace "
              "Cassis Dijon America Bayern Lorraine Helsinki Itália Finlandia Waddenzee Eurostat Frontex Recueil Reapreciação Spanish Église Musique Ouest Postkantoor".split())

# «processo 910/79, Fulano contra Insurance Officer»: o nome vem depois do número.
_CASE_AFTER = re.compile(rf"(?<![\w/])(?:[CTF]{_GAP}?[{_HY}–]{_GAP}?)?\d{{1,4}}/\d{{2}}{_GAP}?[,:(]{_GAP}?(?P<name>{_SURS})(?={_GAP}(?:contra|v\.?|c\.){_GAP}|/|,{_GAP}(?:Recueil|Colet|Colect|ECR|EU:C)|{_GAP}\((?:Recueil|Colet|Colect))")

# Os queixosos dos processos do Tribunal Europeu dos Direitos do Homem: «Fulano c. Itália», «Fulano (Série A», «Fulano (62617/00».
_STATES = (
    r"(?:l[ae]s?{_GAP}|l[’']|the{_GAP}|a{_GAP}|o{_GAP}|die{_GAP})?(?:Alb[aâ]n|Austr[aá]l|Aleman|Alemanh|Allemagne|Andorr|Arm[eé]n|[AÁ]ustria|Austria|Autriche|Azerba|Belg|Bélg|Bosn|Bulg|Chipre|Chypre|Cro[aá]|Cyprus|"
    r"Czech|Denmark|Dinamarca|Dänemark|Danemark|Deutschland|Eslov|Espa[gnñ]|Est[oó]n|Finl[aâ]n|Fran[cçk]|Georgia|Geórgia|Germany|Gr[eé]c|Greece|Griechenland|Hungary|Hungria|Hongrie|Ireland|Irland|"
    r"Irlanda|Iceland|Isl[aâ]nd|Ital|Itál|Latvia|Let[oó]n|Lettonie|Lit[uh]|Luxemb|Mac[eé]d|Malt|M[oó]ld|Monaco|Netherlands|Niederlande|Noruega|Norway|Norvège|Norwegen|Österreich|Países{_GAP}Baixos|Pays|"
    r"Pol[oôó]n|Poland|Polen|Pologne|Portugal|Reino{_GAP}Unido|Republik|República|République|Rom[aâeé]n|Roumanie|Rumän|Royaume|Russ|Rússia|San{_GAP}Marin|Schwe|S[eé]r[bv]|Slov|Spa[i]n|Su[eèé]|Suíça|Suiss|"
    r"Sweden|Switzerland|Tschech|Turk|Turq|Türk|Ucr[aâ]n|Ukrain|Ungarn|United{_GAP}Kingdom|Vereinigtes)"
).replace("{_GAP}", _GAP)
_HUMAN_RIGHTS = re.compile(
    rf"(?<![\w.{_HY}/])(?P<name>{_SURS}(?:,{_GAP}{_SURS}){{0,4}}(?:,?{_GAP}(?:e|et|and|und|y){_GAP}{_SURS})?)(?:{_GAP}(?:e|et|and|u\.){_GAP}?(?:o(?:utros|\.)|a\.|others|Others|autres|a\.))?(?:{_GAP}(?:GmbH|AG|AS|SA))?(?:{_GAP}?[\[(]GC[\])])?"
    rf"(?:{_GAP}?(?:/|{_GAP}(?:v\.?|vs\.?|c\.|contra|contre|contro|gegen|against){_GAP}){_STATES}\w*|(?=,?{_GAP}?(?:\((?:CE:ECHR|ainda{_GAP}não{_GAP}publicad[oa]{_GAP}na{_GAP}Recueil{_GAP}des{_GAP}arrêts{_GAP}et|ECLI:CE|S[ée]rie{_GAP}A|Series{_GAP}A|queixa|petição|requête|application|Beschwerde)|\(?(?:n\.?[º°os.]*{_GAP}?)?\d{{3,5}}/\d{{2}}{_GAP}?[,;)§])))"
)
_HUMAN_RIGHTS_COURT = re.compile(
    rf"(?:TEDH|CEDH|EGMR|ECHR|ECtHR|Cour{_GAP}eur\.{_GAP}D\.{_GAP}H\.),?{_GAP}(?i:acórdãos?|arrêts?|judgments?|urteile?|decisão|sentenza|sentencia|sentenze){_GAP}"
    rf"(?P<name>{_SURS}(?:,?{_GAP}(?:e|et|and|und|y){_GAP}{_SURS})?)"
)
# «acórdão Fulano (23)», «the Fulano case»: um processo citado só pelo nome, sem o número ao pé.
_NAMED_CASE = re.compile(
    rf"(?i:(?<!\w)(?:acórdãos?|despachos?|processos?|casos?|jurisprudência|judgments?|orders?|rulings?|cases?|arrêts?|ordonnances?|affaires?|urteile?n?|beschl[uü]ss\w*|rechtssachen?|sentenz[ae]|ordinanz[ae]|"
    rf"cause|causa|sentencias?|autos?|asuntos?|arresten|arrest|zaak)),?{_GAP}(?i:(?:já{_GAP}(?:referid|citad)os?|in|the|in{_GAP}the|(?P<of>of|do|da|dos)|de|dit|précités?|cited|citata|citada),?{_GAP}){{0,2}}[«“\"]?(?P<name>{_SURS}(?:,?{_GAP}(?:e|et|and|und|y){_GAP}{_SURS})?)"
    rf"|(?<!\w)(?:19|20)\d\d,{_GAP}(?P<name3>{_SURS})(?={_GAP}?\()"
    rf"|(?<!\w)[Tt]he{_GAP}(?P<name2>{_SURS}){_GAP}(?:cases?|judgments?|line)(?!\w)"
)
_LAWYER = re.compile(
    rf"(?<![\w.{_HY}/])(?P<name>(?:{_INIT}{_GAP}?)?{_SURS}(?:,?{_GAP}(?:e|et|and|und|y){_GAP}(?:{_INIT}{_GAP}?)?{_SURS})?),{_GAP}(?i:na{_GAP}qualidade{_GAP}de{_GAP}agente|"
    rf"advogad[oa]s?(?![-‑\w])|abogad[oa]s?(?!{_GAP}general)|avocate?s?(?!{_GAP}général|[-‑\w])|avvocat[oi]|rechtsanw\w+|lawyers?|solicitors?|barristers?|QC(?!\w)|BL(?!\w)|membros?{_GAP}d[oa]s?{_GAP}(?:seus?{_GAP}|mesmos?{_GAP})?serviço|"
    rf"consultor[ae]?s?{_GAP}jurídic|en{_GAP}qualité{_GAP}d|acting{_GAP}as{_GAP}|(?:member|principal|legal){_GAP}(?:of{_GAP}(?:its|the)|legal|advis[eo]r))"
)
# «Empresa/IHMI – Fulano (MARCA)»: quem se opôs à marca.
_INTERVENER = re.compile(rf"(?:IHMI|OHMI|OHIM|HABM|OAMI|UAMI|BHIM|EUIPO){_GAP}?[–—-]{_GAP}?(?P<name>{_SURS}(?:,?{_GAP}(?:e|et|and|und|y){_GAP}{_SURS})?)")
_RESIDENT = re.compile(
    rf"(?<![\w.{_HY}/])(?P<name>(?:{_NW}{_GAP}|{_INIT}{_GAP}?){{1,3}}{_SUR}(?:{_GAP}{_SUR}){{0,2}}),{_GAP}(?i:(?:cidad[ãa]o{_GAP}[^,]{{3,20}},{_GAP})?(?:residente|residing|demeurant|wohnhaft|residenti?|wonende|domiciliad[oa]{_GAP}em|living)(?!\w))"
)
_GLUED = re.compile(rf"referid[oa]s?(?:n\.|[a-z]?\()|[a-zç]{_GAP}de{_GAP}(?:19|20)\d\d[{_U}][{_L}]{{3}}")
# «Case 185/80 X v …», em que o nome pode vir mal lido do papel.
_CASE_BEFORE = re.compile(rf"(?i:Cases?|Affaires?|Processos?){_GAP}(?P<cases>[\dC\-‑/, and]{{4,60}}?){_GAP}(?P<name>{_ANY}[^\n/()\[\]]{{0,60}}?){_GAP}(?:v|contra|contre){_GAP}(?=[{_U}])")
_ROW = re.compile(rf"(?m)^[ \u00a0]*(?P<name>{_ANY}(?:{_GAP}(?:{_PART}{_GAP})?{_ANY}){{1,4}}),?[ \u00a0]*$")
_COUNTRIES = set(
    """Portugal Espanha França Itália Alemanha Bélgica Luxemburgo Países Reino Irlanda Grécia Dinamarca Áustria Suécia Finlândia Polónia Hungria República Eslováquia Eslovénia Estónia Letónia
    Lituânia Malta Chipre Bulgária Roménia Croácia Suíça Turquia Noruega Marrocos Argélia Tunísia Estados Spain France Italy Germany Belgium Luxembourg Netherlands United Ireland Greece Denmark
    Austria Sweden Finland Poland Hungary Czech Switzerland Turkey Norway Morocco Algeria Espagne Italie Allemagne Belgique Pays Royaume Irlande Grèce Danemark Autriche Suède Finlande Pologne
    Suisse Turquie Maroc Algérie Grand Belgien Deutschland Frankreich Italien Spanien Niederlande Österreich Griechenland España Italia Alemania Francia Bélgica Lussemburgo Germania Belgio
    Spagna Europa Europe União Union Member Estado""".split()
)

_COMPOSITION = re.compile(
    r"(?is)\b(?:compost[oa] (?:por|pelos?|de|dos)|composed of|composée? de|composta da|compuest[oa] por|integrad[oa] por)\b\s*:?(.{10,900}?)"
    r"(?:\b(?:juízes|juiz|judges?|juges?|giudic[ei]|jueces|juez)\b(?=\s*[,.;)\n]))(?!.{0,3}relat)"
)
_OFFICER = re.compile(
    r"(?i:advogad[oa][-‑]geral|advocate[ -]general|avocate?[ -]général|avvocat[oa] generale|abogad[oa] general|generalanw[aä]lt(?:in)?|secretári[oa]|registrar|greffi(?:er|ère)|cancelliere|secretari[oa]|"
    r"procureur général)\s*:\s*([^\n;]{3,70})"
)


def _tokens(name: str) -> list[str]:
    """As palavras que contam num nome, sem partículas."""
    return [w for w in re.findall(rf"{_ANY}", name) if not re.fullmatch(_PART, w)]


_ACCENTS = {code: base for code in (*range(0x80, 0x530), *range(0x1E00, 0x2000)) if (base := unicodedata.normalize("NFD", chr(code))[0]) != chr(code)}


def _fold(text: str) -> str:
    """O texto sem acentos e com o mesmo tamanho: a mesma pessoa é «Martínez» num documento e «Martinez» noutro."""
    if text.isascii():
        return text
    return text.translate(_ACCENTS)


def key(surname: str) -> str:
    """A forma comum de um apelido: «López‑Real» e «LOPEZ-REAL» são o mesmo."""
    words = (re.sub(rf"[{_HY}]", "-", re.sub(rf"[{_AP}]", "'", _fold(word))).casefold() for word in _tokens(surname))
    return " ".join(re.sub(r"^d'(?=\w{3})", "", word) for word in words)  # «D'Arco» e «d'Arco»


def initials(name: str) -> str:
    parts = re.findall(rf"[{_U}{_L}]+", re.sub(rf"(?<![\w])(?:{_PART})(?![\w])", " ", name)) or re.findall(rf"[{_U}{_L}]+", name)
    return " ".join(part[0].upper() + "..." for part in parts)


def _plain(word: str) -> str:
    """Sem acentos: a lista tem «Noel» e os textos trazem «Noël»."""
    return "".join(letter for letter in unicodedata.normalize("NFD", word) if not unicodedata.combining(letter)).capitalize()


def case_key(celex: str) -> tuple[str, int, int] | None:
    match = re.match(r"6(\d{4})([CTF])\w(\d{4})", celex)
    return (match.group(2), int(match.group(3)), int(match.group(1)) % 100) if match else None


_JOINED = re.compile(r"(?<![\d/])(?:[CTF]?[-‑]?\d{1,4}(?:,\s*|\s+(?:e|and|et|und|a|to|à|bis|en|y)\s+))+$")


def cited_cases(text: str) -> set[tuple[str, int, int]]:
    """Os processos citados. Sem letra só contam os anteriores a 1990; os outros são quase sempre atos («93/98/CE»)."""
    found = set()
    for match in _CITATION.finditer(text):
        year = int(match.group("year"))
        if match.group("court") or 53 <= year <= 89:
            court = match.group("court") or "C"
            found.add((court, int(match.group("num")), year))
            # «Processos apensos 63 e 64/79»: os outros números só trazem o ano no fim.
            joined = _JOINED.search(text, max(0, match.start() - 60), match.start())
            if joined:
                found |= {(court, int(number), year) for number in re.findall(r"\d+", joined.group(0))}
    return found


_CRIMINAL = re.compile(
    r"(?i)^(?:processos?[- ](?:penal|crime|penais)|procedimento penal|processo de extradição|execução de um mandado[^,]*|processo (?:instaurado|intentado|contraordenacional)[^,]*?|"
    r"extradição|pedido de decisão prejudicial[^,]*?)\s*(?:instaurad[oa]s?\s*)?(?:contra|por|relativ[oa] a|de)\s+"
)
# «na qualidade de herdeira de Fulano», «casada com Fulano», «a pedido de Fulano»: o que vem antes do nome.
_BEFORE_PARTY = re.compile(rf"^(?:(?:Casal|Cônjuges|Herdeiros|Sucessores|Héritiers|Succession)\s+)?(?:(?:[{_L}]+|com|e\.?):?\s+|d[’']){{0,8}}(?=[{_U}][{_L}{_U}.])")
_AFTER_PARTY = re.compile(r"\s+(?:e\.\s?[ao]\.?|e\s+(?:mulher|marido|litisconsortes|herdeiros.*|filhos))$")


def _person_after(part: str) -> str:
    """O nome que vem depois de «na qualidade de herdeira de»; «Gemeente te Eindhoven» e nomes entre aspas ficam como estão."""
    rest = _BEFORE_PARTY.sub("", part)
    single = " " not in rest and not re.match(r"(?:e|née?|de solteira|viúva|casada com|a pedido de)[: ]", part)
    return part if single or re.search(r"[\"«“]", part) else rest


def title_parties(title: str | None) -> list[str]:
    """As partes que o título nomeia: o segundo pedaço do título do catálogo, partido em nomes."""
    pieces = [piece.strip(" .") for piece in (title or "").split("#")]
    if len(pieces) < 2:
        return []
    body = re.sub(r"\([^)]*\)", " ", _CRIMINAL.sub("", pieces[1]))
    parts = re.split(r"\s+(?:contra|CONTRA|v\.?|gegen|contre|contro|tegen)\s+|,?\s+ex parte:?\s+|,?\s+(?:agindo|atuando|actuando) por conta de\s+|,?\s+(?:(?:agindo )?(?:na qualidade de|como) )?mandatári[oa] (?:de|para)\s+|,?\s+em representação de\s+|\s+/\s+|,\s+|\s+e\s+(?=[^\W\d_a-zà-ÿ])|\s+e\s+o(?:utros?\b|\.|$|(?=\s))|\s+e\s+outras?|\s+(?:and\s+Others|et\s+autres|and\s+(?=[^\W\d_a-zà-ÿ]))|;|\s+sendo\s+interveniente\w*:?", body)
    cleaned = (re.sub(r"^(?:contra|épouse|viúva|veuve|esposa)\s+", "", re.sub(r"\s+", " ", part).strip(" .,;:«»\"")) for part in parts if part)
    named = (_AFTER_PARTY.sub("", _person_after(part)) for part in cleaned)
    return [re.sub(rf"\s*(?:\s[{_HY}–]|[{_HY}–]\s)\s*", "-", part) for part in named if len(part) > 2]


_NAME_PIECE = re.compile(rf"{_INIT}|{_ANY}|[{_L}]{{1,4}}|[dl][’']{_NW}|[{_AP}][{_L}]")


@dataclass
class Lexicon:
    """O que se aprende na recolha inteira antes de limpar."""

    vocabulary: Mapping[str, int]
    first_names: set[str]
    german_nouns: set[str] = field(default_factory=set)  # em alemão todos os substantivos têm maiúscula
    companies: dict[tuple[str, int, int], set[str]] = field(default_factory=lambda: defaultdict(set))  # processo -> firmas
    company_names: set[str] = field(default_factory=set)
    surnames: set[str] = field(default_factory=set)  # os apelidos de todas as partes que são pessoas
    common_surnames: set[str] = field(default_factory=set)  # os que também são palavras («Costa»): só contam em «de 1998, Costa (»
    company_leads: set[str] = field(default_factory=set)  # a primeira palavra de cada firma com forma jurídica
    known_surnames: set[str] = field(default_factory=set)  # a lista de apelidos de config/
    _learned: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))
    officers: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))  # apelido -> iniciais
    people: dict[tuple[str, int, int], set[str]] = field(default_factory=lambda: defaultdict(set))  # processo -> partes

    def add_german_nouns(self, german: Mapping[str, int], others: Mapping[str, int], *, minimum: int = 8) -> None:
        """As palavras com maiúscula que muitos documentos alemães trazem e os outros quase não. Recebe, por palavra, em quantos
        documentos aparece. Os nomes próprios ficam de fora."""
        self.german_nouns = {
            word for word, count in german.items() if count >= minimum and count >= 1.5 * others.get(word, 0) and word not in self.first_names
        }

    def add_officers(self, counts: Mapping[tuple[str, str], int], *, minimum: int = 3) -> None:
        """Os nomes que a composição do tribunal traz em `minimum` documentos ou mais (os outros podem ser gralhas)."""
        for (surname, letter), count in counts.items():
            if count >= minimum and len(surname) > 2:
                self.officers[surname].add(letter)

    def add_person(self, celex: str, party: str) -> None:
        case = case_key(celex)
        if case:
            self.people[case].add(party)
        words = _tokens(party)
        surname = self.split_party(party)[1]
        self.surnames.add(key(surname))
        for word in _tokens(surname)[-1:]:
            for part in {word, *re.split(rf"[{_HY}]", word)}:
                if len(part) > 3 and part not in _STOP:
                    (self.common_surnames if self.common(part) else self.surnames).add(key(part))
        if len(words) > 1 and not self.common(words[0]) and re.fullmatch(_NW, words[0]) and party.startswith(words[0]):
            # Um nome próprio que a lista não tem só se aprende quando duas partes diferentes o usam.
            self._learned[words[0]].add(words[-1])
            if len(self._learned[words[0]]) >= 2:
                self.first_names.add(words[0])

    def split_party(self, party: str) -> tuple[str, str]:
        """Os nomes próprios (ou iniciais) e os apelidos de uma parte."""
        initial = re.match(rf"{_INIT}{_GAP}?", party)
        if initial:
            return initial.group(0), party[initial.end() :]
        words = _tokens(party)
        count = 0
        while count < len(words) - 1 and self.is_first(words[count]):
            count += 1
        rest = (words[count:] or words)[0]
        position = party.index(rest)
        while (before := re.search(rf"(?<!\w){_PART}{_GAP}?$", party[:position])) and before.start() > 0:
            position = before.start()
        return party[:position], party[position:]

    def add_company(self, celex: str, party: str) -> None:
        """As palavras com que uma firma se chama no texto: «Boehringer Ingelheim» de «Boehringer Ingelheim GmbH»."""
        organisation = _ORG.search(party)
        lead = re.match(rf"{_ANY}(?:{_GAP}{_ANY})*", party[: organisation.start()].strip() if organisation else party)
        case = case_key(celex)
        if lead and organisation:
            self.company_leads.add(key(_tokens(lead.group(0))[0]) if _tokens(lead.group(0)) else "")
        if lead and case and lead.group(0) not in _STOP:
            self.companies[case].add(lead.group(0))
            if len(_tokens(lead.group(0))) >= 2 or _PARTICLE_NAME.match(lead.group(0)):
                self.company_names.add(key(lead.group(0)))

    def add_doubtful(self, celex: str, party: str) -> None:
        """Um nome de uma só palavra sem indícios no seu processo: firma se outro título o traz como firma; senão pessoa, porque na
        dúvida se corta. Chama-se depois de aprendidas todas as firmas."""
        (self.add_company if key(party) in self.company_leads else self.add_person)(celex, party)

    def common(self, word: str) -> bool:
        """Uma palavra que na recolha aparece tanto em minúscula como com maiúscula («Direito», «Costa» não)."""
        if word in _STOP or word.capitalize() in _STOP or word in _PLACES:
            return True
        parts = re.split(rf"[{_HY}]", word)
        if len(parts) > 1 and all(len(part) > 1 and self.common(part) for part in parts):  # «Decreto‑Lei», «Estado‑Membro»
            return True
        if word.capitalize() in self.german_nouns or self.vocabulary.get(word.capitalize(), 0) >= 40000:
            return True
        lower = self.vocabulary.get(word.lower(), 0)
        return lower >= 5 and lower >= 0.3 * self.vocabulary.get(word.capitalize(), 0)

    def never_lowercase(self, words: list[str]) -> bool:
        """A palavra a seguir a um nome próprio duvidoso («Ali», «Sean») só pode ser um apelido."""
        word = words[0] if words else ""
        return bool(
            len(word) > 2 and re.fullmatch(_NW, word) and self.vocabulary.get(word.lower(), 0) <= 2 and self.vocabulary.get(word, 0) < 3000
            and not self.common(word) and not _ORG.search(word) and key(word) not in self.company_leads
        )

    def is_first(self, word: str) -> bool:
        parts = re.split(rf"[{_HY}]", word)
        if word in _DOUBTFUL_FIRST_NAMES:
            return True
        return all(part.capitalize() in self.first_names or _plain(part) in self.first_names for part in parts) and word not in _STOP

    def is_person(self, party: str) -> bool | None:
        """Uma parte do título: pessoa (True), outra coisa (False) ou por decidir no texto (None)."""
        if _ORG.search(party) or not all(_NAME_PIECE.fullmatch(piece) for piece in re.sub(r"\.(?=\S)", ". ", party).split()):
            return False
        if re.match(rf"(?:Lord|Lady|Sir|Baron|Dr\.?|Prof\.?|Mme|Mrs?\.?|Frau|Herr){_GAP}{_ANY}", party):
            return True
        words = _tokens(party)
        if not words or all(_PSEUDO.fullmatch(word) for word in words) or len(words) > 14:
            return False
        if re.match(rf"{_INIT}{_GAP}?", party) or (len(words) >= 2 and self.is_first(words[0])):
            odd = {word for word in words[1:] if word in _STOP}
            return not odd or (odd <= _STOP_IN_NAMES and not self.common(words[0]))
        if len(words) > 6:
            return False
        if len(words) >= 2 and not any(word in _STOP for word in words) and any(key(word) in self.known_surnames for word in words[1:]):
            return None
        if any(word in _STOP for word in words) or self.common(words[-1]) or (len(words) == 1 and self._not_a_surname(words[0])):
            return False
        if len(words) > 1 and any(self.common(word) for word in words) and not self.is_first(words[0]) and len(words) > 2:
            return False
        return None  # «Primo» e «Rosa» também são palavras: decide o texto

    def _not_a_surname(self, word: str) -> bool:
        """Uma só palavra que é sigla, país, terra ou firma com hífen («Maxiflor‑Promoção»)."""
        parts = re.split(rf"[{_HY}]", word)
        return word.isupper() or word in _PLACES or bool(re.match(_STATES, word)) or len(parts) > 1 and any(self.common(part.capitalize()) or _ORG.search(part) for part in parts)

    def may_be_person(self, name: str) -> bool:
        words = _tokens(name)
        return (
            len(words) >= 2
            and not _ORG.search(name)
            and not any(self.common(word) or self.officers.get(key(word)) for word in words)
            and all(re.fullmatch(_NW, word) for word in words)
        )

    def may_be_case_name(self, name: str) -> bool:
        """Um processo citado só pelo nome, que nenhum título da recolha explica: na dúvida é uma pessoa."""
        words = _tokens(name)
        return not (
            _ORG.search(name) or key(name) in self.company_names or self.officers.get(key(name)) or key(words[0]) in self.company_leads
            or any(self.common(word) or word.isupper() or word in _COUNTRIES or re.match(rf"{_STATES}\w*$", word) for word in words)
        )

    def is_officer(self, first: str, surname: str) -> bool:
        letters = self.officers.get(key(surname))
        return bool(letters) and (not first or first[0].upper() in letters or not letters - {""})


def named_as_person(text: str, party: str) -> bool | None:
    """Uma parte que o título não deixa decidir: pessoa se o texto a trata por «Mr», «Sr.»… ou lhe põe um nome próprio
    ou inicial antes; e, com duas palavras ou mais, na dúvida, também. Com uma só palavra e sem indício nenhum fica por decidir (None)."""
    words = _tokens(party)
    last = re.escape(words[-1])
    if re.search(rf"(?<![\w.])(?:{_TITLES}){_GAP}+(?:[^\s,;.]+{_GAP}|{_INIT}{_GAP}?){{0,4}}{last}(?!\w)", text) or re.search(
        rf"(?<![\w.{_HY}])[{_U}]\.{_GAP}{last}(?!\w)", text
    ):
        return True
    if len(words) == 1:
        return True if _PARTICLE_NAME.fullmatch(party) else False if _treated_as_company(text, party) else None
    return len(words) >= 2 and all(re.fullmatch(_NW, word) for word in words) and all(
        re.fullmatch(_PART, piece) or not piece[0].islower() for piece in party.split()
    )


def _treated_as_company(text: str, party: str) -> bool:
    """Um nome de uma só palavra («Fulano», «Orkem») é de uma firma quando o texto lhe põe a forma jurídica, a sede, a palavra
    «sociedade» ou, em português, o artigo feminino."""
    name = re.escape(party)
    legal = r"S\.?A\.?S?|S\.?p\.?A|S\.?[rR]\.?[lL]|GmbH|AG|KG|OHG|SE|N\.?V|B\.?V|Ltd|Limited|plc|PLC|LLC|Inc|Corp|Lda|SARL|SPRL|BVBA|ASBL|A/S|ApS|AB|Oy|Oyj|Kft|Zrt|Bt|UAB|SIA|EOOD|OOD|AD|AE|EPE|GIE|SL|SCA|SNC"
    return bool(
        re.search(rf"(?i:(?<!\w){name})(?:{_GAP}[^\s,;.()]+){{0,4}},?{_GAP}(?:{legal})(?!\w)", text)
        or re.search(rf"(?i:sociedades?|empresas?|firmas?|sociétés?|entreprises?|company|companies|undertakings?|firm|gesellschaft|società|impresa|sociedad|associação|association|grupo|group){_GAP}[«“\"]?(?i:{name})(?!\w)", text)
        or re.search(rf"(?i:(?<!\w){name}),?{_GAP}(?:com sede|estabelecida|established|whose registered|having its|établie|dont le siège|ayant son siège|mit Sitz|con sede|stabilita|gevestigd)", text)
        or len(re.findall(rf"(?<!\w)(?:[Dd]a|[Pp]ela|[Nn]a){_GAP}{name}(?!\w)", text)) >= 2
    )


def residents_in(text: str) -> list[str]:
    """Quem a abertura diz que reside num sítio é uma pessoa («Fulano, residente em Valência»): também os que o título não nomeia."""
    return [re.sub(rf"^(?:{_TITLES}){_GAP}", "", match.group("name")) for match in _RESIDENT.finditer(text[:8000])]


def officers_in(text: str) -> Counter[tuple[str, str]]:
    """Os juízes, advogados-gerais e secretários que a abertura do documento identifica: (apelido, inicial)."""
    found: Counter[tuple[str, str]] = Counter()
    opening = text[:15000]
    blocks = [match.group(1) for match in _COMPOSITION.finditer(opening)] + [match.group(1) for match in _OFFICER.finditer(opening)]
    for block in blocks:
        for match in _INITIAL_NAME.finditer(truecase_names(block)):
            surname = re.split(rf"{_GAP}(?:Sr|Sra)\b", match.group("sur"))[0]
            found[key(surname), match.group("first")[0]] += 1
    return found


def truecase_names(text: str) -> str:
    return re.sub(rf"(?<![\w]){_UW}(?![\w])", lambda m: "".join(p.capitalize() for p in re.split(rf"([{_AP}{_HY}])", m.group(0))), text)


def mostly_upper(text: str) -> bool:
    letters = [char for char in text if char.isalpha()]
    return len(letters) > 20 and sum(char.isupper() for char in letters) > 0.7 * len(letters)


def truecase(text: str, lexicon: Lexicon) -> str:
    """Um parágrafo em maiúsculas (textos ingleses até meados dos anos 80) em escrita normal, com o mesmo tamanho:
    minúsculas nas palavras que a recolha conhece em minúscula, inicial maiúscula nas outras."""

    def word(match: re.Match[str]) -> str:
        raw = match.group(0)
        low = raw.lower()
        if len(low) != len(raw):
            return raw
        if len(raw) == 1:
            return raw
        plain, capital = lexicon.vocabulary.get(low, 0), lexicon.vocabulary.get(raw.capitalize(), 0)
        if raw.capitalize() in ("Mr", "Mrs", "Miss"):
            return raw.capitalize()
        return low if plain >= 3 and plain > 0.3 * capital else raw[0] + low[1:]

    return re.sub(r"[^\W\d_]+", word, text)


@dataclass(frozen=True)
class Change:
    kind: str
    original: str
    replacement: str


def _company_at(text: str, start: int, end: int) -> bool:
    """Se o nome está dentro de uma firma: a sequência com maiúscula que o rodeia traz uma palavra de empresa."""
    after = re.match(rf"(?:{_GAP}(?:&{_GAP})?(?:{_PART}{_GAP})?(?:{_ANY}|[{_U}]\.)){{0,5}}(?:,?{_GAP}(?:S\.?[AL]\.?|S\.?p\.?A|S\.?r\.?l|GmbH|Ltd|Inc|AG|KG|plc|BV|NV|N\.V|B\.V|SARL|SPRL|Lda|Co\.|Cie|A/S|AB|Oy|OHG|LLC))?", text[end : end + 90])
    tail = after.group(0) if after else ""
    before = re.search(rf"(?:(?:{_ANY}|&){_GAP}){{1,3}}$", text[max(0, start - 60) : start])
    head = before.group(0) if before else ""
    return bool(re.search(r"(?<!\w)(?:S\.?A\.?S?|S\.?p\.?A|S\.?[rR]\.?[lL]|GmbH|mbH|Ltd|Limited|Inc|Corp|AG|KG|OHG|plc|BV|NV|N\.V|B\.V|SARL|SPRL|Lda|Co|Cie|A/S|AB|Oy|LLC|LLP|SL|S\.L)(?!\w)", tail)
                or re.search(r"&", tail[:4]) or re.search(r"(?:Société|Firma|Établissements|Etablissements|Ets|Fratelli|Gebr|Gebrüder|Fundação|Fondation|Stiftung|Stichting|Hospital|Hotel|Universidade|Université|University|Universität|Banco|Banca|Bank|&)\W*$", head))


def _opening_end(text: str) -> int:
    """Onde acaba a parte que nomeia as partes. Nos reenvios antigos elas vêm depois de «que tem por objeto um pedido…», antes de «## Objeto»."""
    for mark in (r"## Objeto", r"## Fundamentação", r"tem por objec?to"):
        if found := re.search(mark, text[:12000]):
            return found.start()
    return 0


def find_people(text: str, view: str, lexicon: Lexicon) -> list[tuple[int, int, str, str, str]]:
    """Os nomes de pessoas de um texto: (início, fim, nomes próprios, apelidos, regra). `view` é o texto em escrita normal."""
    found: list[tuple[int, int, str, str, str]] = []
    represented = [(match.start(), min(len(view), match.start() + 400)) for match in _REPRESENT.finditer(view)]
    index = 0

    def in_representation(position: int) -> bool:
        nonlocal index
        if index and represented[index - 1][1] >= position:  # outra regra voltou ao princípio do texto
            index = 0
        while index < len(represented) and represented[index][1] < position:
            index += 1
        return index < len(represented) and represented[index][0] <= position

    def trim(surname: str, *, lenient: bool) -> str:
        """Corta o apelido na primeira palavra comum («Müller Rechtsanwalt», «Schmid Professor»)."""
        end = number = 0
        for match in re.finditer(_ANY, surname):
            word = match.group(0)
            if re.fullmatch(_PART, word) and match.end() < len(surname):
                continue
            if (word in _STOP and not (lenient and number == 0 and word in _STOP_IN_NAMES)) or (lexicon.common(word) and not (lenient and number == 0)):
                break
            number += 1
            end = match.end()
        return surname[:end]

    # Na abertura, onde estão as partes, um nome próprio basta: o apelido pode ser uma palavra comum.
    opening = min(_opening_end(view), 6000)

    for match in _INITIAL_NAME.finditer(view):
        first = match.group("first")
        if first.split(".")[0] in _NOT_INITIAL or re.fullmatch(r"[IVXL]\.", first) and lexicon.common(_tokens(match.group("sur") + " ")[0] if _tokens(match.group("sur")) else "O"):
            continue
        surname = trim(match.group("sur"), lenient=in_representation(match.start()))
        if surname and (len(key(surname)) > 2):
            found.append((match.start(), match.start("sur") + len(surname), first, surname, "inicial"))
    for match in _TITLED.finditer(view):
        name = trim(match.group("name"), lenient=match.group("title") in ("Mr", "Mrs", "Mme", "Herr", "Frau", "Mr.", "Mrs."))
        if match.group("title")[1:].startswith(("dvogad", "vocat", "vvocat", "bogad")) and name[:1].islower():
            continue  # «o advogado da Bosch», «o avvocato del Tribunale»
        if name and _tokens(name):
            found.append((match.start("name"), match.start("name") + len(name), "", name, "tratamento"))
    for match in _TITLED_LIST.finditer(view):
        for piece in re.finditer(rf"(?P<first>{_INIT}{_GAP}?)?(?P<sur>{_SURS})", match.group("names")):
            name = trim(piece.group("sur"), lenient=False)
            if name and _tokens(name):
                start = match.start("names") + piece.start()
                kind = "advogado" if re.match(r"(?i:advogad|avocat|avvocat|lawyer|doutor|rechtsanw|escritório|gabinete)", match.group(0)) else "tratamento"
                found.append((start, match.start("names") + piece.start("sur") + len(name), (piece.group("first") or "").strip(), name, kind))
    for match in _BY.finditer(view):
        words = _tokens(match.group("name"))
        if words and in_representation(match.start()) and not any(lexicon.common(word) for word in words) and not _ORG.search(match.group("name")):
            count = len(words) > 1
            found.append((match.start("name"), match.end("name"), words[0] if count else "", " ".join(words[1:]) if count else words[0], "nome"))
    for match in _PARTICLE_NAME.finditer(view):
        if not lexicon.common(match.group("name")) and not _ORG.search(match.group(0)) and key(match.group(0)) not in lexicon.company_names:
            found.append((match.start(), match.end(), "", match.group(0), "particula"))
    for match in _ROW.finditer(view):  # uma linha só com um nome, também «Apelido Nome» (listas de recorrentes, assinaturas)
        name = match.group("name")
        words = _tokens(name)
        if len(words) >= 2 and any(lexicon.is_first(word) for word in words) and not any(lexicon.common(word) for word in words) and not _ORG.search(name):
            if lexicon.is_first(words[0]):
                found.append((match.start("name"), match.end("name"), words[0], name[name.index(words[0]) + len(words[0]) :].strip(), "nome"))
            else:
                found.append((match.start("name"), match.end("name"), words[-1], name[: name.rindex(words[-1])].strip(), "nome"))
    position = 0
    while match := _FULL_NAME.search(view, position):
        first = match.group("first")
        if not lexicon.is_first(first) or (lexicon.common(first) and not (lexicon.never_lowercase(_tokens(match.group("sur"))) or in_representation(match.start()))):
            position = match.start() + len(first)
            continue
        body = view[match.end("first") : match.end()]
        surname = trim(body.lstrip(" \u00a0"), lenient=match.start() < opening or in_representation(match.start()))
        lead = len(body) - len(body.lstrip(" \u00a0"))
        if surname:
            end = match.end("first") + lead + len(surname)
            found.append((match.start(), end, first, surname, "nome"))
            position = end
        else:
            position = match.start() + len(first)
    return found


def _flexible(name: str) -> str:
    """O nome como expressão: qualquer espaço ou hífen entre as palavras."""
    parts = [re.escape(part) for part in re.split(rf"[\s{_HY}]+", _fold(name)) if part]
    return rf"[\s{_HY}]+".join(re.sub(rf"[{_AP}]", f"[{_AP}]", part) for part in parts)


def anonymize_document(
    fields: Mapping[str, str],
    lexicon: Lexicon,
    *,
    celex: str = "",
    entities: Iterable[str] = (),
    known: Iterable[str] = (),
    inflected: bool = False,
) -> tuple[dict[str, str], list[Change]]:
    """Limpa os textos de um documento; os nomes achados num campo saem de todos.

    `entities` são nomes de pessoas que o reconhecimento de entidades achou (usa-se nos textos em grego, em que o
    título traz as partes noutro alfabeto). `known` são os nomes que já se tiraram do original, quando o texto é uma
    tradução; `inflected` diz que o texto está numa língua que declina os nomes."""
    text_all = "\n\n".join(fields.values())
    views = {}
    for name, text in fields.items():
        paragraphs = re.split(r"(\n+)", text)
        views[name] = "".join(truecase(part, lexicon) if mostly_upper(part) else part for part in paragraphs)
        views[name] = _LANDMARK.sub(lambda match: match.group(0).lower(), views[name])
    # Quem é parte: neste processo e nos que ele cita. Estes nomes saem mesmo que um juiz tenha o mesmo apelido.
    own = set(lexicon.people.get(case_key(celex) or ("", 0, 0), set()))
    own |= {name for view in views.values() for name in residents_in(view) if lexicon.is_person(name) is not False}
    own_full = {key(party) for party in own}
    parties = set(own) | {name for name in entities if lexicon.may_be_person(name)}
    for case in cited_cases(text_all):
        parties |= lexicon.people.get(case, set())
    firms = {firm for case in ({case_key(celex)} | cited_cases(text_all)) for firm in lexicon.companies.get(case, ())}
    firm_words = {key(firm) for firm in firms} | {key(_tokens(firm)[0]) for firm in firms if _tokens(firm)}
    # «Fulano e Fulano International/Conselho»: a pessoa que deu o nome à firma sai, e leva o nome da firma atrás.
    firm_words -= {key(name) for party in parties for name in (lexicon.split_party(party)[1], *_tokens(party)[-1:])}
    surnames: dict[str, str] = {}  # apelido -> regra
    own_keys: set[str] = set()
    for party in parties:
        surname = lexicon.split_party(party)[1]
        rest = _tokens(surname)
        surnames[surname] = "parte"
        if party in own:
            own_keys.add(key(surname))
        for word in {rest[0], rest[-1]} if len(rest) > 1 else set():
            surnames.setdefault(word, "parte" if word not in _STOP else "nome")
        for word in rest[1:-1]:  # «Ritter von Fulano und Beltrano» é citado por «von Fulano»
            if len(word) > 3 and not lexicon.is_first(word):
                surnames.setdefault(word, "nome")
        for word in rest[-1:]:  # «Viúva Fulano-Beltrano» é citada só por «Beltrano»
            for part in re.split(rf"[{_HY}]", word)[1:]:
                if len(part) > 3:
                    surnames.setdefault(part, "nome")

    changes: list[Change] = []
    spans: dict[str, list[tuple[int, int, str]]] = {name: [] for name in fields}
    kept: dict[str, list[tuple[int, int]]] = {name: [] for name in fields}
    for name, view in views.items():
        for start, end, first, surname, kind in find_people(fields[name], view, lexicon):
            full = key(view[start:end])
            if (_company_at(view, start, end) and full not in own_full) or (kind == "nome" and (_ORG.search(view[start:end]) or full in lexicon.company_names)):
                kept[name].append((start, end))
                continue
            own_party = key(surname) in own_keys
            title_first = ""
            if kind == "tratamento":
                initial = re.match(_INIT, surname)
                words = _tokens(surname)
                if initial:
                    title_first, surname = initial.group(0), surname[initial.end() :].strip()
                elif len(words) > 1 and lexicon.is_first(words[0]):
                    title_first, surname = words[0], surname[surname.index(words[0]) + len(words[0]) :].strip()
            if not own_party and kind != "advogado" and (lexicon.is_officer(first or title_first, surname) or ((not re.match(_INIT, first or title_first) or len(_tokens(surname)) > 1) and lexicon.officers.get(full))):
                kept[name].append((start, end))
                continue
            if not own_party and kind != "tratamento" and _WORK_AFTER.match(view[end : end + 90]):
                kept[name].append((start, end))
                continue
            spans[name].append((start, end, kind))
            words = _tokens(surname)
            surnames.setdefault(surname, kind)
            if len(words) > 1:
                for word in (words[0], words[-1]):
                    surnames.setdefault(word, kind)

    if inflected:  # «Fulanam», «Fulanovi»: o radical do apelido de uma parte, com outra terminação
        stems = {word[:-1] if word[-1] in "aeiouysš" else word for party in own for word in _tokens(lexicon.split_party(party)[1]) if len(word) > 4 and not lexicon.common(word)}
        if stems:
            declined = re.compile(rf"(?<![\w{_HY}])(?:{'|'.join(sorted(map(_flexible, stems), key=len, reverse=True))})[{_L}]{{1,5}}(?![\w])")
            for name, view in views.items():
                spans[name] += [(*match.span(), "apelido") for match in declined.finditer(_fold(view)) if not lexicon.common(view[match.start() : match.end()])]
    already = {name for name in known if any(word not in _STOP and not lexicon.common(word) for word in _tokens(truecase_names(name))) and len(key(name)) > 2}
    for name in list(already):  # «J. Fulano» no original pode ser só «Fulano» na tradução
        surname = lexicon.split_party(truecase_names(name))[1]
        if len(key(surname)) > 3 and not all(word in _STOP or lexicon.common(word) for word in _tokens(surname)) and not lexicon.is_officer("", surname) and key(surname) not in firm_words:
            already.add(surname)
    if already:
        forms = {_flexible(form) for name in already for form in (name, truecase_names(name))}
        again = re.compile(rf"(?<![\w{_HY}])(?:{'|'.join(sorted(forms, key=len, reverse=True))})(?![\w])")
        for name, view in views.items():
            for match in again.finditer(_fold(view)):
                if not any(a <= match.start() and match.end() <= b for a, b in kept[name]) and not _company_at(view, *match.span()):
                    spans[name].append((*match.span(), "original"))

    # Os advogados e agentes: um juiz não representa ninguém, por isso aqui o apelido de um juiz não protege.
    for name, view in views.items():
        for block in _COUNSEL.finditer(view):
            for match in _COUNSEL_NAME.finditer(view, block.start(), block.end()):
                words = _tokens(match.group("name"))
                if not words or _ORG.search(match.group("name")) or any(word in _PROFESSIONS for word in words) or any(word in _STOP and word not in _STOP_IN_NAMES or word in _PLACES or word in _COUNTRIES or word.isupper() for word in words):
                    continue
                if len(words) == 1 and words[0] in _STOP or (all(lexicon.common(word) for word in words) and not re.match(_INIT, match.group("name"))) or _company_at(view, *match.span("name")):
                    continue
                spans[name].append((*match.span("name"), "advogado"))
                if not lexicon.is_officer("", words[-1]) and not lexicon.common(words[-1]):
                    surnames.setdefault(words[-1], "advogado")

    # Os queixosos citados do Tribunal Europeu dos Direitos do Homem saem também onde o texto só repete o apelido.
    for name, view in views.items():
        for match in (*_HUMAN_RIGHTS.finditer(view), *_HUMAN_RIGHTS_COURT.finditer(view)):
            for piece in re.split(rf",?{_GAP}(?:e|et|and|und|y){_GAP}|,{_GAP}", match.group("name")):
                piece = re.sub(rf"^(?:{_PART}{_GAP})?(?:{_UW}{_GAP})+(?={_NW})", "", piece)  # «acórdãos do TEDH Fulano c. Itália»
                words = _tokens(piece)
                if not words or _ORG.search(piece) or re.match(_STATES, piece) or any(word in _STOP or word.isupper() for word in words) or all(lexicon.common(word) for word in words):
                    continue
                spans[name].append((view.index(piece, match.start()), view.index(piece, match.start()) + len(piece), "citacao"))
                surnames.setdefault(piece, "parte")

    # Os apelidos soltos, em todo o documento.
    usable = []
    for surname, kind in surnames.items():
        words = _tokens(surname)
        if not words or len(key(surname)) < 3 or (len(words) == 1 and (words[0] in _STOP or lexicon.common(words[0]) and kind != "parte")):
            continue
        if kind != "parte" and (lexicon.is_officer("", surname) or key(surname) in firm_words) or key(surname) in firm_words - own_keys:
            continue
        usable.append(surname)
    result = {}
    if usable:
        ordered = sorted({_flexible(item) for item in usable}, key=len, reverse=True)
        ordered += sorted({_flexible(item.upper()) for item in usable if len(item) > 3}, key=len, reverse=True)
        loose = re.compile(rf"(?<![\w{_HY}])(?:{'|'.join(ordered)})(?![\w])")
        if len(_GLUED.findall(text_all)) >= 8:  # dois ou três textos da fonte têm as palavras coladas: «2006Fulano», «Fulanojá»
            long = [item for item in ordered if len(item) >= 4]
            loose = re.compile(rf"(?<![{_U}{_HY}])(?:{'|'.join(long)})" + (rf"|{loose.pattern}"))
        for name, view in views.items():
            for match in loose.finditer(_fold(view)):
                start, end = match.span()
                if any(a <= start and end <= b for a, b in kept[name]) or (_company_at(view, start, end) and key(view[start:end]) not in own_full):
                    continue
                spans[name].append((start, end, "apelido"))
    cited: set[str] = set()
    for name, view in views.items():
        for match in _CASE_NAME.finditer(view):
            called = re.sub(rf"^[Ii]n{_GAP}[{_AP}]t{_GAP}", "", match.group("name"))
            if any(word in _STOP or word.isupper() for word in _tokens(called)) or all(word in _PLACES or word in _COUNTRIES for word in _tokens(called)) or _ORG.search(called) or key(called) in firm_words or lexicon.officers.get(key(called)):
                continue
            case = next(iter(cited_cases(view[match.end("name") : match.end() + 45])), None)
            unknown = case and case not in lexicon.people and case not in lexicon.companies  # um processo que não temos
            if key(called) in lexicon.surnames or (case in lexicon.people and key(called) not in lexicon.company_names and case not in lexicon.companies) or (unknown and not any(lexicon.common(word) for word in _tokens(called))):
                spans[name].append((match.start("name"), match.end("name"), "citacao"))
        for match in _CASE_AFTER.finditer(view):
            called = match.group("name")
            case = next(iter(cited_cases(view[match.start() : match.start("name")])), None)
            if key(called) not in firm_words and case not in lexicon.companies and (key(called) in lexicon.surnames or lexicon.may_be_case_name(called)):
                spans[name].append((*match.span("name"), "citacao"))
        for match in _CASE_BEFORE.finditer(view):
            cases = cited_cases(match.group("cases"))
            if any(case in lexicon.people for case in cases) and not _ORG.search(match.group("name")):
                for word in re.finditer(_NW, match.group("name")):
                    if word.group(0) not in _STOP and not lexicon.common(word.group(0)):
                        spans[name].append((match.start("name") + word.start(), match.start("name") + word.end(), "citacao"))
        for pattern, kind in ((_NAMED_CASE, "citacao"), (_INTERVENER, "citacao"), (_LAWYER, "advogado")):
            for match in pattern.finditer(view):
                group = next(name for name, value in match.groupdict().items() if value and name.startswith("name"))
                through = match.groupdict().get("of")  # «processo da Bosch», «acórdão do Bundesgerichtshof»: só apelidos conhecidos
                offset = match.start(group)
                for piece in re.finditer(rf"(?:{_INIT}{_GAP}?)?{_SURS}", match.group(group)):
                    words = _tokens(piece.group(0))
                    odd = {word for word in words if word in _STOP or word in _PLACES or word.isupper()}
                    if (kind == "advogado" and len(words) > 1 and words[0] not in odd) or (pattern is _INTERVENER and len(words) > 1):
                        odd -= _STOP_IN_NAMES
                    if not words or odd or _ORG.search(piece.group(0)):
                        continue
                    if kind == "advogado":
                        cut = not all(lexicon.common(word) for word in words) and not _company_at(view, offset + piece.start(), offset + piece.end())
                    elif pattern is _INTERVENER:
                        cut = key(piece.group(0)) in lexicon.surnames or lexicon.is_first(words[0]) or any(key(word) in lexicon.known_surnames for word in words) or (
                            len(words) > 1 and key(piece.group(0)) not in lexicon.company_names and key(words[0]) not in lexicon.company_leads and not all(lexicon.common(word) for word in words)
                        )
                    else:
                        called = key(piece.group(0))
                        known = called in lexicon.surnames or (group == "name3" and called in lexicon.common_surnames)
                        unknown = group == "name" and not through and lexicon.may_be_case_name(piece.group(0))
                        cut = (known or unknown) and called not in firm_words
                        if cut and len(called) > 4 and not all(lexicon.common(word) for word in words):
                            cited.add(piece.group(0))
                    if cut:
                        spans[name].append((offset + piece.start(), offset + piece.end(), kind))
    # O nome por que se citou um processo sai também onde o texto só o repete.
    again = re.compile(rf"(?<![\w{_HY}])(?:{'|'.join(sorted(map(_flexible, cited), key=len, reverse=True))})(?![\w])") if cited else None
    for name, view in views.items():
        if again:
            for match in again.finditer(_fold(view)):
                if not any(a <= match.start() and match.end() <= b for a, b in kept[name]) and not _company_at(view, *match.span()):
                    spans[name].append((*match.span(), "citacao"))
        spans[name] = [_extend(view, span, lexicon) for span in spans[name]]
    for name, text in fields.items():
        result[name] = _cut_home_town(_apply(text, spans[name], changes), lexicon, changes)
        result[name] = _remove_contacts(result[name], changes)
    return result, changes


def _extend(view: str, span: tuple[int, int, str], lexicon: Lexicon) -> tuple[int, int, str]:
    """Junta ao apelido solto a palavra de nome que lhe está colada («Fulano Beltrano»)."""
    start, end, kind = span
    joined = re.match(rf"[{_HY}]{_NW}(?![\w])", view[end : end + 40])  # «Fulano‑Beltrano»
    if joined:
        end += joined.end()
    if kind != "apelido":
        return start, end, kind

    def belongs(word: str) -> bool:
        return not lexicon.common(word) and not _ORG.search(word) and not lexicon.officers.get(key(word)) and not re.fullmatch(_PART, word)

    for _ in range(3):  # «José Manuel T.»
        before = re.search(rf"(?<![\w.{_HY}/])(?P<word>{_NW}){_GAP}(?:{_PART}{_GAP})?$", view[max(0, start - 50) : start])
        if not before or not belongs(before.group("word")):
            break
        start -= len(before.group(0))
    after = re.match(rf"{_GAP}(?:{_PART}{_GAP})?(?P<word>{_NW})(?![\w])", view[end : end + 50])
    if after and belongs(after.group("word")):
        end += after.end()
    return start, end, kind


def _apply(text: str, spans: list[tuple[int, int, str]], changes: list[Change]) -> str:
    out, position = [], 0
    merged: list[list] = []
    for start, end, kind in sorted(spans):
        if merged and start < merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end, kind])
    for start, end, kind in merged:
        original = text[start:end]
        replacement = initials(original)
        changes.append(Change(kind, original, replacement))
        out += [text[position:start], replacement]
        position = end
    return "".join(out) + text[position:]


def _remove_contacts(text: str, changes: list[Change]) -> str:
    def cut(kind: str, group: int | str = 0):
        def replace(match: re.Match[str]) -> str:
            start, end = match.start(group) - match.start(), match.end(group) - match.start()
            changes.append(Change(kind, match.group(group), "..."))
            return match.group(0)[:start] + "..." + match.group(0)[end:]

        return replace

    text = _EMAIL.sub(cut("email"), text)
    text = _IBAN.sub(cut("iban"), text)
    text = _PHONE.sub(cut("telefone", 1), text)
    text = _BIRTH.sub(cut("nascimento", 1), text)
    text = _ADDRESS.sub(cut("morada"), text)
    text = _HOME.sub(lambda match: _without_home(match, changes), text)
    residence = cut("residencia", "place")
    return _RESIDENCE.sub(lambda match: match.group(0) if _is_country(match.group("place")) else residence(match), text)


_CITIES = set(
    "Bruxelas Brussels Bruxelles Paris Londres London Roma Rome Milão Milan Milano Lisboa Porto Madrid Barcelona Berlim Berlin Hamburg Hamburgo München Munique Köln Colónia Frankfurt Wien Viena Atenas Dublin Haia "
    "Amsterdam Amesterdão Rotterdam Roterdão Copenhaga Estocolmo Helsínquia Varsóvia Praga Budapeste Strasbourg Estrasburgo Genebra Lugano Nice Oviedo Munich Nuremberg Lyon Liège Bonn Turim Nápoles".split()
)
_HOME_TOWN = re.compile(
    rf"(?P<who>(?:[{_U}]\.\.\.{_GAP}?)+,{_GAP}(?:(?:médic|comerciante|agricultor|estudante|advogad|empresári|engenheir|arquitet|notári)\w*{_GAP}em{_GAP}|de{_GAP}|em{_GAP}|\.\.\.,{_GAP})?)"
    rf"(?P<place>(?:[A-Z]{{1,2}}-)?{_PLACE}(?:,{_GAP}(?:[A-Z]{{1,2}}-)?\d{{4,5}}{_GAP}{_NW}(?:[{_HY}{_GAP[1:-1]}]{_NW})*)?)(?=,|;|\n|\.\n|{_GAP}\(|{_GAP}e{_GAP}|$)"
)


def _cut_home_town(text: str, lexicon: Lexicon, changes: list[Change]) -> str:
    """«F... B..., Florença,»: nos acórdãos antigos a terra da parte vem logo a seguir ao nome, na abertura."""
    end = _opening_end(text)

    def cut(match: re.Match[str]) -> str:
        place = match.group("place")
        words = _tokens(place)
        if not words or _is_country(place) or _ORG.search(" ".join(words)) or any(word in _PROFESSIONS for word in words) or (words[0] not in _CITIES and all(lexicon.common(word) for word in words)):
            return match.group(0)
        changes.append(Change("residencia", place, "..."))
        return match.group("who") + "..."

    return _HOME_TOWN.sub(cut, text[:end]) + text[end:]


def _is_country(place: str) -> bool:
    first = re.split(rf"[\s{_HY}]", place)[0]
    return first in _COUNTRIES or first + "s" in _COUNTRIES or first in ("Grão", "Comunidade", "Comunidades", "EFTA", "EEE")


def _without_home(match: re.Match[str], changes: list[Change]) -> str:
    pieces = [piece for piece in re.split(rf",{_GAP}(?:em{_GAP}|na{_GAP}|no{_GAP})?|{_GAP}?\((?:província{_GAP}d[aeo]s?{_GAP})?|\)", match.group("place")) if piece]
    countries = [piece for piece in pieces if _is_country(piece)]
    if len(countries) == len(pieces) or pieces == ["..."]:
        return match.group(0)
    if set(pieces) - set(countries) != {"..."}:
        changes.append(Change("residencia", match.group("place"), "..."))
    return match.group("label") + ", ".join(["...", *countries])
