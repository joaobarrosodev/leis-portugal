"""Limpeza de dados pessoais em decisões recolhidas (DGSI, Tribunal de Contas, JORAM…).

As fontes publicam as decisões pseudonimizadas (AA, BB, A...), mas deixam escapar nomes, contactos e
identificadores de pessoas singulares: numa amostra aleatória de 300 acórdãos da DGSI (19/12/2026), pelo
menos 13 dos 203 com texto integral tinham nomes de arguidos, executados, herdeiros ou testemunhas, e 3
tinham números de telefone. O projeto não republica o que escapou à fonte.

O que se retira:

- **identificadores**, por regras: telefones, correio eletrónico, NIF/NIPC, número de identificação de
  segurança social, cartão de cidadão e bilhete de identidade, IBAN, números de cartão, matrículas,
  códigos postais e moradas (rua, avenida… com o número);
- **nomes de pessoas**, por duas vias que se somam:
  1. a regra dos papéis: o nome logo a seguir a «arguido», «testemunha», «ré», «filho», «falecida»…;
  2. o reconhecimento de entidades (spaCy, `pt_core_news_lg`), para os nomes noutros sítios.

  Cada nome encontrado é trocado pelas iniciais com reticências («João Vargas» → «J... V...»), como a
  própria DGSI faz, em todas as ocorrências do documento.

O que fica, por ser público: os juízes que assinam e o relator; os autores citados na doutrina (nome
seguido de obra, «in», «ob. cit.», página…); e os nomes da lista de nomes públicos, que se constrói na
recolha inteira com os nomes que aparecem em vários processos diferentes (juízes, autores, advogados de
acórdãos publicados). Um nome encontrado pela regra dos papéis nunca é tratado como público.

Na dúvida, retira-se: um autor ou um juiz tirado por engano perde-se na citação, mas um nome de uma
parte que fica é uma difusão de dados pessoais. A limpeza não é uma garantia: mede-se numa amostra lida
à mão antes de cada publicação (ver `reports/jurisprudencia-dgsi-recolha.md`).
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass, field


# --- identificadores --------------------------------------------------------------------------

_MONTHS = (
    r"(?:janeiro|fevereiro|mar[çc]o|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro|"
    r"jan|fev|mar|abr|mai|jun|jul|ago|set|out|nov|dez)\.?"
)
# 12-03-1961, 12/03/61, 22-05- 1999, 1965.04.12, 3 de Maio de 2001, 3 Mar 85, .../.../1957
_DATE = (
    r"(?:\d{1,2}\s?[./-]\s?\d{1,2}\s?[./-]\s?\d{2,4}|\d{4}[./-]\d{1,2}[./-]\d{1,2}"
    rf"|\d{{1,2}}(?:\.?º)?\s+(?:de\s+)?(?i:{_MONTHS})\s+(?:de\s+)?(?:\d{{4}}|\d{{2}}\b)"
    r"|(?:\.{2,}|…)\s?/\s?(?:\.{2,}|…)\s?/\s?\d{4})"
)
_PLACE_WORD = r"(?:[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-z]{0,2}\.|[A-ZÁÉÍÓÚÂÊÔÃÕÇ][\wÀ-ÿ'-]*)"  # «S.», «Dr.», «Av.» ou uma palavra
_NUM = r"(?:(?:n\.?\s?[º°o]s?\.?|n\.s\.|n\.|nr\.?|n[úu]mero)\s*)"  # «n.º», «nº.», «n.o», «n.s.», «n.», «nr.», «número»
# Um ponto que não acaba a frase: o das abreviaturas curtas («S. João», «Vila N. de Gaia», «fls.»).
_NOT_STOP = r"(?:[^.;\n]|(?<=\b\w)\.|(?<=\b\w\w)\.|(?<=\bfls)\.)"
# Depois do número, uma referência a uma lei não é um bem de ninguém («artigo 50.º e ss. do CP»).
_NOT_LAW = (
    r"(?!\s*\.?\s?[º°]\s*,\s*(?:n\.?\s?[º°]|al[íi]nea|als?\.)|\s*\.?\s?[º°]?\s*,?\s*(?:n\.?\s?[º°]\s*\d+\s*,?\s*)?(?:e\s+s(?:s|eg)|d[oa]s?\s+(?:C\.?\s?[CP]|C[ÓO]D|Código|Lei|L\.|D\.?\s?L|Decreto|"
    r"Regime|Estatuto|Regulamento|C\.?\s?P\.?\s?[CP]|CPP|CPC|CRP|RGIT|CIMI|CIRS|CIRC|CIVA|CT|CIRE|EBF|LGT|RAU|NRAU|diploma)))"
)

_IDENTIFIERS: list[tuple[str, re.Pattern[str]]] = [
    # O endereço de um serviço público fica (Segurança Social, tribunais, ministérios…).
    (
        "email",
        re.compile(
            r"\b[\w.+-]+@(?!(?:[\w-]+\.)*(?:gov\.pt|seg-social\.pt|mj\.pt|tribunais\.org\.pt|csm\.org\.pt|pgr\.pt|oa\.pt|dgsi\.pt|igfej\.pt)\b)"
            r"[\w-]+(?:\.[\w-]+)+\b"
        ),
    ),
    ("iban", re.compile(r"\b[A-Z]{2}\d{2}(?:\s?[\dA-Z]{4}){4,7}(?:\s?[\dA-Z]{1,3})?\b")),
    ("cartao", re.compile(r"\b\d{4}[ -]?\d{4}[ -]?\d{4}[ -]?\d{4}\b")),
    ("cartao_cidadao", re.compile(r"\b\d{8}\s?\d\s?[A-Z0-9]{2}\d\b")),
    (
        "nif",
        re.compile(
            r"(?i:\b(?:NIFS?|NIPC|N\.?I\.?F\.?|contribuinte(?:\s+fiscal)?|identifica[çc][ãa]o\s+fiscal)\b\D{0,25})"
            r"(\d{3}\s?\d{3}\s?\d{3})\b"
        ),
    ),
    ("niss", re.compile(r"(?i:\b(?:NISS|seguran[çc]a\s+social)\b\D{0,25})(\d{11})\b")),
    (
        "identificacao",
        re.compile(r"(?i:\b(?:B\.?I\.?|bilhete\s+de\s+identidade|passaporte|cart[ãa]o\s+de\s+cidad[ãa]o)\b\D{0,25})([A-Z]?\d{6,9})\b"),
    ),
    # Uma vírgula ao lado só protege um número com casas decimais («…,15»); numa lista «207008815,207018115» são dois.
    ("telefone", re.compile(r"(?<![\w/.-])(?<!\b\d,)(?:\+351\s?)?(?:2\d|9[1236])\d\s?\d{3}\s?\d{3}(?![\w]|[/.-][\dA-Z]|,\d{1,2}(?!\d))")),
    (
        "matricula",
        re.compile(
            r"(?<!/)(?<!/ )\b(?!CJ-|BMJ)(?:\d-[A-Z]{3}-\d{2}-\d{2}|[A-Z]{2}-\d{2}-\d{2}|\d{2}-[A-Z]{2}-\d{2}|\d{2}-\d{2}-[A-Z]{2}|[A-Z]{2}-\d{2}-[A-Z]{2})\b"
        ),
    ),
    ("codigo_postal", re.compile(r"\b\d{4}-\d{3}\b")),
    ("utente", re.compile(r"(?i:\b(?:n[úu]mero\s+de\s+utente|utente(?:\s+do\s+SNS)?|SNS)\b\D{0,20})(\d{9})\b")),
    ("carta_conducao", re.compile(r"(?i:\bcarta\s+de\s+condu[çc][ãa]o\b\D{0,25})([A-Z]{0,2}-?\d{5,9}(?:\s?\d)?)\b")),
    (
        "nascimento",
        # «nasceu em 12-03-1961», «nasceram respectivamente em 1965.04.12 e 1968.09.30», «nascido a 3 Mar 85 em
        # Vila Chã», «nasceu em .../.../1957»: saem a data (ou as datas) e a terra a seguir.
        re.compile(
            r"(?i:\b(?:nasce(?:u|ram|ra|ram)|nascid[oa]s?|data\s+de\s+nascimento|(?<!processo )(?<!proc\. )(?<!proc )n\.\s+(?=\d))"
            rf"(?:[\s,]+(?:respe(?:c)?tivamente|no\s+dia|em|a|aos|no|dia|de|n[ao]s?\s+(?-i:{_PLACE_WORD})(?:\s+(?-i:{_PLACE_WORD}))?))*\W{{0,5}}(?:dia\s+)?)"
            rf"((?:(?:\.{{3}}|…)\s*(?:e\s+)?(?:{_DATE})?|{_DATE})(?:\s*(?:,|e)\s*{_DATE})*"
            rf"(?:,?[ \t]+(?:em|n[ao]s?)[ \t]+(?-i:{_PLACE_WORD})(?:[ \t]*,?[ \t]+(?:d[aoe]s?[ \t]+)?(?-i:{_PLACE_WORD})){{0,6}})?)"
        ),
    ),
    (
        # «A 3 de Maio de 2001, nasceu FF», «Em 12.03.2005, tiveram a sua primeira filha», «a maioridade no dia
        # 12/03/2010»: a data vem antes do verbo, ou é a da maioridade (que dá a de nascimento).
        "nascimento_antes",
        re.compile(
            rf"(?i:\b(?:a|em|no\s+dia)\s+)({_DATE})"
            r"(?=,?[^.;\n]{0,60}?\b(?:nasce(?:u|ram)|tiveram\s+(?:o|a)\s+(?:seu|sua)\s+\w+\s+(?:filh|net)|deu\s+[àa]\s+luz))"
        ),
    ),
    (
        # «deste casamento nasceram três filhos: D, em 12/03/90, B, em 14/05/92, e C, em …»: cada data a seguir.
        "nascimento_lista",
        re.compile(
            r"(?i:\bnasce(?:u|ram)\b(?:[^;\n.]|\.(?=\d)|\.\.\.){0,160}?[,:]\s*(?:e\s+)?(?:a\s+|o\s+)?(?-i:[A-Z]{1,3}|[A-Z]\.{2,3}),?\s+(?:em|a|no\s+dia)\s+)"
            + rf"({_DATE})"
        ),
    ),
    ("maioridade", re.compile(rf"(?i:\bmaioridade\b[^.;\n]{{0,30}}?)({_DATE})")),
    ("maioridade_antes", re.compile(rf"({_DATE})(?=\s+(?i:em\s+raz[ãa]o\s+d[ao]|por\s+(?:ter\s+)?ating\w*\s+a)\s+maioridade)")),
    ("ip", re.compile(r"(?i:\b(?:endere[çc]o\s+(?:de\s+)?)?IP\b\D{0,15})((?:\d{1,3}\.){3}\d{1,3})\b")),
    (
        "artigo_matricial",
        re.compile(
            r"(?i:\b(?:artigos?\s+(?:matricia(?:l|is)\s+)?(?:urban[oa]s?|r[úu]stic[oa]s?|matricia(?:l|is))(?:\s+(?:urban|r[úu]stic)[oa]s?)?|(?:inscrit[oa]s?\s+na\s+|respe(?:c)?tiva\s+)?matriz"
            r"(?:[^.;\d\n]|(?<=\b\w)\.|(?<=\b\w\w)\.){0,80}?"
            r"(?:sob\s+(?:os?\s+)?(?:artigos?|arts?\.?(?:[º°o]s?)?)?|artigos?|arts?\.?(?:[º°o]s?)?)|inscrit[oa]s?\s+(?:no|sob\s+o)\s+art(?:igo|\.)?[º°]?|(?:anterior|a(?:c)?tual(?:mente)?)\s+artigo(?:\s+matricial)?|"
            r"sob\s+os?\s+art(?:igos?|\.?(?:[º°o]s?)?)\s*(?=\d+(?![\d/]|\s*\.?\s?[º°])(?:\s?-\s?[A-Z]\b)?\s+(?:urbano|r[úu]stico|e\s+\d|,|d[aoe]\s+(?:freguesia|matriz|sec)))|"
            r"Reparti[çc][ãa]o\s+de\s+Finan[çc]as[^.;\d\n]{0,40}?sob\s+(?:os?\s+)?art(?:igos?|\.?[º°]?))"
            r"\s*(?:n\.?\s?[º°o]s?\.?\s*|n[úu]mero\s+)?\.{0,4}\(?)(\d[\d/.-]*(?:\s?-\s?[A-Z]\b)?(?:\s+(?:NIP|ARV|urbano|r[úu]stico))?(?:\s*(?:,|e)\s*\d[\d/.-]*(?:\s?-\s?[A-Z]\b)?(?:\s+(?:NIP|ARV|urbano|r[úu]stico))?)*"
            r"(?:\s*,?\s*da\s+sec[çc][ãa]o\s+[A-Z0-9]{1,3}\b)?)(?!\d)" + _NOT_LAW
        ),
    ),
    (
        "descricao_predial",
        re.compile(
            r"(?i:\b(?:descrit[oa]s?\s+(?:na|no)\s+(?:\(?[\di]\.?\s?[ªa]\)?\s+)?(?:Conservat[óo]ria|CRP|CPR|C\.?\s?R\.?\s?Predial|Registo\s+Predial)"
            rf"{_NOT_STOP}{{0,80}}?(?:sob\s+(?:o\s+)?(?:a\s+)?(?:ficha\s*|art\.?[º°]\s*)?{_NUM}?|(?:ficha\s*){_NUM}?|{_NUM})"
            r"|descrit[oa]s?\s+sob\s+(?:o\s+)?(?:a\s+)?(?:ficha\s*)?" + _NUM + r"?|descrit[oa]s?\s+com\s+(?:o\s+)?" + _NUM + r"?"
            r"|descri[çc][ãa]o\s+predial\s*" + _NUM + r"?|\bficha\s+" + _NUM + r"))"
            r"(\d+(?:/\d+)?(?:\s?[/–-]\s?(?:[A-Z]\b|(?-i:[A-ZÁÉÍÓÚ][a-zà-ÿ]+)))?(?:\s*,\s*(?:a\s+)?fls\.?\s*\d+(?:\s*v\.?)?)?(?:\s*,?\s*(?:do\s+)?Livro\s+[A-Z]?-?\s?\d+)?)(?!\d|,\d)"
        ),
    ),
    ("beneficiario", re.compile(r"(?i:\bbenefici[áa]rio\s+(?:n\.?\s?[º°o]\.?\s*)?)(\d{6,})\b")),
    ("mecanografico", re.compile(r"(?i:\bmecanogr[áa]fico\D{0,10})(\d{3,})\b")),
    ("licenca_arma", re.compile(r"(?i:\blicen[çc]a\s+de\s+uso\s+e\s+porte\s+de\s+arma\D{0,25})([A-Z]?\d[\d/.-]*\d)")),
    ("imei", re.compile(r"(?i:\b[ij1l]m[e3][ij1l]s?\b\D{0,8})(\d(?:[\s/-]?\d){13,15})\b")),
    (
        "conta",
        re.compile(
            r"(?i:\b(?:contas?(?:\s+(?:banc[áa]rias?|de\s+dep[óo]sitos?|[àa]\s+ordem|a\s+prazo|poupan[çc]a|corrente|com\s+o))*(?:\s+titulad[ao]s?\s+(?:pel[oa]s?|por)[^.;\n\d]{1,40}?,?)?|NIB)\s+(?:n\.?\s?[º°o]s?\.?\s*|n\.\s*|nr\.?\s*)?"
            r"(?:D/O\s+)?)"
            r"(\d[\d\s/.-]{1,23}\d(?:,?\s+a(?:c)?tualmente\s+\d[\d\s/.-]{4,23}\d)?(?:\s+e\s+\d[\d/.-]{1,23}\d)*)\b(?!,\d|\s*€|\s*euros)"
        ),
    ),
    # Números que identificam bens de uma pessoa (verificação às cegas de 24/12/2026): apólice, cheque, quadro e
    # motor de um veículo, número de série, matrícula estrangeira ou parcial, identificador num endereço.
    ("apolice", re.compile(r"(?i:\bap[óo]lices?\s+" + _NUM + r"?)(\d[\d.\s/-]{3,22}\d)")),
    (
        # «empréstimo n.º …», «contrato de crédito … com o n.º …», «certificado de aforro - série B, nº …», «o aderente
        # …», «processo clínico n.º …», «com o PIN …», «cartão …».
        "numero_de_contrato",
        re.compile(
            r"(?i:\b(?:(?:contratos?\s+de\s+(?:cr[ée]dito|m[úu]tuo|empr[ée]stimo|leasing|loca[çc][ãa]o\s+financeira)|certificados?\s+de\s+aforro)[^.;\n]{0,40}?"
            + _NUM
            + r"|(?:empr[ée]stimos?|aderente|processo\s+cl[íi]nico|PIN|cart[õoã]o(?:es)?(?:\s+(?:de\s+cr[ée]dito|de\s+d[ée]bito|multibanco|banc[áa]rio))?)\s+(?:com\s+o\s+)?"
            + _NUM
            + r"?))(\d[\d\s.-]{2,22}\d)(?![\d,]|\.\d|\s*[º°ª]|\s*(?:€|euros|dígitos|algarismos|%))"
        ),
    ),
    # «utilizador do telemóvel n.º …», «números de telemóvel … e …», «n. o de telemóvel …», «com o n.º de arma …»
    (
        "telemovel",
        re.compile(
            r"(?i:\b(?:telem[óo]ve(?:l|is)\s+" + _NUM + r"?|n[úu]meros?\s+de\s+telem[óo]ve(?:l|is)\s+|n\.?\s?[º°o]\s+de\s+telem[óo]vel\s+))"
            r"(9\d(?:\s?\d){7}(?:\s*(?:,|e)\s*9\d(?:\s?\d){7})*)\b"
        ),
    ),
    (
        "arma",
        re.compile(
            r"(?i:\b(?:n\.?\s?[º°o]?\s*de\s+arma|n\.?\s?[º°o\"]?\s*(?=[\w/-]*\d[\w/-]*\s+inscrito\s+no\s+cano)))\s*([A-Z0-9][\w/-]*\d[\w/-]*)"
        ),
    ),
    # «conhecido pelas alcunhas de «…», «Zé Pequeno»»: a alcunha diz quem é.
    (
        "alcunha",
        re.compile(
            r"(?i:\b(?:alcunhas?|conhecid[oa]s?\s+(?:por|como)|apelidad[oa]\s+de)\s+(?:de\s+)?(?:o\s+|a\s+)?)"
            r"((?:«[^»\n]{1,40}»|\"[^\"\n]{1,40}\"|“[^”\n]{1,40}”)(?:\s*(?:,|e|ou)\s*(?:«[^»\n]{1,40}»|\"[^\"\n]{1,40}\"|“[^”\n]{1,40}”))*)"
        ),
    ),
    (
        "cheque",
        re.compile(
            r"(?i:\bcheques?(?:[^.;\n\d]{0,60}?\s+com\s+os?)?\s+" + _NUM + r"?)"
            r"(\d{5,}(?:\s*(?:,|e)\s*\d{5,})*)"
        ),
    ),
    (
        "numero_de_serie",
        re.compile(
            r"(?i:\b(?:quadro|motor|chassi[sz]?|s[ée]rie|cart[ãa]o\s+SIM)\s+(?:n\.?\s?[º°o]s?\.?\s*)?)"
            r"((?=[\w.-]*\d)[A-Z0-9][A-Z0-9.-]{3,}[A-Z0-9])"
        ),
    ),
    (
        "matricula_texto",
        re.compile(
            r"(?i:\bmatr[íi]culas?\s+(?:n\.?\s?[º°o]s?\.?\s*)?(?:[A-ZÁÉÍÓÚ][a-zà-ÿ]+\s+)?)"
            r"((?:[A-Z0-9]{1,3}|\.\.)\s?[-–]\s?(?:[A-Z0-9]{1,3}|\.\.)(?:\s?[-–]\s?(?:[A-Z0-9]{1,3}|\.\.))?|[A-Z]{1,3}\d{3,7}|\d{3,7}[A-Z]{1,3})(?![\w])"
        ),
    ),
    ("url_id", re.compile(r"(?i:\b(?:player|user|perfil|profile|cliente)[_-]?id[/=])(\d+)")),
    (
        "morada",
        # «Rua Cónego Barreiros, n.º 12», «Avenida da República 45»: a palavra com maiúscula, o nome com maiúscula
        # e o número da porta. Sem número não é uma morada de alguém («Estrada Nacional»).
        re.compile(
            r"\b(?:Rua|Avenida|Av\.|Travessa|Largo|Praça|Praceta|Estrada(?!\s+(?:Nacional|Municipal|Regional|Florestal)\b)|Calçada|Beco|Alameda|Urbanização|Lugar|Bairro|Quinta|"
            r"Vale|Sítio|Caminho|Loteamento)\s"
            r"((?:d[aoe]s?\s)?[A-ZÁÉÍÓÚÂÊÔÃÕÇ][\wÀ-ÿ.'-]*(?:\s(?:d[aoe]s?\s|e\s)?[A-ZÁÉÍÓÚÂÊÔÃÕÇ][\wÀ-ÿ.'-]*){0,5}"
            r",?\s*(?:n\.?\s?[º°o]\s*)?\d{1,4}(?:-?[A-Z])?)\b"
        ),
    ),
]

# «residente no Vale do Barreiro, n.º 20, Soutocico, Arrabal, Leiria»: sai tudo o que vem a seguir, pedaço a
# pedaço (nomes com maiúscula, números, as reticências que a DGSI já lá pôs), até à primeira palavra comum.
# Depois da palavra que anuncia a residência, sai tudo o que parece morada, pedaço a pedaço: nomes com
# maiúscula, números, as reticências que a fonte já lá pôs («residente na ... …, n.º …, Valongo») e as palavras
# de morada em minúscula (rua, n.º, hab., r/c, concelho de…), até à primeira palavra comum («instaurou»).
_ADDRESS_WORD = (
    r"(?i:rua|av\.?|avenida|travessa|largo|lugar|bairro|n\.?[ \t]?[º°o]s?\.?|hab\.?|habita[çc][ãa]o|r/c|rc|"
    r"esq\.?|dto\.?|dt\.?|direito|esquerdo|frente|andar|lote|bloco|cave|concelho|freguesia|cidade|estado|junto|casa|zona|munic[íi]pio|"
    r"d[aoe]s?|em|no|na|nos|nas|e)(?![\wÀ-ÿ])"
)
_PLACE_TOKEN = (
    rf"(?:\.{{2,}}[º°ª]?|…+\.*|(?<=[ \t])\.(?=[ \t]*[,–A-ZÁÉÍÓÚ…-])|\d[\wº°ª./-]*|{_ADDRESS_WORD}|[A-ZÁÉÍÓÚÂÊÔÃÕÇ][\wÀ-ÿ'./-]*(?<![.]))"
)
_PLACE_TAIL = rf"{_PLACE_TOKEN}(?:[ \t]*[,–/-]?[ \t]*{_PLACE_TOKEN}){{0,30}}"
_TRAILING_ADDRESS = re.compile(
    r"(?:[ \t]*[,–/-]?[ \t]*(?<![\wÀ-ÿ])(?i:d[aoe]s?|em|no|na|nos|nas|e|junto|casa|concelho|freguesia|cidade|estado|lugar|rua|av\.?|avenida)(?![\wÀ-ÿ]))+[ \t]*$"
)
_IDENTIFIERS.insert(
    0,
    (
        "residencia",
        re.compile(
            r"(?i:\b(?:(?:inicialmente\s+)?residentes?|domiciliad[oa]s?|morador(?:a|as)?|moradores(?!\s+d[aoe]s?\s)|com\s+domic[íi]lio|com\s+resid[êe]ncia|"
            r"[áa]rea\s+de\s+resid[êe]ncia(?:\s+d[aoe]s?\s+\S+)?|resid[êe]ncia\s+d[aoe]s?\s+\S+|"
            r"reside|residia|residem|residiam|residiram|residir|residirem|residindo|vive|vivia|vivem|viviam|viver|morava|moravam|morando|"
            r"(?:passando|passou|passaram|passa|passam)\s+a\s+residir|fix(?:a|am|ando|aram|ou|ar)(?:\s+(?:a\s+sua|ambos))?\s+(?:a\s+)?resid[êe]ncia|"
            r"identidade\s+e\s+resid[êe]ncia|resid[êe]ncia,?\s+sita|sit[oa]s?(?:\s+também)?|situad[oa]s?|naturais|natural|"
            r"(?<!ter )(?<!teve )(?<!tem )(?<!tido )(?<!tenha )(?<!tiveram )(?<!tivesse )(?<!terá )(?<!dar )(?<!deu )(?<!dado )(?<!há )lugar)"
            r"(?:[^\n.;]{0,60}?,)?"
            r"\s+(?:habitualmente\s+|habitual\s+|actualmente\s+|atualmente\s+|também\s+|sozinh[oa]s?\s+|s[óo]\s+)?\(?"
            r"(?:no|na|nos|nas|em|ao|à|de|da|do|das|dos)\s+)"
            rf"({_PLACE_TAIL})"
        ),
    ),
)

_COUNTRIES = set(
    """Portugal França Espanha Alemanha Suíça Inglaterra Reino Unido Luxemburgo Bélgica Holanda Itália Brasil Angola
    Moçambique Cabo Verde Guiné-Bissau Venezuela Canadá Andorra Irlanda Áustria Ucrânia Roménia EUA E.U.A. USA Suécia
    Noruega Dinamarca Finlândia Polónia Rússia Moldávia Bulgária Grécia Turquia Escócia Mónaco Hungria Chéquia Croácia
    Sérvia Geórgia Marrocos Argélia Tunísia Egito Egipto Senegal Guiné Nigéria Gana Timor Macau China Índia Paquistão
    Nepal Bangladesh Japão Austrália Argentina Colômbia Chile Peru México Cuba Uruguai Paraguai Bolívia Equador Israel
    Líbano Holanda Belarus Bielorrússia Lituânia Letónia Estónia Eslováquia Eslovénia Malta Chipre Islândia""".split()
) | {
    "Reino Unido",
    "Cabo Verde",
    "Países Baixos",
    "Estados Unidos",
    "Estados Unidos da América",
    "São Tomé e Príncipe",
    "África do Sul",
    "Hong Kong",
    "Costa do Marfim",
    "República Checa",
    "Timor-Leste",
}
# Um tribunal, uma comarca, um distrito ou uma data a seguir a «em» não são a terra de uma pessoa.
_NOT_RESIDENCE_BEFORE = re.compile(
    r"(?i:\b(?:comarca|distrito\s+judicial|distrito|ju[íi]zo|ju[íi]zos|tribunal|rela[çc][ãa]o|inst[âa]ncia|conservat[óo]ria|sec[çc][ãa]o|"
    r"cart[óo]rio(?:\s+notarial)?|c[âa]mara\s+municipal|munic[íi]pio|junta\s+de\s+freguesia|(?:servi[çc]o|reparti[çc][ãa]o)\s+de\s+finan[çc]as|"
    r"hospital|centro\s+hospitalar|universidade|faculdade|esquadra|posto|destacamento|comando|diocese|par[óo]quia|santa\s+casa|"
    r"pol[íi]cia|ministério\s+p[úu]blico|procuradoria|DIAP|estabelecimento\s+prisional|EP|aeroporto|porto\s+de|estação|cidade|"
    r"centro\s+educativo|centro\s+comercial|c[óo]digo|monte|quinta|herdade|capela|igreja|junta|CRP|C\.R\.P\.)"
    r"(?:\s+(?-i:[A-ZÁÉÍÓÚ][\wÀ-ÿ.º]*)){0,4})\s+(?:d[aoe]s?\s+)?$"
)
_INSTITUTION_START = re.compile(
    r"(?:Tribunal|Cart[óo]rio|Conservat[óo]ria|C[âa]mara|Munic[íi]pio|Junta|Servi[çc]o|Reparti[çc][ãa]o|Hospital|Centro\s+Hospitalar|"
    r"Universidade|Faculdade|Esquadra|Posto|Minist[ée]rio|Procuradoria|DIAP|Estabelecimento|Escola|Agrupamento|Instituto|Banco|Caixa|CTT)\b"
)
_MONTH_WORDS = set(re.findall(r"[a-zç]+", _MONTHS.replace("(?:", "").replace(")", "").replace("[çc]", "ç"))) | {"marco"}
_DATE_START = re.compile(rf"(?:{_DATE}|\d{{4}}\b|\d{{1,2}}\s+de\s+(?i:{_MONTHS}))")

# Só o número é retirado, não a palavra que o anuncia (NIF, rua…): o grupo 1, quando existe.
_KEEP_PREFIX = {
    "nif",
    "niss",
    "identificacao",
    "morada",
    "residencia",
    "imei",
    "conta",
    "utente",
    "carta_conducao",
    "nascimento",
    "ip",
    "artigo_matricial",
    "descricao_predial",
    "beneficiario",
    "mecanografico",
    "licenca_arma",
    "apolice",
    "cheque",
    "numero_de_serie",
    "matricula_texto",
    "url_id",
    "numero_de_contrato",
    "telemovel",
    "arma",
    "alcunha",
    "nascimento_antes",
    "maioridade",
    "nascimento_lista",
    "maioridade_antes",
}


def remove_identifiers(text: str) -> tuple[str, list[tuple[str, str]]]:
    """Troca os identificadores por reticências; devolve o texto e a lista (tipo, valor retirado)."""
    found: list[tuple[str, str]] = []
    for kind, pattern in _IDENTIFIERS:

        def replace(match: re.Match[str], kind=kind) -> str:
            whole = match.group(0)
            tail = ""
            if kind == "cartao" and re.search(
                r"(?i:PEF|execu[çc][ãa]o\s+fiscal|processos?)[^.;]{0,25}$", match.string[max(0, match.start() - 40) : match.start()]
            ):
                return whole  # números de processos de execução fiscal
            if kind == "residencia":
                place = match.group(1)
                pieces = [piece.strip(" .;") for piece in re.split(r"[ \t]*[,–(/]|[ \t]+-[ \t]", place)]
                pieces = [piece for piece in pieces if piece.strip(".…")] or [""]
                if pieces[0].split(" ")[0].lower().rstrip(".") in _MONTH_WORDS:
                    return whole  # «em meados de Outubro»
                if (
                    pieces[0] in _COUNTRIES
                    or re.match(r"(?:Estado|Província|Cantão|Região)\s+d[aoe]s?\s+\S+$", pieces[0])
                    and all(piece in _COUNTRIES or not piece for piece in pieces[1:])
                ):
                    return whole  # «residente em França», «Estado de Connecticut / EUA» não identificam ninguém
                if (
                    _DATE_START.match(place)  # «a audiência teve lugar em 12.03.2001», «no dia 3 de Maio»
                    or _INSTITUTION_START.match(place)  # «intentou, no Tribunal do Trabalho de …»
                    or not re.search(r"[A-ZÁÉÍÓÚÂÊÔÃÕÇ\d…]|\.\.", place)  # «situado em frente à porta», «na cave»
                    or _NOT_RESIDENCE_BEFORE.search(match.string[max(0, match.start(1) - 40) : match.start(1)])
                ):
                    return whole
                # As preposições e vírgulas do fim («…, Valongo, em que») não são morada: voltam ao texto.
                trailing = _TRAILING_ADDRESS.search(match.group(1))
                if trailing and trailing.start():
                    tail = match.group(1)[trailing.start() :]
            if kind in _KEEP_PREFIX and match.lastindex:
                start, end = match.span(1)
                end -= len(tail)
                # «sito/situado/lugar» é o sítio de uma coisa (um prédio, uma loja): corta-se, mas não se repete.
                weak = kind == "residencia" and re.match(r"(?i:sit|situad|lugar)", whole)
                found.append(("local" if weak else kind, match.string[start:end]))
                whole_start = match.start()
                return whole[: start - whole_start] + "..." + whole[end - whole_start :]
            found.append((kind, match.group(0)))
            return "..."

        for _ in range(8 if kind == "nascimento_lista" else 1):
            new_text = pattern.sub(replace, text)
            if new_text == text:
                break
            text = new_text
    return text, found


# --- nomes ------------------------------------------------------------------------------------

_CAP = r"[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõçàüè]+"
_PARTICLE = r"(?:d[aoe]s?|e|del|y|van|von|di)"
_NAME = rf"{_CAP}(?:\s+(?:{_PARTICLE}\s+)?{_CAP}){{0,5}}"
_PSEUDO = re.compile(r"[A-Z]{1,3}\.*|[A-Z]\.\.\.")
_ROLES = (
    r"autora?|autores|r[ée]us?|r[ée]s?|recorrentes?|recorrid[oa]s?|requerentes?|requerid[oa]s?|arguid[oa]s?|assistentes?|"
    r"ofendid[oa]s?|v[íi]timas?|testemunhas?|exequentes?|executad[oa]s?|insolventes?|devedor(?:a|es)?|credor(?:a|es)?|"
    r"embargantes?|embargad[oa]s?|apelantes?|apelad[oa]s?|filh[oa]s?|netos?|netas?|pai|m[ãa]e|marido|mulher|esposa|"
    r"c[ôo]njuge|companheir[oa]|irm[ãa]os?|irm[ãa]s?|tio|tia|avô|avó|menor|herdeir[oa]s?|trabalhador(?:a|es)?|sinistrad[oa]|"
    r"lesad[oa]s?|condutor(?:a|es)?|pe[ãa]o|propriet[áa]ri[oa]s?|senhorio|inquilin[oa]s?|arrendat[áa]ri[oa]s?|"
    r"falecid[oa]|expropriad[oa]s?|s[óo]ci[oa]s?|gerentes?|colaborador(?:a|es)?|comandante|declarante|denunciante|"
    r"queixos[oa]|interveniente|habilitad[oa]s?|inventariad[oa]s?|cabe[çc]a[- ]de[- ]casal|de cujus|"
    r"sr\.?|sra\.?|srª\.?|dona|d\.|senhor|senhora|chamad[oa]|de nome|nome de|"
    # Tribunal de Contas (medição de 21/12/2026): demandados, funcionários pelo cargo e os anexos com o nome de cada um.
    r"demandad[oa]s?\s*:|demandad[oa]s?|responsáve(?:l|is)|técnic[oa]s? superior(?:es)?|assistentes? técnic[oa]s?|assistentes? operacion(?:al|ais)|"
    r"chefe d[eao] (?:gabinete|divisão|serviço|secção|departamento)|auditor(?:a|es)?(?: coordenador(?:a)?)?|"
    r"eng\.?[ªº]?|engenheir[oa]|anexo\s+[IVXL]+(?:-[A-Z]{1,2})?\s*[-–—]"
)
_UPPER_NAME = r"[A-ZÁÉÍÓÚÂÊÔÃÕÇ]{3,}(?:\s+(?:D[AOE]S?\s+)?[A-ZÁÉÍÓÚÂÊÔÃÕÇ]{3,}){0,4}"  # «a autora TERESA …»
_ROLE_NAME = re.compile(rf"\b(?P<role>(?i:{_ROLES}))\s*,?\s*(?i:o |a |os |as |seu |sua )?({_NAME}|{_UPPER_NAME})\b")
# Tratamentos: depois deles vêm também juízes, ministros e autores, por isso passam pelos mesmos filtros do
# reconhecimento de entidades (nomes públicos, contexto de juiz ou de autor).
_HONORIFICS = re.compile(r"(?i:sr\.?|sra\.?|srª\.?|dona|d\.|senhor|senhora)")

# Palavras que começam sequências com maiúscula sem serem nomes de pessoas.
_NOT_NAME = set(
    """Ministério Público Estado Fazenda Tribunal Tribunais Supremo Relação Segurança Social Banco Caixa Companhia Seguradora
    Câmara Município Instituto Sociedade Associação Massa Insolvente Herança Condomínio Autoridade Direcção Direção Fundo
    Garantia Requerente Recorrente Recorrido Recorrida Arguido Arguida Autora Autor Ré Réu Exequente Executado Executada
    Ora Após Custas Lisboa Porto Coimbra Évora Guimarães Credor Credores Hipotecário Lote Campo Regime Princípio Principio
    Lei Código Junta Freguesia Conselho Casa Estradas Obra Arrendamento Polícia Policia Graduado Notifique Requerida Requerido
    Assistente Vossas Vossa Vossos Meritíssimo Meritíssima Digna Digno Venerandos Venerando Douta Douto Senhor Senhora
    Senhores Ilustre Ilustres Exmo Exma Excelentíssimo Excelentíssima Acórdão Acórdãos Secção Conselheiro Conselheira
    Desembargador Desembargadora Desembargadores Juiz Juíza Juízes Procurador Procuradora Agente Administrador
    Administradora Secretário Secretária Advogada Advogado Mandatário Mandatária Inconformada Inconformado Testemunha
    Testemunhas Universal Na No Nos Nas Ser Sendo Segundo Ver Vistas Mm Dr Dra Sr Sra Por Pelo Pela Com Para Em De Do Da
    Que Se Assim Também Mas Inspecção Inspeção Escrivã Escrivão Oficial Magistrada Magistrado Notário Notária Conservador
    Conservadora Sentença Despacho Decisão Recurso Processo Apelação Revista Factos Facto Matéria Base Instrutória Taxa
    Justiça Comarca Juízo Ação Acção Execução Insolvência Direito Civil Penal Trabalho Estrada Constituição República
    Primeiro Primeira Presidente Provedor Provedora Ministro Ministra Governo""".split()
)
_AUTHOR_AFTER = re.compile(
    # Sem atravessar a linha: numa lista numerada («Maria José Abreu\n1444 …») o número seguinte não é um ano de obra.
    r"^[^\w\n]{0,3}(?:,\s*)?(?:in\b|ob\.|op\.|obra|“|«|\"|\(?(?:1[89]|20)\d{2}\)?(?!\d)|pág|p\.\s*\d|pp\.|vol\.|Direito|Código|Comentário|Lições|"
    r"Manual|Tratado|Noções|Estudos|Revista|RLJ|BMJ|Coimbra Editora|Almedina|anot|Teoria|Curso|Temas|Primeiras Notas|apud)",
    re.I,
)
_AUTHOR_BEFORE = re.compile(
    # «Prof.» e «Doutor» sozinhos não chegam: também se diz «o Prof. Jaime Sousa» de um assessor ou de uma testemunha.
    r"(?:ensina|ensinam|escreve|escrevem|defende|defendem|opinião de|lição de|"
    r"palavras de|dizer de|cfr\.?|vide|apud|relator|relatora|relatado por|Cons\.|Des\.|Juiz Conselheiro|Juíza Conselheira)\s*$",
    re.I,
)
_JUDGE_BEFORE = re.compile(
    r"(?:Juiz[a]?|Desembargador[a]?|Conselheir[oa]|Relator[a]?|Adjunt[oa]s?|\d\.º\s+Adjunt[oa]|Presidente|Procurador[a]?(?:-Geral)?"
    r"(?:\s+Adjunt[oa])?|Magistrad[oa])\s*:?\s*(?:Desembargador[a]?|Conselheir[oa])?\s*(?:Dr[aª]?\.?\s*)?$",
    re.I,
)
# Nomes próprios comuns: um nome encontrado pela regra dos papéis só se retira se começar por um destes (ou
# por um nome que o reconhecimento de entidades também dá como pessoa). Assim «a ré Neste…» ou «o autor Foi…» não contam.
FIRST_NAMES = set(
    """Céu Maria José João António Manuel Ana Paulo Carlos Francisco Joaquim Pedro Luís Luis Jorge Fernando Rui Miguel Rosa
    Teresa Isabel Paula Sandra Sónia Sofia Rita Marta Helena Fátima Conceição Luísa Margarida Cristina Susana Carla
    Patrícia Joana Catarina Armando Florinda Ricardo Nuno Sérgio Vítor Victor Alberto Mário Mario Albino Américo Abílio
    Adelino Alexandre Álvaro Artur Augusto Bruno Daniel David Diogo Eduardo Eduarda Filipe Gonçalo Hélder Henrique Hugo
    Jaime Júlio Leonel Lúcia Marco Mariana Nelson Óscar Raul Raúl Rogério Rodrigo Samuel Tiago Vasco Zita Graça Lurdes
    Glória Aurora Celeste Fernanda Filomena Irene Laura Lídia Natália Olga Rosário Sílvia Silvia Tânia Vera Andreia Ângela
    Anabela Beatriz Bernardo Bárbara Cátia Cláudia Clara Daniela Débora Diana Elisa Elsa Ema Ester Estela Fábio Fausto
    Felisberto Filipa Gabriel Gabriela Gil Gustavo Hermínio Horácio Inês Ivo Jacinto Joel Jéssica Júlia Leonor Liliana
    Lucinda Madalena Mafalda Manuela Marcelo Márcia Marisa Matilde Mónica Natércia Norberto Octávio Orlando Paulino
    Raquel Renato Rúben Ruben Salomé Sara Serafim Silvino Simão Tomás Valter Vanessa Virgínia Xavier Zacarias Adriano
    Agostinho Alice Amélia Anselmo Arlindo Arnaldo Avelino Bento Casimiro Cecília Custódio Deolinda Domingos Emília
    Ernesto Eugénio Firmino Gaspar Germano Guilherme Hilário Idalina Joaquina Josefa Laurinda Lino Lourenço
    Luciano Manuela Marcos Matias Odete Patrício Quitéria Ramiro Rosalina Sebastião Teodoro Ulisses
    Valentim Vicente Virgílio Antónia Amândio Aníbal Belmiro Cândida Daniel Dulce Edite Fernão Flávio Glória Heitor Ilda""".split()
)

# A assinatura dos juízes fica no fim do acórdão, depois da data («Lisboa, 3 de maio de 2020»,
# «Porto, 12/9/2024»): os nomes depois da última data dos últimos 700 caracteres não se tocam.
SIGNATURE_TAIL = 700
_SIGNATURE_DATE = re.compile(
    r"\b\d{1,2}(?:\.º)?\s+de\s+[a-zç]+\s+de\s+\d{4}\b|\b\d{1,2}[./-]\d{1,2}[./-]\d{2,4}\b|\b\d{1,2}[A-Za-z]{3,9}\d{4}\b",
    re.I,
)


def signature_start(text: str) -> int:
    """Onde começa a assinatura: logo a seguir à última data dos últimos 700 caracteres (ou o fim do texto)."""
    tail = max(0, len(text) - SIGNATURE_TAIL)
    dates = list(_SIGNATURE_DATE.finditer(text, tail))
    return dates[-1].end() if dates else len(text)


def _words(name: str) -> list[str]:
    return [word for word in name.split() if not re.fullmatch(_PARTICLE, word)]


def initials(name: str) -> str:
    """«João Vargas» -> «J... V...»; as iniciais da pseudonimização da fonte ficam como estão."""
    return " ".join(word if _PSEUDO.fullmatch(word) else word[0] + "..." for word in _words(name))


def _strip_leading(name: str) -> str:
    words = name.split()
    while words and (words[0] in _NOT_NAME or re.fullmatch(_PARTICLE, words[0])):
        words.pop(0)
    return " ".join(words)


def normalize_name(name: str) -> str:
    return re.sub(r"\s+", " ", name).strip(" ,.;:()[]«»“”\"'")


@dataclass
class PublicNames:
    """Nomes que se podem manter: juízes, relatores e autores citados em vários processos."""

    names: set[str] = field(default_factory=set)

    def add(self, name: str | None) -> None:
        if name:
            self.names.add(normalize_name(name).title())

    def __contains__(self, name: str) -> bool:
        words = _words(name)
        if len(words) < 2:
            return False
        title = name.title()
        if title in self.names:
            return True
        for known in self.names:
            if len(_words(known)) < 2:
                continue
            if title.endswith(" " + known):
                return True
            if known.endswith(" " + title):
                # «Abrantes Geraldes» é «António Santos Abrantes Geraldes» e «Sebastião Póvoas» é «Conselheiro
                # Sebastião Póvoas»; mas «Filipe Sousa» não é «Luís Filipe Sousa»: o que falta não pode ser um
                # nome próprio, a não ser que o nome curto comece pelo apelido, como se citam os autores.
                missing = _words(known[: -len(title)])
                if words[0].title() not in FIRST_NAMES or not any(word in FIRST_NAMES for word in missing):
                    return True
        return False

    @classmethod
    def from_counts(cls, processes_by_name: dict[str, set[str]], *, minimum: int = 3, extra: Iterable[str] = ()) -> PublicNames:
        """Os nomes que aparecem em `minimum` processos diferentes ou mais, e os `extra` (os relatores)."""
        public = cls()
        for name, processes in processes_by_name.items():
            words = _words(name)
            # «José António» só com nomes próprios pode ser qualquer pessoa, mesmo que apareça em muitos processos
            # (como pedaço do nome de um juiz); só fica se for o de um relator.
            if len(processes) >= minimum and len(words) >= 2 and not all(word.title() in FIRST_NAMES for word in words):
                public.add(name)
        for name in extra:
            public.add(name)
        return public


@dataclass(frozen=True)
class Replacement:
    kind: str  # «papel», «ner» ou o tipo de identificador
    original: str
    replacement: str


def person_entities(nlp, text: str) -> list[tuple[int, int, str]]:
    """As entidades PER do spaCy: (início, fim, texto)."""
    if not text:
        return []
    return [(ent.start_char, ent.end_char, ent.text) for ent in nlp(text).ents if ent.label_ == "PER"]


# Nomes próprios de uma lista grande (`config/nomes-proprios.txt`). Só servem para «nome + apelido» e para os nomes
# em maiúsculas: um nome destes sozinho («Mota», «Mercedes») é muitas vezes apelido ou marca, por isso não conta.
EXTRA_FIRST_NAMES: set[str] = set()


def load_first_names(path) -> int:
    """Junta os nomes próprios de um ficheiro (um por linha; as linhas com # são comentários), por exemplo a lista
    de `config/nomes-proprios.txt` ou a do IRN. Devolve quantos nomes novos entraram."""
    from pathlib import Path

    before = len(EXTRA_FIRST_NAMES)
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        name = line.strip()
        if re.fullmatch(_CAP, name) and name not in _NOT_NAME and name not in FIRST_NAMES:
            EXTRA_FIRST_NAMES.add(name)
    return len(EXTRA_FIRST_NAMES) - before


# Apelidos (`config/apelidos.txt`): só servem para os nomes em maiúsculas que não começam por um nome próprio
# conhecido («O TO PELÁGIO MENDONÇA GOUVEIA», OCR mau de «MARIA LUDOVINA GOMES CÂMARA ANDRADE»).
SURNAMES: set[str] = set()


def load_surnames(path) -> int:
    """Junta os apelidos de um ficheiro (um por linha; as linhas com # são comentários). Devolve quantos entraram."""
    from pathlib import Path

    before = len(SURNAMES)
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        name = line.strip()
        if re.fullmatch(_CAP, name) and name not in _NOT_NAME:
            SURNAMES.add(name)
    return len(SURNAMES) - before


def is_first_name(word: str) -> bool:
    return word in FIRST_NAMES or word in EXTRA_FIRST_NAMES


_FIRST_NAME_RE: re.Pattern[str] | None = None


class _Span:
    def __init__(self, text: str, start: int, end: int) -> None:
        self._text, self._start, self._end = text, start, end

    def start(self) -> int:
        return self._start

    def end(self) -> int:
        return self._end

    def group(self, index: int = 0) -> str:
        return self._text[self._start : self._end]


def _candidate_names(text: str):
    """Para cada sequência com maiúscula, os começos possíveis de um nome: cada nome próprio da lista que tenha
    pelo menos mais uma palavra a seguir («EB1 de São Roque Liliana Afonso Ribeiro»: «Roque…» e «Liliana…»)."""
    for match in _FIRST_NAME_RE.finditer(text):
        starts = []
        for word in re.finditer(_CAP, match.group(0)):
            if is_first_name(word.group(0)) and re.search(_CAP, text[match.start() + word.end() : match.end()]):
                starts.append(_Span(text, match.start() + word.start(), match.end()))
        if starts:
            yield starts


_CITY_SURNAMES = {"Lisboa", "Porto", "Coimbra", "Évora", "Guimarães"}


def list_entities(text: str) -> list[tuple[int, int, str]]:
    """Nomes achados pela lista de nomes próprios, em qualquer sítio do texto: um nome próprio seguido de um ou
    mais nomes com maiúscula («Joaquim Ferreira Leite», «Maria da Conceição Rosa»). Passam pelos mesmos filtros que
    as entidades do spaCy (juízes, autores, nomes públicos, assinaturas), por isso só se juntam a elas."""
    global _FIRST_NAME_RE
    if _FIRST_NAME_RE is None:
        # Uma sequência de palavras com maiúscula; o nome próprio procura-se depois, num conjunto (uma alternância
        # com milhares de nomes no regex tornava a limpeza dezenas de vezes mais lenta).
        _FIRST_NAME_RE = re.compile(rf"(?<![\w.]){_CAP}(?:[ \t]*\n?[ \t]*(?<=\s)(?:d[aoe]s?\s+)?{_CAP})+(?![\w])")
    found = []
    for starts in _candidate_names(text):
        # Fica o primeiro começo que passe os filtros: «Rua João Augusto…» não, «São Roque Liliana…» sim a partir de
        # «Liliana». Um nome cortado a meio deixa no máximo o nome próprio de antes, que é o erro admitido.
        for match in starts:
            words = _words(match.group(0))
            # Uma cidade que também é apelido («Rosa Cristina Guimarães de Matos») não impede o nome.
            if words[0] in _NOT_NAME or any(word in _NOT_NAME and word not in _CITY_SURNAMES for word in words[1:]):
                continue
            if _NOT_A_PERSON_BEFORE.search(text[max(0, match.start() - 40) : match.start()]):
                continue  # «Santa Maria da Feira», «Rua Miguel Bombarda», «Madre Teresa de Calcutá» fica
            found.append((match.start(), match.end(), match.group(0)))
            break
    return found


# Sítios em que o nome de uma pessoa vem sem papel antes dele (medição do Tribunal de Contas, 21/12/2026): as linhas
# das tabelas de vencimentos e de subsídios, uma parte transcrita em maiúsculas antes do papel («NOME, Arguido…») e um
# cargo com a unidade orgânica entre ele e o nome («Chefe de Divisão da Divisão de Gestão de Recursos Nome»).
_SALARY_ROW = re.compile(
    rf"(?:\b\d{{1,3}}|\bTOTAL)\s+(?P<name>{_NAME})\s+(?:\([a-z]\)\s+)?(?:\d{{2}}[-/]\d{{2}}[-/]\d{{4}}\s+)?(?:Venc|V\.\.\.|S\. F/N)"
)
_DATED_ROW = re.compile(rf"\b\d{{2}}[-/]\d{{2}}[-/]\d{{4}}\s+(?P<name>{_NAME})")
_UPPER_BEFORE_ROLE = re.compile(rf"(?P<name>{_UPPER_NAME}),?\s+(?i:arguid[oa]|demandad[oa]|requerente|recorrente|respondente|exponente)\b")
_ROLE_THEN_UNIT = re.compile(
    rf"(?i:chefe\s+d[eao]\s+(?:divis[ãa]o|servi[çc]o|sec[çc][ãa]o|departamento)|diret(?:or|ora)\s+d[eao]\s+(?:departamento|servi[çc]os?))"
    rf"\s+d[ao]\s+(?:Divis[ãa]o|Departamento|Servi[çc]os?|Sec[çc][ãa]o|Unidade|N[úu]cleo)\b[^,.;:\n]{{0,80}}?\s(?P<name>{_NAME})"
)


def _person_part(raw: str, *, surname_start: bool = False) -> str | None:
    """A parte de `raw` que é um nome de pessoa: a partir do 1.º nome próprio conhecido (ou, numa linha de tabela de
    vencimentos, também de um apelido: «Jesus Vieira»), com 2 palavras ou mais."""
    words = raw.split()
    start = next(
        (i for i, word in enumerate(words) if is_first_name(word.title()) or (surname_start and word.title() in SURNAMES | {"Jesus"})),
        None,
    )
    if start is None:
        return None
    name = " ".join(words[start:])
    return name if len([w for w in _words(name) if not re.fullmatch(_PARTICLE, w, re.I)]) >= 2 else None


def _names_without_role(text: str) -> list[str]:
    """Os nomes destes sítios, sem as assinaturas («Lisboa, 28-11-2012 Nome (Relator)»)."""
    names = []
    for pattern in (_SALARY_ROW, _DATED_ROW, _UPPER_BEFORE_ROLE, _ROLE_THEN_UNIT):
        for match in pattern.finditer(text):
            name = _person_part(match.group("name"), surname_start=pattern is _SALARY_ROW)
            before = text[max(0, match.start() - 30) : match.start()]
            after = text[match.end("name") : match.end("name") + 40]
            if not name or re.match(r"\W{0,3}(?i:relator|juiz|ju[íi]za|conselheir|procurador)", after):
                continue
            if pattern is _DATED_ROW and re.search(r"[A-ZÁÉÍÓÚ][\w-]+,\s*$", before):
                continue  # «Lisboa, 28-11-2012 Nome»: a data e o lugar de uma assinatura
            names.append(name)
    return names


def find_names(text: str, entities: Iterable[tuple[int, int, str]], public: PublicNames, *, keep: Iterable[str] = ()) -> dict[str, str]:
    """Os nomes de pessoas a retirar do texto: nome -> origem («papel» ou «ner»)."""
    keep_lower = {item.lower() for item in keep if item}
    entities = list(entities)
    entity_names = {_strip_leading(normalize_name(raw)) for _, _, raw in entities}
    found: dict[str, str] = {}
    for match in _ROLE_NAME.finditer(text):
        name = _strip_leading(normalize_name(match.group(2)))
        words = _words(name)
        if not words or name.lower() in keep_lower:
            continue
        if all(_PSEUDO.fullmatch(word) or re.fullmatch(r"([A-Z])\1+", word) for word in words):
            continue  # «o arguido CCC» já vem pseudonimizado
        if (
            words[0].title() not in FIRST_NAMES
            and not (
                name in entity_names
                and re.fullmatch(_CAP, words[0])  # um nome só em maiúsculas («ZURICH», «IPATH») é quase sempre uma empresa
                and words[0] not in _NOT_NAME
                and not re.search(rf"(?<![\w]){re.escape(words[0].lower())}(?![\w])", text)  # «Fidelidade», «Condene»
                and not re.match(r"\W{0,3}(?:,?\s*(?:S\.?\s?A\b|Lda|L\.da|Unipessoal|Seguros|Companhia|Banco))", text[match.end(2) :])
            )
        ):
            continue
        if _HONORIFICS.fullmatch(match.group("role")):
            following = text[match.end(2) : match.end(2) + 45]
            if name in public or match.group(2).split()[0] in _NOT_NAME or _AUTHOR_AFTER.search(following):
                continue
        found[name] = "papel"
    for raw in _names_without_role(text):
        name = _strip_leading(normalize_name(raw))
        if name and name.lower() not in keep_lower and name not in public:
            found.setdefault(name, "papel")
    tail = signature_start(text)
    for start, end, raw in entities:
        name = _strip_leading(normalize_name(raw))
        words = _words(name)
        if not words or all(_PSEUDO.fullmatch(word) for word in words):
            continue
        pseudo = [word for word in words if _PSEUDO.fullmatch(word)]
        real = [
            word
            for word in words
            if not _PSEUDO.fullmatch(word) and (re.fullmatch(_CAP, word) or re.fullmatch(r"[A-ZÁÉÍÓÚÂÊÔÃÕÇ]{2,}", word))
        ]
        if not real or len(real) + len(pseudo) != len(words):
            continue
        if len(words) < 2 and not pseudo:
            continue  # um apelido solto é quase sempre um autor citado ou um juiz («Varela», «Geraldes»)
        if name in found or name.lower() in keep_lower or start >= tail:
            continue
        if not pseudo and name in public:
            continue
        before = text[max(0, start - 45) : start]
        after = text[end : end + 45]
        if not pseudo and (_JUDGE_BEFORE.search(before) or _AUTHOR_BEFORE.search(before) or _AUTHOR_AFTER.search(after)):
            continue
        found[name] = "ner"
    return found


def anonymize(
    text: str | None,
    *,
    entities: Iterable[tuple[int, int, str]] = (),
    public: PublicNames | None = None,
    keep: Iterable[str] = (),
) -> tuple[str | None, list[Replacement]]:
    """Retira os nomes e os identificadores de pessoas de um texto.

    `entities` são as entidades PER do texto tal como está (de `person_entities`); sem elas, só se aplica a
    regra dos papéis, que não chega para publicar. `keep` são nomes a manter (o relator do acórdão)."""
    if not text:
        return text, []
    replacements: list[Replacement] = []
    entities = list(entities) + list_entities(text)
    names = find_names(text, entities, public or PublicNames(), keep=keep)
    for name in sorted(names, key=len, reverse=True):
        replacement = initials(name)
        if len(_words(name)) == 1:
            # «a testemunha Maria»: troca-se só a seguir ao papel, para não tocar noutras «Maria» (juízes, autores).
            pattern = re.compile(rf"(\b(?i:{_ROLES})\s*,?\s*(?i:o |a |os |as |seu |sua )?){re.escape(name)}(?![\w])")
            text, count = pattern.subn(lambda match, replacement=replacement: match.group(1) + replacement, text)
            if count:
                replacements.append(Replacement(names[name], name, replacement))
            continue
        # O texto dos PDF parte os nomes ao fim da linha («Benvinda\nNeves Almeida»): qualquer espaço entre as palavras.
        flexible = r"\s+".join(re.escape(word) for word in name.split())
        pattern = re.compile(rf"(?<![\w]){flexible}(?![\w])")
        if pattern.search(text):
            text = pattern.sub(replacement, text)
            replacements.append(Replacement(names[name], name, replacement))
    text = _replace_after_initials(text, replacements)
    text = _replace_surname_after_pseudonym(text, replacements)
    text = _replace_loose_surnames(text, names, entities, replacements)
    text = _replace_first_name_beside_pseudonym(text, replacements)
    single = {name for name in names if len(_words(name)) == 1 and not _PSEUDO.fullmatch(name)}
    text = _replace_lone_first_names(text, replacements, extra=single)
    text = _replace_labelled_names(text, replacements)
    text = _replace_uppercase_names(text, replacements)
    text = _replace_introduced_names(text, replacements)
    text, identifiers = remove_identifiers(text)
    replacements.extend(Replacement(kind, value, "...") for kind, value in identifiers)
    text = _repeat_cuts(text, replacements)
    return text, replacements


# Uma regra de contexto só corta onde a frase a anuncia («residente em Valbom»); a mesma terra, o mesmo número ou o
# mesmo apelido voltam noutro ponto do acórdão sem a palavra que os anuncia (2.ª verificação às cegas: 197 de 2.321
# substituições). Depois do corte, saem também as outras vezes, menos no nome de um tribunal ou de outra entidade.
_PLACE_KINDS = {"residencia", "nascimento"}
_NUMBER_KINDS = {
    "matricula",
    "matricula_texto",
    "descricao_predial",
    "artigo_matricial",
    "conta",
    "telefone",
    "telemovel",
    "nif",
    "cheque",
    "apolice",
    "imei",
    "numero_de_contrato",
    "numero_de_serie",
    "cartao_cidadao",
    "identificacao",
}
_NOT_A_PLACE = set(
    """Rua Avenida Av Travessa Largo Praça Praceta Estrada Lugar Bairro Urbanização Quinta Norte Sul Este Oeste Esq Dto
    Concelho Freguesia Cidade Estado Vila Casa Bloco Lote Andar Cave Direito Esquerdo Frente Edifício Apartamento Monte
    Quinta Herdade Casal Sítio Tapada Courela Código Civil Penal Autor Autora Réu Ré Nada Juízo Juízos Tribunal Centro
    Comarca Conservatória Junta Câmara""".split()
)


def _repeat_cuts(text: str, replacements: list[Replacement]) -> str:
    tail = signature_start(text)
    targets: dict[str, tuple[str, str]] = {}
    for item in list(replacements):
        if item.kind in _PLACE_KINDS:
            for place in re.findall(rf"{_CAP}(?:[ \t]+(?:d[aoe]s?[ \t]+)?{_CAP})*", item.original):
                if (
                    len(place) >= 4
                    and place not in _COUNTRIES
                    and place.split()[0] not in _NOT_A_PLACE
                    and place.split()[0].lower() not in _MONTH_WORDS
                    and place not in _NOT_NAME
                ):
                    targets[place] = ("...", item.kind)
        elif item.kind in _NUMBER_KINDS:
            for number in re.findall(r"\d[\d/.\s-]*\d", item.original):
                if len(re.sub(r"\D", "", number)) >= 5:
                    targets[number.strip()] = ("...", item.kind)
        elif item.kind == "alcunha":
            for nickname in re.findall(r"[«\"“]([^»\"”\n]{3,40})[»\"”]", item.original):
                if nickname.split()[0] not in _NOT_A_PLACE:  # «Monte …», «Quinta …» são nomes de prédios
                    targets[nickname] = ("...", item.kind)
        elif item.kind == "apelido_pseudonimo":
            targets[item.original] = (item.replacement, item.kind)
    for value, (replacement, kind) in sorted(targets.items(), key=lambda pair: len(pair[0]), reverse=True):
        flexible = r"\s+".join(re.escape(part) for part in value.split())
        pattern = re.compile(rf"(?<![\w]){flexible}(?![\w])")

        def replace(match: re.Match[str], replacement: str = replacement, kind: str = kind) -> str:
            before = match.string[max(0, match.start() - 60) : match.start()]
            after = match.string[match.end() : match.end() + 30]
            if kind in _PLACE_KINDS or kind == "apelido_pseudonimo":
                if match.start() >= tail:
                    return match.group(0)  # «Porto, 12 de março de 2020» na assinatura é a terra do tribunal
                if _NOT_RESIDENCE_BEFORE.search(before) or re.search(rf"{_CAP}[ \t]+(?:d[aoe]s?[ \t]+)?$", before):
                    return match.group(0)  # «Comarca de Valbom», «Luís Quintela»: outra coisa ou outra pessoa
                if re.match(rf"[ \t]+(?:d[aoe]s?[ \t]+)?{_CAP}", after):
                    return match.group(0)
            replacements.append(Replacement(f"repetido_{kind}", match.group(0), replacement))
            return replacement

        text = pattern.sub(replace, text)
    return text


# Nas fichas de sociedades (IV Série do JORAM) os nomes vêm em maiúsculas ou depois de um rótulo («Nome/Firma: …»),
# onde o reconhecimento de nomes não os vê. Uma firma (LDA, S.A., UNIPESSOAL…) fica.
_COMPANY = re.compile(
    r"\b(?:LDA|LIMITADA|UNIPESSOAL|S\.\s?A\.?|SGPS|CRL|LTD|LIMITED|INC|GMBH|S\.L\.|SOCIEDADE|COMPANHIA|ASSOCIA[ÇC][ÃA]O|"
    r"FUNDA[ÇC][ÃA]O|COOPERATIVA|CLUBE|BANCO|HOLDING|GROUP|GRUPO|MUNIC[ÍI]PIO|C[ÂA]MARA|REGI[ÃA]O|GOVERNO|SECRETARIA|"
    r"DIRE[ÇC][ÃA]O|INSTITUTO|SERVI[ÇC]OS?|ESCOLA|HOSPITAL|TRIBUNAL|EDIF[ÍI]CIO|RUA|AVENIDA|ESTRADA|TRAVESSA|ZONA)\b",
    re.I,
)
_LABELLED = re.compile(
    r"(?im)(?P<label>\b(?:Nome(?:\s*/\s*Firma)?|S[óo]ci[oa]s?|Gerentes?|Titular(?:es)?|Administrador(?:a|es|as)?|"
    r"Requerente|Interessad[oa]s?|Propriet[áa]ri[oa]s?|Herdeir[oa]s?)\s*:[ \t]*)(?P<value>(?:(?![ \t]+(?:NIF|NIPC|Cargo|Resid[êe]ncia|Sede|Data|Causa|Morada)\b)[^\n;]){3,120})"
)
_UPPER_WORD = r"[A-ZÁÉÍÓÚÂÊÔÃÕÇ]{2,}"
_UPPER_NAME = re.compile(rf"(?<![\w.])(?P<name>{_UPPER_WORD}(?:[ \t]+(?:D[AOE]S?[ \t]+|E[ \t]+)?{_UPPER_WORD}){{1,7}})(?![\w])")


def _to_initials(value: str) -> str:
    words = [word for word in re.findall(r"[^\W\d_]+", value) if word.lower() not in ("de", "da", "do", "dos", "das", "e")]
    return " ".join(word[0].upper() + "..." for word in words)


def _replace_labelled_names(text: str, replacements: list[Replacement]) -> str:
    def replace(match: re.Match[str]) -> str:
        value = match.group("value").strip()
        if "..." in value and not re.search(_CAP + r"\s+" + _CAP, value) or _COMPANY.search(value) or re.fullmatch(r"[\W\d]*", value):
            return match.group(0)
        words = [word.title() for word in re.findall(r"[^\W\d_]+", value)]
        if not words or (
            not is_first_name(words[0]) and not re.fullmatch(_CAP + r"(?:\s+(?:d[aoe]s?\s+|e\s+)?" + _CAP + r")+", value.title())
        ):
            return match.group(0)
        replacement = _to_initials(value)
        replacements.append(Replacement("rotulo", value, replacement))
        return match.group("label") + replacement

    return _LABELLED.sub(replace, text)


def _replace_uppercase_names(text: str, replacements: list[Replacement]) -> str:
    def replace(match: re.Match[str]) -> str:
        name = match.group("name")
        words = [word for word in re.split(r"\s+", name) if word not in ("DA", "DE", "DO", "DAS", "DOS", "E")]
        titled = [word.title() for word in words]
        following = text[match.end() : match.end() + 40]
        if len(words) < 2:
            return match.group(0)
        # A partir do primeiro nome próprio da sequência («O TO PELÁGIO MENDONÇA GOUVEIA»), ou a sequência toda se
        # acabar em dois apelidos (OCR mau: «MARI AL UDOVIN AGOMES CÂMARA ANDRADE»).
        first = next((i for i, word in enumerate(titled[:-1]) if is_first_name(word) and word not in _NOT_NAME), None)
        two_surnames = len(words) >= 2 and all(word in SURNAMES for word in titled[-2:])
        if first is None and not two_surnames:
            return match.group(0)
        company_text = re.sub(r"\bC[ÂA]MARA(?!\s+(?:MUNICIPAL|DE|DO|DA|DOS|DAS|REGIONAL)\b)", "", name)
        if _COMPANY.search(company_text) or re.match(r"\s*[,–&-]?\s*(?:LDA|LIMITADA|UNIPESSOAL|S\.?\s?A\b|SGPS|&)", following, re.I):
            return match.group(0)
        if re.search(r"&\s*$", text[max(0, match.start() - 4) : match.start()]):
            return match.group(0)  # «FREITAS & LAURENTINA, LIMITADA»
        if re.match(rf",\s*{_CAP}\b", following):
            return match.group(0)  # «SIMAS SANTOS, Manuel, in …»: a forma de citar um autor
        if first is not None and not two_surnames:
            # Só o nome a partir do nome próprio; o que vem antes («O TO») fica.
            offset = [m.start() for m in re.finditer(r"\S+", name) if m.group(0) not in ("DA", "DE", "DO", "DAS", "DOS", "E")][first]
            kept, name = name[:offset], name[offset:]
        else:
            kept = ""
        replacement = _to_initials(name)
        replacements.append(Replacement("maiusculas", name, replacement))
        return kept + replacement

    return _UPPER_NAME.sub(replace, text)


# «o Sr. Paul McDonald», «a Sra. D. Maria …», «representada por Virgílio de Sousa Encarnação», «Arnalda Mª Vale
# Fernandes»: depois de um tratamento, de «representado por» ou de «Mª», o que vem com maiúscula é o nome de uma pessoa.
_NAME_WORD = r"[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõçàüèA-Z'’]*[a-záéíóúâêôãõçàüè]"
_INTRODUCED_NAME = re.compile(
    r"(?P<intro>(?:\b(?:Sr|Sra|Srª|Exm[oa]|Ex\.m[oa])\.?|\b(?:[Ss]enhora?|Dona)|\brepresentad[oa]s?\s+(?:neste\s+a(?:c)?to\s+)?(?:por|pel[oa])"
    r"|(?<![\w.])M\.?ª)[ \t]+(?:(?:D|Dr|Dra|Drª|Eng|Engª|Eng\.º)\.?[ \t]+)?)"
    # O primeiro nome pode vir partido pelo OCR («Vi rgílio»).
    rf"(?P<name>(?:[A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóú]?[ \t](?!(?:d[aoe]s?|e)\b)[a-záéíóúâêôãõçàüè]{{3,}}|{_NAME_WORD})(?:[ \t]*\n?[ \t]*(?:(?:d[aoe]s?|e)[ \t]+)?{_NAME_WORD}){{0,6}})"
)


def _replace_introduced_names(text: str, replacements: list[Replacement]) -> str:
    def replace(match: re.Match[str]) -> str:
        name = match.group("name")
        words = _words(name)
        if (
            words[0] in _NOT_NAME
            or _COMPANY.search(name)
            or words[0] in {"Presidente", "Secretário", "Secretária", "Diretor", "Director", "Diretora", "Directora"}
        ):
            return match.group(0)
        # Uma palavra só depois de «Sr.» pode ser um cargo («Sr. Vereador»): só sai se for nome próprio ou apelido.
        if len(words) == 1 and not (is_first_name(words[0]) or words[0] in SURNAMES):
            return match.group(0)
        replacements.append(Replacement("tratamento", name, initials(name)))
        return match.group("intro") + initials(name)

    return _INTRODUCED_NAME.sub(replace, text)


# «os referidos José e GG», «AA e Maria»: um nome próprio solto ao lado de um pseudónimo é uma pessoa do processo.
_FIRST_NAME_ALT = "|".join(sorted((re.escape(name) for name in FIRST_NAMES), key=len, reverse=True))
_BESIDE_PSEUDONYM = re.compile(
    rf"(?P<before>\b([A-Z])\2{{1,2}}\s+e\s+)(?P<name>{_FIRST_NAME_ALT})\b"
    rf"|\b(?P<name2>{_FIRST_NAME_ALT})(?P<after>\s+e\s+([A-Z])\6{{1,2}}\b)"
)


# «A... J... S... P... de Abreu Sepúlveda Monteiro», «D... I... M... e Lencastre da Silva Prates»: o que vem logo a
# seguir a iniciais já cortadas é o resto do mesmo nome (o NER ou a lista só apanharam o princípio).
_AFTER_INITIALS = re.compile(
    rf"(?P<initials>(?:\b[A-ZÁÉÍÓÚÂÊÔÃÕÇ]\.\.\.[ \t\n]+){{2,}}(?:[A-ZÁÉÍÓÚÂÊÔÃÕÇ]\.[ \t]*)*(?:(?:d[aoe]s?|e)[ \t\n]+)?)"
    rf"(?P<rest>{_CAP}(?:[ \t\n]+(?:(?:d[aoe]s?|e)[ \t\n]+)?{_CAP})*)"
)


def _replace_after_initials(text: str, replacements: list[Replacement]) -> str:
    tail = signature_start(text)

    def replace(match: re.Match[str]) -> str:
        rest = match.group("rest")
        # O nome acaba antes da primeira palavra que não é nome («S.S. Amorim Em processo…»: fica «Em processo»).
        cut = next((m.start() for m in re.finditer(_CAP, rest) if m.group(0) in _NOT_NAME), None)
        if cut is not None and cut > 0:
            rest = rest[:cut].rstrip()
            tail_text = match.group("rest")[len(rest) :]
        else:
            tail_text = ""
        words = _words(rest)
        if not words:
            return match.group(0)
        if (
            match.start("rest") >= tail  # assinaturas dos juízes
            or any(word in _NOT_NAME or len(word) < 3 for word in words)
            or re.match(r"\W{0,3}(?:Lda|L\.da|S\.?\s?A\b|Unipessoal)", rest[len(words[0]) :] if len(words) == 1 else "")
            or words[0] in {"Lda", "Voto", "Equipamentos"}
        ):
            return match.group(0)
        replacements.append(Replacement("resto_de_nome", rest, initials(rest)))
        return match.group("initials") + initials(rest) + tail_text

    return _AFTER_INITIALS.sub(replace, text)


# «AA Sousa foi submetido», «A.. Ferreira foi, até…», «o menor FF Lopes», «AA136 Pinto»: a fonte trocou o nome pelo
# pseudónimo mas deixou o apelido a seguir (verificação às cegas de 24/12/2026).
_SURNAME_AFTER_PSEUDONYM = re.compile(
    rf"(?<![\w.])(?P<pseudo>([A-Z])\2{{1,2}}\d*|[A-Z]\.{{2,3}}|[A-Z]…)[ \t]+(?P<rest>{_CAP}(?:[ \t]+(?:d[aoe]s?[ \t]+)?{_CAP}){{0,3}})(?![\w])"
)


_FIRM_AFTER = re.compile(
    r"[\w\s.,–-]{0,25}?(?:\bS\.?\s?A\b|\bLda\b|\bL\.da|\bUnipessoal|\bSociedade|\bSGPS|\bLimitada|&|\bCompanhia|\bSeguros|\bBanco|”|\")"
)


def _replace_surname_after_pseudonym(text: str, replacements: list[Replacement]) -> str:
    tail = signature_start(text)

    def replace(match: re.Match[str]) -> str:
        rest = match.group("rest")
        if match.start("rest") >= tail:
            return match.group(0)
        before = match.string[max(0, match.start() - 3) : match.start()]
        after = match.string[match.end() : match.end() + 40]
        if re.search(r"[“\"«]\s*$", before) or _FIRM_AFTER.match(rest + after):
            return match.group(0)  # dentro de uma firma: «“GG Portugal, S.A.”», «DD Silva Sociedade de Advogados»
        kept = []
        for word in re.findall(_CAP, rest):
            # Só um apelido conhecido: «II Volume», «I Série», «II Fundamentação» e as palavras das firmas ficam.
            if word in _NOT_NAME or len(word) < 3 or word not in SURNAMES:
                break
            kept.append(word)
        if not kept:
            return match.group(0)
        surname = rest[: rest.index(kept[-1]) + len(kept[-1])]
        replacements.append(Replacement("apelido_pseudonimo", surname, initials(surname)))
        return match.group("pseudo") + " " + initials(surname) + rest[len(surname) :]

    return _SURNAME_AFTER_PSEUDONYM.sub(replace, text)


def _replace_first_name_beside_pseudonym(text: str, replacements: list[Replacement]) -> str:
    def replace(match: re.Match[str]) -> str:
        if match.group("name"):
            name = match.group("name")
            replacements.append(Replacement("papel", name, initials(name)))
            return match.group("before") + initials(name)
        name = match.group("name2")
        replacements.append(Replacement("papel", name, initials(name)))
        return initials(name) + match.group("after")

    return _BESIDE_PSEUDONYM.sub(replace, text)


_NOT_A_PERSON_BEFORE = re.compile(
    r"(?:\bS\.|\bSão|\bSanta|\bSanto|\bD\.|\bDom|\bRua|\bAvenida|\bAv\.|\bTravessa|\bLargo|\bPraça|\bTeatro|"
    r"\bHospital|\bEscola|\bColégio|\bIgreja|\bInstituto|\bFundação|\bQuinta|\bBairro|\bVila|\bPapa|\bRei|"
    r"\bRainha|\bInfante|\bPadre|\bFrei|\bNossa\s+Senhora|\bCentro|\bClínica|\bAgrupamento|\bExternato|\bCasa|"
    r"\bMadre|\bBeato|\bBeata|\bIrmã|\b(?:freguesia|concelho|lugar|localidade|cidade|vila|aldeia|paróquia|santuário)\s+(?:d[aoe]s?|em))\s+$"
)


def _replace_lone_first_names(text: str, replacements: list[Replacement], *, extra: Iterable[str] = ()) -> str:
    """«contra José, pedindo…», «cederam a Rosa a exploração»: um nome próprio sozinho também é uma pessoa do processo.

    Fica quando faz parte de um nome maior («José Lebre de Freitas», «Pires da Graça»), quando é o nome de uma rua,
    escola ou santo, quando é a forma «APELIDO, Nome» das citações, quando também é palavra comum no mesmo texto
    («rosa», «clara») e na zona das assinaturas."""
    tail = signature_start(text)

    def replace(match: re.Match[str]) -> str:
        name = match.group(0)
        if match.start() >= tail:
            return name
        before = text[max(0, match.start() - 40) : match.start()]
        after = text[match.end() : match.end() + 40]
        if (
            re.search(rf"{_CAP}\s+(?:{_PARTICLE}\s+)?$", before)
            or re.search(rf"(?:[A-ZÁÉÍÓÚÂÊÔÃÕÇ]{{4,}}[\w-]*|{_CAP}),\s*$", before)  # «Abrantes Geraldes, António»
            or re.search(r"\b(?:marca|modelo|veículo|automóvel|viatura)\s+$", before, re.I)
            or _NOT_A_PERSON_BEFORE.search(before)
            or re.match(rf"\s+(?:d[aoe]s?\s+)?(?:{_CAP}|[A-ZÁÉÍÓÚÂÊÔÃÕÇ]{{2,}})", after)
            or _AUTHOR_AFTER.search(after)
        ):
            return name
        replacements.append(Replacement("nome_proprio", name, initials(name)))
        return initials(name)

    extra = set(extra)  # e os nomes que a regra dos papéis já achou («o filho Dany»)
    # Um nome que também aparece em minúsculas no texto é palavra comum aqui («rosa», «clara»). Procura-se por
    # palavras num conjunto: com milhares de nomes na lista, um regex por nome tornava isto muito lento.
    lower_words = set(re.findall(r"[^\W\d_]+", text))
    multiword = [name for name in extra if not re.fullmatch(_CAP, name)]

    def is_candidate(word: str) -> bool:
        return (word in FIRST_NAMES or word in extra) and word.lower() not in lower_words

    def replace_word(match: re.Match[str]) -> str:
        return replace(match) if is_candidate(match.group(0)) else match.group(0)

    text = re.sub(rf"(?<![\w.]){_CAP}(?![\w])", replace_word, text)
    for name in multiword:
        if name.lower() not in text:
            text = re.sub(rf"(?<![\w.]){re.escape(name)}(?![\w])", replace, text)
    return text


def _replace_loose_surnames(
    text: str,
    names: dict[str, str],
    entities: Iterable[tuple[int, int, str]],
    replacements: list[Replacement],
) -> str:
    """Depois de «a testemunha António Alface», o texto diz só «Alface»: o apelido solto também sai.

    Não se toca num apelido que também esteja no nome de alguém que fica (um juiz ou um autor com o mesmo apelido),
    nem quando vem colado a outro nome com maiúscula («Luís Filipe Sousa»)."""
    kept_words: set[str] = set()
    for _, _, raw in entities:
        name = _strip_leading(normalize_name(raw))
        if name not in names and len(_words(name)) >= 2:  # um apelido solto («Alface») não diz quem fica
            kept_words.update(_words(name))
    for name in names:
        words = [word for word in _words(name) if not _PSEUDO.fullmatch(word)]
        if len(words) < 2 or words[0] not in FIRST_NAMES:
            continue  # só nomes com cara de nome de pessoa: «Maria Alface», não «N. A Devedora»
        surname = words[-1]
        if (
            re.search(rf"(?<![\w]){re.escape(surname.lower())}(?![\w])", text)  # também é palavra comum
            or _PSEUDO.fullmatch(surname)
            or len(surname) < 4
            or not re.fullmatch(_CAP, surname)
            or surname in kept_words
            or surname in _NOT_NAME
            or surname in FIRST_NAMES
        ):
            continue
        pattern = re.compile(rf"(?<![\w.]){re.escape(surname)}(?![\w])")
        replacement = initials(surname)

        def replace(match: re.Match[str], replacement: str = replacement) -> str:
            before = match.string[max(0, match.start() - 40) : match.start()]
            after = match.string[match.end() : match.end() + 40]
            if re.search(rf"{_CAP}\s+(?:d[aoe]s?\s+)?$", before) or re.match(rf"\s+(?:d[aoe]s?\s+)?{_CAP}", after):
                return match.group(0)  # faz parte de outro nome («Luís Filipe Sousa», «Pereira Madeira»)
            return replacement

        new_text = pattern.sub(replace, text)
        if new_text != text:
            replacements.append(Replacement(names[name], surname, replacement))
            text = new_text
    return text


def ocr_noise(vocab, text: str | None, *, limit: int = 200_000) -> float:
    """Fração das palavras (3+ letras, não em maiúsculas) que o vocabulário do modelo não conhece.

    O OCR mau («J0nilÀL 0FlilÀL», «Gonç alves») sobe este número; num texto bom fica perto de 0,01. Um texto com
    muito ruído não se publica: a limpeza de nomes não é de confiança quando as palavras vêm partidas."""
    words = [word for word in re.findall(r"[A-Za-zÀ-ÿ]{3,}", (text or "")[:limit]) if not word.isupper()]
    if not words:
        return 0.0
    unknown = sum(1 for word in words if not vocab.has_vector(word.lower()) and not vocab.has_vector(word))
    return unknown / len(words)
