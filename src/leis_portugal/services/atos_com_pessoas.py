"""Retém os atos da 2.ª Série que trazem nomes, moradas ou contactos de pessoas.

Serve a recolha diária, que publica sozinha. Não corta nada do texto: ou o ato fica inteiro, ou não entra. Na dúvida
retém, e por isso também ficam de fora atos sem ninguém lá dentro (uma obra na «Rua X, n.º 3», uma escola com nome de
pessoa que não se reconheceu). O contrário é que não pode acontecer.

A única pessoa que pode aparecer num ato que passa é quem o assina no exercício do cargo, e só na linha da assinatura
(«4 de julho de 2024. - O Diretor, …»). Um titular de cargo citado no meio do texto já faz reter."""

from __future__ import annotations

import re
import unicodedata
from collections.abc import Iterable
from pathlib import Path

from . import anonimizacao as anon


_CAP = r"(?:[A-ZÀ-Þd]['’])?[A-ZÀ-ÖØ-Þ][a-zß-öø-ÿ]+(?:['’-][A-Za-zÀ-ÿ]+)*"
_UP = r"[A-ZÀ-ÖØ-Þ]{2,}(?:['’-][A-ZÀ-Þ]+)*"
_LINK = r"(?:d[aeo]s?|del|della|di|e|y|van|von|der|la|el|D[AEO]S?|E)"
_SEQUENCE = re.compile(rf"(?<![\w@])(?:{_CAP}|{_UP}|[A-ZÀ-Þ]\.)(?:[ \t]+(?:{_LINK}[ \t]+){{0,2}}(?:{_CAP}|{_UP}|[A-ZÀ-Þ]\.))+(?![\w@])")

# --- quem assina -----------------------------------------------------------------------------------------------------

_OFFICE = (
    r"(?:Vice[- ]|Sub|Pr[óo][- ]|Co)?(?:[Pp]resident[ea]|[Dd]iret?c?tora?|[Dd]irec[çt][ãa]o|[Ss]ecret[áa]ri[oa]|[Mm]inistr[oa]|[Rr]eitora?|[Cc]hefe|"
    r"[Vv]ereadora?|[Vv]ogal|[Vv]ogais|[Aa]dministradora?|[Cc]onselh(?:o|eir[oa])|[Cc]oordenadora?|[Cc]omandante|[Ii]nspet?c?tora?|"
    r"[Pp]rovedora?|[Pp]rocuradora?|[Gg]overnadora?|[Rr]epresentante|[Bb]aston[áa]ri[oa]|[Ss]uperintendente|[Ss]ubdiretora?|[Dd]ecan[oa])"
)
_DATE = r"\d{1,2}(?:\.?[ºo°])?\s+de\s+[A-Za-zçÇ]+\s+de\s+\d{4}"
_SIGNER = re.compile(
    rf"[-–—]\s*(?:(?:Por|Em)\s[^,.]{{3,60}},\s*)?(?:Pel)?(?:[OA]s?|[oa]s?)\s+{_OFFICE}\b(?:[^.;:«»|]|\b[A-Z]\.)*?,\s*(?:em\s+(?:substitui[çc][ãa]o|suplência|regime\s+de\s+substitui[çc][ãa]o),?\s*)?"
    rf"(?:(?:Dra?|Eng|Prof|Doutora?|Arq|Lic)\.?[ªºa]?\s+)*(?P<name>{_CAP}(?:\s+(?:{_LINK}\s+)?(?:{_CAP}|[A-ZÀ-Þ]\.))*)"
    r"(?=\s*(?:\.|,\s*(?:(?:Tenente-|Major-|Brigadeiro-|Vice-|Contra-)?(?:General|[Aa]lmirante)|Coronel|Comodoro)\.|,\s*[a-z][^.;:«»|]{0,80}\.|\(|$|\s[-–—]\s))"
)
_SIGNATURE_LINE = re.compile(rf"^\W{{0,3}}(?:[A-ZÀ-Þ][\w\s]{{2,40}},\s*)?(?:Assinad[oa]\s+em\s+|Em\s+)?{_DATE}\s*\.?\s*[-–—]")


def _without_signatures(text: str) -> str:
    """Tira o nome de quem assina, só nas linhas que começam pela data e trazem o cargo antes do nome."""

    def blank(line: str) -> str:
        if len(line) > 1200 or not _SIGNATURE_LINE.match(line):
            return line
        return _SIGNER.sub(lambda match: match.group(0)[: match.start("name") - match.start()] + "(assinatura)", line)

    return "\n".join(blank(line) for line in text.split("\n"))


# --- nomes -----------------------------------------------------------------------------------------------------------

# O que vem logo a seguir a estas palavras é o nome de um lugar, de uma instituição ou de um prémio.
_PLACE_BEFORE = re.compile(
    r"\b(?:Ruas?|R\.|Avenidas?|Av\.|Largo|Pra[çc]a|Praceta|Travessa|Alameda|Estrada|Ponte|Bairro|Parque|Jardim|Escolas?(?:\s+(?:Superior|B[áa]sica|"
    r"Secund[áa]ria|Profissional|Art[íi]stica|Integrada|EB|e|/|com|de|do|2[.,]?[º°]?|3[.,]?[º°]?|1[.,]?[º°]?|Ciclos?|Jardim|Inf[âa]ncia|\d))*|"
    r"(?:Agrupamento|Conservat[óo]rio)(?:\s+(?:de|Escolas|M[úu]sica))*|Hospital(?:ar)?|Centro(?:\s+(?:Hospitalar|de|Escolar|Sa[úu]de|Cultural))*|Maternidade|"
    r"Instituto(?:\s+(?:Nacional|de|Sa[úu]de|Superior))*|Oncologia(?:\s+d[eo]\s+(?:Lisboa|Porto|Coimbra))?|Col[ée]gio|Externato|Funda[çc][ãa]o|Pr[ée]mio|Museu|Biblioteca|Teatro|Est[áa]dio|Pal[áa]cio|Aeroporto|"
    r"Pavilh[ãa]o|Universidade|Casa|Quinta|Capela|Igreja|Laborat[óo]rio(?:\s+Nacional)?|Navio|NRP|Lei|EB(?:\s?\d[/,\d]*)?|ES|EBS|EBI|S[ãa]o|Santa|Santo|S\.|Sta\.|Sto\.)"
    r"\s+(?:(?:d[aeo]s?|e|Dra?\.ª?|Prof\.ª?|Eng\.º?|Doutora?|Professora?|Rainha|Rei|Infante|D\.|Dona?)\s+)*[«\"“]?$"
)
# Instituições com nome de pessoa, e outras expressões que aparecem muito.
_INSTITUTION = re.compile(r"(?:(?<=Biomédicas )Abel Salazar|(?<=Oncologia )Francisco Gentil|Next Generation EU|Dão[- ]Lafões)(?!\s+(?:d[aeo]s?\s+)?[A-ZÀ-Þ][a-zà-ÿ])")
# Palavras com maiúscula que nestes atos não são nomes de ninguém, mesmo que a lista de nomes as tenha.
_WORDS = set(
    """Abril Acesso Acordo Administração Administrativo Administrativa Agência Alta Alto Ambiente Anexo Anual Apoio Área Artigo Assembleia Assistente Associação Autónoma
    Autoridade Avaliação Aviso Banco Base Bolsa Câmara Campus Capital Carreira Carta Categoria Central Centro Ciência Ciências Civil Classe Clínica Código Comando Comissão
    Comunidade Concelho Conselho Conservação Constituição Contas Contrato Coordenação Cultura Curso Data Decreto Defesa Delegação Departamento Desenvolvimento Desporto
    Despacho Diário Digital Direção Direcção Direito Direitos Distrito Divisão Económica Economia Edital Educação Emprego Empresa Energia Enfermagem Engenharia Ensino
    Entidade Equipa Escola Especial Estado Estatuto Estrada Estratégia Estrutura Europa Europeia Europeu Exército Faculdade Federal Finanças Financeira Financeiro Física
    Força Forças Formação Freguesia Função Funções Fundo Gabinete Geral Gestão Governo Grande Grupo Guarda História Hospital Humanos Informação Inovação Instituto
    Internacional Investigação Janeiro Junho Julho Junta Justiça Laboratório Lei Lisboa Local Lote Março Maio Marinha Medicina Médica Metropolitana Militar Ministério Ministro
    Mobilidade Modernização Mundo Municipal Município Nacional Naval Norte Nova Novo Obras Oeste Operacional Ordem Ordenamento Orçamento Organização Parque Pessoal
    Planeamento Plano Plurianual Polícia Política Porto Portugal Portuguesa Português Portaria Portugal Posição Presidência Presidente Processo Procedimento Produção Professor
    Profissional Programa Projeto Proteção Pública Público Públicas Públicos Qualidade Quadro Recursos Rede Região Regional Regulamento República Resolução Saúde Secretaria
    Secretário Secção Segurança Série Serviço Serviços Sistema Social Sociais Sociedade Sul Superior Técnica Técnico Tecnologia Tecnologias Território Trabalho Tribunal
    Tributária Turismo União Unidade Universidade Universitário Universitária Urbana Urbano Vale Vila Vigor Zona Santa Santo São Este Leste Orgânica Nível Natureza Terra
    Campo Costa Ribeira Lagoa Serra Ilha Ponte Rua Avenida Praça Largo Aveiro Braga Beja Bragança Coimbra Évora Faro Guarda Leiria Portalegre Santarém Setúbal Viana
    Next Generation Smart Borders European Union Training Mission Force Commander Headquarters Operation Maritime Group Groups North Atlantic Council Military Authorities
    Allied Reaction Joint Task Command United Nations Africa African Forward Presence Enhanced Policing Management Project Business Center Centre Software Enterprise Licence System Systems
    Portuguese Science Research International Federação Russa Ucrânia Diocesana Biomoleculares Aplicadas Península Ibérica Austral Reino Unido Estados Unidos
    Viseu Açores Madeira Algarve Alentejo Tejo Douro Minho Beira NATO Air Cruz Vermelha Security Matosinhos Gaia Sintra Cascais Almada Amadora Loures Oeiras Odivelas Guimarães Famalicão Barcelos""".split()
)
_WORDS |= {word.upper() for word in _WORDS}
# Títulos, postos e categorias: a palavra com maiúscula a seguir é um nome, conhecido ou não.
_TITLE = re.compile(
    r"\b(?:Dr\.ª?|Dr\.a|Dra\.|Dr\.ª|Eng\.[ºªoa]?|Prof\.ª?|Arq\.[ºªoa]?|Lic\.|Sr\.ª?|Sra\.|[Ss]enhora?|Doutora?|[Ll]icenciad[oa]|[Mm]estre|[Mm]estrad[oa]\s+em\s+\w+,?|Dona|"
    r"[Pp]rofessora?(?:\s+(?:[Dd]outora?|[Cc]atedr[áa]tic[oa]|[Aa]uxiliar|[Aa]ssociad[oa]|[Aa]djunt[oa]|[Cc]oordenadora?))?|[Tt]rabalhadora?|[Dd]ocente|[Ee]nfermeir[oa]|[Cc]andidat[oa]|"
    r"[Cc]oronel|[Tt]enente(?:-\w+)?|[Mm]ajor(?:-\w+)?|[Cc]apit[ãa]o(?:-\w+)*|[Ss]argento(?:-\w+)*|[Aa]lferes|[Cc]abo(?:-\w+)*|[Gg]eneral|[Aa]lmirante|[Cc]omodoro|[Cc]omiss[áa]ri[oa]|[Aa]gente|[Ss]oldado|"
    rf"[Ff]alecid[oa]|[Vv]i[úu]v[oa]|[Ff]ilh[oa]\s+de)\s*,?\s+(?:[oa]\s+)?(?:\(?\d[\d\s-]*\)?,?\s+)?(?P<name>{_CAP}(?:[ \t]+(?:{_LINK}[ \t]+)?{_CAP})*)"
)
_PEOPLE_MARK = (
    ("juri", re.compile(r"(?i)\b(?:vogal|vogais)\s+(?:efet?c?tiv|suplent)|\bj[úu]ri\s*:|\bpresidente\s+do\s+j[úu]ri\s*:")),
    ("lista de nomes", re.compile(r"(?im)^\|(?:[^|\n]*\|){0,6}?\s*(?:\**)(?:nomes?(?:\s+completos?)?|candidat[oa]s?|trabalhador(?:es|as?)?|docentes?|nome\s+d[oa]s?\s[^|\n]{1,40})(?:\**)\s*\|")),
    ("nome rotulado", re.compile(r"(?i)\bnomes?(?:\s+completo)?\s*:\s*[A-ZÀ-Þ]")),
)
# Um currículo identifica uma pessoa mesmo sem o nome dela.
_PEOPLE_MARK += (("currículo", re.compile(r"(?i)\bnotas?\s+curricular(?:es)?\b|\bcargos\s[^.\n]{0,25}relevantes|\bs[íi]ntese\s+curricular")),)
# O que o sumário diz que se faz a alguém.
_DONE_TO_SOMEONE = re.compile(
    r"(?i)^\W*(?:louv|exoner|nomei|nomea|promo[vç]|condecor|demit|demiss|desig(?:na[çr]|n[ao]\b)|transfer[êe]ncia\s+(?:para|d[oa])\s+(?:situa|reserva|reforma)|passagem\s+[àa]\s|"
    r"conced[eo]\s+(?:a|ao|à)?\s*(?:medalha|gr[ãa]|cruz|licen)|concess[ãa]o\s+d[ea]\s+(?:medalha|gr[ãa]|licen)|ingress|gradua[çr]|aposent|reintegra|reform)"
)


# As palavras de `config/palavras-comuns.txt`.
COMMON_WORDS: set[str] = set()


def _plain(word: str) -> str:
    return "".join(char for char in unicodedata.normalize("NFD", word) if not unicodedata.combining(char))


def _is_first(word: str) -> bool:
    return anon.is_first_name(word) or anon.is_first_name(_plain(word))


def _is_surname(word: str) -> bool:
    return word in anon.SURNAMES or _plain(word) in anon.SURNAMES


def _runs(text: str) -> Iterable[tuple[str, int]]:
    """As sequências de palavras com maiúscula, partidas nas palavras que não são nomes de pessoas."""
    for match in _SEQUENCE.finditer(text):
        run: list[re.Match[str]] = []
        for word in [*re.finditer(r"\S+", match.group(0)), None]:
            if word is not None:
                ordinary = word.group(0) in _WORDS or word.group(0).capitalize() in anon._NOT_NAME
                last = next((item.group(0) for item in reversed(run) if not re.fullmatch(_LINK, item.group(0))), "")
                # «Ana Costa», «Rui da Costa Pereira»: a seguir a um nome próprio, uma terra ou uma palavra comum é apelido.
                if not ordinary or _is_first(last.capitalize()):
                    run.append(word)
                    continue
            if len(run) >= 2:
                yield match.group(0)[run[0].start() : run[-1].end()], match.start() + run[0].start()
            run = []


def _looks_like_person(run: str) -> bool:
    """Um nome próprio conhecido seguido de outra palavra com maiúscula, ou dois apelidos conhecidos."""
    words = [word.rstrip(".").capitalize() if len(word) > 2 else word for word in run.split() if not re.fullmatch(_LINK, word)]
    if len(words) < 2:
        return False
    if any(_is_first(word) for word in words[:-1]):
        return True
    known = sum(_is_surname(word) or _is_first(word) for word in words)
    if known >= 2 or known and re.match(r"[A-ZÀ-Þ]\.", words[0]):  # «J. Silva»
        return True
    # Nenhuma lista tem todos os nomes estrangeiros: duas palavras que o Diário nunca escreve com minúscula podem ser um.
    return sum(_is_unknown(word) for word in words) + known >= 2


def _is_unknown(word: str) -> bool:
    if len(word) < 3 or not re.search(r"[aeiouyà-ÿ]", word.lower()):
        return False
    return not all(piece.lower() in COMMON_WORDS or piece in _WORDS or len(piece) < 3 for piece in re.split(r"[-'’]", word))


def _names(text: str) -> Iterable[str]:
    for run, start in _runs(text):
        if _looks_like_person(run) and not _PLACE_BEFORE.search(text[max(0, start - 120) : start]):
            yield run
    for match in _TITLE.finditer(text):
        words = match["name"].split()
        if len(words) == 1 and not (_is_first(words[0]) or _is_surname(words[0])):
            continue
        if not (set(words) & _WORDS) and not _PLACE_BEFORE.search(text[max(0, match.start() - 120) : match.start()]):
            yield match["name"]


# --- moradas e contactos ---------------------------------------------------------------------------------------------

_SERVICE_MAIL = re.compile(
    r"(?i)^(?:geral|info|secretariado|secretaria|gabinete|correio|contact[oe]s?|municipio|cm|camara|servicos|recursos\.?humanos|rh|drh|dgrh|concursos?|"
    r"recrutamento|candidaturas?|dpo|epd|rgpd|expediente|atendimento|apoio|suporte)[\w.-]{0,12}@"
)
_PHONE_CONTEXT = re.compile(r"(?i)\b(?:tel(?:ef(?:one)?|em[óo]vel)?|fax|contac?tos?|m[óo]vel)\b[^\n|]{0,25}?\d{3}")
_MONEY_AFTER = re.compile(r"\s*(?:€|euros?\b|EUR\b|,\d{2}\b|\d)")
_SKIPPED = {"telefone", "email", "nif", "ip", "cartao", "artigo_matricial", "descricao_predial", "matricula", "iban", "conta"}


def _contacts(text: str) -> Iterable[str]:
    for kind, pattern in anon._IDENTIFIERS:
        for match in pattern.finditer(text):
            value = match.group(0)
            if kind == "email" and _SERVICE_MAIL.match(value):
                continue
            if kind == "telefone" and (_MONEY_AFTER.match(text[match.end() :]) or not re.search(r"9[1236]\d\s?\d{3}\s?\d{3}$", value)):
                continue
            if kind == "nif" and re.sub(r"\D", "", match.group(1))[:1] in "56789":  # os das pessoas coletivas
                continue
            if kind in _SKIPPED - {"telefone", "email", "nif", "iban", "conta"}:
                continue
            yield kind
    if _PHONE_CONTEXT.search(text):
        yield "telefone"


# --- decisão ---------------------------------------------------------------------------------------------------------


def load_lists(root: Path) -> None:
    """Junta as listas do projeto: nomes próprios, apelidos e palavras comuns. Sem elas o filtro não vê quase nada, e por isso a
    falta de um dos ficheiros é um erro."""
    anon.load_first_names(root / "config" / "nomes-proprios.txt")
    anon.load_surnames(root / "config" / "apelidos.txt")
    lines = (root / "config" / "palavras-comuns.txt").read_text(encoding="utf-8").splitlines()
    COMMON_WORDS.update(line for line in lines if line and not line.startswith("#"))


def _readable(markdown: str) -> str:
    text = re.sub(r"\]\([^)\s]*\)", "]", markdown).replace("[", "").replace("]", "")
    text = re.sub(r"[\u00a0\u2009\u202f]", " ", text).replace("\u00ad", "").replace("<br>", " ").replace("\\", "")
    text = _INSTITUTION.sub("(instituição)", text)
    text = re.sub(r"[*_]{1,3}(?=\S)|(?<=\S)[*_]{1,3}", "", text)
    return re.sub(r"(?m)^\d{9}$", "", text)  # o número da publicação, no fim


def reasons(summary: str | None, body: str) -> list[str]:
    """Porque é que o ato fica retido; uma lista vazia quer dizer que pode entrar. Só diz o tipo do que encontrou, nunca
    o nome ou o contacto, porque vai para um relatório público."""
    summary = re.sub(r"\s+", " ", summary or "").strip()
    text = _without_signatures(_readable(f"{summary}\n\n{body}"))
    found = [kind for kind, pattern in _PEOPLE_MARK if pattern.search(text)]
    if _DONE_TO_SOMEONE.search(summary):
        found.append("ato sobre uma pessoa")
    if next(iter(_names(text)), None):
        found.append("nome")
    found.extend(sorted(set(_contacts(text))))
    return list(dict.fromkeys(found))
