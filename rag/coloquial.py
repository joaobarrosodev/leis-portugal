"""Perguntas como as escreve quem não é jurista: abreviaturas e palavras do dia a dia.

Duas coisas, sem LLM (com LLM a pergunta já se reescreve em consulta jurídica, `rag.reescrita`):

- `normalizar`: desfaz as abreviaturas de mensagem («qd», «q», «d», «pq», «qts»…). A pergunta
  normalizada é a que o BM25, a pesquisa semântica e o reranker leem.
- `termos_juridicos`: as palavras da lei que correspondem às do dia a dia («patrão» → empregador,
  «pôr na rua» → despedimento, «às prestações» → pagamento em prestações). Juntam-se só à consulta do
  BM25 e da pesquisa semântica, para trazer o artigo aos candidatos; o reranker continua a ler a
  pergunta (normalizada) e não estas palavras, por isso a nota do «não sei» não muda por causa delas.

O léxico está escrito a partir do vocabulário geral de quem pergunta, por temas, e não pergunta a
pergunta: medir sempre nas perguntas que não serviram para o escrever (`rag/README.md`).
"""

from __future__ import annotations

import re

from rag.texto import radical, termos


# Abreviaturas de mensagem → palavra. Só as que não têm outro sentido numa pergunta sobre a lei.
ABREVIATURAS = {
    "d": "de", "q": "que", "k": "que", "n": "não", "nao": "não", "ñ": "não",
    "pq": "porque", "pk": "porque", "xq": "porque", "porq": "porque",
    "qd": "quando", "qdo": "quando", "qnd": "quando", "qto": "quanto", "qt": "quanto", "qts": "quantos",
    "qtos": "quantos", "qtas": "quantas", "qtt": "quantidade",
    "mt": "muito", "mto": "muito", "mts": "muitos", "mta": "muita", "mtas": "muitas",
    "tb": "também", "tmb": "também", "tbm": "também", "pra": "para", "pro": "para o", 
    "ha": "há", "ate": "até", "alem": "além", "entao": "então", "ja": "já", "so": "só", "msm": "mesmo",
    "hj": "hoje", "td": "tudo", "tds": "todos", "cm": "como", "oq": "o que", "nd": "nada", "ngm": "ninguém",
    "dps": "depois", "vc": "você", "cmg": "comigo", "tou": "estou", "ta": "está", "tao": "tão",
    "vcs": "vocês", "qq": "qualquer", "qlq": "qualquer", "obg": "obrigado", "sff": "se faz favor",
    "1a": "primeira", "1o": "primeiro", "2a": "segunda", "2o": "segundo", "3a": "terceira",
    "pt": "Portugal", "ss": "Segurança Social", "at": "Autoridade Tributária",
}

# Siglas que o texto da lei escreve por extenso.
SIGLAS = {
    "ipss": "instituição particular de solidariedade social",
    "sns": "Serviço Nacional de Saúde",
    "imi": "imposto municipal sobre imóveis",
    "imt": "imposto municipal sobre as transmissões onerosas de imóveis",
    "iuc": "imposto único de circulação",
    "irs": "imposto sobre o rendimento das pessoas singulares",
    "irc": "imposto sobre o rendimento das pessoas coletivas",
    "iva": "imposto sobre o valor acrescentado",
    "ivg": "interrupção voluntária da gravidez",
    "ifici": "incentivo fiscal à investigação científica e inovação",
    "nrau": "novo regime do arrendamento urbano",
    "gnr": "Guarda Nacional Republicana autoridade",
    "psp": "Polícia de Segurança Pública autoridade",
    "rgpd": "regulamento geral sobre a proteção de dados",
    "iefp": "Instituto do Emprego e Formação Profissional",
    "act": "Autoridade para as Condições do Trabalho",
}

# Expressão do dia a dia → termos da lei. A expressão casa pelos radicais (`rag.texto.radical`), por
# isso «patrões», «patroa» e «patrão» são a mesma; várias palavras casam seguidas e pela ordem.
LEXICO: tuple[tuple[str, str], ...] = (
    # trabalho
    ("patrão", "empregador entidade empregadora"),
    ("patroa", "empregador entidade empregadora"),
    ("chefe", "empregador"),
    ("empresa onde trabalho", "empregador"),
    ("pôr na rua", "despedimento"),
    ("pôs na rua", "despedimento"),
    ("pôs-me na rua", "despedimento"),
    ("pôr-me na rua", "despedimento"),
    ("puseram-me na rua", "despedimento"),
    ("mandar embora", "despedimento"),
    ("mandou embora", "despedimento"),
    ("despedir", "despedimento"),
    ("despediu", "despedimento"),
    ("despedir-me", "denúncia do contrato pelo trabalhador"),
    ("demitir", "denúncia do contrato pelo trabalhador resolução"),
    ("ordenado", "retribuição"),
    ("salário", "retribuição"),
    ("vencimento", "retribuição"),
    ("horas extra", "trabalho suplementar"),
    ("horas extraordinárias", "trabalho suplementar"),
    ("trabalho de noite", "trabalho noturno"),
    ("trabalhar de noite", "trabalho noturno"),
    ("por turnos", "trabalho por turnos"),
    ("contrato a prazo", "contrato de trabalho a termo"),
    ("contrato a termo", "contrato de trabalho a termo"),
    ("faltar", "faltas falta justificada"),
    ("faltas", "falta justificada injustificada"),
    ("baixa", "incapacidade temporária doença subsídio de doença"),
    ("casar", "casamento"),
    ("vou casar", "casamento faltas justificadas"),
    ("funeral", "falecimento faltas"),
    ("morreu", "falecimento"),
    ("bebé", "filho nascimento"),
    ("grávida", "trabalhadora grávida gravidez"),
    ("recém-parida", "trabalhadora puérpera parto"),
    ("amamentar", "amamentação aleitação"),
    ("ficar em casa com", "licença"),
    ("trabalho em casa", "teletrabalho"),
    ("trabalhar em casa", "teletrabalho"),
    ("trabalhar a partir de casa", "teletrabalho"),
    ("câmara ligada", "teletrabalho controlo à distância meios de vigilância"),
    ("férias aos bocados", "férias gozo interpolado"),
    ("aos bocados", "interpolado"),
    ("estudar", "trabalhador-estudante"),
    ("trabalha e estuda", "trabalhador-estudante"),
    ("aponta as horas", "registo dos tempos de trabalho"),
    ("registo das horas", "registo dos tempos de trabalho"),
    ("recibos verdes", "trabalhador independente"),
    ("por conta própria", "trabalhador independente"),
    ("fundo de desemprego", "subsídio de desemprego"),
    ("estágio", "estágio profissional"),
    ("sindicato", "associação sindical"),
    # reforma e segurança social
    ("reformar", "pensão de velhice antecipação reforma"),
    ("reforma", "pensão de velhice"),
    ("reformado", "pensionista pensão de velhice"),
    ("descontos", "carreira contributiva contribuições"),
    ("anos de descontos", "carreira contributiva"),
    ("trato da minha", "cuidador informal"),
    ("cuido", "cuidador informal pessoa cuidada"),
    ("cuidar", "cuidador informal"),
    ("abono", "abono de família prestações familiares"),
    ("rsi", "rendimento social de inserção"),
    # impostos
    ("finanças", "administração tributária autoridade tributária"),
    ("fisco", "administração tributária"),
    ("às prestações", "pagamento em prestações"),
    ("devolvem", "reembolso"),
    ("devolver o dinheiro", "reembolso restituição"),
    ("devem a mim", "compensação crédito"),
    ("descontar uma coisa na outra", "compensação de dívidas"),
    ("acerto de contas", "compensação"),
    ("passar a fatura", "emissão da fatura obrigação de faturação"),
    ("passar fatura", "emissão da fatura"),
    ("papéis", "documentos declaração"),
    ("cobrar iva", "isenção liquidação do imposto"),
    ("cobra iva", "isenção liquidação do imposto"),
    ("três em três meses", "trimestral periodicidade"),
    ("todos os meses", "mensal periodicidade"),
    ("conta num banco lá fora", "contas no estrangeiro instituição financeira não residente"),
    ("lá fora", "estrangeiro"),
    ("herança", "sucessão por morte transmissão gratuita imposto do selo participação"),
    ("herdar", "sucessão herança"),
    ("herdeiros", "herdeiros sucessíveis"),
    ("doação", "transmissão gratuita"),
    ("avaliam uma casa", "avaliação de prédios urbanos"),
    ("avaliação da casa", "avaliação de prédios urbanos"),
    ("idade do prédio", "coeficiente de vetustez"),
    ("idade da casa", "coeficiente de vetustez"),
    ("pelo uso", "usucapião"),
    ("uso há muitos anos", "usucapião"),
    ("multa das finanças", "coima contraordenação tributária"),
    # casa
    ("casa alugada", "arrendamento arrendatário locado"),
    ("alugar", "arrendamento locação"),
    ("aluguei", "arrendamento"),
    ("alugo", "arrendamento senhorio"),
    ("aluguer", "arrendamento renda"),
    ("inquilino", "arrendatário"),
    ("dono da casa", "senhorio"),
    ("contrato de casa", "contrato de arrendamento"),
    ("de boca", "forma escrita"),
    ("em papel", "forma escrita"),
    ("acabar com o contrato", "denúncia oposição à renovação cessação"),
    ("sair de casa", "desocupação entrega do locado"),
    ("pôr fora de casa", "despejo"),
    ("obras grandes", "obras de remodelação ou restauro profundos"),
    ("condomínio", "condomínio propriedade horizontal"),
    ("ajuda para a renda", "apoio financeiro ao arrendamento"),
    # estrada
    ("multa", "coima contraordenação"),
    ("multas de trânsito", "contraordenações rodoviárias coima"),
    ("carta de condução", "título de condução"),
    ("carro", "veículo automóvel"),
    ("mota", "motociclo"),
    ("polícia mandou-me parar", "fiscalização agente de autoridade"),
    ("mandou-me parar", "fiscalização"),
    ("beber", "álcool"),
    ("bêbado", "influência de álcool"),
    ("reincidente", "reincidência"),
    ("já não tem volta", "decisão definitiva"),
    # família
    ("divorciar", "divórcio"),
    ("separar", "divórcio separação"),
    ("guarda dos filhos", "responsabilidades parentais"),
    ("pensão de alimentos", "alimentos"),
    ("mesada", "alimentos"),
    # saúde
    ("operação", "cirurgia tempos máximos de resposta garantidos"),
    ("tempo que me prometeram", "tempos máximos de resposta garantidos"),
    ("queixo", "reclamação"),
    ("queixar", "reclamação"),
    ("queixa", "reclamação queixa"),
    ("médico de família", "cuidados de saúde primários"),
    ("centro de saúde", "cuidados de saúde primários"),
    ("taxas moderadoras", "taxas moderadoras isenção"),
    ("interromper a gravidez", "interrupção voluntária da gravidez"),
    ("abortar", "interrupção voluntária da gravidez"),
    ("decida por mim os tratamentos", "procurador de cuidados de saúde diretivas antecipadas de vontade"),
    ("testamento vital", "diretivas antecipadas de vontade"),
    ("atestado multiuso", "atestado médico de incapacidade multiuso"),
    ("multiuso", "atestado médico de incapacidade multiuso"),
    ("deficiência", "pessoa com deficiência"),
    # justiça e outros
    ("advogado", "mandatário"),
    ("processar", "ação judicial"),
    ("queixa na polícia", "queixa crime denúncia"),
    ("roubaram", "furto roubo"),
    ("bateu", "ofensa à integridade física"),
    ("ameaçou", "ameaça"),
    ("julgado de paz", "julgados de paz"),
    ("comprei", "compra e venda consumidor"),
    ("garantia", "garantia de bens de consumo"),
    ("lojinha", "sujeito passivo comerciante"),
    ("devo dinheiro", "dívida devedor"),
    ("emprestei", "mútuo empréstimo"),
    ("empréstimo", "mútuo crédito"),
)

_PALAVRA = re.compile(r"\w+", re.UNICODE)
_SEQUENCIAS: list[tuple[tuple[str, ...], str]] | None = None


def _radicais(texto: str) -> list[str]:
    return [radical(p) for p in _PALAVRA.findall(texto.lower()) if p]


def _sequencias() -> list[tuple[tuple[str, ...], str]]:
    global _SEQUENCIAS
    if _SEQUENCIAS is None:
        _SEQUENCIAS = [(tuple(_radicais(expressao)), juridico) for expressao, juridico in LEXICO]
    return _SEQUENCIAS


def normalizar(pergunta: str) -> str:
    """A pergunta com as abreviaturas de mensagem desfeitas («qd tenho d pagar» → «quando tenho de pagar»).

    Só muda palavras inteiras em minúsculas, como se escrevem nas mensagens: «D.» ou «N.º» ficam."""

    def troca(m: re.Match) -> str:
        palavra = m.group(0)
        if palavra != palavra.lower():
            return palavra
        if palavra == "n" and re.match(r"\s*\d", m.string[m.end():]):
            return palavra  # «n 3»: o número, não «não»
        return ABREVIATURAS.get(palavra, palavra)

    return re.sub(r"(?<![\w.º/(-])[\wñ]+(?![\w.º/)-])", troca, pergunta)


def termos_juridicos(pergunta: str) -> str:
    """Os termos da lei para as expressões do dia a dia e as siglas da pergunta, sem repetir, ou ''."""
    radicais = _radicais(pergunta)
    palavras = {p.lower() for p in _PALAVRA.findall(pergunta)}
    extra: list[str] = []
    for sigla, extenso in SIGLAS.items():
        if sigla in palavras:
            extra.append(extenso)
    for sequencia, juridico in _sequencias():
        n = len(sequencia)
        if n and any(tuple(radicais[i:i + n]) == sequencia for i in range(len(radicais) - n + 1)):
            extra.append(juridico)
    # Sem repetir termos que a pergunta já tem ou que outra expressão já juntou.
    vistos = set(termos(pergunta))
    saida: list[str] = []
    for frase in extra:
        novos = [t for t in termos(frase) if t not in vistos]
        if novos:
            vistos.update(novos)
            saida.append(frase)
    return " ".join(saida)
