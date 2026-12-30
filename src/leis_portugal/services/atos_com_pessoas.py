"""Corta dos atos da 2.ª Série os nomes, moradas, contactos e identificadores de particulares, e deixa o resto.

Serve as recolhas automáticas, que publicam sozinhas. No lugar do que sai fica uma das marcas de `particulares`
(`[nome]`, `[número]`, `[morada]`, `[data]`), que a recolha reconhece quando volta a pedir o ato. Uma nota curricular sai
inteira («[…]»), porque o percurso de uma pessoa identifica-a mesmo sem o nome. Na dúvida corta: o que
se perde a mais (uma marca, uma terra com nome de pessoa) lê-se no Diário, e o contrário é que não pode acontecer.

Fica o nome de quem assina, o de quem abre o ato e o de quem o texto cita no cargo que exerce (`quem_exerce_o_cargo`). Ficam as
instituições, as empresas, os planos, os prémios, as ruas e as escolas com nome de pessoa que se reconhecem. Num loteamento ou numa
obra em nome de um particular saem também o lote, o sítio e os números do prédio e do processo (`obras_de_particulares`).

Usa as listas e os padrões da limpeza dos acórdãos (`anonimizacao`), com regras próprias para estes atos, onde os nomes
não vêm atrás de «autor» ou «réu», mas em tabelas, júris, louvores e retificações."""

from __future__ import annotations

import re
import unicodedata
from collections.abc import Iterable
from functools import lru_cache
from pathlib import Path
from typing import NamedTuple

from leis_portugal.infrastructure.identificadores import DATA
from leis_portugal.infrastructure.particulares import MORADA, NOME, NUMERO

from . import anonimizacao as anon
from . import obras_de_particulares as obras
from .quem_exerce_o_cargo import _CAP, _LINK, _OFFICE, _SIGNATURE_LINE, _UP, without_office_holders


_PERSON_RUN = rf"(?:{_CAP}|{_UP}|[A-ZÀ-Þ]\.)(?:[ \t]+(?:{_LINK}[ \t]+){{0,2}}(?:{_CAP}|{_UP}|[A-ZÀ-Þ]\.))+(?![\w@])"
_SEQUENCE = re.compile(rf"(?<![\w@]){_PERSON_RUN}")

_ANY_MARK = re.compile(r"\[(?:nome|número|morada|data)\]")
# O que `_masked` põe no lugar de uma marca, para nenhuma regra a ler como texto.
_CUT_NAME, _CUT_OTHER, _CUT_ADDRESS = obras.NAME, "\ue001", "\ue002"
_CUT = {NOME: _CUT_NAME, MORADA: _CUT_ADDRESS}

# --- nomes -----------------------------------------------------------------------------------------------------------

# O que vem logo a seguir a estas palavras é o nome de um lugar, de uma instituição ou de um prémio.
_PLACE_BEFORE = re.compile(
    r"\b(?:Ruas?|R\.|Avenidas?|Av\.|Largo|Pra[çc]a|Praceta|Travessa|Alameda|Estrada|Ponte|Bairro|Parque|Jardim|Escolas?(?:\s+(?:Superior|B[áa]sica|"
    r"Secund[áa]ria|Profissional|Art[íi]stica|Integrada|EB|e|/|com|de|do|2[.,]?[º°]?|3[.,]?[º°]?|1[.,]?[º°]?|Ciclos?|Jardim|Inf[âa]ncia|\d))*|"
    r"(?:Agrupamento|Conservat[óo]rio)(?:\s+(?:de|Escolas|M[úu]sica))*|Hospital(?:ar)?|Centro(?:\s+(?:Hospitalar|de|Escolar|Sa[úu]de|Cultural))*|Maternidade|"
    r"Instituto(?:\s+(?:Nacional|de|Sa[úu]de|Superior))*|Oncologia(?:\s+d[eo]\s+(?:Lisboa|Porto|Coimbra))?|Col[ée]gio|Externato|Funda[çc][ãa]o|Pr[ée]mio|Museu|Biblioteca|Teatro|Est[áa]dio|Pal[áa]cio|Aeroporto|"
    r"Pavilh[ãa]o|Est\.?|Estr\.?|Qta\.?|P[çc]a\.?|Pct\.?|Rot(?:unda|\.)?|Trav\.?|Alam\.?|Urb(?:aniza[çc][ãa]o|\.)?|Av|Viaduto|Monumento(?:\s+a)?|USF|Centro\s+Escolar|Audit[óo]rio|Cineteatro|Cine-Teatro|Lar|Complexo(?:\s+(?:Desportivo|Escolar))?|Piscinas?|Casa-Museu|Creche|Infant[áa]rio|"
    r"Praia|Barragem|Loteamento|Edif[íi]cio|Forte|Fortaleza|Est[áa][çc][ãa]o|Herdade|Hangar|Quartel|Pr[ée]dio|Beco|Cal[çc]ada|Miradouro|Mercado|Jardim-de-Inf[âa]ncia|JI|C[âa]tedra|Bolsas?|"
    r"Universidade|Casa|Quinta|Capela|Igreja|Laborat[óo]rio(?:\s+Nacional)?|Navio|NRP|Lei|EB(?:\s?\d[/,\d]*)?|ES|EBS|EBI|S[ãa]o|Santa|Santo|S\.|Sta\.|Sto\.)"
    r"[ \t]+(?:(?:d[aeo]s?|e|Municipal|Conselheir[oa]|Comendador|Padre|Cónego|Bispo|Cardeal|General|Almirante|Marechal|Capitão|Major|Conde|Condessa|Visconde|Barão|Marquês|Duque|Dom|Poeta|Dra?\.ª?|Prof\.ª?|Eng\.º?|Doutora?|Professora?|Rainha|Rei|Infante|D\.|Dona?)[ \t]+)*[«\"“]?$"
)
# O mesmo, mas o nome tem de vir logo a seguir, com ou sem a preposição: «Plano de Pormenor de», «Prémio Literário», «Ribeira de», «UOPG 7 -».
_THING_BEFORE = re.compile(
    r"(?:\b(?:Planos?|PP|PU|PIER|PDM|S?UOPG|ARU|ORU|UE\d*|Unidades?\s+Operativas?|[ÁA]reas?\s+de\s+Reabilita[çc][ãa]o\s+Urbana|Unidades?\s+de\s+Execu[çc][ãa]o|Opera[çc][ãa]o\s+de\s+Reabilita[çc][ãa]o)\b"
    r"(?:(?!\b(?:autor|coorden|elabor|respons|arquitet|engenh|trabalhador|t[ée]cnic|vereador|president|requer|propriet|Dr|Eng|Arq|Sr)\w*)[^.;:,\n|«»()]){0,110}?\s(?:d[aeo]s?|[-–—]|\d+)"
    r"|\b(?:Pr[ée]mios?|Concursos?|Medalha|Galard[ãa]o|Fundo|Programa|Projec?to|Festival|Feira|Bolsas?)(?:\s+(?:[A-ZÀ-Þ][\wà-ÿ-]+|d[aeo]s?|de)){0,4}"
    r"|\b(?:Bombeiros\s+Volunt[áa]rios|Cr[ée]dito\s+Agr[íi]cola(?:\s+M[úu]tuo)?|Santa\s+Casa(?:\s+da\s+Miseric[óo]rdia)?|Miseric[óo]rdia|Clube|Grupo\s+(?:Desportivo|Folcl[óo]rico|Recreativo|Coral)|Irmandade|Confraria|Par[óo]quia|Diocese|"
    r"Aproveitamento\s+Hidroagr[íi]cola|Per[íi]metro\s+(?:Florestal|Urbano)|Bacia\s+Hidrogr[áa]fica|Regi[ãa]o\s+Hidrogr[áa]fica|Albufeira|Subsistema|Sistema\s+Aqu[íi]fero|Aqu[íi]fero|Reserva|Matas?|Serras?|Zona(?:\s+(?:Industrial|Empresarial|Hist[óo]rica|de\s+Ca[çc]a|de\s+Actividades\s+Econ[óo]micas|de\s+Atividades\s+Econ[óo]micas))?|"
    r"Externato|Embarca[çc][ãa]o(?:\s+[Tt]radicional)?(?:\s+Varino)?|Varino|Centros?\s+de\s+(?:Estudos|Investiga[çc][ãa]o|Documenta[çc][ãa]o)|Gabinete\s+de\s+Hist[óo]ria(?:\s+d[ae]\s+Cidade)?|Sala\s+de\s+(?:[Ll]eitura|[Rr]euni[õo]es|[Aa]ulas)|Sala\s+do\s+Livro\s+Antigo|"
    r"[ÁA]rea|N[úu]cleo|Conjunto|Aldeia|Tapada|Castelo|Torre|Solar|Cruzeiro|Pelourinho|Chafariz|Fontan[áa]rio|Fonte|Moinho|Mosteiro|Convento|Ermida|Capela|Cine[- ]?Teatro|Audit[óo]rio|Galeria|Sala|Sal[ãa]o|Anfiteatro|Espa[çc]o|Reservat[óo]rio|"
    r"Campo(?:\s+(?:Municipal|de\s+Futebol|de\s+Jogos|de\s+T[ée]nis))?|Complexo(?:\s+(?:de\s+Piscinas|Desportivo|Municipal))?|Est[áa]dio(?:\s+Municipal)?|Pavilh[ãa]o(?:\s+(?:Municipal|Desportivo|Gimnodesportivo|Multiusos))?|Biblioteca\s+Municipal|Museu\s+(?:Municipal|Nacional)|"
    r"Resid[êe]ncia(?:\s+(?:Universit[áa]ria|de\s+Estudantes))?|Escola\s+Superior\s+de\s+[A-ZÀ-Þ][\wà-ÿ]+|Instituto\s+(?:Universit[áa]rio|Polit[ée]cnico|Piaget)|CED|ACES|USF|UCSP|CAM|CAO|ERPI|IPSS|Ribeir[ao]|Rio|Foz|Lugar|Vale|Vales|Ilha|Praia|Porto|Marina|Doca|Cais|Terminal|Polo|P[óo]lo|Parcela|Unidade\s+Local\s+de\s+Sa[úu]de)"
    r")(?:[ \t]+(?:d[aeo]s?|de|e|n\.?[ºo°]|Dr\.?ª?|Dra\.|Prof\.ª?|Doutora?|Eng\.[ºª]?|D\.|Dona?|Dom|Padre|Comendador|General|Conde|Visconde|Marqu[êe]s|Infante|Rainha|Rei|Poeta|Escritora?))*[ \t]+[«\"“‘']?$"
)
# «Rio Leça», «Horta da Xilreira», «Miradouro da Xilreira»: a primeira palavra é a coisa. Uma que também seja apelido pede que as outras não o sejam.
_THING_FIRST = set(
    """Horta Fonte Ribeiro Ribeira Castro Rio Eixo Miradouro Reservatório Cine Cineteatro Capela Casal Cancela Moitas Chã Leiras Portela Pego Feitoria Tapada Lugar Vale Anta Veiga Mata Eira Cabeço Outeiro Torre Biótopo
    Zona Área Plano Núcleo Encosta Costa Serra Monte Herdade Quinta Ponte Poço Lagoa Barragem Cerca Largo Travessa Beco Sítio Póvoa Aldeia Alto Lomba Chão Várzea Vila Vilar Couto Paço Torrão Bairro Urbanização Parque Jardim
    Máximo Máxima Mínimo Mínima Índice Sim Preço Valor Fator Instalação Pós-graduação Certificação Subfator Lote Bloco Edifício Moinho Cruzeiro Castelo Igreja Ermida Convento Mosteiro Solar Palácio Cais Praia Foz Ilha""".split()
)
# Estas nunca são o nome de ninguém: «Externato Xarepe Quintela» é sempre a casa.
_ALWAYS_A_THING = set("Externato Colégio Biblioteca Auditório Museu Teatro Ficha Varino Embarcação Navio Sala".split())
_SCHEMATIC = re.compile(r"[A-Z]{2,6}(?:/[A-Z]+)?$")
# Instituições com nome de pessoa, e outras expressões que aparecem muito.
_INSTITUTION = re.compile(
    r"(?:(?<=Biomédicas )Abel Salazar|(?<=Oncologia )Francisco Gentil|(?<=Saúde )Egas Moniz|(?<=Cooperativa )António Sérgio(?= para)|Next Generation EU|(?:Sem|Com) IVA|Dão[- ]Lafões|Cabo Delgado)(?!\s+(?:d[aeo]s?\s+)?[A-ZÀ-Þ][a-zà-ÿ])"
)
# Palavras com maiúscula que nestes atos não são nomes de ninguém, mesmo que a lista de nomes as tenha.
_WORDS = set(
    """Não Júri Mão Pão Francês Inglês Alemão Espanhol Feriados Dívida Discriminação Família Menores Génese Infância Sessão Espaços Urbanos Florestais Agrícolas Summer School Winter Alliance Health Clean Open Access
    USF UCSP UCC ULS ULPC UOGEC ACES INA LAV Projeto Duração Igreja Matriz Claustro Teleférico Mártir Festas Contacto Morada
    Abril Acesso Acordo Administração Administrativo Administrativa Agência Alta Alto Ambiente Anexo Anual Apoio Área Artigo Assembleia Assistente Associação Autónoma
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
    Estado-Maior Estado-Maior-General Armada Piloto Aviador Coronel Tenente-Coronel Capitão-Tenente Capitão-de-Fragata Capitão-de-Mar-e-Guerra Major Tenente Capitão Sargento Brigadeiro-General
    Major-General Tenente-General Piloto-Aviador Aeronáutico Obstetrícia Ginecologia Malária Tuberculose Paixão Mérito Científico Apto Incluído Clube Operação Palacete Edifício Quinta Rainha Rei Engenheiro
    Engenheira Aeronáutica Mosteiro Convento Operador Operadora Soldado Condutor Fuzileiros Santíssimo Sacramento Assistentes Técnicos Monte Emérito Titular Associado Auxiliar Principal
    Viseu Açores Madeira Algarve Alentejo Tejo Douro Minho Beira NATO Air Cruz Vermelha Security Matosinhos Gaia Sintra Cascais Almada Amadora Loures Oeiras Odivelas Guimarães Famalicão Barcelos""".split()
)
_WORDS |= {word.upper() for word in _WORDS}
# Títulos, postos e categorias: a palavra com maiúscula a seguir é um nome, conhecido ou não.
_TITLE = re.compile(
    r"\b(?:Dr\.ª?|Dr\.a|Dra\.|Dr\.ª|Eng\.[ºªoa]?|Prof\.ª?|Arq\.[ºªoa]?|Lic\.|Sr\.ª?|Sra\.|[Ss]enhora?|Doutora?|[Ll]icenciad[oa]|[Mm]estre|[Mm]estrad[oa]\s+em\s+\w+,?|Dona|"
    r"[Pp]rofessora?(?:\s+(?:[Dd]outora?|[Cc]atedr[áa]tic[oa]|[Aa]uxiliar|[Aa]ssociad[oa]|[Aa]djunt[oa]|[Cc]oordenadora?))?|[Tt]rabalhadora?|[Dd]ocente|[Ee]nfermeir[oa]|[Cc]andidat[oa]|"
    r"[Cc]oronel|[Tt]enente(?:-\w+)?|[Mm]ajor(?:-\w+)?|[Cc]apit[ãa]o(?:-\w+)*|[Ss]argento(?:-\w+)*|[Aa]lferes|[Cc]abo(?:-\w+)*|[Gg]eneral|[Aa]lmirante|[Cc]omodoro|[Cc]omiss[áa]ri[oa]|[Aa]gente|[Ee]ngenheir[oa]|[Aa]rquitet?c?t[oa]|[Ee]mbaixadora?|[Ss]oldado|[Mm]otorista|[Mm][ée]dic[oa]|"
    r"[Tt][ée]cnic[oa](?:\s+(?:superior|especialista|profissional))?|[Aa]ssistente(?:\s+(?:t[ée]cnic[oa]|operacional|hospitalar|graduad[oa](?:\s+s[ée]nior)?))?|"
    rf"[Ff]alecid[oa]|[Vv]i[úu]v[oa]|[Ff]ilh[oa]\s+de)\s*,?\s+(?:[oa]\s+)?(?:\(?\d[\d\s-]*\)?,?\s+)?(?P<name>{_CAP}(?:[ \t]+(?:{_LINK}[ \t]+)?{_CAP})*)"
)

# Apelidos que também são palavras e que a lista de apelidos não tem. Só contam depois de um título ou de um posto («o Sargento Ramos»),
# ou quando o mesmo ato já cortou um nome com eles.
_WORD_SURNAMES = set(
    """Abrantes Amarante Anjos Bandeira Barreiro Barreiros Bravo Branco Caldas Campos Carreira Carreiras Castelo Chaves Cordeiro Cortes Cruz Delgado Dias Dores Espinho Fazenda Ferro
    Figueira Flores Fontes Forte França Frade Gama Garrido Gomes Gouveia Guerra Horta Lago Lagos Lamas Leão Leitão Leite Lima Lobo Luz Machado Madeira Maia Marinho Marques Meireles Mendes
    Moita Moniz Montenegro Morais Moreira Moreno Moura Mourão Nascimento Navarro Neto Neves Nogueira Nobre Oliveira Pacheco Padrão Pais Paiva Palma Paredes Passos Patrão Paz Pedro Pedrosa
    Pena Peres Pessoa Piedade Pinheiro Pires Ponte Portas Portela Prata Quadrado Queiroz Ramalho Ramos Raposo Rato Real Reis Ribeiro Rico Rio Rios Rocha Romão Rosas Roseta Ruas Sá Salgado
    Salgueiro Santana Santos Saraiva Seabra Seixas Serra Serrano Silveira Simões Sobral Soares Sousa Tavares Teixeira Teles Torres Trindade Valadares Valença Vales Valente Varela Vaz
    Velho Ventura Viana Vicente Vidal Vieira Vilar Xavier""".split()
)

# Nomes próprios que também são palavras, e que a lista de nomes não tem.
_WORD_FIRST_NAMES = set(
    "Branca Clara Linda Bela Justa Esperança Prudência Felicidade Alegria Pureza Perpétua Generosa Vitória Modesta Máxima Primavera".split()
)

# As palavras de `config/palavras-comuns.txt`.
COMMON_WORDS: set[str] = set()
# As de `config/palavras-institucionais.txt`: siglas, terras, missões e marcas que aparecem em muitos atos.
INSTITUTIONAL_WORDS: set[str] = set()


def _plain(word: str) -> str:
    return "".join(char for char in unicodedata.normalize("NFD", word) if not unicodedata.combining(char))


def _is_first(word: str) -> bool:
    return anon.is_first_name(word) or anon.is_first_name(_plain(word))


def _is_surname(word: str) -> bool:
    return word in anon.SURNAMES or _plain(word) in anon.SURNAMES


_FORCES = (
    r"(?:GEN|TGEN|MGEN|BGEN|ALM|VALM|CALM|COR|TCOR|MAJ|CAP|TEN|ALF|ASP|SMOR|SCH|SAJ|1SAR|2SAR|FUR|CMG|CFR|CTEN|TENG|TENC|CED|NIM|[12]TEN)"
)


def _not_a_run(run: list[re.Match[str]]) -> bool:
    """Postos e especialidades («MAJ INF»), numerais («Francês II») e nomes de ficheiros («REN_Carta») não são pessoas."""
    words = [item.group(0) for item in run if not re.fullmatch(_LINK, item.group(0))]
    if any("_" in word for word in words):
        return True
    if re.fullmatch(_FORCES, words[0]) and all(re.fullmatch(r"[A-Z-]{2,7}", word) for word in words):
        return True
    return len(words) == 2 and bool(re.fullmatch(r"[IVX]{1,5}", words[1]))


def _runs(text: str) -> Iterable[tuple[str, int]]:
    """As sequências de palavras com maiúscula, partidas nas palavras que não são nomes de pessoas."""
    for match in _SEQUENCE.finditer(text):
        run: list[re.Match[str]] = []
        for word in [*re.finditer(r"\S+", match.group(0)), None]:
            if word is not None:
                if re.fullmatch(_LINK, word.group(0)):
                    if run:
                        run.append(word)
                    continue
                ordinary = word.group(0) in _WORDS or word.group(0).capitalize() in anon._NOT_NAME
                last = next((item.group(0) for item in reversed(run) if not re.fullmatch(_LINK, item.group(0))), "")
                # «Ana Costa», «Rui da Costa Pereira»: a seguir a um nome próprio, uma terra ou uma palavra comum é apelido.
                follows_name = _is_first(last.capitalize()) or _is_surname(word.group(0)) and (_is_surname(last) or _is_unknown(last))
                # «Ana Flores da Cruz Braga»: já dentro de um nome, uma palavra que também é apelido continua-o.
                inside_name = (_is_surname(word.group(0)) or word.group(0) in _ALSO_SURNAMES) and any(
                    _is_first(item.group(0).capitalize()) for item in run
                )
                if not ordinary or follows_name or inside_name:
                    run.append(word)
                    continue
            while run and re.fullmatch(_LINK, run[-1].group(0)):
                run.pop()
            if len(run) >= 2 and not _not_a_run(run):
                yield match.group(0)[run[0].start() : run[-1].end()], match.start() + run[0].start()
            run = []


def _is_thing(run: str) -> bool:
    """O nome de um sítio ou de uma sigla, e não o de alguém: «Ribeiro do Vale do Texugo», «RAN e REN», «CIM do Ave»."""
    words = run.split()
    content = [word for word in words if not re.fullmatch(_LINK, word)]
    if not run.isupper() and _SCHEMATIC.match(content[0]) and not any(_is_first(word.capitalize()) for word in content):
        return True
    if all(re.fullmatch(r"[A-Z]{2,4}", word) for word in content) and not any(
        _is_first(word.capitalize()) or _is_surname(word.capitalize()) for word in content
    ):
        return True
    if content[0] in _ALWAYS_A_THING:
        return True
    if content[0] not in _THING_FIRST:
        return False
    rest = [word for word in content[1:] if _is_first(word) or _is_surname(word)]
    if re.fullmatch(_LINK, words[1]):  # «Vale da Silva» pode ser alguém, e «Ribeiro da Cegonha» não
        return not rest or content[0].startswith("Máxim") or not _is_surname(content[0])
    return not rest and not _is_first(content[0])


def _looks_like_person(run: str) -> bool:
    """Um nome próprio conhecido seguido de outra palavra com maiúscula, ou dois apelidos conhecidos."""
    words = [word.rstrip(".").capitalize() if len(word) > 2 else word for word in run.split() if not re.fullmatch(_LINK, word)]
    if len(words) < 2 or _is_thing(run):
        return False
    if any(_is_first(word) for word in words[:-1]):
        return True
    if len(words) == 2 and re.search(rf"\s{_LINK}\s", run):  # «Cova da Beira», «Armação de Pêra»
        return False
    known = sum(_is_surname(word) or _is_first(word) for word in words)
    if known >= 2 or known and re.match(r"[A-ZÀ-Þ]\.", words[0]):  # «J. Silva»
        return True
    # «Xuldrano Dias de Lima»: um nome próprio que nenhuma lista tem, e só apelidos a seguir.
    if len(words) > 2 and _is_rare(words[0]) and all(_may_be_surname(word) for word in words[1:]):
        return True
    # Nenhuma lista tem todos os nomes estrangeiros: duas palavras que quase não se veem no Diário podem ser um.
    return sum(_is_rare(word) for word in words) + known >= 2


# «PaulGarcia» são duas palavras a que falta o espaço.
_PIECES = re.compile(r"[-'’]|(?<=[a-zß-öø-ÿ])(?=[A-ZÀ-ÖØ-Þ])")


def _is_unknown(word: str) -> bool:
    if len(word) < 3 or re.search(r"[/_]", word) or not re.search(r"[aeiouyà-ÿ]", word.lower()):
        return False
    return not all(piece.lower() in COMMON_WORDS or piece in _WORDS or len(piece) < 3 for piece in _PIECES.split(word))


def _not_surnames(words: Iterable[str]) -> set[str]:
    return {word for word in words if word in _WORDS and not _is_surname(word) and word not in _WORD_SURNAMES}


def is_unlisted(word: str) -> bool:
    """Não é uma palavra comum nem está nas listas de nomes."""
    return _is_unknown(word) and not _is_first(word) and not _is_surname(word)


def _may_be_surname(word: str) -> bool:
    return _is_first(word) or _is_surname(word) or word in _WORD_SURNAMES


def _is_rare(word: str) -> bool:
    return (
        _is_unknown(word)
        and not all(
            piece.lower() in COMMON_WORDS or piece.lower() in INSTITUTIONAL_WORDS or len(piece) < 3 for piece in _PIECES.split(word)
        )
        and word.lower() not in INSTITUTIONAL_WORDS
    )


# --- moradas e contactos ---------------------------------------------------------------------------------------------

_SERVICE_MAIL = re.compile(
    r"(?i)^(?:geral|info|secretariado|secretaria|gabinete|correio|contact[oe]s?|municipio|cm|camara|servicos|recursos\.?humanos|rh|drh|dgrh|concursos?|"
    r"recrutamento|candidaturas?|dpo|epd|rgpd|expediente|atendimento|apoio|suporte)[\w.-]{0,12}@"
)
_PHONE_CONTEXT = re.compile(r"(?i)\b(?:tel(?:ef(?:one)?|em[óo]vel)?|fax|contac?tos?|m[óo]vel)\b[^\n|]{0,25}?(?P<number>\d{3}[\d ]{4,12}\d)")
_MONEY_AFTER = re.compile(r"\s*(?:€|euros?\b|EUR\b|,\d{2}\b|\d)")
# Endereços de rede e grupos de 16 algarismos: nestes atos são tabelas de valores.
_NOT_PERSONAL = {"ip", "cartao"}


_OF_A_PROPERTY = {"artigo_matricial", "descricao_predial"}
# Sem um nome à vista, o prédio só fica quando se diz que é de uma empresa ou de uma entidade.
_ENTITY_APPLICANT = re.compile(
    r"\b(?i:requer\w+|interessad\w+|em\s+nome|propriedade|pertenc\w+|promo\w+|titular\w*)\b[^;\n]{0,120}?(?:\b(?:Lda|LDA|Limitada|Unipessoal|CRL|SA)\b|\bS\.\s?A\b|\bE\.\s?[MP]\b|\b(?:Munic[íi]pio|C[âa]mara|Funda[çc][ãa]o|Associa[çc][ãa]o|Cooperativa|Miseric[óo]rdia|Junta)\b)"
    r"|(?:\b(?:Lda|LDA|Limitada|Unipessoal|CRL)\b|\bS\.\s?A\b)[.,\s]{0,4}(?:pretende|requer|solicit|apresent)|\ba\s+favor\s+d[ao]\s+(?:empresa|sociedade|requerente\s+empresa)\b"
)
# «sob os n.os 101/20010203, 102/20010203 e 103/20010203», «201-rústico e 202-urbano»: a lista é toda do mesmo dono.
_MORE_OF_THE_PROPERTY = re.compile(
    r"(?:(?<=-)(?:r[úu]stic|urban)\w*|[/-]\d{4,8}\b|[/-](?:r[úu]stic|urban)\w*)?(?:\s*(?:,|e)\s*(?:\d{1,6}/\d{4,8}\b|\d{1,6}-?(?:r[úu]stic|urban)\w*|\d{3,6}(?=\s*(?:,|e)\s*\d{1,6}(?:/\d{4,8}|-?(?:r[úu]stic|urban)))))*"
)
# A morada de um serviço, ou a de um imóvel que o ato classifica, não é a de um particular.
_SERVICE_PLACE = re.compile(
    r"(?i)\b(?:campus|reitoria|universidade|faculdade|c[âa]mara|munic[íi]pio|junta|edif[íi]cio|sede|instala[çc][õo]es|servi[çc]os?|escola|hospital|centro|instituto|unidade|balc[ãa]o|"
    r"secretaria|dire[çc][ãa]o|departamento|museu|pal[áa]cio|igreja|tribunal|minist[ée]rio|biblioteca|teatro|gabinete|endere[çc]o\s+(?:postal|eletr[óo]nico)|envi\w+|remet\w+|entregue?s?)\b"
)
_HERITAGE = re.compile(
    r"(?i)zona\s+(?:especial|geral)\s+de\s+prote[çc][ãa]o|\bclassifica\w*\s+(?:como|d[eoa]s?)\s+[^.]{0,80}?(?:monumento|im[óo]ve(?:l|is)|s[íi]tio|conjunto|interesse)|im[óo]vel\s+de\s+interesse"
)
_LIVES_THERE = re.compile(
    r"(?i)\b(?:resid\w+|morador\w*|domic\w+|morada\s+(?:d[oa]\s+(?:candidat|trabalhador|requerente))|habita[çc][ãa]o|propriet[áa]ri\w+|herdeir\w+|fra[çc][ãa]o)\b"
)


_NOT_ONE_RESIDENT = re.compile(
    r"(?i)(?:n[ãa]o|popula[çc][ãa]o|pessoas|cidad[ãa]os|utentes|alunos|fam[íi]lias|estudantes|crian[çc]as|(?<!\w)(?:os|as|dos|das|aos|às))\s+$"
)
_OFFICIAL_DOMAIN = re.compile(
    r"(?i)@(?:[\w-]+\.)*(?:gov\.pt|min-?\.?saude\.pt|(?:cm|jf|uf|mun|freguesia|municipio)[.-][\w-]+\.pt|"
    r"[\w-]*(?:ul|up|uc|ua|uminho|ubi|ualg|uevora|utad|iscte|ips?\w*|tcontas|parlamento|tribunais|dgpc|mil|psp|gnr)[\w-]*\.(?:pt|org\.pt|edu\.pt))$"
)


_FREE_MAIL = re.compile(
    r"(?i)@(?:[\w-]+\.)*(?:gmail|googlemail|hotmail|outlook|live|msn|yahoo|ymail|icloud|me|mac|aol|gmx|proton|protonmail|mail|email|sapo|iol|clix|netcabo|telepac|portugalmail|meo|vodafone|nos|zonmail|kanguru|oninet|aeiou|netvisao|mail\.telepac|"
    r"net\.novis|net\.sapo|optimus|simplesnet)\.[a-z.]{2,8}$"
)


def _names_someone(piece: str) -> bool:
    """«costa», «acosta», «anacosta»: na caixa de correio, um nome inteiro ou a inicial colada ao apelido."""
    word = piece.capitalize()
    if word.lower() in COMMON_WORDS and not _is_first(word):
        return False
    if _is_first(word) or _is_surname(word):
        return True
    return any(
        _is_surname(piece[cut:].capitalize()) and (cut < 3 or _is_first(piece[:cut].capitalize())) for cut in range(1, len(piece) - 3)
    )


def _is_service_mail(address: str, text: str = "") -> bool:
    if _SERVICE_MAIL.match(address):
        return True
    if _OFFICIAL_DOMAIN.search(address):  # também quando a caixa tem o nome de quem lá trabalha: é o contacto do serviço
        return True
    box, _, domain = address.partition("@")
    pieces = [piece for piece in re.split(r"[\W\d_]+", box.lower()) if len(piece) > 2]
    if any(_names_someone(piece) for piece in pieces):
        return False
    if re.search(r"(?i)@(?:ae|agr|esc)[\w-]{2,}\.(?:edu\.)?pt$", address):  # um agrupamento de escolas
        return True
    # Numa empresa ou associação, a caixa tem de ser uma palavra comum, uma sigla (que o ato escreva em maiúsculas) ou o nome da casa.
    return (
        bool(pieces)
        and not _FREE_MAIL.search(address)
        and all(
            piece in COMMON_WORDS or len(piece) < 5 or piece in domain.lower() or re.search(rf"\b{piece.upper()}\b", text)
            for piece in pieces
        )
    )


# O número da porta, o andar e o lado que vêm a seguir à rua.
_ADDRESS_TAIL = re.compile(
    r"(?i)(?:\s*,?\s*(?:n\.?\s?[ºo°]\s*\d+(?:-?[A-Z]\b)?|lote\s+\w+|\d{1,2}\.?\s?[ºo°ª]|r/c|cave|esq(?:uerdo|\.)?|d(?:irei)?to\.?|frente|andar|bloco\s+\w+)(?!\w))*"
)


def _is_public_address(text: str, start: int) -> bool:
    before = text[max(0, start - 160) : start]
    return not _LIVES_THERE.search(before) and bool(_SERVICE_PLACE.search(before) or _HERITAGE.search(text))


# «residente na Rua», «com morada em»: o que vem a seguir é a casa de alguém, tenha ou não número de porta.
_HOME = re.compile(
    r"\b(?i:resid(?:e|em|ente|entes|ia|iam|indo|[êe]ncia)|domicili(?:ad[oa]s?|o)|morador(?:a|as|es)?|(?:[úu]ltima\s+)?morada(?:\s+(?:conhecida|fiscal))?)\s*:?\s+(?:(?i:conhecida|habitual|habitualmente|actualmente|atualmente|sita)\s+)?(?i:em|n[oa]s?|[àa]o?)\s+"
    r"(?P<place>(?:(?i:rua|avenida|av\.|travessa|largo|lugar|bairro|praceta|pra[çc]a|quinta|urbaniza[çc][ãa]o|beco|estrada|caminho|alameda|monte|vale|s[íi]tio|casal|vila|cal[çc]ada)\s+)?(?=[A-ZÀ-Þ\d\ue002]|xx)(?:[^;\n.()|»]|(?<=\b\w)\.|(?<=\b\w\w)\.|(?<=\b[Ee]sq)\.|(?<=\b[Dd]to)\.|(?<=\b[Uu]rb)\.|(?<=\bEng)\.|(?<=\bDra)\.|(?<=\bSta)\.|(?<=\bQta)\.|(?<=\bProf)\.|(?<=\b[Tt]rav)\.|(?<=\d)\.(?=[ºª\d])){1,170}?)"
    r"(?=\s*(?:,\s*(?=(?i:freguesia|concelho|munic|distrito|que|casad|solteir|vi[úu]v|divorc|titular|portador|contribuinte|nif|bilhete|b\.|cart[ãa]o|com\s|na\s+qualidade|nascid|natural|adiante|de\s+nacionalidade|filh|é\s|foi\s|fica|para\s|no[st]?\s+termos|doravante|aqui|os\s+quais|o\s+qual|a\s+qual|e\s+[A-ZÀ-Þ\ue000]))"
    r"|\s(?=(?i:que|e\s+(?:com|de|nela|nele|residente|contribuinte)|na\s+qualidade|adiante|doravante|contribuinte|portador|foi|[ée]|tem|para|com|desde|nos\s+termos|incide|requer|relativ|ao\s+abrigo)\s)|[;\n()|»]|(?<!\b[Uu]rb)(?<!\b[Aa]v)(?<!\bDr)(?<!\bDra)(?<!\bEng)(?<!\bProf)(?<!\bSt)(?<!\bSta)(?<!\b[Tt]rav)(?<!\b[Ll]g)(?<!\bQta)(?<!\bR)(?<!\bS)(?<!\bD)\.(?:\s|$)|,?\s*\ue000|$))"
)
# O que ficou da morada depois da marca: «[morada] - 5.º E, Aldeia Nova», «[morada], Aldeia Nova».
_REST_OF_ADDRESS = re.compile(
    rf"(?<=\ue002)(?P<rest>(?:\s*[-,–/]*\s*(?:n\.?\s?[ºo°]\s*)?(?:\d{{1,4}}(?:-?[A-Z]\b)?(?:\.?\s?[ºª°])?|(?i:r/c(?:h)?|cave|esq(?:uerdo|\.)?|d(?:irei)?to\.?|frente|andar|bloco\s+\w+|lote\s+\w+|hab\.?|sala\s+\w+)|[A-Z]\b)(?![\w]))+(?:\s*,?\s*(?:em\s+)?(?!Presid|Vice|Direc|Dire[tç]|Contrib){_CAP}(?:\s+(?:{_LINK}\s+)?{_CAP})*(?=\s*(?:[,;.\n]|$)))?)"
    rf"|(?<=\ue002)\s*,\s*(?:em\s+)?(?P<town>(?!Presid|Vice|Direc|Dire[tç]|Contrib|Portugal){_CAP}(?:\s+(?:{_LINK}\s+)?{_CAP}){{0,4}})(?=\s*(?:,|;|\.(?:\s|$)|\n|$))"
)
_ENTITY_SEAT = re.compile(
    r"(?i)\b(?:sede|endere[çc]o\s*:|design\w+\s*:|nipc|pessoa\s+colectiva|pessoa\s+coletiva|S\.\s?A\.|E\.\s?P\.\s?E|E\.\s?M\.|I\.\s?P\.|Lda|entidade|empresa|site|s[íi]tio\s+(?:da|na)\s+internet|p[áa]gina|consulta\w*|atendimento)"
)


def _names_near(text: str, start: int, end: int, reach: int = 300) -> bool:
    return any(char in text[max(0, start - reach) : end + reach] for char in (_CUT_NAME,))


def _is_private_land(text: str, before: str, end: int) -> bool:
    """«Parcela de terreno …, sita em Fontinha, descrita na Conservatória»: num ato com particulares e sem empresa que peça, é de um deles."""
    return (
        _CUT_NAME in text
        and bool(re.search(r"(?i)\b(?:parcelas?|pr[ée]dios?|terrenos?|lotes?|fra[çc][ãa]o)\b[^;\n]{0,150}$", before))
        and bool(re.match(r"(?i)[^;\n]{0,160}?\b(?:descrit|inscrit|conservat[óo]ria|matriz)", text[end : end + 200]))
        and not _ENTITY_APPLICANT.search(text)
    )


def _contact_cuts(text: str) -> Iterable[Cut]:
    """As moradas, os contactos e os números. O `text` já traz tapados os nomes achados, para se saber o que está ao lado de alguém."""
    addresses: list[int] = []
    for kind, pattern in sorted(anon._IDENTIFIERS, key=lambda item: item[0] == "codigo_postal"):
        if kind in _NOT_PERSONAL:
            continue
        for match in pattern.finditer(text):
            value = match.group(0)
            before = text[max(0, match.start() - 160) : match.start()]
            if kind == "email" and _is_service_mail(value, text):
                continue
            if kind == "telefone" and (_MONEY_AFTER.match(text[match.end() :]) or not re.search(r"9[1236]\d\s?\d{3}\s?\d{3}$", value)):
                continue
            if kind in _OF_A_PROPERTY and _CUT_NAME not in text and _ENTITY_APPLICANT.search(text):
                continue  # o prédio de uma empresa ou de uma entidade
            if kind == "artigo_matricial" and re.match(r"\s?\.?\s?[ºª°]", text[match.end() :]):  # «(Anterior artigo 12.º)»
                continue
            if kind == "nif" and re.sub(r"\D", "", match.group(1))[:1] in "56789":  # os das pessoas coletivas
                continue
            if "\n" in value.strip():
                continue
            if kind == "residencia":
                first = match.group(1).split()[0].rstrip(",")
                if (
                    match.group(1) in anon._COUNTRIES
                    or first in _WORDS
                    and first not in _STREET_WORDS
                    or first.lower()
                    in {"freguesia", "concelho", "cidade", "distrito", "município"}  # só a terra ao nível da freguesia, como até aqui
                    or re.search(r"_{2}|\.{3}|…", match.group(1))  # «Rua ___, n.º ___»: um impresso por preencher
                    or _NOT_ONE_RESIDENT.search(before[-40:])
                    or not re.search(r"[A-ZÀ-Þ]", match.group(1))
                ):
                    continue
                # «sito em», «situado na», «lugar de» e «Parque Natural da»: só é de alguém se alguém lá estiver.
                if not re.match(
                    r"(?i)(?:inicialmente\s+)?(?:resid|domic|morad|com\s+(?:domic|resid)|[áa]rea|vive|vivi|mora|pass|fix|identidade)", value
                ):
                    if re.match(r"(?i)natura", value) and (
                        value[0] == "N"
                        or re.search(
                            r"(?i)(?:parque|patrim[óo]nio|reserva|monumento|recursos?|valor\w*|s[íi]tio|meio|espa[çc]os?)\s+$", before
                        )
                    ):
                        continue
                    if _is_private_land(text, before, match.end()):
                        pass
                    elif not _names_near(text, *match.span()) or _is_public_address(text, match.start()) or _ENTITY_SEAT.search(before):
                        continue
            if (
                kind == "morada"
                and not _is_private_land(text, before, match.end())
                and (
                    _is_public_address(text, match.start())
                    or not _LIVES_THERE.search(before)
                    and (_ENTITY_SEAT.search(before) or not _names_near(text, *match.span()))
                )
            ):
                continue
            if kind == "codigo_postal" and not any(0 <= match.start() - end <= 80 for end in addresses):
                continue
            start, end = match.span(1) if kind in anon._KEEP_PREFIX and match.lastindex else match.span()
            if kind in {"morada", "residencia"}:
                end += len(_ADDRESS_TAIL.match(text[end:]).group(0))
                addresses.append(end)
            if kind in _OF_A_PROPERTY:
                end = _MORE_OF_THE_PROPERTY.match(text, end).end()
            yield Cut(start, end, kind)
    for match in _HOME.finditer(text):
        place = match["place"].strip()
        # «residente em Faro» fica: só a cidade ou o concelho não dizem onde alguém mora. «Rua ___, n.º ___» é um impresso por preencher.
        nowhere = (
            place in _WORDS
            or set(place) == {"x"}
            or bool(
                _MUNICIPALITY.fullmatch(place)
                or re.search(r"_{2}|\.{3}|…", place)
                or _SERVICE_PLACE.match(place)
                or re.match(r"(?i)(?:freguesia|concelho|pa[íi]s|regi[ãa]o|[áa]rea|territ[óo]rio|cidade|distrito|portugal)\b", place)
            )
        )
        if (
            not nowhere
            and not _NOT_ONE_RESIDENT.search(text[max(0, match.start() - 40) : match.start()])
            and _names_near(text, *match.span())
        ):
            yield Cut(match.start("place"), match.end("place"), "morada")
    for match in _REST_OF_ADDRESS.finditer(text):
        if re.search(r"\w", match.group(0)) and _LIVES_THERE.search(text[max(0, match.start() - 200) : match.start()]):
            yield Cut(*match.span("rest" if match["rest"] else "town"), "morada")
    for match in _BORN_IN.finditer(text):
        yield Cut(*match.span("town"), "morada")
    for match in _IDENTITY_CARD.finditer(text):
        yield Cut(*match.span("number"), "identificacao")
    for match in _PHONE_CONTEXT.finditer(text):
        # O telefone fixo de um serviço ou de uma empresa fica.
        before = text[max(0, match.start() - 200) : match.start()]
        if (
            re.sub(r"\D", "", match["number"])[-9:][:1] == "9"
            or _LIVES_THERE.search(before)
            or _CUT_NAME in before[-120:]
            and not _ENTITY_SEAT.search(before)
        ):
            yield Cut(*match.span("number"), "telefone")


# «Data de nascimento: …. Natural de Faro»: a terra vem noutra frase, mas a data diz que é de uma pessoa.
_BORN_IN = re.compile(
    r"(?i:data\s+de\s+nascimento|nascid[oa]|nasceu)\b[^\n;]{0,60}?[.,]?\s+(?i:natural)\s+d(?:e|a|o)\s+(?P<town>[A-ZÀ-Þ][\w'’-]*(?:\s+(?:d[aeo]s?\s+)?[A-ZÀ-Þ][\w'’-]*){0,3}(?:\s*\([^)\n]{2,30}\))?)"
)
# Um bilhete antigo tem menos algarismos do que os seis que a regra geral pede.
_IDENTITY_CARD = re.compile(
    r"\b(?i:b\.\s?i\.?|identifica[çc][ãa]o\s+civil|bilhetes?\s+de\s+identidade|cart[ãa]o\s+de\s+cidad[ãa]o|cart[ãa]o\s+[úu]nico|passaporte|(?<!\w)(?:cc|bi)(?=\s+n\.?\s?[ºo°]))(?:\s+(?i:de\s+cidad[ãa]o\s+\w+|militar|nacional))?\s*(?:,?\s*(?i:com\s+o|sob\s+o))?\s*(?i:n\.?\s?[ºo°]|n[úu]mero)?\s*(?P<number>[A-Z]{0,2}\d(?:[ .]?\d){3,8}(?:\s?\d?\s?[A-Z]{2}\d)?)(?![\w/]|,\d)"
)
_STREET_WORDS = set(
    "Rua Avenida Praça Largo Quinta Monte Vale Vila Estrada Campo Lote Bairro Travessa Lugar Casal Alto Costa Serra Ponte Santa Santo São Urbanização Edifício".split()
)


# --- listas e corte ---------------------------------------------------------------------------------------------------------


# Terras com mais de uma palavra (`config/lugares-compostos.txt`), pela primeira palavra, da mais comprida para a mais curta.
_PLACES: dict[str, list[str]] = {}


def load_lists(root: Path) -> None:
    """Junta as listas do projeto: nomes próprios, apelidos e palavras do Diário. Sem elas a limpeza não vê quase nada, e por isso a
    falta de um dos ficheiros é um erro."""
    if COMMON_WORDS and INSTITUTIONAL_WORDS and anon.SURNAMES and anon.EXTRA_FIRST_NAMES:
        return
    anon.load_first_names(root / "config" / "nomes-proprios.txt")
    anon.load_surnames(root / "config" / "apelidos.txt")
    lines = (root / "config" / "palavras-comuns.txt").read_text(encoding="utf-8").splitlines()
    COMMON_WORDS.update(line for line in lines if line and not line.startswith("#"))
    lines = (root / "config" / "palavras-institucionais.txt").read_text(encoding="utf-8").splitlines()
    INSTITUTIONAL_WORDS.update(line for line in lines if line and not line.startswith("#"))
    lines = (root / "config" / "lugares-compostos.txt").read_text(encoding="utf-8").splitlines()
    for place in sorted((line for line in lines if line and not line.startswith("#")), key=len, reverse=True):
        for form in {place, place.upper()}:
            _PLACES.setdefault(re.match(r"\w+", form).group(0), []).append(form)


# Municípios com nome de apelidos ou de nomes próprios.
_MUNICIPALITY = re.compile(
    r"(?<!\w)(?:Cova da Beira|Cruz Quebrada(?:[- ]Dafundo)?|Pouca de Aguiar|Aguiar da Beira|Albergaria-a-Velha|Alter do Chão|Alcácer do Sal|Arcos de Valdevez|Arruda dos Vinhos|Cabeceiras de Basto|Caldas da Rainha|Campo Maior|"
    r"Carrazeda de Ansiães|Carregal do Sal|Castelo Branco|Castelo de Paiva|Castelo de Vide|Castro Daire|Castro Marim|Castro Verde|Celorico d[ae] (?:Basto|Beira)|Ferreira do (?:Alentejo|Zêzere)|"
    r"Figueira(?: da)? Foz|Figueira de Castelo Rodrigo|Figueiró dos Vinhos|Fornos de Algodres|Macedo de Cavaleiros|Marco de Canaveses|Marinha Grande|Miranda do (?:Corvo|Douro)|"
    r"Moimenta da Beira|Mondim de Basto|Montemor-o-(?:Novo|Velho)|Oliveira d[eo] (?:Azeméis|Frades|Bairro|Hospital)|Paços de Ferreira|Paredes de Coura|Pedrógão Grande|Penalva do Castelo|"
    r"Póvoa(?: de)? (?:Lanhoso|Varzim|Santo Adrião|Santa Iria)|Reguengos de Monsaraz|Ribeira de Pena|Ribeira Grande|Salvaterra de Magos|Santa Comba Dão|Santa Marta de Penaguião|Santiago(?: do)? Cacém|"
    r"Sever do Vouga|Sobral de Monte Agraço|Torre de Moncorvo|Torres (?:Vedras|Novas)|Viana do (?:Alentejo|Castelo)|Vieira do Minho|Vila Pouca de Aguiar|Tâmega e Sousa|São Pedro do Sul)(?!\w)"
)


_SAINT = re.compile(
    rf"(?<![\w.])(?:S\.|St[oa]\.?|São|Santo|Santa|SÃO|SANTO|SANTA)\s?(?:(?i:João|Pedro|Martinho|Miguel|Tiago|Paio|Vicente|Sebastião|Tomé|Cristóvão|Lourenço|Domingos|Salvador|Mamede|Julião|Romão|Roque|Brás|Bento|"
    rf"Bartolomeu|Jorge|José|Marcos|Mateus|Simão|Cosme|António|Nicolau|Francisco|Gonçalo|Teotónio|V[ií]c?tor|Gens|Gião|Félix|Torcato|Luís|Paulo|Gregório|Estêvão|Adrião|André|Amaro|Ildefonso|Isidoro|Ovídio|Antão|Aleixo|"
    rf"Tirso|Agostinho|Maria|Marta|Marinha|Eulália|Catarina|Luzia|Bárbara|Iria|Clara|Cruz|Comba|Justa|Leocádia|Margarida|Isabel|Eugénia|Joana|Engrácia|Apolónia))(?!\w)(?:\s+(?:d[aeo]s?\s+|e\s+(?=S\.|S[ãa]))(?:{_CAP}|S\.))*"
)
# «União das Freguesias de Arrentela e Aldeia de Baixo», «freguesias de Olaia, Paço e Ribeira Branca»: até onde for a lista.
_PARISHES = re.compile(
    rf"(?:\bU\.\s?F\.|(?i:freguesias?|concelhos?|munic[íi]pios?|lugar(?:es)?|povoaç(?:ão|ões)|(?:zonas?|áreas?|parques?)[ \t]+(?:industria(?:l|is)|empresaria(?:l|is))))[ \t]+d[aeo]s?[ \t]+(?P<places>(?:S\.(?:ta|to)?[ \t]+)?{_CAP}(?:(?:[ \t]+(?:{_LINK}[ \t]+){{0,2}}|,[ \t]+)(?:{_CAP}|S\.(?:ta|to)?))*)"
)
# Ruas, escolas, hospitais, monumentos e bolsas com o nome destas pessoas, já mortas e conhecidas de todos.
_EPONYM = re.compile(
    r"(?<!\w)(?:Almirante\s+)?(?:Gago\s+Coutinho|Sacadura\s+Cabral|Egas\s+Moniz|Abel\s+Salazar|Almeida\s+Garrett|Bissaya\s+Barreto|Francisco\s+Gentil|Humberto\s+Delgado|Vasco\s+da\s+Gama|D\.\s+Maria\s+II|Dona\s+Maria\s+II|"
    r"Florbela\s+Espanca|Em[íi]dio\s+Navarro|Duarte\s+Pacheco|E[çc]a\s+(?:de\s+)?Queir[óo][sz]|Francisco\s+Sá\s+Carneiro|Sá\s+Carneiro|Bordalo\s+Pinheiro|Lu[íi]s\s+de\s+Cam[õo]es|Fernando\s+Pessoa|Camilo\s+Castelo\s+Branco|"
    r"Beatriz\s+Ângelo|Soares\s+dos\s+Reis|António\s+Arroio|Marquês\s+de\s+Pombal|Afonso\s+Henriques|Nuno\s+Álvares(?:\s+Pereira)?|Pedro\s+Nunes|Aristides\s+de\s+Sousa\s+Mendes|Calouste\s+Gulbenkian|Salgueiro\s+Maia|"
    r"Aquilino\s+Ribeiro|Ant[óo]nio\s+Nobre|Guerra\s+Junqueiro|Antero\s+de\s+Quental|Jean\s+Monnet|Marie\s+Curie|Padre\s+Cruz|Machado\s+de\s+Castro|Teixeira\s+de\s+Pascoaes|Virg[íi]nia\s+Quaresma)(?!\w)"
)


def _is_place(text: str, start: int, end: int) -> bool:
    """«Rui Paio Pires», «Vasco da Gama Costa»: colada a um nome, uma terra é apelido."""
    if re.search(rf"{_CUT_NAME}[ \t]+$", text[max(0, start - 9) : start]):  # «[nome] Vila Nova»
        return False
    before = re.search(rf"({_CAP}|{_UP})[ \t]+(?:(?:{_LINK})[ \t]+)?$", text[max(0, start - 40) : start])
    if before and (_is_first(before[1].capitalize()) or _is_surname(before[1].capitalize()) or _is_rare(before[1].capitalize())):
        return False
    after = re.match(rf"[ \t]+(?:(?:{_LINK})[ \t]+)?({_CAP}|{_UP})", text[end : end + 40])
    return not (after and _is_surname(after[1].capitalize()) and after[1].capitalize() not in _ALSO_SURNAMES)


def _mask_listed_places(text: str) -> str:
    pieces, last = [], 0
    for word in re.finditer(r"(?<![\w-])[A-ZÀ-Þ]\w*", text):
        start = word.start()
        if start < last:
            continue
        for place in _PLACES.get(word.group(0), ()):
            end = start + len(place)
            if text.startswith(place, start) and not re.match(r"[\w-]", text[end : end + 1]):
                if _is_place(text, start, end):
                    pieces += [text[last:start], "x" * len(place)]
                    last = end
                break
    return "".join([*pieces, text[last:]])


def _mask_parishes(match: re.Match[str]) -> str:
    """Numa lista de freguesias, um nome próprio seguido de apelidos («…, João Costa») continua a ser uma pessoa."""
    places, offset = match["places"], match.start("places") - match.start()
    joined = re.search(r"(?i)uni[ãa]o\s+d[ae]s?\s+$", match.string[max(0, match.start() - 12) : match.start()])
    for part in re.finditer(r"(?:(?!,\s|\s+e\s).)+", places):
        if joined and part.group(0).startswith("e "):  # «União de Freguesias de Fontinha e Outeiro Novo»
            continue
        words = [word for word in part.group(0).split() if not re.fullmatch(_LINK, word)]
        if len(words) > 1 and _is_first(words[0]) and (_is_surname(words[-1]) or _is_first(words[-1])) and not re.match(r"S[ãa]", words[0]):
            places = re.sub(r"(?:,|\s+e)?\s*$", "", places[: part.start()])
            break
    return match.group(0)[:offset] + "x" * len(places) + match.group(0)[offset + len(places) :]


def _mask_municipality(match: re.Match[str]) -> str:
    """«Ana Castelo Branco» é uma pessoa."""
    before = re.search(rf"({_CAP})\s+(?:(?:{_LINK})\s+)?$", match.string[max(0, match.start() - 40) : match.start()])
    if before and (_is_first(before[1]) or _is_surname(before[1])):
        return match.group(0)
    return "x" * len(match.group(0))


# Expressões com palavras que também são nomes («Cão de Companhia», nas tabelas de taxas) e, nas listas de aposentados, as escolas e os
# serviços abreviados em maiúsculas («AGRUP ESC ANA COSTA»).
_NOT_PEOPLE = re.compile(
    r"\b(?:C(?:ão|ães|ANÍDEOS?|ÃO|ÃES)(?:[ \t]+(?:d[eao]s?|DE)\b)?(?:[ \t]+(?:Companhia|Caça|Guia|Guarda|Perigos[oa]s?|Potencialmente|COMPANHIA|CAÇA|GUIA|PERIGOSOS?|POTENCIALMENTE))+|"
    r"[Dd]omingos(?:,| e)(?: dias)? [Ff]eriados|(?:Natal(?: e)?(?: dos)? )?[Ss]antos [Pp]opulares(?: e(?: de| do)? Natal)?|Times New Roman|IVA(?: e)?(?: Imposto(?: de)? Selo| Incluído)|"
    r"M[áa]xim[oa]s?(?:\s*<br\s*/?>\s*|\s+)d[aeo]s?(?:\s+[A-ZÀ-Þ]\w+)*|Sim\s+(?:Fatore?s?|Valor|Subfatore?s?|Indicar|Número|Identificador|Cobertura|Percentagem|Tipo)|Costa Vicentina|Costa Azul|Médio Ave|Ria Formosa|Marcos? Geodésicos?|Pit Bull(?: Terrier)?|Pinheiros? (?:Manso|Bravo)s?|Erasmus Mundus|Euronext Lisbon|RAN e(?: da)? REN|REN do Município|Citation (?:Index(?:es)?|Reports)|S(?:\.|ão) Tomé e Príncipe|Timor[- ]Leste|Bela Vista|Infante D\. Henrique|Motas? de Água|Creche Feliz|Late Bottled Vintage|Reserva Ruby|Joia de Inscrição|Abu Dhabi|"
    r"Águas(?: e(?: Drenagem de)? Águas)? Residuais|Região Autónoma d[ao]s? \w+|REGIÃO AUTÓNOMA D[AO]S? \w+|ESTADO-MAIOR D[AO] \w+|Terminale Bac \w+|Código Postal|Hortas? (?:Comunitárias?|Urbanas?|Socia(?:l|is)|Biológicas?|Pedagógicas?|Solidárias?|Municipa(?:l|is))|Marina d[aeo] (?:Porto|Cascais|Lagos|Oeiras|Vilamoura|Albufeira|Portimão|Funchal|Horta|Tróia|Parque das Nações)|Bac(?:calauréat)? Technologique)\b"
)
_SHORT_SCHOOL = re.compile(
    r"(?<![\w.])(?:AGRUP|AG VERT|AG ESC|ESC|SEC|SECUND|BÁS|BAS|EXT|EXTERNATO|COL|COLÉGIO|INST|FAC|GAB|SERV INTERM|SERV MUNIC|EMP|AGERE|ES|EB|EBI|JI|HOSP|CENT)[ \t]+[A-ZÀ-Þ][A-ZÀ-Þ. ’'-]*[A-ZÀ-Þ.](?!\w)"
)


def _masked(markdown: str) -> str:
    """O texto como se lê, sem a marcação e **com o mesmo comprimento**, para um achado valer na mesma posição do original."""

    def blank(match: re.Match[str]) -> str:
        return " " * len(match.group(0))

    text = _ANY_MARK.sub(lambda match: _CUT.get(match.group(0), _CUT_OTHER) * len(match.group(0)), markdown)
    text = re.sub(r"\]\([^)\s]*\)", blank, text)
    text = re.sub(r"(?:https?://|www\.)[^\s|<>)\]»]+", blank, text)  # um endereço de rede não tem nomes de pessoas para cortar
    text = re.sub(r"[\u00a0\u2009\u202f\[\]\\]", " ", text)
    text = re.sub(r"<br\s*/?>", blank, text)
    text = re.sub(r"_{3,}", lambda match: "…" * len(match.group(0)), text)  # os espaços de um impresso por preencher
    text = _INSTITUTION.sub(lambda match: "x" * len(match.group(0)), text)
    for pattern in (_NOT_PEOPLE, _SHORT_SCHOOL):
        text = pattern.sub(lambda match: "x" * len(match.group(0)), text)
    text = _MUNICIPALITY.sub(_mask_municipality, text)
    text = _mask_listed_places(text)
    for pattern in (_SAINT, _EPONYM):
        text = pattern.sub(lambda match: "x" * len(match.group(0)) if _is_place(match.string, *match.span()) else match.group(0), text)
    text = _PARISHES.sub(_mask_parishes, text)
    text = re.sub(r"[*_]{1,3}(?=\S)|(?<=\S)[*_]{1,3}", blank, text)
    return re.sub(r"(?m)^\d{9}$", blank, text)  # o número da publicação, no fim


class Cut(NamedTuple):
    start: int
    end: int
    kind: str


# A marca que fica no lugar de cada tipo de corte. Os outros são números e contactos.
_MARKS = {"nome": NOME, "morada": MORADA, "residencia": MORADA, "codigo_postal": MORADA, "nascimento": DATA, "currículo": "[…]"}
_REPEATED_NAME = re.compile(r"\[nome\](?:[ \t]*(?:d[aeo]s?[ \t]+)?\[nome\])+")


def _mark(kind: str, value: str) -> str:
    if kind == "dado pessoal":  # numa tabela: a data de nascimento, a morada ou o telefone
        return (
            DATA
            if re.fullmatch(r"\d{1,4}[-/. ]\d{1,2}[-/. ]\d{1,4}|\d{1,2}\s+de\s+\w+\s+de\s+\d{4}", value.strip())
            else MORADA
            if re.search(r"[^\W\d_]{2}", value)
            else NUMERO
        )
    return _MARKS.get(kind, NUMERO)


_NOT_BEFORE_A_NAME = {
    "entre",
    "sobre",
    "desde",
    "contra",
    "perante",
    "segundo",
    "conforme",
    "durante",
    "distrito",
    "concelho",
    "freguesia",
    "município",
    "cidade",
    "região",
}
_RANK = re.compile(
    r"[A-Z]{2,7}(?:-[A-Z]+)?|(?:Tenente|Capitão|Major|Brigadeiro|Sargento|Cabo|Primeiro|Segundo|Guarda|Vice|Contra)-\w+(?:-\w+)*|Coronel|Major|Tenente|Capitão|Sargento|Alferes|Cabo|General|Fuzileiros|Doutora?|Mestre"
)


# Só tira do princípio e do fim de um nome as palavras que o Diário também escreve com minúscula («Exonera Ana Costa»).
def _trimmed(run: str) -> tuple[int, int]:
    words = list(re.finditer(r"\S+", run))

    def extra(word: str) -> bool:
        plain = word.rstrip(".").capitalize()
        if plain in _WORD_FIRST_NAMES:  # «Branca Ana Costa»
            return False
        return bool(re.fullmatch(_LINK, word)) or not (_is_first(plain) or _is_surname(plain) or _is_unknown(plain) or len(plain) < 3)

    first, last = 0, len(words)
    # «SAJ ADMIL Ana Costa», «Tenente-Coronel Ana Costa»: o posto fica.
    given = next((index for index, word in enumerate(words) if _is_first(word.group(0).capitalize())), None)
    if given and not run.isupper() and all(_RANK.fullmatch(word.group(0)) for word in words[:given]):
        first = given
    while last - first > 2 and extra(words[first].group(0)):
        first += 1
    while last - first > 2 and re.fullmatch(_LINK, words[last - 1].group(0)):
        last -= 1
    return words[first].start(), words[last - 1].end()


# «Doutor Zulmério Vila Verde Pires»: o que está entre o título e um nome já encontrado também é o nome, mesmo parecendo uma terra.
_AFTER_COURTESY = re.compile(rf"\b(?:Doutora?|Dra?\.ª?|Eng\.[ºª]?|Mestre)[ \t]+(?P<name>(?:{_CAP}[ \t]+(?:{_LINK}[ \t]+)?)+)$")
_MORE_SURNAMES = re.compile(rf"[ \t]+(?P<link>{_LINK}[ \t]+)?({_CAP})(?!\w)")
_NUMBER = r"\d(?:[ ]?\d){4,8}(?:-?[A-Z])?(?!\d|[ ]?€|,\d|/\d)"
# O número de quem está ao lado: «o 03425991 COR INF Ana Costa», «Ana Costa (NIM 12345678)».
_NUMBER_BEFORE = re.compile(rf"\b(?P<number>{_NUMBER})\W{{1,3}}(?:[^\W\d][\w-]*\.?ª?,?\s+(?:de\s+|da\s+)?){{0,6}}$")
_NUMBER_AFTER = re.compile(
    rf"^\s*[,(–-]*\s*(?:(?:NIM|NIP|NII|NMEC|n[úu]mero|n\.\s?[ºo°]|mecanogr[áa]fico|c[ée]dula|profissional|matr[íi]cula|da|de|com|o|a|carteira|ordem)\W*){{0,6}}(?P<number>{_NUMBER})"
)
# «a 141365-B 1CAB SAS Ana Costa», «Ana Costa, agente principal, 131178»: perto de um nome, um número inteiro destes é o da pessoa.
_NEARBY_NUMBER = re.compile(
    r"(?<![\w.,/€-])(?<!\(euro\) )(?<!ID )(?<!ISO )(?<!n\.º )(?<!\bp\. )(?<!\bpp\. )(?<!\bpág\. )(?<!página )(?<!páginas )(?P<number>\d{5,9}(?:-?[A-Z]\b)?)(?![\w/]|[.,:]\d|-\w| ?(?:€|euros?\b|EUR\b)| \(euro\))"
)
# «a 5652, assistente técnica Ana Costa»: com o artigo antes, um número curto também é o da pessoa.
_SHORT_NUMBER_BEFORE = re.compile(r"\b(?:[oa]s?|aos?|às?|d[oa]s?|pel[oa])\s+(?P<number>\d{3,5}),?\s+(?:[^\W\d][\w-]*\s+){0,4}$")
# «o 12345678 Sargento-Mor de Comunicações», sem o nome, também é o número de uma pessoa.
_MILITARY = (
    r"(?:(?:[Pp]rimeiro|[Ss]egundo|1\.º|2\.º)[- ])?(?:[Tt]enente|[Cc]apitão|[Cc]apitã|[Mm]ajor|[Bb]rigadeiro|[Ss]argento|[Cc]abo|Guarda|[Mm]arinheiro|[Gg]rumete|[Ss]oldado|[Ff]urriel|[Aa]lferes|[Aa]spirante|[Cc]oronel|[Gg]eneral|[Cc]omodoro|[Aa]lmirante|[Aa]gente|[Cc]hefe|Subcomissári[oa]|Comissári[oa])"
    r"(?:-[\w]+)*"
)
_RANK_NUMBER = re.compile(
    rf"(?<![\w.,/])(?P<number>{_NUMBER})[ ,()]{{1,3}}{_MILITARY}\b|\b{_MILITARY}(?: (?:[A-Z]{{1,7}}|de \w+))?[ ,()]{{1,3}}(?:n\.\s?[ºo°]\s*)?(?P<after>{_NUMBER})"
)
# «Número: 36146», na linha antes de «NOME:», e «Agente M/137909», nas listas de promoções.
_LISTED_NUMBER = re.compile(
    r"\b[Nn][úu]mero:\s*(?P<number>\d{3,9})(?=\s*(?:NOME|Nome)\b)|\bN\.\s?[ºo°]\s+Ordem:\s*(?P<order>\d+(?:/\d+)?)|(?<!\w)M/(?P<badge>\d{4,8})\b"
)
# «à promoção do 1SAR ZZX 012345-Z, Quintela»: o posto abreviado, o número e só o apelido.
_SHORT_RANK = re.compile(
    rf"\b(?:SOLD?|1?CAB|CADJ|CMOR|2?FUR|[12]?SAR|SAJ|SCH|SMOR|ASPOF|ASP|ALF|TEN|CAP|MAJ|TCOR|COR)\b(?:[ \t]+[A-Z]{{1,7}}){{0,3}}[ \t]+(?P<number>\d{{6}}-?[A-Z])\b(?:,?[ \t]+(?P<name>{_CAP}(?:[ \t]+(?:{_LINK}[ \t]+)?{_CAP})*))?"
)
_LABELLED_NUMBER = re.compile(
    rf"\b(?:NIM|NIP|NII|NMEC|[Nn]\.\s?[ºo°]\s+mecanogr[áa]fico|[Nn][úu]mero\s+mecanogr[áa]fico)\W{{1,4}}(?P<number>{_NUMBER})"
)
# «onde se lê «12345678» deve ler-se «12345687»», assinado por um chefe militar: só o número diz de quem é o ato.
_RECTIFIED_NUMBER = re.compile(
    r"onde\s+se\s+lê\W{0,6}(?P<wrong>\d{6,8})\W{1,6}deve\s+ler-se\W{0,6}(?P<right>\d{6,8})(?!\w|[.,/]\d)", re.IGNORECASE
)
_MILITARY_ACT = re.compile(
    r"Estado-Maior|Pessoal d[oa] (?:Exército|Marinha|Armada|Força Aérea)|Repartição de Sargentos|Guarda Nacional Republicana|(?i:-general|-almirante|mar-e-guerra)"
)
_LABELLED_NAME = re.compile(
    r"\b(?:[Nn]ome(?:\s+completo)?)\s*:\s*(?!Contacto|Morada|NIF|Data|N\.[ºo°])(?P<name>[A-ZÀ-Þ][^\n|;:«»()\d/_]{2,90}?)(?=\s*(?:[\n|;:«»()\d]|\.\s|\.$|,\s*[a-z]|$))"
)
# «revisor oficial de contas n.º 1675», «registado na CMVM com o n.º 20161285», «cédula profissional n.º 1234L»: o número leva à pessoa.
_IN_REGISTER = r"[^\n;»\d]{0,90}?(?:n\.\s?[ºo°]|n[úu]mero)\s*(?P<number>\d[\d ./-]*\d(?:-?[A-Z]\b)?)"
_REGISTERED = re.compile(
    rf"(?:\b(?:[Rr]evisora?\s+[Oo]ficial\s+de\s+[Cc]ontas|R\.?O\.?C\.?|[Aa]dvogad[oa]|[Ss]olicitadora?|[Cc]ontabilista\s+[Cc]ertificad[oa])(?:,?\s+(?:com\s+[oa]\s+)?)|\b[Cc](?:édula|arteira)\s+[Pp]rofissional\b|"
    rf"\b(?:inscrito|registado)\s+na\s+(?=(?:Ordem|Comissão|CMVM|OROC|Câmara|lista|respetiva))){_IN_REGISTER}"
)
_REGISTERED_AFTER_NAME = re.compile(rf"\b(?:inscrit[oa]|registad[oa]|membro|c[ée]dula|carteira|CMVM|OROC|ROC)\b{_IN_REGISTER}")
_NAME_HEADER = re.compile(
    r"(?i)^\W*(?:nomes?(?:\s+completos?)?(?:\s+(?:d[oae]s?(?:\W{0,2}[oa]s?\W?)?\s+)?(?:trabalhador|candidat|docente|alun|militar|funcion|colaborador|requerente|titular|benefici|representante|bolseir|estudante|avaliad)\w*.{0,20})?|"
    r"(?:candidat[oa]s?|trabalhador(?:es|as?)?|docentes?|funcion[áa]ri[oa]s?|militar(?:es)?)(?:\W{0,2}(?:[oa]s?|as|es))?\W?(?:\s+(?:admitid|aprovad|exclu[íi]d|selecionad|ordenad|colocad)\w*.{0,12})?)\W*$"
)
_BIRTH_HEADER = re.compile(
    r"(?i)^\W*(?:data\s+(?:de\s+)?nascimento|nascimento|nascid[oa]\s+[ae]m?|naturalidade|resid[êe]ncia|morada|telef\w+|telem\w+|contac?tos?)\W*$"
)
_NUMBER_HEADER = re.compile(
    r"(?i)^\W*(?:NIM|NIP|NII|NIF|NISS|n\W*[ºo°]?\s*mec\w*\W*|n[úu]mero\s+mecanogr[áa]fico|(?:cart[ãa]o|bilhete)\s.*|BI|CC|c[ée]dula.*)\W*$"
)


def _header_kind(cell: str) -> str:
    return "nome" if _NAME_HEADER.match(cell) else "numero" if _NUMBER_HEADER.match(cell) else "dado" if _BIRTH_HEADER.match(cell) else ""


def _is_label(value: str) -> bool:
    """«Código Postal», «Validade do CC:»: num formulário, o que está por baixo de «Nome» é outro campo."""
    words = [word.strip(".,;()/").capitalize() for word in value.split() if not re.fullmatch(_LINK, word)]
    return (
        value.endswith(":")
        or bool(words)
        and all(word in _WORDS or not (_may_be_surname(word) or _is_rare(word)) for word in words if len(word) > 2)
    )


def _table_cells(text: str) -> Iterable[tuple[int, int, str]]:
    """As células das colunas de nomes e de números de pessoas, conheça-se ou não o nome."""
    for table in re.finditer(r"(?m)(?:^[ \t]*\|.*\|[ \t]*(?:\n|$))+", text):
        columns: dict[int, str] = {}
        offset = table.start()
        for line in table.group(0).splitlines(keepends=True):
            cells = [(match.start(1), match.group(1)) for match in re.finditer(r"\|([^|\n]*)(?=\|)", line)]
            # Abaixo da primeira linha, só um «Nome» abre outra tabela: um «Telefone» sozinho é um artigo de um inventário.
            header = {index: kind for index, (_, cell) in enumerate(cells) if (kind := _header_kind(cell))}
            if offset > table.start() and "nome" not in header.values():
                header = {}
            if header:
                columns = header
            else:
                for index, (start, cell) in enumerate(cells):
                    value = cell.strip()
                    if (
                        columns.get(index) == "nome"
                        and re.search(rf"{_CAP}|{_UP}", value)
                        and not _is_label(value)
                        or columns.get(index) == "numero"
                        and re.search(r"\d{4}", value)
                        or columns.get(index) == "dado"
                        and re.search(r"\w{2}", value)
                        and not value.endswith(":")
                    ):
                        begin = offset + start + cell.index(value)
                        yield begin, begin + len(value), columns[index]
            offset += len(line)


_CV_HEADING = re.compile(
    r"(?im)^\W*(?:anexo(?:\s+(?:[IVXL]+|\d+|[A-Z]))?\b\W*)?(?:(?:nota|s[íi]ntese|sinopse|resumo)s?\s+curricular(?:es)?\W*(?:de\s[^\n]{0,90}|d[oa]\s[^\n]{0,90})?|"
    r"(?P<plain>curriculum\s+vitae|curr[íi]culo(?:\s+s[íi]ntese)?)(?:\s+de\s[^\n]{0,90})?(?<![;,.]))[ \t]*$"
)
# O que não é o percurso de ninguém: o articulado de um regulamento ou outro anexo.
_AFTER_CV = re.compile(r"(?m)^(?:#+\s*)?(?:Artigo\s+\d|CAP[ÍI]TULO\s|SEC[ÇC][ÃA]O\s+[IVX]+|Cl[áa]usula\s|ANEXO\b|Anexo\s+[IVX]+\b)")


def _cv_sections(text: str) -> Iterable[tuple[int, int]]:
    """O percurso de cada pessoa: identifica-a mesmo sem o nome, e por isso sai até ao fim, até à assinatura ou até ao anexo seguinte."""
    done = 0
    for heading in _CV_HEADING.finditer(text):
        # «... os seguintes documentos:», «Carta de motivação;»: numa lista do que se entrega, «Curriculum vitae» é só mais um.
        if heading.start() < done or heading["plain"] and text[: heading.start()].rstrip().endswith((":", ";", ",")):
            continue
        ends = [
            match.start()
            for match in re.finditer(r"(?m)^.*$", text)
            if match.start() > heading.end() and _SIGNATURE_LINE.match(match.group(0))
        ][:1]
        if other := _AFTER_CV.search(text, heading.end() + 1):
            ends.append(other.start())
        done = min(ends, default=len(text.rstrip()))
        section = text[heading.end() : done]
        if section.strip(" \n…«»[]."):  # se não, já foi cortada
            yield heading.end() + len(section) - len(section.lstrip()), heading.end() + len(section.rstrip())


# Terras e palavras comuns que também são apelidos: só contam coladas a um nome.
_ALSO_SURNAMES = set(
    """Cruz Madeira Ponte Serra Costa Vale Vales Campo Campos Ribeira Lagoa Beja Coimbra Braga Bragança Guimarães Faro Viana Porto Lisboa Évora Leiria Santarém Viseu Douro Minho Beira
    Rainha Rei Reis Paixão Monte Praça Guarda Terra Largo Quinta Franca Vila São Santo Santa Marinha Gaia Sintra Cascais Almada Setúbal Aveiro Algarve Novo Nova Norte Ilha Rua Estrada""".split()
)
_MARK_BEFORE = re.compile(rf"(?<={_CUT_NAME})[ \t]+(?P<link>{_LINK}[ \t]+)?({_CAP})(?!\w)")


# O que ficou de um nome à volta de uma marca: «Zelmira N’[nome]», «[nome] -Branco», «[nome] M. [nome]».
_AROUND_MARK = re.compile(
    rf"(?<![\w-])(?P<before>{_CAP})[ \t]+(?:[DN]['’][ \t]?|{_LINK}[ \t]+)?(?={_CUT_NAME})|(?<={_CUT_NAME})[ \t]?-(?P<after>{_CAP})(?![\w-])|(?<={_CUT_NAME})[ \t](?P<initials>(?:[A-ZÀ-Þ]\.[ \t]?)+)(?={_CUT_NAME})"
    rf"|(?<={_CUT_NAME})[ \t]+(?P<last>{_CAP}(?:[ \t]+{_CAP})?)(?=[ \t]*(?:[-–—,:;|\n]|\.(?:\s|$)|$))"
)
# O que pode vir logo a seguir a um nome, sem vírgula, e não é apelido.
_ROLE = re.compile(
    rf"(?i){_OFFICE}|(?:professor|doutor|licenciad|mestre|t[ée]cnic|assistente|investigador|exclu[íi]d|admitid|aprovad|enfermeir|m[ée]dic|advogad|engenheir|arquitet|juiz|ju[íi]za|"
    r"bolseir|encarregad|oper[aá]ri|bombeir|agente|catedr[áa]tic|associad|auxiliar|adjunt|coordenador|unipessoal|limitada|lda|herdeir|filh|irm[ãa]|e\b|universi|school|college|institut)\w*"
)


def _around_marks(text: str) -> Iterable[Cut]:
    for match in _AROUND_MARK.finditer(text):
        if (
            match["before"]
            and is_unlisted(match["before"])
            and _is_rare(match["before"])
            and not _PLACE_BEFORE.search(text[max(0, match.start() - 120) : match.start()])
        ):
            yield Cut(match.start(), match.end(), "nome")
        elif match["after"] and _may_be_surname(match["after"]) or match["initials"]:
            yield Cut(*match.span(), "nome")
        elif match["last"] and not any(_ROLE.match(word) for word in match["last"].split()):  # «[nome] Maio - Excluído»
            yield Cut(*match.span("last"), "nome")
    # «Zelmira do Exemplo [nome]», sozinho numa linha ou numa célula.
    items = _whole_items(text)
    for index, (_, start, end) in enumerate(items):
        value = text[start:end]
        beside = [set(text[slice(*item[1:])]) == {_CUT_NAME} for item in items[max(0, index - 2) : index] + items[index + 1 : index + 3]]
        # Numa lista em que as linhas à volta são só nomes, o resto da linha também é do nome, seja que palavra for.
        if (
            _CUT_NAME in value
            and sum(beside) >= 3
            and set(value) != {_CUT_NAME}
            and _ONE_NAME.fullmatch(value)
            and not any(_ROLE.match(word) for word in value.split())
        ):
            yield Cut(start, end, "nome")
            continue
        if (
            _CUT_NAME in value
            and set(value) != {_CUT_NAME}
            and _ONE_NAME.fullmatch(value)
            and _may_be_name(re.sub(f"{_CUT_NAME}+", "Silva", value) + " Silva")
        ):
            yield Cut(start, end, "nome")


def _continues_name(tail: re.Match[str]) -> bool:
    word = tail[2]
    if tail["link"] and re.match(r"\s+(?:Municipal|Municipais|d[aeo]s?\s)", tail.string[tail.end() :]):  # «… da Câmara Municipal»
        return False
    if _is_surname(word) or _is_rare(word) or word in _ALSO_SURNAMES or word in _WORD_SURNAMES:
        return True
    # «Ana Costa Barcelos»: colada ao nome, uma palavra que o Diário só escreve com maiúscula é apelido, mesmo sendo uma terra.
    return not tail["link"] and len(word) > 3 and word.lower() not in COMMON_WORDS and "-" not in word and not _RANK.fullmatch(word)


# O que antecede o nome numa lista: «1 - », «a) », «1.º ».
_BULLET = re.compile(r"[-–—•*\s]*(?:(?:\d{1,3}(?:\.?[ºª]|[.)])?|[a-z]{1,4}\)|[IVXL]+[.)])\s*[-–—]?\s*)?")


def _whole_items(text: str) -> list[tuple[int, int, int]]:
    """O que ocupa sozinho uma célula, ou o princípio de uma linha até à vírgula: a coluna (-1 fora das tabelas), o princípio e o fim."""
    items = []
    for line in re.finditer(r"[^\n]*\S[^\n]*", text):
        if line.group(0).lstrip().startswith("|"):
            for column, cell in enumerate(re.finditer(r"[^|]+", line.group(0))):
                if value := cell.group(0).strip():
                    begin = line.start() + cell.start() + cell.group(0).index(value)
                    items.append((column, begin, begin + len(value)))
        else:
            begin = _BULLET.match(line.group(0)).end()
            value = re.split(r",|;|\.$|\s[-–—]\s|\s\(", line.group(0)[begin:].rstrip(), maxsplit=1)[0]
            if value.strip():
                items.append((-1, line.start() + begin, line.start() + begin + len(value.rstrip())))
    return items


def _beside_names(text: str, names: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Numa lista, o que está logo acima ou logo abaixo de um nome e tem a forma de um nome também o é, mesmo que nenhuma lista o conheça."""
    found: list[tuple[int, int]] = []
    columns: dict[int, list[tuple[int, int]]] = {}
    for column, start, end in _whole_items(text):
        columns.setdefault(column, []).append((start, end))
    for column, items in columns.items():
        if column >= 0 and re.search(r"(?i)freguesia|concelho", text):  # uma terra com nome de pessoa não faz das outras pessoas
            continue
        known = [
            set(text[start:end]) == {_CUT_NAME} or any(first <= start and end <= last for first, last in names) for start, end in items
        ]
        for order in (range(1, len(items)), range(len(items) - 2, -1, -1)):
            for index in order:
                beside = known[index - 1] if order.step > 0 else known[index + 1]
                if beside and not known[index] and _may_be_name(text[slice(*items[index])]):
                    known[index] = True
                    found.append(items[index])
    return found


_X = rf"(?:{_CUT_NAME}+|{_CAP}|{_UP}|{_LINK}|[A-ZÀ-Þ]\.)"
_SURNAME_FIRST = re.compile(
    rf"(?m)^[ \t]*(?:[-–•*][ \t]*|\d{{1,3}}[.)ºª \t-]+)?(?P<item>{_X}(?:[ \t]+{_X}){{0,4}},[ \t]+(?P<given>{_X})(?:[ \t]+{_X}){{0,5}})[ \t]*[.;]?[ \t]*$"
)


def _surname_first(text: str) -> list[tuple[int, int]]:
    """«Xarepe, Ana», linha a linha: quando cinco ou mais têm esta forma e quase metade tem um nome próprio conhecido, são todas de pessoas."""
    items = list(_SURNAME_FIRST.finditer(text))
    # «Ana Xarepe, Juíza de Direito» também tem a vírgula, mas o que vem depois dela é o cargo.
    items = [
        item
        for item in items
        if _CUT_NAME in item["given"] or _is_first(item["given"].capitalize()) or _is_rare(item["given"].capitalize())
    ]
    known = sum(_CUT_NAME in item["item"] or _is_first(item["given"].capitalize()) for item in items)
    return [item.span("item") for item in items] if len(items) >= 5 and known >= 0.4 * len(items) else []


def _inline_lists(text: str, names: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """«Ana Costa; Zorniva Xpto Alvar; Rui Faria; …»: numa frase que é quase só nomes, o que tem a forma de um nome também o é."""
    found = []
    spans = sorted(names)
    for line in re.finditer(r"[^\n|]*[;,][^\n|]*", text):
        parts = [
            (line.start() + part.start(), line.start() + part.start() + len(part.group(0).rstrip()))
            for part in re.finditer(r"[^;,:\s][^;,:\n]*", line.group(0))
        ]
        if len(parts) < 4:
            continue
        inside = [(start, end) for start, end in spans if line.start() <= start < line.end()]
        known = [
            set(text[start:end].rstrip(".")) == {_CUT_NAME} or any(first <= start and end <= last + 1 for first, last in inside)
            for start, end in parts
        ]
        for index, (start, end) in enumerate(parts):
            beside = known[max(0, index - 2) : index] + known[index + 1 : index + 3]
            value = text[start:end].rstrip(".")
            if not known[index] and sum(beside) >= 2 and _SEQUENCE.fullmatch(value) and _may_be_name(value):
                found.append((start, start + len(value)))
    return found


def _may_be_name(value: str) -> bool:
    if not _SEQUENCE.fullmatch(value):
        return False
    words = [
        word if len(word) < 3 else word.capitalize() if word.isupper() else word for word in value.split() if not re.fullmatch(_LINK, word)
    ]
    if len(words) > 1 and (
        words[0] in _ALSO_SURNAMES or _PLACE_BEFORE.search(f"{words[0]} ") or words[0] == "Travessa"
    ):  # listas de ruas e de ribeiras
        return False
    if len(words) == 2 and (
        len(words[0]) < 3 or re.search(rf"\s{_LINK}\s", value) and not _is_surname(words[1])
    ):  # «Se SIM», «Calçada das Flores»
        return False
    return 2 <= len(words) <= 8 and all(
        _is_rare(word) or _may_be_surname(word) or word in _ALSO_SURNAMES or len(word) < 3 for word in words
    )


_ONE_NAME = re.compile(rf"(?:{_CUT_NAME}+|{_CAP}|{_UP}|{_LINK}|[A-ZÀ-Þ]\.?)(?:\s+(?:{_CUT_NAME}+|{_CAP}|{_UP}|{_LINK}|[A-ZÀ-Þ]\.?))*")
_POSTCODE = re.compile(r"\b\d{4}\s?[-–]\s?\d{3}\b")
_STREET = re.compile(
    r"(?i)^\W*(?:r|rua|av|avenida|tr|trav|travessa|lg|largo|pra[çc]a|praceta|pct|urb|urbaniza[çc][ãa]o|bairro|estr|estrada|e\.?n|quinta|qta|lugar|beco|alameda|cal[çc]ada|caminho|rotunda|viela|loteamento)\b\.?\s.*\d"
)


def _table_people(text: str) -> Iterable[Cut]:
    """Nas tabelas em que uma coluna é quase toda de nomes já cortados: o resto dessa coluna, e as moradas que a tabela dê.

    São as listas de aposentados, de proprietários de parcelas a expropriar e de candidatos, com centenas de nomes, onde uma lista de
    nomes conhecidos deixa sempre alguns por cortar."""
    # Num mapa de expropriações, as linhas dos segundos proprietários têm menos células e os nomes caem noutra coluna.
    expropriation = bool(re.search(r"(?i)expropria|servid[ãa]o\s+administrativa", text))
    share = 0.12 if expropriation else 0.4
    for table in re.finditer(r"(?m)(?:^[ \t]*\|.*\|[ \t]*(?:\n|$))+", text):
        columns: dict[int, list[tuple[int, str]]] = {}
        for line in re.finditer(r"[^\n]+", table.group(0)):
            for index, cell in enumerate(re.finditer(r"\|([^|\n]*)(?=\|)", line.group(0))):
                value = cell.group(1).strip()
                if re.search(rf"[^\W\d_]|{_CUT_NAME}|{_CUT_OTHER}|{_CUT_ADDRESS}", value):
                    columns.setdefault(index, []).append((table.start() + line.start() + cell.start(1) + cell.group(1).index(value), value))
        people = {
            index
            for index, cells in columns.items()
            if len(cells) >= 4 and sum(value[0] == _CUT_NAME for _, value in cells) >= share * len(cells)
        }
        if not people:
            continue
        for index, cells in columns.items():
            addresses = sum(
                set(value) <= {_CUT_OTHER, _CUT_ADDRESS} or bool(_POSTCODE.search(value) or _STREET.match(value)) for _, value in cells
            )
            if expropriation and addresses >= share * len(cells):  # «Caracas, Venezuela», na coluna das moradas
                found = [
                    (start, value)
                    for start, value in cells[1:]
                    if re.search(r"[a-zà-ÿ]{3}", value)
                    and not re.match(r"(?:Área|Total|Urban|Rústic)", value)
                    and _CUT_NAME not in value
                    and not {_CUT_OTHER, _CUT_ADDRESS} & set(value)
                ]
                yield from (Cut(start, start + len(value), "morada") for start, value in found)
            for start, value in cells:
                if number := re.match(
                    r"0?\d{5,9}(?:-?[A-Z])?(?![\w.,/])", value
                ):  # o número de identificação de um militar, na coluna do serviço
                    yield Cut(start, start + number.end(), "número pessoal")
                if (_POSTCODE.search(value) or _STREET.match(value)) and not set(value) <= {_CUT_OTHER, _CUT_ADDRESS}:
                    yield Cut(start, start + len(value), "morada")
                elif index in people and set(value) != {_CUT_NAME} and _ONE_NAME.fullmatch(value):
                    words = [word.capitalize() if len(word) > 2 else word for word in value.split() if not re.fullmatch(_LINK, word)]
                    if _CUT_NAME in value or len(words) > 1 and any(_may_be_surname(word) or _is_rare(word) for word in words):
                        yield Cut(start, start + len(value), "nome")


def _is_a_thing(text: str, start: int) -> bool:
    """O nome é o de uma rua, de uma escola, de um plano, de um prémio…"""
    before = text[max(0, start - 160) : start]
    # «do quadro desta Maternidade Zulmira Xarepe»: depois de «desta», a casa não tem nome e a pessoa vem a seguir.
    if re.search(r"(?i)\b[dn]?ess?t?[ae]s?\s+[A-ZÀ-Þ][\wà-ÿ-]+\s+$", before):
        return False
    if _PLACE_BEFORE.search(before[-120:]):
        return True
    # «… - Porto Zulmira Xarepe Quintela»: colado a um nome próprio, «Porto» é a terra da linha de cima e não um porto.
    if re.search(r"\b(?:Porto|Vales?|Foz|Ilha|Praia|Castelo|Torre|Fonte|Rio|Ribeir[ao]|Solar|Serra|Aldeia)\s+$", before) and _is_first(
        re.match(r"[\w'’-]+", text[start:]).group(0).capitalize()
    ):
        return False
    return bool(_THING_BEFORE.search(before))


def _is_parish(text: str, run: str, start: int) -> bool:
    """Dois apelidos sem nome próprio, numa tabela de freguesias ou concelhos."""
    if any(_is_first(word.capitalize()) for word in run.split()[:-1]) or not re.search(r"(?i)freguesia|concelho|munic[íi]pio", text):
        return False
    return text[text.rfind("\n", 0, start) + 1 : start].lstrip().startswith("|")


# O nome de uma rua não é de quem lá mora: fica inteiro. A morada de uma pessoa corta-se à parte (`_contact_cuts`).
_STREET_NAME = re.compile(
    rf"(?<![\w-])(?:Ruas?|R\.|Avenidas?|Av\.?(?:ª)?|Travessas?|Trav\.?(?:ª)?|Becos?|Largos?|Praças?|Pracetas?|Alamedas?|Calçadas?|Estradas?|Escadas|Escadinhas|Vielas?|Rotundas?|Caminhos?|Bairros?|Pontes?)[ \t]+"
    rf"(?:(?:d[aeo]s?|Dra?\.ª?|Prof\.ª?|Eng\.[ºª]?|D\.|Frei|Padre|Dom)[ \t]+)*(?:{_CAP}|{_UP}|[A-ZÀ-Þ]\.)(?:[ \t]+(?:(?:d[aeo]s?)[ \t]+)?(?:{_CAP}|{_UP}|[A-ZÀ-Þ]\.))*"
)


_GLUED = re.compile(
    rf"(?<![\w/.,-])(?P<number>\d{{4,9}})(?=(?P<name>{_CAP}(?:[ \t]+(?:{_LINK}[ \t]+)?{_CAP})*)|{_CUT_NAME})|(?P<name2>{_CAP})(?P<number2>\d{{5,9}})(?!\w)|(?<={_CUT_NAME})(?P<number3>\d{{4,9}})(?!\w)"
)


def _glued(text: str) -> Iterable[Cut]:
    """«20999Zulmira Xarepe»: o número de um militar colado ao nome."""
    for match in _GLUED.finditer(text):
        name = match["name"] or match["name2"]
        first = name.split()[0] if name else ""
        if first and not (_is_first(first) or _is_surname(first) or _is_rare(first) and " " in name and _CUT_NAME in text):
            continue
        group = next(key for key in ("number", "number2", "number3") if match[key])
        yield Cut(*match.span(group), "número pessoal")
        if name:
            yield Cut(*match.span("name" if match["name"] else "name2"), "nome")


# Num pedido de obras, quem pede é um particular até prova em contrário, conheçam-se ou não os nomes: «em que é requerente Zorniva Xpto Alvar».
_APPLICANT = re.compile(
    rf"\b(?i:requerid[oa]s?\s+(?:por|pel[oa]s?)|requerentes?|interessad[oa]s?|em\s+nome\s+d[eoa]|pertencente\s+a|propriedade\s+d[eoa])\s*:?\s+(?:(?:[oa]s?\s+)?(?:[Ss]r\.?ª?|[Ss]enhora?|Dr\.?ª?|Dra\.|Eng\.[ºª]?|D\.)\s+)?(?P<name>{_PERSON_RUN})"
)
_ENTITY_WORD = re.compile(
    r"(?i)entidade|gestora|constru|imobil|socied|empre|invest|munic|c[âa]mara|junta|companhia|grupo|coop|assoc|funda[çc]|igreja|f[áa]brica|caixa|banco|turis|promo[çct]|\blda|s\.\s?a\b|urban|gest[ãa]o|habita|par[óo]qu|santa casa|miseric|hot[eé]l|ind[úu]str|com[ée]rc|"
    r"agr[íi]col|instituto|minist|universi|centro|clube|f[áa]br|diocese|estado|regi[ãa]o|servi[çc]os|projec?tos|properties|holding|group|supermerc|administra"
)


def _is_service_phone(text: str, start: int, end: int) -> bool:
    """O telefone fixo, ou o 112, numa linha de tabela que não fala de ninguém: «Bombeiros | 291000000»."""
    if not re.fullmatch(r"\s*(?:112|[28]\d{2}\s?\d{3}\s?\d{3})\s*", text[start:end]):
        return False
    line = text[text.rfind("\n", 0, start) + 1 : (text + "\n").index("\n", end)]
    return _CUT_NAME not in line and not any(_looks_like_person(run) for run, _ in _runs(line))


def _is_company(text: str, start: int, end: int) -> bool:
    return bool(obras.COMPANY_AFTER.match(text, end)) or bool(re.search(r"(?:&|\bLda|\bS\.\s?A)", text[start:end]))


def _cuts(text: str, *, forced: bool = False) -> list[Cut]:
    """O que sai do texto (já sem marcação e sem o nome de quem assina)."""
    found = [Cut(start, end, "currículo") for start, end in _cv_sections(text)]
    names: list[tuple[int, int]] = []
    for run, start in _runs(text):
        if _looks_like_person(run) and not _is_parish(text, run, start) and not _is_a_thing(text, start):
            first, last = _trimmed(run)
            if first and _is_a_thing(text, start + first):  # «Prémio Literário Zulmira Xarepe»
                continue
            names.append((start + first, start + last))
    for match in _TITLE.finditer(text):
        words = [word for word in match["name"].split() if not re.fullmatch(_LINK, word)]
        # «Dr.ª Anísia Braga»: depois de um nome que nenhuma lista tem, uma terra é apelido.
        unlisted = (
            len(words) > 1
            and _is_rare(words[0])
            and all(_is_rare(word) or _may_be_surname(word) or word in _ALSO_SURNAMES for word in words[1:])
        )
        if not unlisted and not any(map(_may_be_surname, words)) or re.match(_OFFICE, match["name"]):  # «Sr. Vice-Presidente da Câmara»
            continue
        if (unlisted or not _not_surnames(words)) and not _PLACE_BEFORE.search(text[max(0, match.start() - 120) : match.start()]):
            names.append(match.span("name"))
    names.extend(match.span("name") for match in _LABELLED_NAME.finditer(text) if not _not_surnames(match["name"].split()))
    # A segunda leitura é a da limpeza dos acórdãos (papéis, apelidos ligados, nomes partidos).
    for start, end, name in anon.list_entities(text):
        # «Nome: Ana Costa\nCargo: Presidente»: a palavra da linha de baixo é outro campo.
        if (
            "\n" in text[start:end]
            and (label := re.search(r"\s*\n\s*\S+$", text[start:end]))
            and (re.match(r"\s*:", text[end:]) or not _may_be_surname(name.split()[-1]))
        ):
            end = start + label.start()
            name = text[start:end]
        if len(name.split()) > 1 and not _is_a_thing(text, start) and not _not_surnames(name.split()) and not _is_thing(name):
            names.append((start, end))
    for start, end, kind in _table_cells(text):
        if kind == "nome":
            names.append((start, end))
        elif not _is_service_phone(text, start, end):
            found.append(Cut(start, end, "número pessoal" if kind == "numero" else "dado pessoal"))
    names.extend(_beside_names(text, names))
    names.extend(_inline_lists(text, names))
    names.extend(_surname_first(text))
    if obras._WORKS.search(text):
        names.extend(
            match.span("name")
            for match in _APPLICANT.finditer(text)
            if not _ENTITY_WORD.search(match["name"]) and not _is_a_thing(text, match.start("name"))
        )
    names = [(start, end) for start, end in names if not _is_company(text, start, end)]
    names = [(start, end) for start, end in names if not re.fullmatch(rf"{_FORCES}(?:[ \t-]+[A-Z-]{{2,7}})*", text[start:end])]
    surnames: set[str] = set()
    for start, end in names:
        if courtesy := _AFTER_COURTESY.search(text[max(0, start - 60) : start]):
            start -= len(courtesy["name"])
        # «… Costa de Sá», «… Lopes Vila Franca»: sem vírgula pelo meio, o que vem colado a um nome ainda é o nome.
        while (tail := _MORE_SURNAMES.match(text[end : end + 60])) and _continues_name(tail):
            end += tail.end()
        found.append(Cut(start, end, "nome"))
        surnames.update(
            word
            for word in re.findall(_CAP, text[start:end])[1:]
            if len(word) > 3 and word not in _WORDS and word.lower() not in COMMON_WORDS and word.lower() not in INSTITUTIONAL_WORDS
        )
        before = _NUMBER_BEFORE.search(text[max(0, start - 90) : start])
        if before:
            base = max(0, start - 90)
            found.append(Cut(base + before.start("number"), base + before.end("number"), "número pessoal"))
        short = _SHORT_NUMBER_BEFORE.search(text[max(0, start - 90) : start])
        if short:
            base = max(0, start - 90)
            found.append(Cut(base + short.start("number"), base + short.end("number"), "número pessoal"))
        after = _NUMBER_AFTER.match(text[end : end + 90])
        if after:
            found.append(Cut(end + after.start("number"), end + after.end("number"), "número pessoal"))
        near = re.search(r"[^\n|]{0,120}$", text[max(0, start - 120) : start]).group(0), re.match(r"[^\n|]{0,120}", text[end:]).group(0)
        for offset, piece in zip((start - len(near[0]), end), near, strict=True):
            found.extend(
                Cut(offset + match.start("number"), offset + match.end("number"), "número pessoal")
                for match in _NEARBY_NUMBER.finditer(piece)
            )
        clause = re.match(r"[^\n;»]{0,260}", text[end:]).group(0)
        found.extend(
            Cut(end + match.start("number"), end + len(clause[: match.end("number")].rstrip(" ./-")), "número pessoal")
            for match in _REGISTERED_AFTER_NAME.finditer(clause)
        )
    found.extend(Cut(*match.span("number"), "número pessoal") for match in _LABELLED_NUMBER.finditer(text))
    if _MILITARY_ACT.search(text):
        found.extend(Cut(*match.span(side), "número pessoal") for match in _RECTIFIED_NUMBER.finditer(text) for side in ("wrong", "right"))
    found.extend(
        Cut(match.start("number"), len(text[: match.end("number")].rstrip(" ./-")), "número pessoal")
        for match in _REGISTERED.finditer(text)
    )
    found.extend(Cut(*match.span(match.lastgroup), "número pessoal") for match in _LISTED_NUMBER.finditer(text))
    for match in _SHORT_RANK.finditer(text):
        found.append(Cut(*match.span("number"), "número pessoal"))
        if match["name"]:
            found.append(Cut(*match.span("name"), "nome"))
    for match in _RANK_NUMBER.finditer(text):
        found.append(Cut(*match.span("number" if match["number"] else "after"), "número pessoal"))
    # «a primeiro-tenente Ramos», «o militar Costa», mais abaixo: o apelido também é uma palavra ou uma terra, e pede outra antes que não seja de ligação.
    listed = {
        word
        for start, end in names
        for word in re.findall(_CAP, text[start:end])[1:]
        if word not in surnames and (_may_be_surname(word) or word in _ALSO_SURNAMES)
    }
    if listed:
        for match in re.finditer(
            rf"(?<![\w-])(?P<before>[a-zà-ÿ][\w-]{{4,}})[ \t]+(?P<name>{'|'.join(map(re.escape, sorted(listed)))})(?![\w-])(?![ \t]+[A-ZÀ-Þ])",
            text,
        ):
            if match["before"] not in _NOT_BEFORE_A_NAME and not _PLACE_BEFORE.search(
                text[max(0, match.start("name") - 120) : match.start("name")]
            ):
                found.append(Cut(*match.span("name"), "nome"))
    if surnames:  # «o Sargento Xarepe», mais abaixo
        for match in re.finditer(rf"(?<![\w-])(?:{'|'.join(map(re.escape, sorted(surnames)))})(?![\w-])", text):
            before = text[max(0, match.start() - 120) : match.start()]
            # «freguesia de Vilar», «em Santiago», «Vilar Seco»: o apelido também é uma terra.
            if (
                not _PLACE_BEFORE.search(before)
                and not re.search(r"\b(?:d[aeo]s?|em|n[ao]s?|para|e|a)\s+$|,\s+$", before)
                and not re.match(r"\s+[A-ZÀ-Þ]", text[match.end() :])
            ):
                found.append(Cut(*match.span(), "nome"))
    # O que sobrou colado a um nome já cortado («[nome] Costa»).
    found.extend(Cut(*match.span(2), "nome") for match in _MARK_BEFORE.finditer(text) if _continues_name(match))
    found.extend(_glued(text))
    # O nome de uma rua faz parte da morada, e não se tapa: «residente na Rua Dr. Xarepe Quintela, n.º 13».
    streets = [match.span() for match in _STREET_NAME.finditer(text)]
    found = [cut for cut in found if cut.kind != "nome" or not any(start <= cut.start and cut.end <= end for start, end in streets)]
    shown = _with_names_cut(text, [cut for cut in found if cut.kind == "nome"])
    found.extend(_contact_cuts(shown))
    found.extend(Cut(*cut) for cut in obras.cuts(shown, forced=forced))
    found.extend(_table_people(text))
    found.extend(_around_marks(text))
    return _merged([cut for cut in found if cut.kind != "nome" or not any(start <= cut.start and cut.end <= end for start, end in streets)])


def _with_names_cut(text: str, names: list[Cut]) -> str:
    pieces, last = [], 0
    for cut in _merged(names):
        pieces += [text[last : cut.start], _CUT_NAME * (cut.end - cut.start)]
        last = cut.end
    return "".join([*pieces, text[last:]])


def _merged(cuts: list[Cut]) -> list[Cut]:
    """Sem sobreposições: fica o corte que começa antes, alargado ao que lhe toca."""
    merged: list[Cut] = []
    for cut in sorted(cuts, key=lambda item: (item.start, -item.end)):
        if merged and cut.start < merged[-1].end:
            if cut.end > merged[-1].end:
                last = merged[-1]
                merged[-1] = Cut(last.start, cut.end, last.kind)
            continue
        merged.append(cut)
    return merged


@lru_cache(maxsize=8)  # `leftovers` volta a perguntar pelo texto em que `clean` acabou
def _pending(text: str, forced: bool = False) -> list[Cut]:
    masked = without_office_holders(_masked(text))
    return [cut for cut in _cuts(masked, forced=forced) if re.search(r"\w", masked[cut.start : cut.end])]


def is_private_works(text: str | None) -> bool:
    """O ato é de um loteamento ou de uma obra em nome de um particular: o título e o sumário limpam-se com essa regra (`clean`)."""
    if not text or not obras._WORKS.search(text):
        return False
    masked = without_office_holders(_masked(text))
    return obras.is_private(_with_names_cut(masked, [cut for cut in _cuts(masked) if cut.kind == "nome"]))


def leftovers(text: str, *, private_works: bool = False) -> list[str]:
    """Os tipos do que ainda há para cortar num texto já limpo. Vazio é o normal."""
    return sorted({cut.kind for cut in _pending(text, private_works)})


def clean(text: str | None, *, private_works: bool = False) -> tuple[str, list[str]]:
    """O texto sem os dados de particulares, e o tipo de cada coisa cortada (nunca o que era).

    Repete até não encontrar mais nada: um nome cortado pode deixar à vista outro que estava colado a ele."""
    result, kinds = (text or "").replace("\u00ad", ""), []
    for _ in range(8):
        cuts = _pending(result, private_works)
        if not cuts:
            break
        for cut in reversed(cuts):
            result = result[: cut.start] + _mark(cut.kind, result[cut.start : cut.end]) + result[cut.end :]
        result = _REPEATED_NAME.sub(NOME, result)
        kinds.extend(cut.kind for cut in cuts)
    return result, kinds
