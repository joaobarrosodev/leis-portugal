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
    c = pesquisa.pesquisar("O que dizem o artigo 1.º e o artigo 2.º da Lei n.º 5/2000 sobre o sinistro?", "2026-01-01")
    assert c.referencias.artigos == ["1.º", "2.º"]
    assert c.resultados[0].chave == "1.º"
    assert not any(r.citado_revogado for r in c.resultados)
    assert not responder(c, limiar=100, usar_llm=False).responde


def test_dois_artigos_citados_e_ambos_revogados(pesquisa):
    c = pesquisa.pesquisar("O que dizem o artigo 2.º e o artigo 3.º da Lei n.º 5/2000 sobre o sinistro?", "2026-01-01")
    assert c.referencias.artigos == ["2.º", "3.º"]
    assert [r.chave for r in c.resultados[:2]] in (["2.º", "3.º"], ["3.º", "2.º"])
    assert all(r.citado_revogado for r in c.resultados[:2])


@pytest.mark.parametrize("artigos", [
    "os artigos 1.º e 2.º", "os arts. 1.º e 2.º", "o artigo 1.º e 2.º", "o artigo 1.º, 2.º", "os artigos 1.º a 2.º", "o artigo 1.º ou o 2.º",
    "o artigo 2.º e seguintes",
    # Nestes só o 2.º, revogado, é lido.
    "o artigo 2 e 1", "o artigo 2 e o 1", "o artigo 2, 1", "o artigo 2, bem como o 1", "o artigo 2.º, bem como o 1.º,", "o art. 2 ou 1",
    "o artigo 2 e seguintes",
])
def test_uma_lista_de_artigos_nao_ativa_a_regra(pesquisa, artigos):
    # O leitor das referências só lê um dos números da lista: o que falta pode estar em vigor.
    c = pesquisa.pesquisar(f"O que dizem {artigos} da Lei n.º 5/2000 sobre o sinistro?", "2026-01-01")
    assert not any(r.citado_revogado for r in c.resultados)
    assert not responder(c, limiar=100, usar_llm=False).responde


@pytest.mark.parametrize("artigo", [
    "o artigo 2", "o art. 2.º", "o artigo 2, n.º 1,", "o artigo 2.º, n.º 1 e 2,", "o artigo 2.º, 1,", "o n.º 1 do artigo 2", "a alínea a) do artigo 2",
])
def test_um_so_artigo_revogado_ativa_a_regra(pesquisa, artigo):
    c = pesquisa.pesquisar(f"O que diz {artigo} da Lei n.º 5/2000 sobre o sinistro?", "2026-01-01")
    assert c.resultados[0].chave == "2.º" and c.resultados[0].citado_revogado


def test_um_artigo_citado_que_nao_existe_nao_ativa_a_regra(pesquisa):
    c = pesquisa.pesquisar("O que dizem o artigo 2.º e o artigo 99.º da Lei n.º 5/2000 sobre o sinistro?", "2026-01-01")
    assert c.referencias.artigos == ["2.º", "99.º"]
    assert not any(r.citado_revogado for r in c.resultados)


def test_sem_citar_o_artigo_o_revogado_nao_passa_a_frente(pesquisa):
    c = pesquisa.pesquisar("Em que prazo participa o segurado o sinistro, segundo a Lei n.º 5/2000?", "2026-01-01")
    assert c.resultados[0].chave == "1.º" and not any(r.citado_revogado for r in c.resultados)
