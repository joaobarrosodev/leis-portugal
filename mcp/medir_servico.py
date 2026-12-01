"""Mede o que a pesquisa precisa para correr num servidor: memória, tempo de arranque e tempo por pergunta.

Serve para escolher onde alojar o servidor MCP por HTTP (`mcp/servidor_http.py`). Cada modo corre num processo
à parte, para a memória de um não contar no outro:

    RAG_INDICE=… python mcp/medir_servico.py --modo bm25 --n 40 --saida bm25.json
    RAG_INDICE=… python mcp/medir_servico.py --modo mcp --n 40 --fios 2 --saida mcp-2fios.json
    RAG_INDICE=… python mcp/medir_servico.py --modo aplicacao --n 40 --saida aplicacao.json
    python mcp/medir_servico.py --http http://127.0.0.1:8765 --n 40 --clientes 4 --saida http.json

Modos:
- `bm25`: a pesquisa sem reranker (`RAG_RERANKER=0` no servidor MCP);
- `mcp`: como o servidor MCP de hoje, com o reranker cruzado em lotes de 16 (`Reranker("cruzado")`);
- `aplicacao`: como a aplicação 0.1.2 (`rag.pesquisa.abrir`): notas estáveis, um texto de cada vez, e as perguntas
  por artigo lidas pelo reranker;
- `--http URL`: as mesmas perguntas mandadas ao servidor HTTP já a correr, por `clientes` ligações ao mesmo tempo.

As perguntas são `n` de `avaliacao/perguntas.jsonl` (públicas), tiradas ao acaso com uma semente fixa, com a data de
referência de cada uma. A primeira pergunta conta à parte (o modelo ainda frio). O tempo de CPU soma todos os fios.
A memória é o pico do processo (RSS); a cache de disco do sistema não conta, e o índice (6,4 GB) pode lá estar
quente de outras sessões: o tempo com o disco frio não se mede aqui.

Com o modelo do reranker já descarregado, corre com `HF_HUB_OFFLINE=1`: sem isso, numa máquina sem acesso ao Hugging
Face (o sandbox), o fastembed fica à espera da rede e a medição não avança.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import random
import resource
import statistics
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))
PERGUNTAS = RAIZ / "avaliacao" / "perguntas.jsonl"
SEMENTE = 20261201


def perguntas(n: int) -> list[dict]:
    todas = [json.loads(linha) for linha in PERGUNTAS.read_text(encoding="utf-8").splitlines() if linha.strip()]
    return random.Random(SEMENTE).sample(todas, min(n, len(todas)))


def pico_memoria_mb() -> float:
    pico = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return round(pico / (1024 * 1024) if sys.platform == "darwin" else pico / 1024, 1)  # bytes no macOS, KB no Linux


def resumo(valores: list[float]) -> dict:
    if not valores:
        return {}
    ordenados = sorted(valores)
    p90 = ordenados[min(len(ordenados) - 1, int(round(0.9 * (len(ordenados) - 1))))]
    return {"n": len(valores), "mediana": round(statistics.median(valores), 3), "p90": round(p90, 3),
            "maximo": round(max(valores), 3), "media": round(statistics.fmean(valores), 3)}


def abrir(modo: str, fios: int | None):
    from rag.pesquisa import NOTAS_GUARDADAS, Pesquisa

    if modo == "bm25":
        return Pesquisa()
    from rag.modelos import Reranker

    if modo == "mcp":
        return Pesquisa(reranker=Reranker("cruzado", fios=fios))
    if modo == "aplicacao":
        return Pesquisa(reranker=Reranker("cruzado", fios=fios, estavel=True, limite_notas=NOTAS_GUARDADAS), reranker_com_perguntas=True)
    raise SystemExit(f"modo desconhecido: {modo}")


def medir_local(modo: str, n: int, fios: int | None, k: int) -> dict:
    lista = perguntas(n)
    memoria_inicio = pico_memoria_mb()
    inicio = time.perf_counter()
    p = abrir(modo, fios)
    arranque = time.perf_counter() - inicio
    memoria_aberta = pico_memoria_mb()
    tempos, cpu = [], []
    for pergunta in lista:
        parede, cpu0 = time.perf_counter(), time.process_time()
        p.pesquisar(pergunta["pergunta"], pergunta.get("data_referencia"), k=k)
        tempos.append(time.perf_counter() - parede)
        cpu.append(time.process_time() - cpu0)
    return {
        "modo": modo, "fios": fios, "k": k, "arranque_s": round(arranque, 2),
        "memoria_mb": {"antes_de_abrir": memoria_inicio, "depois_de_abrir": memoria_aberta, "pico_no_fim": pico_memoria_mb()},
        "primeira_pergunta_s": round(tempos[0], 3),
        "por_pergunta_s": resumo(tempos[1:]), "cpu_por_pergunta_s": resumo(cpu[1:]),
    }


def _chamar(url: str, pergunta: dict, k: int) -> float:
    corpo = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": {"name": "pesquisar", "arguments": {
        "pergunta": pergunta["pergunta"], "data": pergunta.get("data_referencia"), "k": k}}}).encode()
    pedido = urllib.request.Request(url.rstrip("/") + "/mcp", data=corpo, method="POST", headers={
        "Content-Type": "application/json", "Accept": "application/json, text/event-stream"})
    inicio = time.perf_counter()
    with urllib.request.urlopen(pedido, timeout=300) as resposta:
        dados = json.loads(resposta.read())
    if "result" not in dados or dados["result"].get("isError"):
        raise RuntimeError(f"resposta com erro: {str(dados)[:300]}")
    return time.perf_counter() - inicio


def medir_http(url: str, n: int, clientes: int, k: int) -> dict:
    lista = perguntas(n)
    primeira = _chamar(url, lista[0], k)
    inicio = time.perf_counter()
    with ThreadPoolExecutor(clientes) as fila:
        tempos = list(fila.map(lambda q: _chamar(url, q, k), lista[1:]))
    total = time.perf_counter() - inicio
    return {"http": url, "clientes": clientes, "k": k, "primeira_pergunta_s": round(primeira, 3),
            "por_pergunta_s": resumo(tempos), "perguntas_por_minuto": round(60 * len(tempos) / total, 1), "total_s": round(total, 1)}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--modo", choices=["bm25", "mcp", "aplicacao"], default="bm25")
    ap.add_argument("--n", type=int, default=40)
    ap.add_argument("--k", type=int, default=8)
    ap.add_argument("--fios", type=int, default=None, help="fios do ONNX Runtime para o reranker (por omissão, todos)")
    ap.add_argument("--http", help="mede o servidor HTTP neste endereço em vez da pesquisa local")
    ap.add_argument("--clientes", type=int, default=1)
    ap.add_argument("--saida", type=Path)
    a = ap.parse_args()
    r = medir_http(a.http, a.n, a.clientes, a.k) if a.http else medir_local(a.modo, a.n, a.fios, a.k)
    r["maquina"] = {"sistema": platform.platform(), "processador": platform.processor() or platform.machine(), "cpus": os.cpu_count()}
    r["data"] = time.strftime("%Y-%m-%d %H:%M")
    texto = json.dumps(r, ensure_ascii=False, indent=1)
    print(texto)
    if a.saida:
        a.saida.write_text(texto + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
