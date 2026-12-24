"""O aviso «Texto original; alterado por …» quando o alterador só cita o diploma (`rag.fontes.alteracoes_so_citadas`)."""

import json
from collections import Counter

import pytest


pytest.importorskip("rag.pesquisa")

from rag import fontes
from rag.pesquisa import Pesquisa

from test_dados import ENCHIMENTO, _construir


LISTA = fontes.RAIZ / "consolidacao" / "auditoria" / fontes.ALTERACOES_POR_PROVA


def _avisos(tmp_path, relacoes):
    caminho = _construir(tmp_path / "i.sqlite", {
        **ENCHIMENTO,
        "pt:dados": ("Lei dos dados", "Proteção de dados pessoais", [
            ("", "25.º", "Dados em jornal oficial", "A publicação de dados pessoais em jornais oficiais obedece à finalidade.", "2019-08-09", None)], relacoes),
    })
    resultados = Pesquisa(caminho).pesquisar("publicação de dados pessoais em jornais oficiais", "2026-11-30", k=5).resultados
    return next(r.avisos for r in resultados if r.documento == "pt:dados")


def test_sem_aviso_quando_o_alterador_so_cita(tmp_path, monkeypatch):
    monkeypatch.setattr(fontes, "alteracoes_so_citadas", lambda: frozenset({("pt:dados", "pt:x")}))
    assert not any(a.startswith("Texto original") for a in _avisos(tmp_path, [("amended_by", "pt:x")]))


def test_outro_alterador_mantem_o_aviso(tmp_path, monkeypatch):
    monkeypatch.setattr(fontes, "alteracoes_so_citadas", lambda: frozenset({("pt:dados", "pt:x")}))
    avisos = _avisos(tmp_path, [("amended_by", "pt:x"), ("amended_by", "pt:z")])
    assert sum(a.startswith("Texto original") for a in avisos) == 1


def test_a_excecao_nao_passa_para_outro_diploma(tmp_path, monkeypatch):
    monkeypatch.setattr(fontes, "alteracoes_so_citadas", lambda: frozenset({("pt:outro", "pt:x")}))
    assert any(a.startswith("Texto original") for a in _avisos(tmp_path, [("amended_by", "pt:x")]))


def test_so_contam_as_linhas_so_cita(tmp_path, monkeypatch):
    (tmp_path / fontes.ALTERACOES_POR_PROVA).write_text(
        "".join(json.dumps({"documento": d, "alterador": "pt:x", "decisao": e}) + "\n" for d, e in (("pt:a", "so_cita"), ("pt:b", "fica"))),
        encoding="utf-8")
    monkeypatch.setattr(fontes, "PASTA_INDICE", tmp_path)
    fontes.alteracoes_so_citadas.cache_clear()
    try:
        assert fontes.so_citado("pt:a", "pt:x")
        assert not fontes.so_citado("pt:b", "pt:x")
    finally:
        fontes.alteracoes_so_citadas.cache_clear()


def test_a_lista_do_repositorio():
    linhas = [json.loads(linha) for linha in LISTA.read_text(encoding="utf-8").splitlines()]
    assert len({r["documento"] for r in linhas}) == 300
    assert len({(r["documento"], r["alterador"]) for r in linhas}) == len(linhas)
    assert Counter(r["decisao"] for r in linhas) == {"so_cita": 70, "fica": 233}
    assert all(r["motivo"] for r in linhas) and all(r["prova"] for r in linhas if r["decisao"] == "so_cita")
    # A decisão é por diploma: nenhum fica com um alterador de cada lado.
    assert all(len({r["decisao"] for r in linhas if r["documento"] == d}) == 1 for d in {r["documento"] for r in linhas})
