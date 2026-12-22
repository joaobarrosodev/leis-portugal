"""`avaliacao/jurisprudencia`: o conjunto não leva dados de pessoas e as contas são as que o README diz."""

from __future__ import annotations

import copy
import importlib.util
import json
from pathlib import Path

import pytest


PASTA = Path(__file__).resolve().parents[1] / "avaliacao" / "jurisprudencia"
_spec = importlib.util.spec_from_file_location("medir_jurisprudencia", PASTA / "medir.py")
medir = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(medir)

A, B, C = (f"pt:dgsi:jstj:{letra * 32}" for letra in "ABC")
PERGUNTA = {"id": "jur-1", "tipo": "orientacao", "acordaos": [{"id": A, "no_dr": "pt:dre:1:por"}, {"id": B}]}


@pytest.fixture
def conjunto():
    return medir.ler(medir.PERGUNTAS)


def _gravar(caminho: Path, linhas: list[dict]) -> Path:
    caminho.write_text("".join(json.dumps(x) + "\n" for x in linhas), encoding="utf-8")
    return caminho


def test_o_conjunto_nao_tem_erros(conjunto):
    assert medir.erros(conjunto) == []


@pytest.mark.parametrize("texto", ["AA pediu", "ligar 912 345 678", "alguem@example.org", "o carro 12-AB-34"])
def test_dados_de_pessoas_sao_erro(conjunto, texto):
    p = copy.deepcopy(conjunto[0])
    p["resposta"] += " " + texto
    assert medir.erros([p])


def test_o_acordao_nao_leva_mais_campos(conjunto):
    p = copy.deepcopy(conjunto[0])
    p["acordaos"][0]["sumario"] = "texto"
    assert any("sumario" in e for e in medir.erros([p]))


def test_o_acordao_conta_pelo_id_da_dgsi_ou_do_dr():
    x = medir.pontuar(PERGUNTA, [C, "pt:dre:1:por"], {})
    assert (x["posicao"], x["achados_10"], x["esperados"]) == (2, 1, 2)
    # O mesmo acórdão pelas duas fontes conta uma vez.
    assert medir.pontuar(PERGUNTA, [A, "pt:dre:1:por"], {})["achados_10"] == 1
    assert medir.pontuar(PERGUNTA, [C], {})["posicao"] is None


def test_fora_da_lista_so_conta_com_os_dois_juizes(tmp_path):
    a = _gravar(tmp_path / "a", [{"id": "jur-1", "acordao": C, "serve": True}])
    b = _gravar(tmp_path / "b", [{"id": "jur-1", "acordao": C, "serve": False}])
    assert not medir.ler_julgados([a, b])
    assert medir.pontuar(PERGUNTA, [C], medir.ler_julgados([a, a]))["posicao"] == 1


def test_pergunta_em_falta_para_a_medicao():
    with pytest.raises(SystemExit, match="em falta jur-2"):
        medir.por_id([{"id": "jur-1"}], "x", {"jur-1", "jur-2"})


def test_juizes():
    ps = [{"id": str(i), "tipo": "orientacao"} for i in range(4)]
    a = {str(i): {"veredicto": "certa"} for i in range(4)}
    b = {"0": {"veredicto": "certa"}, "1": {"veredicto": "parcial"}, "2": {"veredicto": "errada"},
         "3": {"veredicto": "certa", "acordao_inventado": True}}
    r = medir.juntar_juizes(ps, a, b)["total"]
    assert (r["certa"], r["parcial"], r["errada"], r["acordao_inventado"]) == (1, 1, 2, 1)


def test_estatisticas():
    assert medir.mcnemar(0, 0) == 1.0
    assert medir.mcnemar(6, 0) == pytest.approx(0.03125)
    baixo, alto = medir.wilson(5, 10)
    assert baixo == pytest.approx(23.7, abs=0.1) and alto == pytest.approx(76.3, abs=0.1)


def test_comparar_duas_corridas(tmp_path, conjunto, capsys):
    vazia = _gravar(tmp_path / "antes", [{"id": p["id"], "acordaos": []} for p in conjunto])
    cheia = _gravar(tmp_path / "depois", [{"id": p["id"], "acordaos": [a["id"] for a in p["acordaos"]]} for p in conjunto])
    assert medir.main(["pesquisa", "--respostas", str(cheia), "--antes", str(vazia)]) == 0
    n = sum(bool(p["acordaos"]) for p in conjunto)
    assert f"@10: {n} ganhos, 0 perdas" in capsys.readouterr().out


def test_cobertura_da_recolha(tmp_path, conjunto, capsys):
    primeiro = conjunto[0]["acordaos"][0]["id"]
    _gravar(tmp_path / "jstj.jsonl", [{"id": primeiro, "texto": "…"}])
    assert medir.main(["cobertura", "--recolha", str(tmp_path)]) == 0
    assert capsys.readouterr().out.startswith("1 de ")
