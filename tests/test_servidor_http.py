"""O servidor MCP por HTTP (`mcp/servidor_http.py`): o protocolo, a API, os limites e o interruptor, sem o índice."""

from __future__ import annotations

import importlib.util
import json
import sys
import threading
import urllib.error
import urllib.request
from pathlib import Path

import pytest


RAIZ = Path(__file__).resolve().parents[1]
if not (RAIZ / "mcp" / "servidor_http.py").exists():
    pytest.skip("mcp/ não está nesta cópia", allow_module_level=True)
sys.path.insert(0, str(RAIZ / "mcp"))
_spec = importlib.util.spec_from_file_location("servidor_http", RAIZ / "mcp" / "servidor_http.py")
sh = importlib.util.module_from_spec(_spec)
sys.modules["servidor_http"] = sh  # o @dataclass procura o módulo aqui
_spec.loader.exec_module(sh)  # type: ignore[union-attr]

MCP = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}


def rpc(metodo, id_=1, **params):
    return json.dumps({"jsonrpc": "2.0", "id": id_, "method": metodo, "params": params}).encode()


def corpo(r):
    return json.loads(r.corpo)


class Relogio:
    def __init__(self):
        self.t = 0.0

    def __call__(self):
        return self.t


def falsas(funcao):
    """As ferramentas do servidor com as mesmas propriedades, mas a pesquisa trocada por `funcao`."""
    f = dict(sh.servidor.FERRAMENTAS)
    _, d, p, r = f["pesquisar"]
    f["pesquisar"] = (funcao, d, p, r)
    return f


def responder_com(ferramentas):
    def responder(pedido):
        params = pedido.get("params") or {}
        dados = ferramentas[params["name"]][0](**(params.get("arguments") or {}))
        return {"jsonrpc": "2.0", "id": pedido["id"], "result": {"content": [{"type": "text", "text": json.dumps(dados)}], "isError": False}}
    return responder


def test_mcp_protocolo_sem_indice():
    s = sh.Servico()
    r = s.tratar("POST", "/mcp", MCP, rpc("initialize", protocolVersion="2025-06-18"))
    assert r.estado == 200 and r.cabecalhos["Content-Type"].startswith("application/json")
    resultado = corpo(r)["result"]
    assert resultado["protocolVersion"] == "2025-06-18" and "advogado" in resultado["instructions"]
    nomes = [t["name"] for t in corpo(s.tratar("POST", "/mcp", MCP, rpc("tools/list", 2)))["result"]["tools"]]
    assert nomes == ["pesquisar", "ler_artigo", "diploma", "relacoes", "contar_prazo", "caso_pesquisar", "caso_completar"]
    assert {"caso_pesquisar", "caso_completar"} <= sh.PESADAS  # leem o índice: esperam pela vez, como `pesquisar`
    prompts = corpo(s.tratar("POST", "/mcp", MCP, rpc("prompts/list", 4)))["result"]["prompts"]
    assert [p["name"] for p in prompts] == ["caso", "caso_profissional"]
    notificacao = json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}).encode()
    assert s.tratar("POST", "/mcp", MCP, notificacao).estado == 202
    r = s.tratar("POST", "/mcp", MCP, rpc("tools/call", 3, name="contar_prazo", arguments={
        "inicio": "2026-10-31", "quantidade": 60, "regime": "civil_em_juizo", "data_referencia": "2026-11-26"}))
    assert json.loads(corpo(r)["result"]["content"][0]["text"])["fim"] == "2027-01-04"


def test_mcp_pedidos_invalidos():
    s = sh.Servico()
    assert corpo(s.tratar("POST", "/mcp", MCP, b"{nada"))["error"]["code"] == -32700
    lote = json.dumps([{"jsonrpc": "2.0", "id": 1, "method": "ping"}]).encode()
    assert s.tratar("POST", "/mcp", MCP, lote).estado == 400
    assert s.tratar("GET", "/mcp", MCP, b"").estado == 405
    assert s.tratar("DELETE", "/mcp", MCP, b"").estado == 405
    r = s.tratar("POST", "/mcp", {**MCP, "MCP-Protocol-Version": "1999-01-01"}, rpc("ping"))
    assert r.estado == 400
    assert s.tratar("POST", "/mcp", {**MCP, "MCP-Protocol-Version": "2025-06-18"}, rpc("ping")).estado == 200
    assert s.tratar("GET", "/nada", {}, b"").estado == 404
    assert s.tratar("POST", "/mcp", MCP, b" " * (s.limites.corpo_bytes + 1)).estado == 413


def test_mcp_origem():
    s = sh.Servico(sh.Limites(origens=("https://exemplo.pt",)))
    assert s.tratar("POST", "/mcp", {**MCP, "Origin": "https://mau.example"}, rpc("ping")).estado == 403
    assert s.tratar("POST", "/mcp", {**MCP, "Origin": "https://exemplo.pt"}, rpc("ping")).estado == 200
    assert s.tratar("POST", "/mcp", MCP, rpc("ping")).estado == 200  # clientes fora do browser não mandam Origin


def test_limite_por_ip():
    relogio = Relogio()
    s = sh.Servico(sh.Limites(pedidos_por_minuto=6, rajada=2), relogio=relogio)
    pedir = lambda ip: s.tratar("POST", "/mcp", MCP, rpc("ping"), ip)  # noqa: E731
    assert pedir("1.1.1.1").estado == 200 and pedir("1.1.1.1").estado == 200
    r = pedir("1.1.1.1")
    assert r.estado == 429 and r.cabecalhos["Retry-After"] == "10"
    assert pedir("2.2.2.2").estado == 200  # outro endereço tem o seu balde
    relogio.t += 10  # 6 por minuto: uma ficha a cada 10 s
    assert pedir("1.1.1.1").estado == 200 and pedir("1.1.1.1").estado == 429


def test_ip_atras_de_proxy():
    cab = {"X-Forwarded-For": "9.9.9.9, 3.3.3.3"}
    assert sh.Servico().ip({k.lower(): v for k, v in cab.items()}, "10.0.0.1") == "10.0.0.1"
    assert sh.Servico(sh.Limites(atras_de_proxy=True)).ip({"x-forwarded-for": "9.9.9.9, 3.3.3.3"}, "10.0.0.1") == "3.3.3.3"


def test_api_sem_indice():
    s = sh.Servico()
    r = s.tratar("GET", "/api/prazo?inicio=2026-10-31&quantidade=60&regime=civil_em_juizo&data_referencia=2026-11-26", {}, b"")
    assert r.estado == 200 and corpo(r)["fim"] == "2027-01-04" and r.cabecalhos["Access-Control-Allow-Origin"] == "*"
    r = s.tratar("POST", "/api/prazo", {}, json.dumps({"inicio": "2026-10-31", "quantidade": 60, "regime": "civil"}).encode())
    assert r.estado == 200
    assert "Faltam" in corpo(s.tratar("GET", "/api/prazo?inicio=2026-10-31", {}, b""))["erro"]
    assert "desconhecidos" in corpo(s.tratar("GET", "/api/prazo?inicio=2026-10-31&quantidade=1&regime=civil&x=1", {}, b""))["erro"]
    assert "inteiros" in corpo(s.tratar("GET", "/api/prazo?inicio=2026-10-31&quantidade=um&regime=civil", {}, b""))["erro"]
    assert s.tratar("GET", "/api/prazo?inicio=31/10/2026&quantidade=1&regime=civil", {}, b"").estado == 400
    assert s.tratar("POST", "/api/prazo", {}, b"[1]").estado == 400
    assert s.tratar("OPTIONS", "/api/pesquisar", {}, b"").estado == 204
    assert s.tratar("PUT", "/api/pesquisar", {}, b"").estado == 405
    assert corpo(s.tratar("GET", "/saude", {}, b""))["estado"] == "ok"


def test_pergunta_longa():
    chamadas = []
    f = falsas(lambda **a: chamadas.append(a) or {"artigos": []})
    s = sh.Servico(sh.Limites(pergunta_caracteres=20), responder=responder_com(f), ferramentas=f)
    assert s.tratar("GET", "/api/pesquisar?pergunta=" + "a" * 21, {}, b"").estado == 400
    r = s.tratar("POST", "/mcp", MCP, rpc("tools/call", name="pesquisar", arguments={"pergunta": "a" * 21}))
    assert corpo(r)["result"]["isError"] is True
    assert s.tratar("GET", "/api/pesquisar?pergunta=despedimento&k=3", {}, b"").estado == 200
    assert chamadas == [{"pergunta": "despedimento", "k": 3}]


def test_erro_interno_da_500_sem_a_pergunta(capsys):
    def falha(**_):
        raise ValueError("pergunta secreta")

    f = falsas(falha)
    r = sh.Servico(responder=responder_com(f), ferramentas=f).tratar("GET", "/api/pesquisar?pergunta=secreta", {}, b"")
    assert r.estado == 500 and "secreta" not in r.corpo.decode()
    assert "secreta" not in capsys.readouterr().err


def test_fila_cheia_da_503():
    solta, dentro = threading.Event(), threading.Event()

    def lenta(**_):
        dentro.set()
        solta.wait(5)
        return {"artigos": []}

    f = falsas(lenta)
    s = sh.Servico(sh.Limites(fila=0), responder=responder_com(f), ferramentas=f)
    primeira = threading.Thread(target=s.tratar, args=("GET", "/api/pesquisar?pergunta=a", {}, b""))
    primeira.start()
    assert dentro.wait(5)
    r = s.tratar("GET", "/api/pesquisar?pergunta=b", {}, b"", "5.5.5.5")
    assert r.estado == 503 and r.cabecalhos["Retry-After"]
    r = s.tratar("POST", "/mcp", MCP, rpc("tools/call", name="pesquisar", arguments={"pergunta": "c"}), "6.6.6.6")
    assert r.estado == 503 and corpo(r)["error"]["code"] == -32000
    solta.set()
    primeira.join(5)
    assert s.tratar("GET", "/api/pesquisar?pergunta=d", {}, b"", "7.7.7.7").estado == 200


def test_interruptor_desligado(monkeypatch, capsys):
    assert not sh.publico("127.0.0.1") and not sh.publico("::1") and not sh.publico("localhost")
    assert sh.publico("0.0.0.0") and sh.publico("") and sh.publico("192.168.1.10") and sh.publico("exemplo.pt")
    monkeypatch.delenv(sh.INTERRUPTOR, raising=False)
    assert sh.main(["--host", "0.0.0.0", "--sem-aquecer"]) == 2
    assert "desligado por omissão" in capsys.readouterr().err


def test_http_de_ponta_a_ponta(capsys):
    """Pelo socket, em 127.0.0.1 numa porta livre; os registos não levam a query (a pergunta)."""
    try:
        http = sh.ThreadingHTTPServer(("127.0.0.1", 0), sh.manipulador(sh.Servico()))
    except PermissionError:
        pytest.skip("sem permissão para escutar numa porta local")
    fio = threading.Thread(target=http.serve_forever, daemon=True)
    fio.start()
    base = f"http://127.0.0.1:{http.server_address[1]}"
    try:
        with pytest.raises(urllib.error.HTTPError) as erro:  # o parâmetro a mais é recusado
            urllib.request.urlopen(base + "/api/prazo?inicio=2026-10-31&quantidade=60&regime=civil_em_juizo&segredo=nao")
        assert erro.value.code == 400
        pedido = urllib.request.Request(base + "/mcp", data=rpc("tools/list"), headers=MCP, method="POST")
        with urllib.request.urlopen(pedido) as resposta:
            assert len(json.loads(resposta.read())["result"]["tools"]) == 7
    finally:
        http.shutdown()
        http.server_close()
    registos = capsys.readouterr().err
    assert "/api/prazo 400" in registos and "segredo" not in registos and "inicio" not in registos


def test_registos_dos_pedidos_mal_formados_sem_ip_nem_pedido(capsys):
    """O `log_error` e o `log_message` da biblioteca escreviam o IP e a linha do pedido; aqui não."""
    classe = sh.manipulador(sh.Servico())
    m = classe.__new__(classe)  # sem socket: só os métodos dos registos
    m.client_address = ("203.0.113.7", 50000)
    m.requestline = "GET /api/pesquisar?q=despedimento+da+Maria HTTP/9.9"
    m.command = None  # como o parse_request deixa um pedido mal formado
    m.log_error("code %d, message %s", 400, "Bad request version ('HTTP/9.9') q=despedimento+da+Maria")
    m.log_message('"%s" %s %s', m.requestline, "400", "-")
    m.log_request(400)
    registos = capsys.readouterr().err
    assert "pedido recusado 400" in registos and " - - 400 " in registos
    assert "203.0.113.7" not in registos and "Maria" not in registos and "despedimento" not in registos


def test_http_pedido_mal_formado_pelo_socket(capsys):
    import socket

    try:
        http = sh.ThreadingHTTPServer(("127.0.0.1", 0), sh.manipulador(sh.Servico()))
    except PermissionError:
        pytest.skip("sem permissão para escutar numa porta local")
    fio = threading.Thread(target=http.serve_forever, daemon=True)
    fio.start()
    try:
        with socket.create_connection(("127.0.0.1", http.server_address[1])) as s:
            s.sendall(b"GET /api/pesquisar?q=segredo HTTP/9.9\r\n\r\n")
            s.recv(1024)
    finally:
        http.shutdown()
        http.server_close()
    registos = capsys.readouterr().err
    assert "segredo" not in registos and "127.0.0.1" not in registos
