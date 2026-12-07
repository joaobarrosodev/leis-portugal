"""As ferramentas do nosso servidor MCP (`mcp/servidor.py`) para os agentes da variante b, sem recarregar o reranker.

O servidor abre a pesquisa uma vez (com o reranker cruzado, como o MCP) e responde a pedidos deixados numa pasta.
Os agentes chamam o cliente, que deixa o pedido e espera a resposta:

    RAG_INDICE=… python avaliacao/lexifina/nossa.py servir                    # em segundo plano
    python avaliacao/lexifina/nossa.py pesquisar "prazo da reclamação graciosa" [--data 2026-10-27] [-k 8]
    python avaliacao/lexifina/nossa.py ler_artigo pt:dre:692261:por "Anexo — CÓDIGO …::288.º"
    python avaliacao/lexifina/nossa.py diploma "Decreto-Lei n.º 433/99"
"""

from __future__ import annotations

import json
import os
import sys
import time
import uuid
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[2]
FILA = Path(os.environ.get("NOSSA_FILA", RAIZ / ".cache" / "lexifina" / "fila-nossa"))


def servir() -> int:
    sys.path.insert(0, str(RAIZ / "mcp"))
    sys.path.insert(0, str(RAIZ / "src"))
    sys.path.insert(0, str(RAIZ))
    import servidor  # mcp/servidor.py

    servidor.pesquisa()  # abre o índice e o reranker antes do primeiro pedido
    FILA.mkdir(parents=True, exist_ok=True)
    (FILA / "pronto").write_text(str(os.getpid()))
    print("pronto", flush=True)
    while True:
        pedidos = sorted(FILA.glob("*.req"), key=lambda p: p.stat().st_mtime)
        if not pedidos:
            time.sleep(0.2)
            continue
        for p in pedidos:
            try:
                pedido = json.loads(p.read_text(encoding="utf-8"))
                nome, args = pedido["ferramenta"], pedido["argumentos"]
                funcao = {"pesquisar": servidor.t_pesquisar, "ler_artigo": servidor.t_ler_artigo, "diploma": servidor.t_diploma}[nome]
                dados = funcao(**args)
            except Exception as e:  # noqa: BLE001 (o erro vai ao agente, o servidor continua)
                dados = {"erro": f"{type(e).__name__}: {e}"}
            tmp = p.with_suffix(".tmp")
            tmp.write_text(json.dumps(dados, ensure_ascii=False, indent=1), encoding="utf-8")
            os.replace(tmp, p.with_suffix(".resp"))
            p.unlink(missing_ok=True)


def pedir(ferramenta: str, argumentos: dict, espera: float = 900) -> str:
    if not (FILA / "pronto").exists():
        return json.dumps({"erro": "O servidor ainda não está pronto."}, ensure_ascii=False)
    nome = uuid.uuid4().hex
    tmp = FILA / f"{nome}.tmpreq"
    tmp.write_text(json.dumps({"ferramenta": ferramenta, "argumentos": argumentos}, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, FILA / f"{nome}.req")
    resp = FILA / f"{nome}.resp"
    fim = time.monotonic() + espera
    while time.monotonic() < fim:
        if resp.exists():
            texto = resp.read_text(encoding="utf-8")
            resp.unlink(missing_ok=True)
            return texto
        time.sleep(0.3)
    return json.dumps({"erro": "Sem resposta do servidor."}, ensure_ascii=False)


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 1
    cmd, resto = argv[0], argv[1:]
    if cmd == "servir":
        return servir()
    if cmd == "pesquisar":
        import argparse

        ap = argparse.ArgumentParser()
        ap.add_argument("pergunta")
        ap.add_argument("--data")
        ap.add_argument("-k", type=int, default=8)
        a = ap.parse_args(resto)
        print(pedir("pesquisar", {"pergunta": a.pergunta, "data": a.data, "k": a.k}))
    elif cmd == "ler_artigo" and len(resto) == 2:
        print(pedir("ler_artigo", {"documento": resto[0], "artigo": resto[1]}))
    elif cmd == "diploma" and len(resto) == 1:
        print(pedir("diploma", {"referencia": resto[0]}))
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
