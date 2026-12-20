"""A medição do fluxo de caso pelo servidor MCP (`avaliacao/casos/pelo_mcp.py`): as mensagens e a junção, sem índice."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

import pytest


RAIZ = Path(__file__).resolve().parents[1]
if not (RAIZ / "avaliacao" / "casos" / "pelo_mcp.py").exists():
    pytest.skip("avaliacao/casos/ não está nesta cópia", allow_module_level=True)
_spec = importlib.util.spec_from_file_location("pelo_mcp", RAIZ / "avaliacao" / "casos" / "pelo_mcp.py")
pelo_mcp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pelo_mcp)  # type: ignore[union-attr]

CASO = {"id": "caso-x-01", "area": "trabalho", "data_referencia": "2026-11-30", "narrativa": "O meu cliente foi despedido.",
        "leis_pensadas": [{"como_cita": "o 351.º do CT"}], "questoes": ["Pode impugnar?", "Até quando?"],
        "resposta": {"artigos_essenciais": [{"documento": "CT", "artigo": "387.º"}, {"documento": "CT", "artigo": "337.º"},
                                             {"documento": "CC", "artigo": "323.º"}]}}


def test_a_mensagem_leva_a_declaracao_a_data_e_o_pedido():
    m = pelo_mcp.mensagem(CASO)
    assert m.startswith("Sou advogado, inscrito na Ordem dos Advogados. Hoje é 2026-11-30.\n\nO meu cliente foi despedido.")
    assert m.endswith("Estou a pensar usar: o 351.º do CT.\n\nPode impugnar? Até quando?")
    assert pelo_mcp.mensagem(CASO, declaracao=False).startswith("Hoje é 2026-11-30.")


def _chamada(nome, argumentos, dados=None, vistos=None, erro=False):
    return {"caso": "caso-x-01", "hora": "2026-12-18T17:00:00", "metodo": "tools/call", "nome": nome, "argumentos": argumentos,
            "segundos": 1.0, "erro": erro, "caracteres": 10, "dados": dados, "vistos": vistos or [], "texto": "…"}


def test_juntar_da_a_forma_dos_juizes_e_conta_o_que_chegou(tmp_path, capsys):
    casos = tmp_path / "casos.jsonl"
    casos.write_text(json.dumps(CASO, ensure_ascii=False) + "\n", encoding="utf-8")
    pasta = tmp_path / "corrida"
    (pasta / "finais").mkdir(parents=True)
    antes = [[1, "CT", "351.º", "CT, art. 351.º"], [2, "CT", "387.º", "CT, art. 387.º"]]
    depois = antes + [[3, "CT", "337.º", "CT, art. 337.º"]]
    linhas = [
        {"caso": "caso-x-01", "hora": "…", "metodo": "initialize", "nome": None, "argumentos": None, "segundos": 0.0},
        _chamada("caso_pesquisar", {"consultas": ["q1", "q2", "q3"], "profissional": True}, antes),
        _chamada("pesquisar", {"pergunta": "interrupção da prescrição"}, vistos=[["CC", "323.º"]]),
        _chamada("caso_completar", {"artigos_dados": [1, 2], "falta": ["q4"], "contas": [{"inicio": "2026-10-31"}]}, depois),
    ]
    (pasta / "registo.jsonl").write_text("".join(json.dumps(l, ensure_ascii=False) + "\n" for l in linhas), encoding="utf-8")
    (pasta / "finais" / "caso-x-01.md").write_text("Questões: pode impugnar [2] e o prazo é de um ano [3]; o [9] não existe.\n", encoding="utf-8")
    assert pelo_mcp.juntar(casos, pasta, tmp_path / "llm", None) == 0
    resumo = json.loads(capsys.readouterr().out)
    assert resumo["seguiram_o_fluxo"] == 1 and resumo["modo_profissional"] == 1 and resumo["completaram"] == 1
    assert (resumo["essenciais"], resumo["essenciais_antes"], resumo["essenciais_depois"], resumo["essenciais_vistos_fora_do_fluxo"]) == (3, 1, 2, 1)
    assert resumo["consultas"] == 3 and resumo["consultas_em_falta"] == 1 and resumo["contas_pedidas"] == 1
    assert resumo["chamadas_por_ferramenta"] == {"caso_completar": 1, "caso_pesquisar": 1, "pesquisar": 1}
    entrada = json.loads((tmp_path / "llm" / "entrada-01.jsonl").read_text(encoding="utf-8"))
    saida = json.loads((tmp_path / "llm" / "saida-01.jsonl").read_text(encoding="utf-8"))
    # a numeração [n] é a da última resposta do fluxo, e só contam as citações de artigos dados
    assert entrada["chaves"] == [["CT", "351.º"], ["CT", "387.º"], ["CT", "337.º"]] and entrada["rotulos"][2] == "CT, art. 337.º"
    assert saida["responde"] is True and saida["citacoes"] == [2, 3] and saida["analise"].startswith("Questões")
    chamadas = json.loads((tmp_path / "llm" / "chamadas-01.jsonl").read_text(encoding="utf-8"))
    assert [c["nome"] for c in chamadas["chamadas"]] == ["caso_pesquisar", "pesquisar", "caso_completar"] and "texto" not in chamadas["chamadas"][0]


def test_juntar_sem_resposta_conta_como_recusa(tmp_path, capsys):
    casos = tmp_path / "casos.jsonl"
    casos.write_text(json.dumps(CASO, ensure_ascii=False) + "\n", encoding="utf-8")
    pasta = tmp_path / "corrida"
    pasta.mkdir()
    (pasta / "registo.jsonl").write_text("", encoding="utf-8")
    pelo_mcp.juntar(casos, pasta, tmp_path / "llm", None)
    resumo = json.loads(capsys.readouterr().out)
    assert resumo["responderam"] == 0 and resumo["seguiram_o_fluxo"] == 0
    saida = json.loads((tmp_path / "llm" / "saida-01.jsonl").read_text(encoding="utf-8"))
    assert saida["responde"] is False and saida["citacoes"] == []
