"""`consolidacao/llm.py --executar`: uma resposta que não serve fica registada e não para os outros pedidos."""

import importlib.util
import json
import sys
from pathlib import Path
from types import SimpleNamespace as Obj

import pytest


PASTA = Path(__file__).resolve().parents[1] / "consolidacao"


@pytest.fixture
def llm(monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(PASTA))
    spec = importlib.util.spec_from_file_location("consolidacao_llm", PASTA / "llm.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    monkeypatch.setattr(modulo, "SAIDA", tmp_path / "llm")
    monkeypatch.setattr(modulo, "pedido", lambda d, s: d["id"])
    monkeypatch.setattr(modulo, "verificar_resposta", lambda *a: [])
    return modulo


def test_respostas_que_nao_servem_ficam_registadas(monkeypatch, llm):
    bom = json.dumps({"artigos": [], "nao_aplicavel": "x"})
    respostas = {
        "esquema": ("schema_enforcement_failed", '{"artigos": ['),
        "vazia": ("end_turn", ""),
        "cortada": ("max_tokens", '{"art'),
        "boa": ("end_turn", bom),
    }

    def create(**pedido):
        motivo, texto = respostas[pedido["messages"][0]["content"]]
        conteudo = [Obj(type="thinking", thinking="")] + ([Obj(type="text", text=texto)] if texto else [])
        return Obj(stop_reason=motivo, content=conteudo, model=pedido["model"], _request_id="r", usage=Obj(input_tokens=1, output_tokens=1))

    cliente = Obj(beta=Obj(messages=Obj(create=create)))
    monkeypatch.setitem(sys.modules, "anthropic", Obj(Anthropic=lambda: cliente))
    uso = llm.executar([{"id": i} for i in respostas], {i: {} for i in respostas}, llm.MODELO)
    lidas = {i: json.loads((llm.SAIDA / f"{i}.json").read_text(encoding="utf-8")) for i in respostas}
    assert uso["pedidos"] == 4
    assert "schema_enforcement_failed" in lidas["esquema"]["erro"]
    assert "sem JSON" in lidas["vazia"]["erro"] and "max_tokens" in lidas["cortada"]["erro"]
    assert "erro" not in lidas["boa"] and lidas["boa"]["modelo"] == "claude-opus-5-6"
