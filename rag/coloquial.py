"""Perguntas como as escreve quem não é jurista: abreviaturas e palavras do dia a dia.

Duas coisas, sem LLM (com LLM a pergunta já se reescreve em consulta jurídica, `rag.reescrita`):

- `normalizar`: desfaz as abreviaturas de mensagem («qd», «q», «d», «pq», «qts»…). A pergunta
  normalizada é a que o BM25, a pesquisa semântica e o reranker leem.
- `termos_juridicos`: as palavras da lei que correspondem às do dia a dia («patrão» → empregador,
  «pôr na rua» → despedimento, «às prestações» → pagamento em prestações). Juntam-se só à consulta do
  BM25 e da pesquisa semântica, para trazer o artigo aos candidatos; o reranker continua a ler a
  pergunta (normalizada) e não estas palavras, por isso a nota do «não sei» não muda por causa delas.

O léxico (`rag/termos-coloquiais.tsv`) está escrito a partir do vocabulário geral de quem pergunta, por temas, e não pergunta a
pergunta: medir sempre nas perguntas que não serviram para o escrever (`rag/README.md`).
"""

from __future__ import annotations

import re
from pathlib import Path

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

# Expressão do dia a dia → termos da lei, por temas, em `rag/termos-coloquiais.tsv` (as regras de como
# se escreve estão no cabeçalho do ficheiro).
FICHEIRO_LEXICO = Path(__file__).resolve().parent / "termos-coloquiais.tsv"


def ler_lexico(caminho: Path = FICHEIRO_LEXICO) -> tuple[tuple[str, str], ...]:
    """As linhas «expressão<TAB>termos» do ficheiro, sem comentários nem linhas vazias."""
    linhas = []
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        if linha.strip() and not linha.startswith("#"):
            expressao, juridico = linha.split("\t")
            linhas.append((expressao.strip(), juridico.strip()))
    return tuple(linhas)

_PALAVRA = re.compile(r"\w+", re.UNICODE)
_SEQUENCIAS: list[tuple[tuple[str, ...], str]] | None = None


def _radicais(texto: str) -> list[str]:
    return [radical(p) for p in _PALAVRA.findall(texto.lower()) if p]


def _sequencias() -> list[tuple[tuple[str, ...], str]]:
    global _SEQUENCIAS
    if _SEQUENCIAS is None:
        _SEQUENCIAS = [(tuple(_radicais(expressao)), juridico) for expressao, juridico in ler_lexico()]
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
