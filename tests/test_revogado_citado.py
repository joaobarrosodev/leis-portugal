"""Uma pergunta que cita um artigo revogado encontra esse artigo, e a resposta é que está revogado."""

import sqlite3

import pytest
from rag.pesquisa import Pesquisa
from rag.resposta import responder

from test_coloquial import _Reranker
from test_dados import ENCHIMENTO, _construir


@pytest.fixture
def pesquisa(tmp_path):
    indice = _construir(tmp_path / "i.sqlite", {
        **ENCHIMENTO,
        "pt:t": ("Lei n.º 5/2000", "lei", [
            ("", "1.º", "Participação do sinistro", "O segurado participa o sinistro ao segurador no prazo de oito dias.", "2000-01-01", None),
            ("", "2.º", "", "(Revogado.)", "2000-01-01", None),
            ("", "3.º", "", "(Revogado.)", "2000-01-01", None),
        ], []),
    })
    with sqlite3.connect(indice) as con:
        con.execute("UPDATE documentos SET numero = '5/2000' WHERE id = 'pt:t'")
    return Pesquisa(indice, reranker=_Reranker(), codigos_candidatos=0)


def test_o_artigo_revogado_que_a_pergunta_cita_fica_em_primeiro_e_responde(pesquisa):
    c = pesquisa.pesquisar("Em que prazo participa o segurado o sinistro, segundo o artigo 2.º da Lei n.º 5/2000?", "2026-01-01")
    assert c.resultados[0].chave == "2.º" and c.resultados[0].citado_revogado
    assert any("revogado" in a.lower() for a in c.resultados[0].avisos)
    assert responder(c, limiar=100, usar_llm=False).responde


def test_com_outro_artigo_citado_em_vigor_o_revogado_continua_atras(pesquisa):
    c = pesquisa.pesquisar("O que dizem os artigos 1.º e 2.º da Lei n.º 5/2000 sobre o sinistro?", "2026-01-01")
    assert c.resultados[0].chave == "1.º"
    assert not any(r.citado_revogado for r in c.resultados)
    assert not responder(c, limiar=100, usar_llm=False).responde


def test_sem_citar_o_artigo_o_revogado_nao_passa_a_frente(pesquisa):
    c = pesquisa.pesquisar("Em que prazo participa o segurado o sinistro, segundo a Lei n.º 5/2000?", "2026-01-01")
    assert c.resultados[0].chave == "1.º" and not any(r.citado_revogado for r in c.resultados)
