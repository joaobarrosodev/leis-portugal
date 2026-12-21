"""Perguntas que pedem duas coisas: as partes, para o reranker procurar o artigo de cada uma.

Numa pergunta composta («em que prazo responde o arrendatário, e que limites definem a microempresa?»)
as duas respostas estão muitas vezes em artigos diferentes. O reranker lê a pergunta inteira e dá a nota
mais alta ao artigo de uma das partes; o da outra fica muitas vezes abaixo do 3.º lugar, e a aplicação
sem IA só mostra três. Com as partes, a pesquisa garante que o melhor artigo de cada parte fica logo a
seguir ao primeiro (`rag.pesquisa.Pesquisa.pesquisar`).

A divisão é por regras, sem LLM: dois pontos de interrogação, ou «, e» / «e» seguido de uma palavra de
pergunta («e de quanto tempo…», «e com que coima…», «e o que…»). Cada parte precisa de pelo menos
`TERMOS_MINIMOS` termos com conteúdo; senão a pergunta fica inteira.
"""

from __future__ import annotations

import re

from rag.texto import termos


TERMOS_MINIMOS = 3
MAXIMO_PARTES = 3

_INTERROGATIVA = r"(?:que|qual|quais|quant[oa]s?|quando|como|onde|quem|porque|porquê)"
_PREPOSICAO = r"(?:em|com|de|a|até|por|para|sob|desde|durante|no|na|nos|nas)"
# «, e de quanto tempo», «e com que coima», «e o que», «e quem»; também «E que…» depois de «?».
# «que» sozinho só depois de vírgula: «, e que limites…» é pergunta, «cujo curso… e que opte» não.
_JUNCAO = re.compile(
    rf"(?:,\s+e\s+(?=(?:{_PREPOSICAO}\s+)?(?:o\s+|a\s+)?{_INTERROGATIVA}\b)"
    rf"|\s+e\s+(?=(?:{_PREPOSICAO}\s+(?:o\s+|a\s+)?{_INTERROGATIVA}|(?:o\s+|a\s+)?(?!que\b){_INTERROGATIVA})\b))",
    re.IGNORECASE,
)
_FIM_DE_PERGUNTA = re.compile(r"\?\s+(?=\S)")


def partes(pergunta: str) -> list[str]:
    """As partes de uma pergunta composta, ou [] se não se divide (uma parte só, ou partes curtas demais)."""
    pedacos: list[str] = []
    for frase in _FIM_DE_PERGUNTA.split(pergunta.strip()):
        pedacos += [p for p in _JUNCAO.split(frase) if p.strip()]
    pedacos = [re.sub(r"^\s*e\s+", "", p.strip(" ,;?"), flags=re.IGNORECASE) for p in pedacos]
    pedacos = [p for p in pedacos if p]
    if len(pedacos) < 2 or len(pedacos) > MAXIMO_PARTES:
        return []
    # «como e em que prazo são pagas»: a primeira parte acaba numa palavra de pergunta sem conteúdo, não se divide.
    if any(len(termos(p)) < TERMOS_MINIMOS or len(termos(p.rsplit(",", 1)[-1])) < TERMOS_MINIMOS for p in pedacos):
        return []
    return pedacos
