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
import unicodedata
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass, field
from functools import lru_cache

from leis_portugal.services import anonimizacao as comum


CUT = "(...)"
_COUNTRY_MARK = "\ue000"
# Marcas que se põem e tiram à volta da limpeza comum, para ela não tomar por morada ou telefone o que não é.
_NOT_HOME_MARK = "\ue001"
_TABLE_MARK = "\ue002"
_HOME = re.compile(r"(?i:\b(?:resid(?:e|em|ia|iam|entes?)|vive|vivia)\s+n[oa]s?\s+)(?=([A-ZÀ-Ý][\wÀ-ÿ-]+))")
_STREET_WORDS = {"Rua", "Avenida", "Travessa", "Largo", "Praça", "Praceta", "Estrada", "Calçada", "Beco", "Alameda", "Urbanização", "Lugar", "Bairro", "Quinta", "Vale", "Sítio", "Caminho", "Loteamento", "Casa", "Monte", "Vila"}
_KEEP_MARK = "\ue003"
_STREET_WORD = re.compile(rf"\b(?:{'|'.join(sorted(_STREET_WORDS))}|Av\.)(?!\w)")
_LAND_REGISTER = re.compile(r"(?i:\binscrit\w*\s+na\s+matriz|\bsob\b|matricia|urban|r[úu]stic)")
_PLURAL_HOME = re.compile(
    r"(?i:residentes|domiciliad[oa]s|moradores|residem|residiam|residiram|residirem|vivem|viviam|moravam|naturais|natural\b)"
)
_TABLE = re.compile(r"(?<!\d)(?:\d{3} ){7,}\d{3}(?!\d)")

_UP = "A-ZÀ-ÖØ-Ý"
_LOW = "a-zà-öø-ÿ"
# Uma letra que a fonte estragou no meio da palavra («Jos\ufffd», «AntÛnio») não pode esconder o nome.
_BAD = rf"[{_UP}\ufffd?¿¡´`¨~^§£¢¤ƒ](?=[{_LOW}])|[\ufffdÈÉÛÙÌƒ]"
# «d'Assunção» conta como uma palavra do nome.
_WORD = rf"(?:(?:[dD]['’])?[{_UP}](?:[{_LOW}]|{_BAD})*[{_LOW}](?:{_BAD})?(?:-[{_UP}][{_LOW}]+)?|[{_UP}](?:[{_UP}]|[\ufffdƒ](?=[{_UP}]))+|[{_UP}]\.)"
_LINK = r"(?:d[aeo]s?|D[AEO]S?|e|E|del|von|van|di|y)"
# Duas ou mais palavras de nome, com o espaço ou a mudança de linha entre elas («J. J. Gomes Canotilho», «PIRES DE LIMA»).
# No meio, a inicial pode vir sem ponto («Joaquim T Mendonça»).
# O nome pode vir colado ao tratamento («lic.Joaquim Mendonça»).
_SEQUENCE = re.compile(rf"(?:(?<![\w.])|(?<=\b[Ll]ic\.)|(?<=\b[DS]r\.)|(?<=\b[DS]ra\.)|(?<=\bEng\.)){_WORD}(?:\s*(?<=[.\s])(?:{_LINK}\s+)?(?:{_WORD}|[B-DF-NP-Z](?=\s[{_UP}][{_LOW}]{{2}})))+(?=\d{{0,3}}(?!\w))")

_RANK = (
    r"soldados?(?:\s+(?:recrutas?|mil[íi]cias?))?|(?:1\.?[ºo]|2\.?[ºo]|primeiro|segundo|ex-1\.?[ºo])?\s*(?:cabo|sarg(?:ento(?:[- ](?:ajudante|chefe|mor))?|\.)?|furriel)|furriel|alferes|tenente(?:-coronel)?|"
    r"capit[ãa]o(?:[- ]tenente)?|major|coronel|subchefe|marinheiro|grumete"
)
_PRIVATE_ROLE = (
    r"requerentes?|requerid[oa]s?|recorrentes?|recorrid[oa]s?|reclamantes?|exequentes?|executad[oa]s?|exponentes?|arguid[oa]s?|"
    r"r[ée]us?|autor(?:a|es|as)?\s+(?:da\s+ac[çt]?[ãa]o)|denunciantes?|participantes?|queixos[oa]s?|v[íi]timas?|sinistrad[oa]s?|falecid[oa]s?|"
    r"vi[úu]v[oa]|filh[oa]s?|herdeir[oa]s?|c[ôo]njuge|marido|mulher|trabalhador(?:a|es|as)?|funcion[áa]ri[oa]s?|candidat[oa]s?|"
    r"credor(?:a|es)?|devedor(?:a|es)?|atletas?|jogador(?:a|es)?|cidad[ãa]o?s?|lics?\.?|licenciad[oa]s?|mestre|eng\.?[ºªoa]?\.?|engenheir[oa]s?|enfermeir[oa]s?|m[ée]dic[oa]s?|"
    r"pessoa\s+singular|de\s+nome|chamad[oa]|interessad[oa]s?|menor(?:es)?|fam[íi]lia|agentes?|guardas?|professor(?:a|es)?\s+(?:do\s+ensino|efectiv|contratad)\w*"
)
_PRIVATE_BEFORE = re.compile(rf"\b(?:{_PRIVATE_ROLE}|{_RANK})(?:\s*\([^)]{{0,12}}\))?\s*[,:–-]?\s*(?:d[eo]\s+[{_UP}]\w+[.ªº]*\s+)?(?:[oa]\s+)?$", re.I)
_CITED_AFTER = re.compile(
    r"^\s*(?:\(?(?:coord|org|dir)\w*\.?\)?)?\s*(?:[,:;(]\s*(?:“|«|\"|'')|(?<=\s)[“«\"](?=(?-i:[A-ZÀ-Ý]))|[,:;.(\[]*\s*(?:in\b|ob\.|obra|op\.|loc\.|est\.|apud|ibidem|idem|_|"
    r"\(?(?:1[6-9]|20)\d{2}\)?|p[áa]gs?\b|pp?\.\s*\d|vol|tomo|cit))",
    re.I,
)
# Mais longe, a seguir ao título da obra: o editor, a página ou a edição.
_WORK_AFTER = re.compile(
    r"^\s*(?:\((?:coord|org|dir)\w*\.?\))?\s*(?:[,:;–-]\s*(?=(?-i:[A-ZÀ-Ý0-9“«\"'_(\[])|ob|op|in\b|cit|loc|est|trad|anot|vol|p[áa]g|pp|ed|tomo|apud|i[bd]|ap\b|e[mt]?\b|n[ao]s?\b)|,\s*a\s+p[áa]g|/|\be\s+(?=(?-i:(?:(?:[A-ZÀ-Ý][\w.’'-]*|d[aeo]s?|e|y|la|von|van)\s*){1,9}[,:(\[/“«\"]))|Direito|O\s|A\s|Os\s|As\s|Da\s|Do\s)[^\n]{0,260}?"
    r"(?:\bp[áa]gs?\b|\bpp?\.\s*\d|p[áa]ginas?\s+\d|Almedina|Coimbra\s+Editora|\bEd(?:it)?\b|edi[çc][ãa]o|\bcit\b|\bvol(?:ume)?\b|\btomo\b|Revista|"
    r"\bBMJ\b|\bRLJ\b|\bROA\b|Boletim|Estudos|(?:Coimbra|Lisboa|Porto|Paris|Madrid|Milano|Barcelona),\s*(?:1[89]|20)\d{2})",
    re.I,
)
_CITED_BEFORE = re.compile(
    r"(?:\b(?:cfr|cf|vide|v|apud|por\s+todos|veja-se|vejam-se|"
    # «o referido Fulano» não é uma citação: só contam os verbos no presente e no pretérito.
    r"ensinam?|ensinou|escrevem?|escreveu|referem?|referiu|afirmam?|afirmou|sustentam?|sustentou|defendem?|defendeu|entendem?|"
    r"salientam?|sublinham?|observam?|acentuam?|"
    r"(?:li[çc][ãa]o|opini[ãa]o|ensinamento|palavras|express[ãa]o|dizer|tese|posi[çc][ãa]o|(?:parecer|estudo|artigo|trabalho|monografia|anota[çc][ãa]o)\s+(?:\w+\s+)?da\s+autoria|tradu[çc][ãa]o|anota[çc][ãa]o|pensamento|"
    r"f[óo]rmula|constru[çc][ãa]o|doutrina|obra|homenagem\s+a[o]?)(?:\s+d[eoa])?)\b\.?|\bcfr\.?,?)\s*[:,;]?\s*$",
    re.I,
)
# «como ensina o Prof. Fulano»: o tratamento não prova nada, mas também não pode esconder o verbo que está antes dele.
_TITLE_BEFORE = re.compile(r"(?:\b[oa]s?\s+)?(?:\bSenhor[a]?\s+)?(?:\b(?:Prof(?:essor)?(?:a|es)?|Doutor(?:a|es)?)\b\.?[ªº]?\s*)+$", re.I)
_ANY_TITLE_BEFORE = re.compile(r"(?:\b(?:Prof(?:essor)?|Doutor|Dr)\b\.?\s*)+$")
_OPINION = (
    r"(?:considera|sustenta|destaca|entende|qualifica|defende|escreve|ensina|refere|observa|afirma|diz|conclui|salienta|sublinha|acentua|nota|explica|distingue|define|discorda|"
    r"propõe|admite|critica|alude|fala)m?(?:-se|-n?os?|-n?as?)?\b"
)
# «Escreve Fulano de Tal», «Já Fulano de Tal»: a palavra com maiúscula por começar a frase.
_LEAD_WORD = re.compile(rf"(?:{_OPINION}|(?:Escreve|Ensina|Observa|Refer|Afirm|Previn|Explic)\w*|Citando|Recordando|Segundo|Conforme|Também|Já|Ainda|Assim|Para)$", re.I)
# «FULANO[57] sustenta que», «Segundo Fulano (28),»: a chamada de nota a seguir ao nome, com um verbo de opinião ou «segundo».
_NOTE_AFTER = re.compile(r"^\s*(?:\[\d{1,3}\]|\(\d{1,3}\))")
_OPINION_AFTER = re.compile(rf"^\s*(?:\[\d{{1,3}}\]|\(\d{{1,3}}\))[^.;\n]{{0,80}}?\b{_OPINION}")
_OPINION_BEFORE = re.compile(rf"\b(?:segundo|conforme|para|como\s+diz|na\s+esteira\s+de|{_OPINION})\s*(?:,[^,.;\n]{{0,20}},)?\s*$", re.I)
# O assunto pessoal de quem também tem um cargo: «o processo de aposentação de Fulano, Deputado», «Fulano, juiz, requereu a pensão».
_MATTER = (
    r"(?:aposenta[çc][ãa]o|jubila[çc][ãa]o|pens[ãa]o|pens[õo]es|subven[çc][ãa]o\s+(?:mensal\s+)?vital[íi]cia|subs[íi]dio\s+de\s+reintegra[çc][ãa]o|passagem\s+[àa]\s+reforma|"
    r"processo\s+disciplinar|pena\s+disciplinar|junta\s+m[ée]dica|doen[çc]a|invalidez|acidente\s+(?:em|de)\s+servi[çc]o)"
)
_OWN_TITLE = r"(?:(?:Exm[oa]s?\.?|Senhor(?:a|es)?|Sr\.?ª?|Sra\.?|Dr\.?ª?|Dra\.?|Doutor[a]?|Prof(?:essor)?[a]?\.?|Eng\.?[ºª]?|Lic\.?|Deputad[oa]|Conselheir[oa]|Juiz(?:a)?|Procurador(?:a)?(?:-Geral)?(?:[- ]Adjunt[oa])?)\s+)*"
_MATTER_BEFORE = re.compile(rf"\b{_MATTER}\b[^.;:\n“”«»\"(\[]{{0,50}}?\b(?:d[eoa]|a|à|ao|(?:sofrid|requerid|pedid|apresentad)[oa]\s+(?:por|pel[oa]))\s+{_OWN_TITLE}$", re.I)
_MATTER_AFTER = re.compile(
    rf"^(?:\s*,[^.;:\n“”«»\"(\[]{{0,140}},|\s*,)?\s*(?:requereu|pediu|solicitou|requer|pede|pretende)\s+(?:a\s+sua\s+|a\s+|o\s+seu\s+|que\s+lhe\s+)?[^.;:,\n“”«»\"]{{0,40}}?\b{_MATTER}|"
    rf"^\s*(?:,[^.;:\n“”«»\"(\[]{{0,140}},)?\s*(?:foi|est[áa]|ficou|encontra-se)\s+(?:aposentad|jubilad|reformad|punid|acometid|v[íi]tima)",
    re.I,
)
_NOTE = re.compile(r"\s*[\[(]{0,2}\s*x?\d{1,3}\s*[\])]*\s*[).–-]?\s*\D")
_BIBLIOGRAPHY = re.compile(r"\bp[áa]gs?\b|p[áa]ginas?\s+\d|\bpp?\.\s*\d|Almedina|Editor|\bed\.|\bcit\.|\bvol\.|Coimbra,\s*(?:19|20)\d\d|Revista|Boletim|L\.G\.D\.J|https?://|Dicion[áa]rio|Manual\s+d|voto\s+de\s+vencid", re.I)
_OFFICE_BEFORE = re.compile(
    r"\b(?:Ministr[oa]|Secret[áa]ri[oa](?:\s+de\s+Estado)?|Conselheir[oa]|Juiz(?:a)?|Desembargador(?:a)?|Relator(?:a)?|"
    r"Procurador(?:a)?(?:-Geral)?(?:[- ]Adjunt[oa])?|Colegas?(?:\s+Dr\.?ª?)?|Baston[áa]ri[oa]|VOTOS?|[Dd]eputad[oa]s?\s+[Ii]ndependentes?|[Dd]eputad[oa]s|Presidente\s+d[ao]\s+Rep[úu]blica)\s*[,:]?\s*(?:\(|Dr\.?ª?\s*|Doutor[a]?\s*)?$"
)
_MP_AFTER = re.compile(r"^\s*[\[(](?:Di[áa]rio\s+da\s+Assembleia|PS|PSD|PPD|CDS|PCP|PRD|MDP|UDP|BE|PEV|Os Verdes|ID|ASDI|UEDS|PPM|Indep)\b")
_SIGNATURE_AFTER = re.compile(r"^\s*(?:\((?:Relator|vencid|com\s|voto|votei|tem\s+voto)|\)\s*[-–:]\s*(?:vot|vencid|com\s))", re.I)
# O que tem forma de nome e não é uma pessoa: ruas, escolas, terras, fundações.
_THING_BEFORE = re.compile(
    r"\b(?:Rua|Avenida|Av\.|Largo|Praça|Hospital(?:\s+[A-Z][\w/]+)?(?:\s+d[eo])?|Laborat[óo]rio(?:\s+[A-Z][\w-]+)?|Centro\s+Hospitalar|Infante|Escola(?:\s+Superior\s+d[eo]\s+\w+)?|Liceu|Fundação|Instituto(?:\s+Superior)?|Universidade|Colégio|Aeroporto|Livraria|Editora|Santa|Santo|São|S\.|"
    r"Vila|Quinta|Porto|Ponte(?:\s+\w+)?|Palácio|Casa(?:\s+Agrícola)?|Sociedade|Empresa|Companhia|Banco|Estádio|Teatro|Concelho|Freguesia|Lei|Código)\s+(?:d[aeo]s?\s+)?$"
)
_THING = re.compile(r"(?:V\.\s*Ex|S\.?\s+[A-Z]|Santa\s|Santo\s|São\s|Quinta\s|Igreja\s|Os\s|As\s|Ao\s|Majestade\s)")
# «Ministerio da Saude», sem acentos; se vier com um nome próprio, já pode ser uma pessoa.
_INSTITUTION = re.compile(r"(?:Minist[ée]rio|Secretaria|Direc?[çc][ãa]o|Inspec?[çc][ãa]o|Tribunal|Fundo|Comiss[ãa]o|Junta|C[âa]mara)(?:-Geral)?\s", re.I)
# Também não são pessoas, mas só se não vierem com um papel de particular: reinos, reis, monumentos, costas e praias, firmas.
_NOT_PERSON = re.compile(
    r"(?:(?:[dD]['’])?El[- ]Rei\b|Reino\s+d|Imam\s+d|Marquês\s+de\s+Pombal|Grão-Ducado|Infante\s+D|Torre\s+(?:do\s+Tombo|e\s+Espada)|Costa\s+(?:Rica|Vicentina|do\s+Estoril|da\s+Caparica)|Praia\s+d|Vila\s+(?:d|Nova|Real|Franca)|"
    r"D(?:\.|om)?\s+\w+\s+(?:I{1,3}|IV|VI{0,3}|IX)$|C\.\s*(?:Civ|Pen|Proc|Com)\b)|.*\b(?:Systems?|Foundation|Authority|Consortium|Organisation|Clube)\b",
    re.S,
)
_OFFICE_AFTER = re.compile(
    r"^\s*[,(–-]\s*(?:(?:então|à\s+data|actual|atual|antigo|ex-?)\s+)?(?:Ministr[oa]|Secret[áa]ri[oa]\s+de\s+Estado|Procurador(?:a)?(?:-|\s)Geral|Procurador(?:a)?\s+da\s+Rep[úu]blica|"
    r"(?:Juiz(?:a)?\s+)?Conselheir[oa]|(?:Juiz(?:a)?\s+)?Desembargador(?:a)?|Presidente\s+d[ao]\s+(?:Rep[úu]blica|Assembleia\s+da|Governo|Supremo|Tribunal)|"
    r"Provedor(?:a)?\s+de\s+Justi[çc]a|Deputad[oa])"
)
_COMPANY_AFTER = re.compile(r"^\s*(?:,?\s*(?:&|S\.?\s?A\b|S\.?A\.?R\.?L|L\.?da|Limitada|Unipessoal|Filhos|Irm[ãa]os|E\.?\s?P\.?|[-–]\s*(?:Engenharia|Constru[çc][õo]es)))")
# «Fulano de Tal e Tal, Limitada»: uma firma com o nome completo de uma pessoa identifica-a.
_FAMILY_FIRM = re.compile(r"^\s*,?\s*(?:(?:&\s*)?(?:L\.?da|Limitada|Unipessoal|Filhos|Irm[ãa]os)|&\s*Associad[oa]s|(?-i:S\.\s?A\.|S\.?A\.?(?!\w)))", re.I)
_RANK_SURNAME = re.compile(
    rf"\b(?P<rank>(?i:{_RANK}))\s+(?:(?:de|do)\s+[{_UP}][{_LOW}]{{2,}}[.ªº]*\s+)?(?P<name>[{_UP}](?:[{_LOW}]{{2,}}|[{_UP}]{{3,}}))(?!\w)"
)
_RANK_INITIALS = re.compile(rf"\b(?i:{_RANK})\s+(?P<name>[A-Z]{{2,4}}|(?:[A-Z]\.\s?){{2,4}})(?=\s*[,;)]|\s+\(\.\.\.\))")
_MILITARY_ACRONYMS = {"NM", "NIM", "SAR", "SAS", "INF", "ART", "CAV", "ENG", "PSP", "GNR", "QP", "QC", "PQ", "PILAV", "RD", "MMA", "OPC", "FZ", "FZE", "GF"}
# O número de um guarda ou soldado identifica-o tanto como o nome.
# Entre o posto e o número pode vir a arma, a classe ou a situação («sargento de artilharia, na reforma, NIM 12345678»), mas não uma lei.
_RANK_NUMBER = re.compile(
    rf"\b(?i:guardas?|agentes?|{_RANK})(?:\s+(?i:principal|provis[óo]rio|\(\.\.\.\)))?,?\s+(?i:n\.?\s?[ºo°]\.?|NM|NIM|NIP)\s*(?P<name>\d[\d./-]*\d(?:\s?-\s?[{_UP}]\b)?)|"
    rf"\b(?i:guardas?|agentes?|{_RANK})\b(?:(?i:n\.?\s?[ºo°]\.?)|\d\.?[ªº]|(?!(?i:dec|lei|parecer|ac[óo]rd[ãa]o|senten[çc]a|stc|portaria|artigo|art\.|aviso|pel[oa]|processo|despacho|of[íi]cio|regulamento))[^.;:\n\d]){{0,60}}?"
    rf"(?<![\w/.])(?P<far>(?:(?:N/)?M/?)?\d{{5,}}(?:\s?-\s?[{_UP}]\b)?|\d{{3,}}/\d{{2,}})(?![\d/]|\.\d|\s?\$)"
)
# «o guarda Mendonça», «o arguido Mendonça», «a filha Rita», «o dito Mendonça»: um só nome a seguir ao papel.
_ROLE_SURNAME = re.compile(
    rf"\b(?i:(?:guardas?|agentes?)(?:\s+(?:principal|provis[óo]rio|de\s+\w+\s+classe))?|dit[oa]|referid[oa]|mencionad[oa]|aludid[oa]|{_PRIVATE_ROLE})\s+(?:[oa]\s+)?(?P<name>[{_UP}](?:[{_LOW}]{{2,}}|[{_UP}]{{3,}}))(?![\w’'-])"
    rf"(?!\s+(?:d[aeo]s?\s+|e\s+)?[{_UP}])"
)
# «o apelido Mendonça», «de alcunha "Pardal"»: a alcunha não está nas listas de nomes e corta-se em todo o texto.
_ALIAS = re.compile(rf"\b(?i:(?P<kind>apelido|alcunha))\s+(?:de\s+)?[«“\"]?(?P<name>[{_UP}][{_LOW}]{{2,}})(?![\w’'-])")
# A casa ou a firma com o apelido de quem se cortou: «Organização Mendonça», «Mendonça & Filhos».
_FIRM_BEFORE = r"(?:Organiza[çc](?:[ãa]o|[õo]es)|Casa|Firma|firma|Grupo|Empresas?|empresa|Sociedade|sociedade|Constru[çc][õo]es|Transportes|Vi[úu]va|Herdeiros|Irm[ãa]os|Hotel|Pens[ãa]o|Caf[ée]|Farm[áa]cia|Papelarias?)\s+"
# O apelido que sobra ao lado de um corte da própria PGR: «(...) Mendonça», «Mendonça (...)».
_BETWEEN_CUTS = re.compile(rf"(?<=\(\.\.\.\), )(?P<name>{_WORD}(?:\s+(?:{_LINK}\s+)?{_WORD}){{1,5}})(?=(?:,| e|,? e) \(\.\.\.\))")
_BESIDE_CUT = re.compile(
    rf"\(\.\.\.\)\s+(?:d[aeo]s?\s+|e\s+)?(?P<after>[{_UP}](?:[{_LOW}]{{2,}}|[{_UP}]{{3,}}))(?!\w)|(?<!\w)(?P<before>[{_UP}](?:[{_LOW}]{{2,}}|[{_UP}]{{3,}}))\s+(?:[{_UP}]\.?\s+)?(?:d[aeo]s?\s+)?\(\.\.\.\)"
)
_STREET = re.compile(rf"(?:^|\b(?:Rua|Avenida|Av\.|Travessa|Largo|Praceta|Beco|Bairro|Urbaniza[çc][ãa]o|Quinta|Lugar|S[íi]tio)\s+)(?:d[aeo]s?\s+)?(?P<name>[{_UP}][\w.]+(?:\s+(?:d[aeo]s?\s+|e\s+)?[{_UP}][\w.]+)*)")
_RANK_WORD = re.compile(rf"(?:{_RANK}|p[áa]ra\w*|comando|inf\w*|art\w*|cav\w*|eng\w*|general|miliciano|graduado|recruta)$", re.I)
# Só o posto por extenso: «art…» de artilharia também é o princípio de «Artur».
_RANK_ONLY = re.compile(rf"(?:{_RANK}|miliciano|recruta|paraquedista|p[áa]ra)$", re.I)
_TREATMENT = r"(?:Sr\.?ª?|Dr\.?ª?|Dra\.?|Eng\.?[ºª]?|Senhora?|Lic\.?)\s+"
# «a Drª Fulana respondeu»: um só nome depois do tratamento. Não conta se vier outra palavra com maiúscula ou «-Geral».
_LONE_NAME = re.compile(
    rf"\b(?i:Sr\.?ª?|Sra\.?|Dr\.?ª?|Dra\.?|Eng\.?[ºª]?|Senhora?|Lic\.?|Licenciad[oa]|Prof\.?(?:essora?)?|Doutora?)\s+(?:[{_UP}]\.\s*)*"
    rf"(?P<name>[{_UP}](?:[{_LOW}]{{2,}}|[{_UP}]{{2,}})(?:-[{_UP}]\w+)?)(?![\w-])(?!\s+(?:d[aeo]s?\s+|e\s+)?[{_UP}])"
)
_OFFICE_WORD = re.compile(
    r"(?:(?:Sub|Vice-?)?(?:Direc?tor|Inspec?tor)|Auditor|Bastonári|Deputad|Tenente|Cônsul|Embaixador|Sindicante|Instrutor|Relator|Síndic|Reitor|Provedor|Governador|Comissári|Vogal|Notári|Conservador|"
    r"Advogad|Chefe|Geral|Coordenador|Administrador|Adjunt|Árbitr|Perit)(?:[ao]s?|es|as)?$",
    re.I,
)
_NEXT_WORD = re.compile(rf"\s+(?:d[aeo]s?\s+)?((?:[{_UP}][{_LOW}]+|[{_UP}]{{3,}}))(?!\w)")


def _plain(word: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", word) if not unicodedata.combining(c))


def _is_first_name(word: str) -> bool:
    """Se é um nome próprio, também sem acentos: os sumários antigos escrevem «Antonio»."""
    return word in comum.FIRST_NAMES or word in _plain_first_names(len(comum.FIRST_NAMES))


@lru_cache(maxsize=2)
def _plain_first_names(size: int) -> frozenset[str]:
    """A lista sem acentos; `size` refaz a conta se entretanto se carregar outra lista."""
    return frozenset(_plain(name) for name in comum.FIRST_NAMES)


def _title(word: str) -> str:
    return "-".join(part[:1].upper() + part[1:].lower() for part in word.split("-"))


def _content(name: str) -> list[str]:
    """As palavras de um nome sem partículas nem iniciais, com a maiúscula só no início."""
    return [_title(word) for word in name.split() if len(word.rstrip(".")) > 1 and not re.fullmatch(_LINK, word)]


def _bare(word: str) -> str:
    """Sem acentos: muitos pareceres antigos foram escritos assim («Ministerio», «Codigo»)."""
    return "".join(char for char in unicodedata.normalize("NFD", word.lower()) if not unicodedata.combining(char))


def key(name: str) -> str:
    return " ".join(_content(re.sub(r"(?<=\.)(?=\S)", " ", name)))


@dataclass
class Vocabulary:
    """Palavras que não são nomes de pessoas (`config/palavras-*.txt`), para não cortar «Assembleia Municipal».

    `words` são as que se escrevem com minúscula; `places`, as que só aparecem com maiúscula (siglas, terras, marcas).
    Uma destas não começa um nome, mas pode acabá-lo: há apelidos raros entre elas."""

    words: set[str] = field(default_factory=set)
    places: set[str] = field(default_factory=set)
    lands: set[str] = field(default_factory=set)
    """Terras com mais de uma palavra («Castro Marim»), que têm forma de nome de pessoa."""
    bare: set[str] = field(default_factory=set)

    def __post_init__(self) -> None:
        self.bare = {_bare(word) for word in self.words | {word.lower() for word in comum._NOT_NAME} if len(word) >= 6}

    @classmethod
    def load(cls, words, places, lands=None) -> Vocabulary:
        def read(path) -> set[str]:
            return {line.strip().lower() for line in path.read_text(encoding="utf-8").splitlines() if line.strip() and line[0] != "#"}

        return cls(read(words), read(places), read(lands) if lands else set())

    def is_name(self, word: str) -> bool:
        return comum.is_first_name(word) or word in comum.SURNAMES

    def is_plain(self, word: str, *, first: bool = False) -> bool:
        if word in comum._NOT_NAME or any(part in comum._NOT_NAME for part in word.split("-")):
            return True
        if self.is_name(word):
            return False
        return word.lower() in self.words or word.lower() in self.bare or (first and word.lower() in self.places)

    def is_land(self, name: str) -> bool:
        """«Castro Marim», e também «Matosinhos e Vila do Conde»."""
        parts = re.split(r"\s+e\s+", " ".join(name.split()))
        return all(p.lower() in self.lands or p.lower() in self.places or p.startswith("Vila d") for p in parts)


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
            # «o Dr. Tomar Xiquelim»: a seguir a um tratamento, uma terra também começa um nome.
            titled = item and re.search(r"\b(?:Sr\.?ª?|Dr\.?ª?|Dra\.?|Eng\.?[ºª]?|Lic\.?)\s+$", text[max(0, item[0] - 12) : item[0]])
            starts = not group and not (titled and not item[2].isupper() and not _OFFICE_WORD.match(item[2].split("-")[0]))
            if item is not None:
                word, link = item[2], bool(re.fullmatch(_LINK, item[2]))
                rest = [w for _, _, w in words[i + 1 :] if not re.fullmatch(_LINK, w)]
                two_people = word in ("e", "E") and size >= 2 and len(rest) >= 2
                # «Rita Flores Mendonça»: uma palavra comum no meio de um nome é um apelido.
                inside = size >= 1 and bool(rest) and vocabulary.is_name(_title(rest[0])) and _title(word) not in comum._NOT_NAME
                if not two_people and (group if link else inside or not vocabulary.is_plain(_title(word), first=starts)):
                    group.append(item)
                    continue
            while group and re.fullmatch(_LINK, group[-1][2]):
                group.pop()
            # «Soldado NM», «Tenente XZ»: o posto não é do nome, e uma sigla militar também não.
            while len(group) > 1 and _RANK_ONLY.match(group[0][2]):
                group.pop(0)
                size -= 1
            if group and all(word.strip(".") in _MILITARY_ACRONYMS or re.fullmatch(_LINK, word) for _, _, word in group):
                group = []
            # «Discorda FIGUEIREDO DIAS»: a primeira palavra não está em maiúsculas como as outras, não é do nome.
            if size >= 3 and _LEAD_WORD.match(group[0][2]):
                group.pop(0)
                size -= 1
            if size >= 3 and not group[0][2].isupper() and not vocabulary.is_name(group[0][2]) and all(w.isupper() or re.fullmatch(_LINK, w) for _, _, w in group[1:]):
                group.pop(0)
                size -= 1
            content = [_title(word) for _, _, word in group if len(word.rstrip(".")) > 1 and not re.fullmatch(_LINK, word)]
            if content and size >= 2:
                start, end = group[0][0], group[-1][1]
                known = any(vocabulary.is_name(word) or re.search(r"\w[\ufffdƒ]\w", word) for word in content)
                seen = any(s < end and e > start for s, e in spans)
                # «Adoeceu Joaquim Mendonça»: o verbo do início da frase não é do nome.
                if size >= 3 and re.search(r"(?:^|[.!?:;»”\"\n])\s*$", text[max(0, start - 5) : start]):
                    if not vocabulary.is_name(content[0]) and len(content) > 1 and content[1] in comum.FIRST_NAMES:
                        start = group[1][0]
                role = _PRIVATE_BEFORE.search(text[max(0, start - 60) : start])
                role = role or (0 <= listed < start and re.fullmatch(r"\s*(?:[,;]|\be\b)\s*(?:\be\s+)?", text[listed:start]))
                listed = end if role else listed
                # «a requerente Drª Xiquelim Zulmar»: depois de um tratamento é um nome, mesmo que nenhuma palavra esteja nas listas.
                treated = re.search(rf"\b{_TREATMENT}$", text[max(0, start - 12) : start]) and not (_OFFICE_WORD.match(content[0].split("-")[0]) or group[0][2].isupper() and len(group[0][2]) <= 4)
                if (known or seen or role or treated) and not all(comum._PSEUDO.fullmatch(word) for _, _, word in group):
                    found.append(Mention(start, end, text[start:end]))
            group = []
    return found


def _in_bibliography(text: str, mention: Mention) -> bool:
    """Se o nome está numa nota de rodapé que cita obras («[12] Cfr. FULANO, Título, Almedina, 1999, pág. 3»)."""
    start = text.rfind("\n", 0, mention.start) + 1
    end = text.find("\n", mention.end)
    line = text[start : end if end >= 0 else len(text)]
    return bool(_NOTE.match(line) and _BIBLIOGRAPHY.search(line))


def _is_cited(text: str, mention: Mention) -> bool:
    """Se o nome vem com a obra, a página, um verbo de citação ou numa nota de rodapé."""
    before, end = text[max(0, mention.start - 90) : mention.start], mention.end
    # «I. S. GARCIA DE PAZ, “...”»: uma palavra comum em maiúsculas a seguir a um nome em maiúsculas ainda é o apelido.
    if mention.name.isupper() and (more := _NEXT_WORD.match(text, end)) and more.group(1).isupper():
        end = more.end()
    after = re.sub(r"^\d{1,3}(?=\W)", "", text[end : end + 320])
    before = _TITLE_BEFORE.sub("", before)
    return bool(
        _CITED_AFTER.search(after)
        or _WORK_AFTER.search(after)
        or _CITED_BEFORE.search(before)
        or _OPINION_AFTER.search(after)
        or (_NOTE_AFTER.search(after) and _OPINION_BEFORE.search(before))
        or _in_bibliography(text, mention)
    )


def _own_matter(text: str, mention: Mention) -> bool:
    """Se o texto trata da aposentação, da pensão, da disciplina ou da saúde desta pessoa, tenha ela o cargo que tiver."""
    if not (_MATTER_BEFORE.search(text[max(0, mention.start - 130) : mention.start]) or _MATTER_AFTER.search(text[mention.end : mention.end + 260])):
        return False
    return any(word in comum.FIRST_NAMES or word in comum.SURNAMES for word in key(mention.name).split()) and not _is_cited(text, mention)


def _context(text: str, mention: Mention) -> str:
    """«privado», «publico» ou «» (sem prova) para uma ocorrência."""
    before, after = text[max(0, mention.start - 60) : mention.start], re.sub(r"^\d{1,3}(?=\W)", "", text[mention.end : mention.end + 320])
    words = key(mention.name).split()
    if _FAMILY_FIRM.match(after) and len(words) >= 2 and _is_first_name(words[0]) and (len(words) >= 3 or words[1] in comum.SURNAMES):
        return "privado"
    if _INSTITUTION.match(mention.name) and not any(word in comum.FIRST_NAMES for word in words):
        return "coisa"
    if _THING.match(mention.name) or _THING_BEFORE.search(_ANY_TITLE_BEFORE.sub("", before)) or _COMPANY_AFTER.search(after):
        return "coisa"
    if _PRIVATE_BEFORE.search(before):
        return "privado"
    # «o "Colégio Almeida Garrett"»: o que fecha umas aspas é o nome de uma coisa, se não começar por um nome próprio.
    if re.match(r"[\"”»]", after) and words and not _is_first_name(words[0]) and not re.search(rf"\b{_TREATMENT}$", before):
        return "coisa"
    if _NOT_PERSON.match(mention.name):
        return "coisa"
    if _own_matter(text, mention):
        return "privado"
    if _OFFICE_BEFORE.search(before) or _OFFICE_AFTER.match(after) or _MP_AFTER.search(after) or _SIGNATURE_AFTER.search(after):
        return "publico"
    if _is_cited(text, mention):
        return "publico"
    return ""


def _contexts(text: str, found: list[Mention]) -> list[str]:
    contexts = [_context(text, mention) for mention in found]
    # «A aposentação, para FULANO, é…»: o autor citado neste texto não é a pessoa de quem se trata.
    authors = {key(m.name) for m in found if _is_cited(text, m)}
    for i, mention in enumerate(found):
        if contexts[i] == "privado" and key(mention.name) in authors and _own_matter(text, mention):
            contexts[i] = ""
    # «FULANO e SICRANO, Direito…», «Fulano/Sicrano»: o coautor de um autor citado também é citado.
    for order in (range(len(found) - 1), range(len(found) - 2, -1, -1)):
        for i in order:
            joined = re.fullmatch(r"\s*(?:\((?:Relator|vencid|com\s|vot)[^)]{0,60}\)\s*)?(?:/|,|;|\be\b|&|et|[-–])\s*", text[found[i].end : found[i + 1].start])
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


def apply_corrections(record: dict, corrections: Iterable[dict]) -> list[dict]:
    """Corta no registo já limpo os trechos escolhidos à mão. Com `antes`, só onde o trecho vem a seguir a esse texto.
    Nos descritores, que são uma lista, o que só tinha o trecho sai inteiro.

    Um trecho que já não existe é um erro: a regra mudou e a correção pode ter deixado de proteger alguém."""
    removed = []
    for item in corrections:
        name, piece, before = item["campo"], item["trecho"], item.get("antes", "")
        value = record.get(name) or ""
        text = "\n".join(value) if isinstance(value, list) else value
        text, count = re.subn(rf"(?<!\w){re.escape(before)}{re.escape(piece)}(?!\w)", lambda _, before=before: before + CUT, text)
        if not count:
            raise ValueError(f"{item['id']}: o trecho de uma correção já não existe em «{name}»")
        record[name] = [line for line in text.split("\n") if line != CUT] if isinstance(value, list) else text
        removed += [{"campo": name, "tipo": "correcao", "original": piece}] * count
    return removed


def _whole_name(text: str, end: int, *, private: bool = False) -> int:
    while more := _NEXT_WORD.match(text, end):
        # «o soldado Fulano de Tal Flores, da»: a seguir a um particular, a palavra comum que acaba o nome é o último apelido.
        last = private and re.match(r"\s*[,;.)]", text[more.end() : more.end() + 3])
        if _title(more.group(1)) in comum._NOT_NAME and not last:
            break
        end = more.end()
    return end


def _is_identifier(kind: str, match: re.Match[str], vocabulary: Vocabulary) -> bool:
    """Se o que a limpeza comum cortaria identifica mesmo alguém.

    A limpeza comum foi afinada em decisões dos tribunais. Num parecer, «o anterior artigo 12», «conhecido por "Lei da Televisão"»,
    «no lugar de Director» e «sito em Lisboa» têm a mesma forma e não são de ninguém."""
    value = match.group(1)
    digits = len(re.sub(r"\D", "", value))
    if kind == "artigo_matricial":
        return bool(_LAND_REGISTER.search(match.string[match.start() : match.start(1)]))
    if kind == "descricao_predial":
        return digits >= 4
    if kind == "conta":
        return digits >= 6 and not re.match(r"\d{1,3}/(?:19|20)\d\d\b", value)
    if kind == "numero_de_serie":
        # «a Decisão-Quadro n.º 2002/475» não é o quadro de um veículo.
        return digits >= 4 and not match.string[: match.start()].endswith("-")
    if kind == "matricula_texto":
        return len(re.findall(r"\w", value)) >= 4
    if kind == "alcunha":
        words = _content(re.sub(r"[«»\"“”]", " ", value))
        return match.group(0).lower().startswith("alcunha") or bool(words) and _is_first_name(words[0])
    # Residência: com rua e porta sai sempre; sem elas, só a terra de uma pessoa («a sua residência, na Caparica»).
    before = match.string[match.start() : match.start(1)]
    if re.search(r"(?<!\w)\d", value) and _STREET_WORD.search(value) or re.search(r"(?i:\blote\s+\w)", value):
        return True
    if re.match(r"(?i:sit|situad|lugar)", before):
        return False
    first = re.sub(r"^(?:(?i:concelho|freguesia|cidade|lugar|d[aeo]s?|e|em|n[ao]s?)\s+)+", "", value)
    if first.split(" ")[0].rstrip(",") in _STREET_WORDS:
        return True
    head = re.match(rf"{_WORD}(?:\s+(?:d[aeo]s?\s+)?{_WORD})*", first)
    if not head or _PLURAL_HOME.match(before):
        return False
    words = _content(head.group(0))
    if not words or words[0] in comum._COUNTRIES or head.group(0) in comum._COUNTRIES:
        return False
    return (
        vocabulary.is_land(head.group(0))
        or (words[0].lower() in vocabulary.places or vocabulary.is_name(words[0]))
        and not any(vocabulary.is_plain(word) for word in words)
    )


_CHECKED_KINDS = {"residencia", "artigo_matricial", "descricao_predial", "conta", "numero_de_serie", "matricula_texto", "alcunha"}


def _keep_marks(text: str, vocabulary: Vocabulary) -> str:
    """Uma marca antes do que a limpeza comum cortaria sem ser um identificador: com ela, a regra já não o apanha."""
    for kind, pattern in comum._IDENTIFIERS:
        if kind not in _CHECKED_KINDS:
            continue
        start = 0
        while match := pattern.search(text, start):
            if _is_identifier(kind, match, vocabulary):
                start = match.end()
            else:
                text = text[: match.start(1)] + _KEEP_MARK + text[match.start(1) :]
                start = match.start()
    return text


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
    cited = Counter(key(m.name) for m, c in zip(found, contexts, strict=True) if c == "publico")
    roles = Counter(key(m.name) for m, c in zip(found, contexts, strict=True) if c == "privado")
    # «a empresa Teixeira Duarte, SA» e depois «a Teixeira Duarte»: a firma sem nome próprio fica em todo o texto.
    firms = {key(m.name) for m, c in zip(found, contexts, strict=True) if c == "coisa" and _COMPANY_AFTER.search(text[m.end : m.end + 40])}
    firms = {name for name in firms - private if len(name.split()) >= 2 and not _is_first_name(name.split()[0])}
    own_matter = {key(m.name) for m, c in zip(found, contexts, strict=True) if c == "privado" and _own_matter(text, m)}
    elsewhere: dict[str, list[str]] = {}
    for name in public | officials:
        elsewhere.setdefault(name.split()[-1], []).append(name)

    def is_public(name: str) -> bool:
        if not name:
            return False
        if name in signers or any(_same_person(name, other) for other in signers):
            return True
        # Um deputado ou um magistrado de outro parecer que aqui trata da sua aposentação é um particular.
        if any(_same_person(name, other) or _same_person(other, name) for other in own_matter):
            return False
        if name in officials:
            return True
        # Na assinatura vem o nome completo de quem nos campos da fonte só tem o primeiro e o último.
        if any(_same_person(other, name) and other.split()[0] == name.split()[0] for other in signers):
            return True
        # Um autor citado aqui e noutros pareceres não deixa de o ser por alguém lhe chamar «Licenciado».
        if name in public and cited[name] > 2 * roles[name]:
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
        if context == "coisa" or name in firms or (context != "privado" and vocabulary.is_land(mention.name)):
            continue
        if is_public(name):
            kept_words.update(name.split())
        else:
            # O que vem colado a seguir e tem maiúscula é ainda do nome («Joaquim Tavares Mendonça»).
            end = _whole_name(text, mention.end, private=context == "privado")
            cuts.append((mention.start, end, "nome"))
            people.append((key(text[mention.start : end]).split(), name in private))
    for match in _RANK_SURNAME.finditer(text):
        word = _title(match.group("name"))
        if _RANK_WORD.match(word):
            continue
        if vocabulary.is_name(word) or (not vocabulary.is_plain(word) and word.lower() not in text):
            end = _whole_name(text, match.end("name"), private=True)
            cuts.append((match.start("name"), end, "posto"))
            people.append((key(text[match.start("name") : end]).split(), True))
    for match in _RANK_INITIALS.finditer(text):
        if re.sub(r"\W", "", match.group("name")) not in _MILITARY_ACRONYMS:
            cuts.append((*match.span("name"), "iniciais"))
    cuts.extend((*match.span("name" if match.group("name") else "far"), "numero") for match in _RANK_NUMBER.finditer(text))
    for match in _ROLE_SURNAME.finditer(text):
        word = _title(match.group("name"))
        if vocabulary.is_name(word) and not vocabulary.is_plain(word) and not _RANK_ONLY.match(word) and word not in kept_words and not _INSTITUTION.match(word + " "):
            # «a Emergência Médica (IPO)»: uma sigla curta não é um nome.
            if len(word) <= 4 and match.group("name").isupper() and not _is_first_name(word):
                continue
            cuts.append((*match.span("name"), "papel"))
            people.append(([word], True))
    for match in _ALIAS.finditer(text):
        if match.group("kind").lower() == "alcunha":
            cuts.extend((*found.span(), "papel") for found in re.finditer(rf"(?<!\w){match.group('name')}(?!\w)", text))
        else:
            cuts.append((*match.span("name"), "papel"))
    for match in _BESIDE_CUT.finditer(text):
        group = "after" if match.group("after") else "before"
        word = _title(match.group(group))
        # «o lic. José (...)»: com o papel à vista, não conta que também haja um José entre os magistrados.
        shown = group == "before" and _is_first_name(word) and _PRIVATE_BEFORE.search(text[max(0, match.start() - 60) : match.start()])
        if _RANK_ONLY.match(word) or not vocabulary.is_name(word) or (word in kept_words and not shown):
            continue
        # «o soldado (...) Tomar,»: a seguir a um papel de particular, um apelido que também é uma terra é apelido.
        role = group == "after" and _PRIVATE_BEFORE.search(text[max(0, match.start() - 60) : match.start()]) and re.match(r"\s*[,;.)]", text[match.end() :])
        if role or shown or word.lower() not in vocabulary.words | vocabulary.places:
            cuts.append((*match.span(group), "resto"))
    # O apelido solto de quem se cortou («o Mendonça»), se não for também o de um autor citado no texto.
    # Sem um papel de particular, só a seguir a um tratamento: «Costa» também é a do Estoril.
    for surname in {person[-1] for person, _ in people if person} - kept_words:
        if vocabulary.is_plain(surname) or (surname.lower() in vocabulary.words and surname.lower() in text):
            continue
        certain = any(sure and person and person[-1] == surname for person, sure in people)
        # «o Sr. Xiquelim» no texto e uma palavra que não é mais nada: é ele em todo o lado.
        rare = surname.lower() not in vocabulary.words | vocabulary.bare
        certain = certain or (rare and re.search(rf"\b{_TREATMENT}(?:[{_UP}]\.\s*)*{surname}(?!\w)", text))
        # Se também é uma terra, fica o que vier com «em» ou «de».
        town = r"(?<!\bem )(?<!\bde )(?<!\ba )" if surname.lower() in vocabulary.places else ""
        before = town if certain else f"(?:{_TREATMENT}|{_FIRM_BEFORE})" if vocabulary.is_name(surname) and len(surname) > 3 else _TREATMENT
        pattern = rf"(?<!\w){before}(?P<name>{surname}|{surname.upper()})(?!\w)"
        cuts.extend((*match.span("name"), "apelido") for match in re.finditer(pattern, text))
    # De «Rita Mendonça Tomar» também se corta «Rita Tomar», mesmo que o apelido seja uma terra ou uma palavra comum.
    for first, last in {(person[0], person[-1]) for person, _ in people if len(person) >= 3 and _is_first_name(person[0])}:
        if len(last) > 2 and not is_public(f"{first} {last}"):
            pattern = rf"(?<!\w)(?:{first}|{first.upper()})\s+(?:{_LINK}\s+)?(?:{last}|{last.upper()})(?!\w)(?!\s+(?:{_LINK}\s+)?[{_UP}])"
            cuts.extend((*match.span(), "nome") for match in re.finditer(pattern, text))
    # O nome sozinho depois de um tratamento, se não for de um magistrado deste parecer nem de um autor citado aqui.
    known_here = {word for name in signers | here for word in name.split()} | kept_words
    for match in _LONE_NAME.finditer(text):
        raw = match.group("name")
        word, mention = _title(raw), Mention(*match.span("name"), raw)
        if word in known_here or any(part in known_here for part in word.split("-")) or _OFFICE_WORD.match(word.split("-")[0]) or word.endswith(("-Geral", "-General")) or vocabulary.is_plain(word):
            continue
        # Uma sigla («Sr. SESS») não é um nome, e uma palavra que o texto usa com minúscula também não.
        if not vocabulary.is_name(word) and (raw.isupper() or word.lower() in text or word.lower() in vocabulary.places):
            continue
        if not _is_cited(text, mention) and not _OFFICE_AFTER.match(text[match.end() : match.end() + 80]):
            cuts.append((*match.span("name"), "solto"))
            # Uma palavra que não é mais nada é a mesma pessoa em todo o texto.
            if word.lower() not in vocabulary.words | vocabulary.bare | vocabulary.places and word.lower() not in text:
                cuts.extend((*other.span(), "solto") for other in re.finditer(rf"(?<![\w-]){re.escape(word)}(?![\w-])", text))
    pieces, removed, position = [], [], 0
    for start, end, kind in sorted(cuts, key=lambda cut: (cut[0], -cut[1])):
        if start < position:
            continue
        pieces += [text[position:start], CUT]
        removed.append((kind, text[start:end]))
        position = end
    text = "".join([*pieces, text[position:]])
    # Numa lista em que os vizinhos se cortaram, o que tem forma de nome também é de um particular.
    if removed:

        def in_list(match: re.Match[str]) -> str:
            words = _content(match.group("name"))
            if is_public(key(match.group("name"))) or not any(vocabulary.is_name(word) or re.search(r"[\ufffdƒ]", word) for word in words):
                return match.group(0)
            removed.append(("nome", match.group("name")))
            return CUT

        text = _BETWEEN_CUTS.sub(in_list, text)
    # «residente no País» é uma condição da lei, não uma morada.
    text = re.sub(r"\bPaís\b", _COUNTRY_MARK, text)

    # «a regra que reside na Constituição» também não é uma morada, nem uma tabela de números um telefone.
    def not_home(match: re.Match[str]) -> str:
        word = match.group(1)
        return match.group(0) + (_NOT_HOME_MARK if vocabulary.is_plain(word) and word not in _STREET_WORDS else "")

    text = _TABLE.sub(lambda m: m.group(0).replace(" ", _TABLE_MARK), _HOME.sub(not_home, text))
    text, identifiers = comum.remove_identifiers(_keep_marks(text, vocabulary))
    text = text.replace(_KEEP_MARK, "").replace(_NOT_HOME_MARK, "").replace(_TABLE_MARK, " ")
    # Uma morada que se cortou não pode ficar escrita de outra forma mais à frente.
    # Só o nome de uma rua ou o que tinha número de porta: «reside no Estado» não é a morada de ninguém.
    streets = set()
    for kind, value in identifiers:
        found_street = _STREET.search(value) if kind in ("morada", "residencia") else None
        if found_street and not all(vocabulary.is_plain(word) for word in _content(found_street.group("name"))):
            if kind == "morada" or found_street.start("name") > 0:
                streets.add(re.sub(r"[\s,.]+\d.*$", "", found_street.group("name"), flags=re.S))
    for street in streets:
        door = r"(?:,?\s*(?:n\.?\s?[ºo°]\.?\s*)?\d+[\w.ºª-]*)"
        text, count = re.subn(rf"\b{re.escape(street)}(?!\w){door}|(?<=Rua )(?:d[aeo]s? )?{re.escape(street)}(?!\w)", CUT, text)
        identifiers += [("morada", street)] * count
    return text.replace(_COUNTRY_MARK, "País"), removed + [(kind, value.replace(_COUNTRY_MARK, "País")) for kind, value in identifiers]
