"""O servidor MCP (`mcp/servidor.py`): o protocolo sem índice, e as ferramentas no índice quando ele existe."""

from __future__ import annotations

import importlib.util
import json
import os
import sqlite3
from pathlib import Path

import pytest
from rag import caso, referencias
from rag.pesquisa import Consulta, Resultado


RAIZ = Path(__file__).resolve().parents[1]
if not (RAIZ / "mcp" / "servidor.py").exists():
    pytest.skip("mcp/ não está nesta cópia", allow_module_level=True)
_spec = importlib.util.spec_from_file_location("servidor_mcp", RAIZ / "mcp" / "servidor.py")
servidor = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(servidor)  # type: ignore[union-attr]


def chamar(nome, **argumentos):
    r = servidor.responder({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": nome, "arguments": argumentos}})
    return r["result"]["isError"], json.loads(r["result"]["content"][0]["text"])


def chamar_texto(nome, **argumentos):
    """Para as ferramentas do fluxo de caso, que devolvem texto corrido (e um objeto JSON com `erro` quando falham)."""
    r = servidor.responder({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": nome, "arguments": argumentos}})
    return r["result"]["isError"], r["result"]["content"][0]["text"]


def test_protocolo():
    r = servidor.responder({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
    assert r["result"]["protocolVersion"] and r["result"]["capabilities"] == {"tools": {}, "prompts": {}}
    assert "caso_pesquisar" in r["result"]["instructions"] and "advogado ou solicitador" in r["result"]["instructions"]
    assert servidor.responder({"jsonrpc": "2.0", "method": "notifications/initialized"}) is None
    ferramentas = servidor.responder({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})["result"]["tools"]
    assert [t["name"] for t in ferramentas] == ["pesquisar", "ler_artigo", "diploma", "relacoes", "contar_prazo", "caso_pesquisar", "caso_completar"]
    assert all(isinstance(t["description"], str) and t["inputSchema"]["type"] == "object" for t in ferramentas)
    assert servidor.responder({"jsonrpc": "2.0", "id": 3, "method": "nada"})["error"]["code"] == -32601
    assert servidor.responder({"jsonrpc": "2.0", "id": 4, "method": "tools/call", "params": {"name": "nada"}})["error"]["code"] == -32602


def test_contar_prazo_sem_indice():
    erro, dados = chamar("contar_prazo", inicio="2026-10-31", quantidade=60, regime="civil_em_juizo", data_referencia="2026-11-26")
    assert not erro and dados["fim"] == "2027-01-04" and dados["ja_passou"] is False
    erro, dados = chamar("contar_prazo", inicio="31/10/2026", quantidade=60, regime="civil")
    assert erro and "inválida" in dados["erro"]
    erro, dados = chamar("contar_prazo", inicio="2026-10-31")
    assert erro and "Argumentos inválidos" in dados["erro"]


INDICE = Path(os.environ.get("RAG_INDICE", RAIZ / "rag" / "indice")) / "indice.sqlite"


@pytest.mark.skipif(not INDICE.exists(), reason="sem o índice de pesquisa")
def test_ferramentas_no_indice(monkeypatch):
    monkeypatch.setenv("RAG_RERANKER", "0")
    erro, dados = chamar("diploma", referencia="Lei n.º 7/2009")
    assert not erro and dados["diplomas"][0]["id"] == "pt:dre:602073:por"
    erro, dados = chamar("ler_artigo", documento="pt:dre:602073:por", artigo="351.º")
    assert not erro and "justa causa" in dados["redacoes"][0]["texto"].lower()
    erro, dados = chamar("pesquisar", pergunta="prazo para impugnar o despedimento Código do Trabalho", k=3)
    assert not erro and len(dados["artigos"]) == 3


# ---------------------------------------------------------------------- o fluxo de caso, com uma pesquisa falsa


def _r(id_: int, doc: str, chave: str, aviso: str | None = None) -> Resultado:
    return Resultado(id_, doc, doc, "", chave, "", chave, f"{doc}, art. {chave}", f"texto do {chave}", "", None, None,
                     avisos=[aviso] if aviso else [])


class PesquisaFalsa:
    def __init__(self, por_consulta: dict[str, list[Resultado]]):
        self.por_consulta = por_consulta
        self.pedidas: list[str] = []
        self.con = sqlite3.connect(":memory:")
        self.con.execute("CREATE TABLE pedacos (id INTEGER PRIMARY KEY, documento TEXT, chave TEXT)")
        todos = {r.id: r for lista in por_consulta.values() for r in lista}
        self.con.executemany("INSERT INTO pedacos VALUES (?, ?, ?)", [(r.id, r.documento, r.chave) for r in todos.values()])

    def pesquisar(self, pergunta, data, k):
        self.pedidas.append(pergunta)
        return Consulta(pergunta, data, referencias.extrair(pergunta), self.por_consulta.get(pergunta, [])[:k])


@pytest.fixture
def falsa(monkeypatch):
    a, b, c, d, e = (_r(11, "CT", "351.º"), _r(12, "CT", "357.º", "Redação antiga."), _r(13, "CT", "387.º"),
                     _r(14, "CC", "483.º"), _r(15, "CT", "337.º"))
    p = PesquisaFalsa({"o 351.º do Código do Trabalho": [a, d], "q1": [b, a], "q2": [c, b, d], "prazo de prescrição": [b, e, d]})
    monkeypatch.setattr(servidor, "_pesquisa", p)
    return p


def test_as_regras_de_partir_vao_na_descricao_da_ferramenta():
    descricao = next(t for t in servidor.lista_ferramentas() if t["name"] == "caso_pesquisar")["description"]
    assert caso.regras_partir() in descricao and "3 a 6 consultas" in descricao
    assert "entrada-NN" not in descricao and "saida-NN" not in descricao and "Responde só com" not in descricao
    assert "advogado ou solicitador" in descricao and "público" in descricao


def test_caso_pesquisar_e_publico_por_omissao(falsa):
    erro, texto = chamar_texto("caso_pesquisar", consultas=["q1", "q2"], artigos_provaveis=["o 351.º do Código do Trabalho"], data="2026-11-26")
    assert not erro and "modo público" in texto and "Data de referência: 2026-11-26" in texto
    # as regras do modo público, tal como estão no ficheiro, e não as do profissional
    assert caso.regras_analise("publico") in texto and "Fazes de sistema de análise de casos para advogados" not in texto
    assert caso.AVISO_PUBLICO in texto and "proteção jurídica" in texto and caso.AVISO_PROFISSIONAL not in texto
    assert "não se fazem contas de prazos" in texto and "`profissional: true`" in texto  # diz como se chega ao outro modo
    # primeiro o artigo provável, depois o 1.º de cada consulta, o 2.º de cada, …, sem repetidos, com os avisos
    assert "artigos_dados: [11, 12, 13, 14]" in texto
    assert texto.index("[1] CT, art. 351.º") < texto.index("[2] CT, art. 357.º\nAviso: Redação antiga.") < texto.index("[4] CC, art. 483.º")
    assert falsa.pedidas == ["o 351.º do Código do Trabalho", "q1", "q2"]


def test_caso_pesquisar_profissional_so_com_a_declaracao(falsa):
    erro, texto = chamar_texto("caso_pesquisar", consultas=["q1", "q2"], profissional=True, data="2026-11-26")
    assert not erro and "modo profissional" in texto and "modo público" not in texto
    assert caso.regras_analise("profissional") in texto and "Não dás aconselhamento jurídico sobre o caso concreto" not in texto
    assert caso.AVISO_PROFISSIONAL in texto and "`caso_completar`" in texto and "Resultado previsível" in texto
    assert "artigos_dados: [12, 13, 11, 14]" in texto
    # sem um booleano não se adivinha a declaração, e sem consultas não há pesquisa
    erro, dados = chamar("caso_pesquisar", consultas=["q1"], profissional="sim")
    assert erro and "true ou false" in dados["erro"]
    erro, dados = chamar("caso_pesquisar", consultas=[])
    assert erro and "consultas" in dados["erro"]
    erro, dados = chamar("caso_pesquisar", consultas=["q1"], data="26/11/2026")
    assert erro and "AAAA-MM-DD" in dados["erro"]
    erro, dados = chamar("caso_pesquisar", consultas=["nada disto existe"])
    assert erro and "não encontrou" in dados["erro"]


def test_caso_completar_junta_os_artigos_em_falta_e_faz_as_contas(falsa):
    contas = [{"o_que": "impugnar o despedimento", "inicio": "2026-10-31", "quantidade": 60, "unidade": "dias", "regime": "civil_em_juizo",
               "dilacao": 0, "artigo": "CT 387.º"}, {"o_que": "mal posta", "inicio": "31/10/2026", "quantidade": 60, "regime": "civil"}]
    erro, texto = chamar_texto("caso_completar", artigos_dados=[12, 13, 11, 14], falta=["prazo de prescrição"], contas=contas,
                               data="2026-11-26", profissional=True)
    assert not erro and "modo profissional" in texto
    # só entra o artigo que ainda não estava no contexto, numerado a seguir aos 4
    assert "[5] CT, art. 337.º" in texto and "[5] CT, art. 357.º" not in texto and "[6]" not in texto
    assert "artigos_dados: [12, 13, 11, 14, 15]" in texto
    assert "Contas de prazos feitas pelo sistema:" in texto and "termina a 04/01/2027, ainda não passou a 26/11/2026" in texto
    assert "1 conta(s) ficaram por fazer" in texto and "Analisa o caso outra vez" in texto and caso.AVISO_PROFISSIONAL in texto


def test_caso_completar_no_modo_publico_nao_faz_contas(falsa):
    contas = [{"o_que": "impugnar", "inicio": "2026-10-31", "quantidade": 60, "unidade": "dias", "regime": "civil_em_juizo"}]
    erro, texto = chamar_texto("caso_completar", artigos_dados=[11, 12], falta=["prazo de prescrição"], contas=contas, data="2026-11-26")
    assert not erro and "modo público" in texto and "[3] CT, art. 337.º" in texto and "[4] CC, art. 483.º" in texto
    assert "termina a" not in texto and "Contas de prazos feitas pelo sistema" not in texto
    assert "não se fazem contas de prazos" in texto and caso.AVISO_PUBLICO in texto
    # sem artigos novos, diz que não os encontrou
    erro, texto = chamar_texto("caso_completar", artigos_dados=[11, 12, 14, 15], falta=["prazo de prescrição"])
    assert not erro and "não trouxe artigos novos" in texto and "artigos_dados: [11, 12, 14, 15]" in texto
    # a lista tem de ser a que `caso_pesquisar` devolveu
    for mal in ([], [999], ["11"], [True], "11"):
        erro, dados = chamar("caso_completar", artigos_dados=mal, falta=["prazo de prescrição"])
        assert erro and "artigos_dados" in dados["erro"]


def test_prompts():
    r = servidor.responder({"jsonrpc": "2.0", "id": 1, "method": "prompts/list"})["result"]["prompts"]
    assert [p["name"] for p in r] == ["caso", "caso_profissional"]
    assert all(p["arguments"][0]["required"] and p["description"] for p in r)
    assert "declaras que és advogado ou solicitador inscrito" in r[1]["description"]

    def obter(nome, **argumentos):
        return servidor.responder({"jsonrpc": "2.0", "id": 2, "method": "prompts/get", "params": {"name": nome, "arguments": argumentos}})

    m = obter("caso_profissional", pedido="O meu cliente foi despedido.", data="2026-11-26")["result"]["messages"]
    texto = m[0]["content"]["text"]
    assert m[0]["role"] == "user" and m[0]["content"]["type"] == "text"
    assert "`profissional: true`" in texto and '`data: "2026-11-26"`' in texto and caso.regras_partir() in texto
    assert texto.endswith("Pedido do advogado:\nO meu cliente foi despedido.")
    publico = obter("caso", situacao="Fui despedido.")["result"]["messages"][0]["content"]["text"]
    assert "`profissional: true`" not in publico and "modo público" in publico and "sem a aplicar ao meu caso" in publico
    assert caso.regras_partir() in publico and publico.endswith("Situação descrita:\nFui despedido.")
    assert obter("caso_profissional")["error"]["code"] == -32602
    assert obter("caso_profissional", pedido="  ")["error"]["code"] == -32602
    assert obter("nada", pedido="x")["error"]["code"] == -32602
