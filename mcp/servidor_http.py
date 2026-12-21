"""O servidor MCP do leis-portugal por HTTP, mais uma API de pesquisa: protótipo, desligado por omissão.

Preparado a 01/12/2026 para a decisão sobre usar o leis-portugal sem instalar nada (`reports/usar-sem-instalar.md`).
**Não está ligado em lado nenhum.** Por omissão só escuta em 127.0.0.1, para testes na própria máquina. Para escutar
noutro endereço (um alojamento público) é preciso `LEIS_PORTUGAL_HTTP_PUBLICO=1`, e ligá-lo é uma decisão do João
que está no `PENDENTE.md`.

    RAG_INDICE=~/leis-portugal-indice python mcp/servidor_http.py --porta 8765

O que serve:
- `POST /mcp`: o transporte Streamable HTTP do MCP (2025-06-18), sem sessões e sem SSE: cada pedido JSON-RPC tem
  a resposta em `application/json`. As ferramentas e as instruções são as do servidor local (`mcp/servidor.py`).
- `GET|POST /api/pesquisar`, `/api/artigo`, `/api/diploma`, `/api/relacoes`, `/api/prazo`: as mesmas ferramentas
  numa API REST de leitura, sem chave, com CORS aberto (dados públicos, sem credenciais). O `POST` com JSON é
  preferível ao `GET`, porque a pergunta no endereço fica nos registos dos intermediários.
- `GET /saude`: o estado e a versão do índice.

Proteções: um limite de pedidos por endereço IP (balde de fichas), uma fila curta para a pesquisa (que corre uma de
cada vez, porque o reranker usa os fios todos) com 503 quando enche, o tamanho máximo do corpo e da pergunta, e a
validação do `Origin` no `/mcp` (contra o DNS rebinding, como o MCP exige). O servidor não regista as perguntas: os
registos levam o método, o caminho sem a query, o estado e o tempo (princípio 6 do `COMO-DECIDIMOS.md`).
"""

from __future__ import annotations

import argparse
import ipaddress
import json
import os
import sys
import threading
import time
from dataclasses import dataclass, field
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qsl, urlsplit


PASTA = Path(__file__).resolve().parent
if str(PASTA) not in sys.path:
    sys.path.insert(0, str(PASTA))

import servidor  # noqa: E402  (mcp/servidor.py: as ferramentas, as instruções e o JSON-RPC)


INTERRUPTOR = "LEIS_PORTUGAL_HTTP_PUBLICO"
VERSOES_PROTOCOLO = {"2025-03-26", "2025-06-18", "2025-11-25"}
# Rotas da API REST → ferramenta do servidor MCP e os parâmetros inteiros.
ROTAS_API = {
    "/api/pesquisar": ("pesquisar", {"k"}),
    "/api/artigo": ("ler_artigo", set()),
    "/api/diploma": ("diploma", {"limite"}),
    "/api/relacoes": ("relacoes", {"limite"}),
    "/api/prazo": ("contar_prazo", {"quantidade", "dilacao"}),
}
PESADAS = {"pesquisar", "ler_artigo", "diploma", "relacoes", "caso_pesquisar", "caso_completar"}  # as que leem o índice: uma de cada vez
CORS = {"Access-Control-Allow-Origin": "*", "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type", "Access-Control-Max-Age": "86400"}


@dataclass
class Limites:
    pedidos_por_minuto: float = 30.0  # por endereço IP, em média
    rajada: int = 10  # pedidos seguidos permitidos antes de o limite se notar
    fila: int = 8  # pedidos ao índice à espera, no máximo; acima disto, 503
    espera_maxima_s: float = 60.0  # quanto um pedido espera pela vez antes de desistir com 503
    corpo_bytes: int = 32 * 1024
    pergunta_caracteres: int = 1000
    origens: tuple[str, ...] = ()  # origens de browser aceites no /mcp, além de nenhuma (clientes fora do browser)
    atras_de_proxy: bool = False  # se sim, o IP vem do último valor de X-Forwarded-For


@dataclass
class Resposta:
    estado: int
    corpo: bytes = b""
    cabecalhos: dict[str, str] = field(default_factory=dict)


def _json(estado: int, dados, cabecalhos: dict[str, str] | None = None) -> Resposta:
    return Resposta(estado, json.dumps(dados, ensure_ascii=False).encode("utf-8"),
                    {"Content-Type": "application/json; charset=utf-8", **(cabecalhos or {})})


def _erro_jsonrpc(estado: int, codigo: int, mensagem: str, id_=None) -> Resposta:
    return _json(estado, {"jsonrpc": "2.0", "id": id_, "error": {"code": codigo, "message": mensagem}})


class Balde:
    """Limite de pedidos por chave (o IP): fichas que se repõem a um ritmo fixo, até `rajada`."""

    def __init__(self, por_minuto: float, rajada: int, relogio=time.monotonic, maximo_chaves: int = 50_000):
        self.ritmo = por_minuto / 60.0
        self.rajada = rajada
        self.relogio = relogio
        self.maximo_chaves = maximo_chaves
        self._fichas: dict[str, tuple[float, float]] = {}
        self._trinco = threading.Lock()

    def tirar(self, chave: str) -> float:
        """0 se o pedido passa; senão, os segundos até haver uma ficha."""
        with self._trinco:
            agora = self.relogio()
            if len(self._fichas) >= self.maximo_chaves:  # não cresce sem fim: esquece os baldes já cheios
                self._fichas = {c: (f, t) for c, (f, t) in self._fichas.items()
                                if f + (agora - t) * self.ritmo < self.rajada}
            fichas, antes = self._fichas.get(chave, (float(self.rajada), agora))
            fichas = min(float(self.rajada), fichas + (agora - antes) * self.ritmo)
            if fichas >= 1:
                self._fichas[chave] = (fichas - 1, agora)
                return 0.0
            self._fichas[chave] = (fichas, agora)
            return (1 - fichas) / self.ritmo if self.ritmo else 60.0


class Servico:
    """O que cada pedido HTTP recebe, sem o socket: assim testa-se sem rede."""

    def __init__(self, limites: Limites | None = None, *, responder=None, ferramentas=None, relogio=time.monotonic):
        self.limites = limites or Limites()
        self.responder = responder or servidor.responder
        self.ferramentas = ferramentas if ferramentas is not None else servidor.FERRAMENTAS
        self.balde = Balde(self.limites.pedidos_por_minuto, self.limites.rajada, relogio)
        self._vez = threading.Lock()  # o índice e o reranker: um pedido de cada vez
        self._lugares = threading.BoundedSemaphore(self.limites.fila + 1)  # o que corre e os que esperam

    # ------------------------------------------------------------------ pedidos ao índice

    def _no_indice(self, funcao):
        """Corre `funcao` na sua vez; `None` se a fila estiver cheia ou a espera passar do limite."""
        if not self._lugares.acquire(blocking=False):
            return None
        try:
            if not self._vez.acquire(timeout=self.limites.espera_maxima_s):
                return None
            try:
                return (funcao(),)
            finally:
                self._vez.release()
        finally:
            self._lugares.release()

    def _ocupado(self, mcp: bool, id_=None) -> Resposta:
        cab = {"Retry-After": "10"}
        if mcp:
            r = _erro_jsonrpc(503, -32000, "O servidor está ocupado; tenta daqui a pouco.", id_)
            r.cabecalhos.update(cab)
            return r
        return _json(503, {"erro": "O servidor está ocupado; tenta daqui a pouco."}, {**cab, **CORS})

    def _pergunta_longa(self, argumentos: dict) -> str | None:
        texto = argumentos.get("pergunta") or argumentos.get("referencia") or ""
        if isinstance(texto, str) and len(texto) > self.limites.pergunta_caracteres:
            return f"O texto tem {len(texto)} caracteres; o máximo é {self.limites.pergunta_caracteres}."
        return None

    # ------------------------------------------------------------------ entrada

    def ip(self, cabecalhos: dict[str, str], ip_socket: str) -> str:
        if self.limites.atras_de_proxy:
            encaminhado = cabecalhos.get("x-forwarded-for", "")
            if encaminhado:
                return encaminhado.split(",")[-1].strip()
        return ip_socket

    def tratar(self, metodo: str, caminho: str, cabecalhos: dict[str, str], corpo: bytes, ip_socket: str = "127.0.0.1") -> Resposta:
        cabecalhos = {k.lower(): v for k, v in cabecalhos.items()}
        partes = urlsplit(caminho)
        rota = partes.path.rstrip("/") or "/"
        if rota == "/saude" and metodo == "GET":
            return _json(200, {"estado": "ok", "protocolo": servidor.VERSAO_PROTOCOLO})
        if metodo == "OPTIONS" and rota in ROTAS_API:
            return Resposta(204, b"", dict(CORS))
        if rota != "/mcp" and rota not in ROTAS_API:
            return _json(404, {"erro": "Não existe. Rotas: /mcp, /saude, " + ", ".join(ROTAS_API)})
        if len(corpo) > self.limites.corpo_bytes:
            return _json(413, {"erro": f"Pedido maior do que {self.limites.corpo_bytes} bytes."})
        espera = self.balde.tirar(self.ip(cabecalhos, ip_socket))
        if espera:
            cab = {"Retry-After": str(max(1, round(espera)))}
            if rota == "/mcp":
                r = _erro_jsonrpc(429, -32000, "Demasiados pedidos deste endereço; tenta daqui a pouco.")
                r.cabecalhos.update(cab)
                return r
            return _json(429, {"erro": "Demasiados pedidos deste endereço; tenta daqui a pouco."}, {**cab, **CORS})
        if rota == "/mcp":
            return self._mcp(metodo, cabecalhos, corpo)
        return self._api(metodo, rota, partes.query, cabecalhos, corpo)

    # ------------------------------------------------------------------ MCP (Streamable HTTP)

    def _mcp(self, metodo: str, cabecalhos: dict[str, str], corpo: bytes) -> Resposta:
        origem = cabecalhos.get("origin")
        if origem and origem not in self.limites.origens:
            return _json(403, {"erro": "Origem não autorizada."})
        if metodo in ("GET", "DELETE"):  # sem fluxo SSE nem sessões
            return Resposta(405, b"", {"Allow": "POST"})
        if metodo != "POST":
            return Resposta(405, b"", {"Allow": "POST"})
        versao = cabecalhos.get("mcp-protocol-version")
        if versao and versao not in VERSOES_PROTOCOLO:
            return _erro_jsonrpc(400, -32600, f"Versão do protocolo não suportada: {versao}.")
        try:
            pedido = json.loads(corpo or b"null")
        except (json.JSONDecodeError, UnicodeDecodeError):
            return _erro_jsonrpc(400, -32700, "JSON inválido.")
        if not isinstance(pedido, dict) or pedido.get("jsonrpc") != "2.0":
            return _erro_jsonrpc(400, -32600, "Um pedido JSON-RPC 2.0 por mensagem (sem lotes).")
        if "method" not in pedido or "id" not in pedido:  # notificação ou resposta do cliente
            return Resposta(202)
        id_ = pedido.get("id")
        if pedido["method"] == "tools/call":
            params = pedido.get("params") or {}
            argumentos = params.get("arguments") or {}
            longa = self._pergunta_longa(argumentos) if isinstance(argumentos, dict) else None
            if longa:
                return _json(200, {"jsonrpc": "2.0", "id": id_, "result": {
                    "content": [{"type": "text", "text": json.dumps({"erro": longa}, ensure_ascii=False)}], "isError": True}})
            if params.get("name") in PESADAS:
                feito = self._no_indice(lambda: self.responder(pedido))
                if feito is None:
                    return self._ocupado(True, id_)
                return _json(200, feito[0])
        return _json(200, self.responder(pedido))

    # ------------------------------------------------------------------ API REST

    def _api(self, metodo: str, rota: str, query: str, cabecalhos: dict[str, str], corpo: bytes) -> Resposta:
        nome, inteiros = ROTAS_API[rota]
        if metodo == "GET":
            argumentos: dict = dict(parse_qsl(query))
        elif metodo == "POST":
            try:
                argumentos = json.loads(corpo or b"{}")
            except (json.JSONDecodeError, UnicodeDecodeError):
                return _json(400, {"erro": "JSON inválido."}, CORS)
            if not isinstance(argumentos, dict):
                return _json(400, {"erro": "O corpo tem de ser um objeto JSON."}, CORS)
        else:
            return Resposta(405, b"", {"Allow": "GET, POST, OPTIONS", **CORS})
        _, _, propriedades, obrigatorios = self.ferramentas[nome]
        desconhecidos = set(argumentos) - set(propriedades)
        if desconhecidos:
            return _json(400, {"erro": f"Parâmetros desconhecidos: {sorted(desconhecidos)}. Aceites: {sorted(propriedades)}."}, CORS)
        em_falta = [p for p in obrigatorios if argumentos.get(p) in (None, "")]
        if em_falta:
            return _json(400, {"erro": f"Faltam parâmetros: {em_falta}."}, CORS)
        try:
            for p in inteiros & set(argumentos):
                argumentos[p] = int(argumentos[p])
        except (TypeError, ValueError):
            return _json(400, {"erro": f"Estes parâmetros são números inteiros: {sorted(inteiros)}."}, CORS)
        longa = self._pergunta_longa(argumentos)
        if longa:
            return _json(400, {"erro": longa}, CORS)
        funcao = self.ferramentas[nome][0]

        def correr():
            try:
                return 200, funcao(**argumentos)
            except TypeError as e:
                return 400, {"erro": f"Argumentos inválidos: {e}"}
            except Exception as e:  # o servidor não cai por uma ferramenta; o registo leva o tipo do erro, não a pergunta
                sys.stderr.write(f"Erro em {nome}: {type(e).__name__}\n")
                return 500, {"erro": "Erro interno do servidor."}

        if nome in PESADAS:
            feito = self._no_indice(correr)
            if feito is None:
                return self._ocupado(False)
            estado, dados = feito[0]
        else:
            estado, dados = correr()
        if estado == 200 and "erro" in dados:
            estado = 400
        return _json(estado, dados, CORS)


# ---------------------------------------------------------------------- HTTP


def manipulador(servico: Servico):
    class Manipulador(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"
        server_version = "leis-portugal"
        sys_version = ""
        timeout = 30

        def _tratar(self):
            inicio = time.perf_counter()
            try:
                tamanho = int(self.headers.get("Content-Length") or 0)
            except ValueError:
                tamanho = -1
            if tamanho < 0 or tamanho > servico.limites.corpo_bytes:
                r = _json(413, {"erro": f"Pedido maior do que {servico.limites.corpo_bytes} bytes."})
            else:
                corpo = self.rfile.read(tamanho) if tamanho else b""
                try:
                    r = servico.tratar(self.command, self.path, dict(self.headers.items()), corpo, self.client_address[0])
                except Exception as e:
                    sys.stderr.write(f"Erro: {type(e).__name__}\n")
                    r = _json(500, {"erro": "Erro interno do servidor."})
            self._tempo = time.perf_counter() - inicio  # antes do send_response, que escreve o registo
            self.send_response(r.estado)
            for nome, valor in {**r.cabecalhos, "Content-Length": str(len(r.corpo)), "Cache-Control": "no-store"}.items():
                self.send_header(nome, valor)
            self.end_headers()
            if r.corpo and self.command != "HEAD":
                self.wfile.write(r.corpo)

        do_GET = do_POST = do_DELETE = do_OPTIONS = _tratar

        def log_request(self, code="-", size="-"):
            # Sem a query nem o corpo: as perguntas não ficam registadas (princípio 6). Num pedido mal formado o
            # `path` pode nem existir.
            caminho = urlsplit(getattr(self, "path", None) or "").path
            sys.stderr.write(f"{self.log_date_time_string()} {self.command or '-'} {caminho or '-'} {code} "
                             f"{getattr(self, '_tempo', 0):.2f}s\n")

        def log_error(self, format, *args):
            # O do BaseHTTPRequestHandler escreve o IP e a linha do pedido (com a query) nos pedidos mal formados.
            # Fica só o código; a linha de `log_request` que se segue diz o resto.
            codigo = args[0] if args and isinstance(args[0], int) else "-"
            sys.stderr.write(f"{self.log_date_time_string()} pedido recusado {codigo}\n")

        def log_message(self, format, *args):
            # Qualquer outra mensagem da biblioteca: sem o IP e sem os argumentos, que podem trazer o pedido.
            sys.stderr.write(f"{self.log_date_time_string()} {format.split('%')[0].strip() or 'mensagem'}\n")

    return Manipulador


def publico(host: str) -> bool:
    """Se escutar em `host` deixa entrar ligações de fora desta máquina ("" e 0.0.0.0 são todas as interfaces)."""
    if host == "localhost":
        return False
    try:
        return not ipaddress.ip_address(host).is_loopback
    except ValueError:
        return True


def aquecer() -> float:
    """Abre o índice e o reranker e faz uma pesquisa, para o primeiro pedido não pagar o arranque (a lista dos códigos)."""
    inicio = time.perf_counter()
    servidor.t_pesquisar("prazo para impugnar o despedimento Código do Trabalho", k=1)
    return time.perf_counter() - inicio


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Servidor MCP por HTTP e API de pesquisa do leis-portugal (protótipo).")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--porta", type=int, default=8765)
    ap.add_argument("--pedidos-por-minuto", type=float, default=Limites.pedidos_por_minuto)
    ap.add_argument("--fila", type=int, default=Limites.fila)
    ap.add_argument("--origem", action="append", default=[], help="origem de browser aceite no /mcp (repetível)")
    ap.add_argument("--atras-de-proxy", action="store_true", help="o IP vem do X-Forwarded-For (só atrás de um proxy de confiança)")
    ap.add_argument("--sem-aquecer", action="store_true")
    a = ap.parse_args(argv)
    if publico(a.host) and os.environ.get(INTERRUPTOR) != "1":
        print(f"Recusado: escutar em {a.host!r} expõe o servidor fora desta máquina. Está desligado por omissão "
              f"(decisão do João, PENDENTE.md). Para testes locais usa --host 127.0.0.1.", file=sys.stderr)
        return 2
    servico = Servico(Limites(pedidos_por_minuto=a.pedidos_por_minuto, fila=a.fila, origens=tuple(a.origem),
                              atras_de_proxy=a.atras_de_proxy))
    if not a.sem_aquecer:
        print(f"A aquecer o índice… ({aquecer():.1f} s)", file=sys.stderr, flush=True)
    http = ThreadingHTTPServer((a.host, a.porta), manipulador(servico))
    http.daemon_threads = True
    print(f"A escutar em http://{a.host}:{http.server_address[1]}/mcp", file=sys.stderr, flush=True)
    try:
        http.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
