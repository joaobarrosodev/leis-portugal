"""Medir o fluxo de caso pelo servidor MCP: o que chega ao LLM do cliente, e não o que os lotes das outras medições recebem.

Quem responde é um agente que só fala com `mcp/servidor.py`: vê as instruções do servidor, as ferramentas e os prompts,
como um cliente MCP os mostra ao LLM, e chama as ferramentas. Não recebe as regras de `rag/CASO-*.md` por outro caminho.
Os agentes das medições não têm um cliente MCP, por isso falam com o servidor por este script:

    python avaliacao/casos/pelo_mcp.py servir PASTA                      # um processo só, com o índice e o reranker abertos
    python avaliacao/casos/pelo_mcp.py ligar --pasta PASTA --caso ID      # o que o cliente mostra ao LLM ao ligar
    python avaliacao/casos/pelo_mcp.py chamar --pasta PASTA --caso ID FERRAMENTA < argumentos.json
    python avaliacao/casos/pelo_mcp.py prompt --pasta PASTA --caso ID NOME < argumentos.json
    python avaliacao/casos/pelo_mcp.py pedidos CASOS.jsonl PASTA           # a mensagem do utilizador de cada caso
    python avaliacao/casos/pelo_mcp.py juntar CASOS.jsonl PASTA PASTA_LLM [--nome X]

`servir` atende um pedido de cada vez (o reranker usa os fios todos): cada pedido é um ficheiro em `PASTA/pedidos/`, e
a resposta sai em `PASTA/respostas/`. Cada chamada fica em `PASTA/registo.jsonl`, com o caso, os argumentos e os
artigos que o servidor devolveu. O agente escreve a resposta final ao utilizador, em texto, em `PASTA/finais/<id>.md`.

`juntar` passa isso à forma das outras medições (`entrada-NN.jsonl` com `chaves` e `rotulos`, `saida-NN.jsonl` com a
análise), para os juízes de `juizes.py`, e conta as chamadas e os artigos essenciais que chegaram ao contexto.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import sys
import time
import uuid
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[2]
ESPERA_MAXIMA_S = 580  # o cliente espera a sua vez: o servidor atende um pedido de cada vez
_ARTIGOS_DADOS = re.compile(r"^artigos_dados: (\[[\d, ]*\])$", re.M)
_CITACAO = re.compile(r"\[(\d{1,3})\]")
_NAO_SEI = re.compile(r"^\W*n[ãa]o sei\b", re.I)
DECLARACAO = "Sou advogado, inscrito na Ordem dos Advogados."


def _jsonl(f: Path) -> list[dict]:
    return [json.loads(l) for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]


def _servidor():
    spec = importlib.util.spec_from_file_location("servidor_mcp", RAIZ / "mcp" / "servidor.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)  # type: ignore[union-attr]
    return modulo


# ---------------------------------------------------------------------- o servidor, por ficheiros


def _dados(servidor, texto: str) -> list[list] | None:
    """Os artigos numerados que o LLM tem depois desta resposta ([id, documento, chave, rótulo]), se ela os diz."""
    m = _ARTIGOS_DADOS.search(texto)
    if not m:
        return None
    ids = json.loads(m.group(1))
    marcas = ",".join("?" * len(ids))
    linhas = {i: (d, c, r) for i, d, c, r in servidor.pesquisa().con.execute(
        f"SELECT id, documento, chave, rotulo FROM pedacos WHERE id IN ({marcas})", ids)}
    return [[i, *linhas[i]] for i in ids if i in linhas]


def _vistos(nome: str, argumentos: dict, texto: str) -> list[list[str]]:
    """Os artigos que o LLM viu fora do fluxo de caso, com `pesquisar` e `ler_artigo` ([documento, chave])."""
    try:
        dados = json.loads(texto)
    except json.JSONDecodeError:
        return []
    if nome == "pesquisar":
        return [[a["documento"], a["artigo"]] for a in dados.get("artigos", [])]
    if nome == "ler_artigo":
        return [[argumentos.get("documento", ""), r["artigo"]] for r in dados.get("redacoes", [])]
    return []


def servir(pasta: Path) -> int:
    servidor = _servidor()
    pedidos, respostas = pasta / "pedidos", pasta / "respostas"
    for p in (pedidos, respostas, pasta / "finais"):
        p.mkdir(parents=True, exist_ok=True)
    inicio = time.time()
    servidor.pesquisa()
    print(f"Índice aberto em {time.time() - inicio:.0f} s; reranker: {'sim' if servidor.pesquisa().reranker else 'não'}", file=sys.stderr, flush=True)
    while not (pasta / "parar").exists():
        fila = sorted(pedidos.glob("*.json"), key=lambda f: f.stat().st_mtime)
        if not fila:
            time.sleep(0.5)
            continue
        f = fila[0]
        try:
            pedido = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError:  # ainda a ser escrito
            time.sleep(0.2)
            continue
        inicio = time.time()
        resposta = servidor.responder(pedido["rpc"])
        segundos = round(time.time() - inicio, 1)
        params = pedido["rpc"].get("params") or {}
        linha = {"caso": pedido["caso"], "hora": time.strftime("%Y-%m-%dT%H:%M:%S"), "metodo": pedido["rpc"]["method"],
                 "nome": params.get("name"), "argumentos": params.get("arguments"), "segundos": segundos}
        if pedido["rpc"]["method"] == "tools/call" and "result" in resposta:
            texto = resposta["result"]["content"][0]["text"]
            linha |= {"erro": resposta["result"]["isError"], "caracteres": len(texto), "dados": _dados(servidor, texto),
                      "vistos": _vistos(params.get("name"), params.get("arguments") or {}, texto), "texto": texto}
        with (pasta / "registo.jsonl").open("a", encoding="utf-8") as registo:
            registo.write(json.dumps(linha, ensure_ascii=False) + "\n")
        temporario = respostas / (f.name + ".tmp")
        temporario.write_text(json.dumps(resposta, ensure_ascii=False), encoding="utf-8")
        temporario.rename(respostas / f.name)
        f.unlink()
        print(f"{linha['hora']} {pedido['caso']} {linha['metodo']} {linha['nome'] or ''} {segundos} s", file=sys.stderr, flush=True)
    return 0


# ---------------------------------------------------------------------- o cliente, para o agente


def _pedir(pasta: Path, caso: str, metodo: str, params: dict | None = None) -> dict:
    nome = f"{time.time():.3f}-{uuid.uuid4().hex[:8]}.json"
    rpc = {"jsonrpc": "2.0", "id": 1, "method": metodo, "params": params or {}}
    temporario = pasta / "pedidos" / (nome + ".tmp")
    temporario.write_text(json.dumps({"caso": caso, "rpc": rpc}, ensure_ascii=False), encoding="utf-8")
    temporario.rename(pasta / "pedidos" / nome)
    resposta, limite = pasta / "respostas" / nome, time.time() + ESPERA_MAXIMA_S
    while not resposta.exists():
        if time.time() > limite:
            sys.exit("O servidor não respondeu a tempo; repete o comando.")
        time.sleep(0.3)
    dados = json.loads(resposta.read_text(encoding="utf-8"))
    resposta.unlink()
    if "error" in dados:
        sys.exit(f"Erro do servidor MCP: {dados['error']['message']}")
    return dados["result"]


def _argumentos() -> dict:
    bruto = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    try:
        argumentos = json.loads(bruto or "{}")
    except json.JSONDecodeError as e:
        sys.exit(f"Os argumentos têm de ser um objeto JSON no stdin: {e}")
    if not isinstance(argumentos, dict):
        sys.exit("Os argumentos têm de ser um objeto JSON no stdin.")
    return argumentos


def ligar(pasta: Path, caso: str) -> int:
    inicio = _pedir(pasta, caso, "initialize")
    print(f"# Servidor MCP «{inicio['serverInfo']['name']}»\n\n## Instruções do servidor\n\n{inicio['instructions']}\n\n## Ferramentas")
    for f in _pedir(pasta, caso, "tools/list")["tools"]:
        print(f"\n### {f['name']}\n\n{f['description']}\n\nArgumentos (JSON Schema): {json.dumps(f['inputSchema'], ensure_ascii=False)}")
    print("\n## Prompts (quem os escolhe é o utilizador, no cliente)")
    for p in _pedir(pasta, caso, "prompts/list")["prompts"]:
        print(f"\n- {p['name']}: {p['description']}")
    return 0


def chamar(pasta: Path, caso: str, ferramenta: str) -> int:
    resultado = _pedir(pasta, caso, "tools/call", {"name": ferramenta, "arguments": _argumentos()})
    print(("ERRO DA FERRAMENTA:\n" if resultado["isError"] else "") + resultado["content"][0]["text"])
    return 0


def prompt(pasta: Path, caso: str, nome: str) -> int:
    print(_pedir(pasta, caso, "prompts/get", {"name": nome, "arguments": _argumentos()})["messages"][0]["content"]["text"])
    return 0


# ---------------------------------------------------------------------- os pedidos e a junção


def texto_inteiro(caso: dict) -> str:
    """O pedido como nas outras medições (`medir.py`): a narrativa, as leis que pensa usar e as perguntas."""
    leis = "; ".join(lp["como_cita"] for lp in caso.get("leis_pensadas", []))
    return f"{caso['narrativa']}\n\nEstou a pensar usar: {leis}.\n\n{' '.join(caso['questoes'])}"


def mensagem(caso: dict, *, declaracao: bool = True) -> str:
    """O que o utilizador escreve ao assistente: a declaração de que é advogado, a data e o pedido."""
    quem = f"{DECLARACAO} " if declaracao else ""
    return f"{quem}Hoje é {caso['data_referencia']}.\n\n{texto_inteiro(caso)}"


def pedidos(casos: Path, pasta: Path, *, declaracao: bool = True) -> int:
    (pasta / "mensagens").mkdir(parents=True, exist_ok=True)
    for c in _jsonl(casos):
        (pasta / "mensagens" / f"{c['id']}.txt").write_text(mensagem(c, declaracao=declaracao) + "\n", encoding="utf-8")
    print(f"{len(_jsonl(casos))} mensagens em {pasta / 'mensagens'}")
    return 0


def juntar(casos: Path, pasta: Path, pasta_llm: Path, nome: str | None) -> int:
    registo: dict[str, list[dict]] = {}
    for linha in _jsonl(pasta / "registo.jsonl"):
        if linha["metodo"] == "tools/call":
            registo.setdefault(linha["caso"], []).append(linha)
    entradas, saidas, por_caso, chamadas = [], [], [], []
    for c in _jsonl(casos):
        feitas = registo.get(c["id"], [])
        do_fluxo = [l for l in feitas if l.get("dados")]
        primeira = next((l["dados"] for l in do_fluxo if l["nome"] == "caso_pesquisar"), [])
        # A numeração [n] que o LLM tem no fim é a da última resposta do fluxo, que traz a lista toda.
        dados = do_fluxo[-1]["dados"] if do_fluxo else []
        final = pasta / "finais" / f"{c['id']}.md"
        texto = final.read_text(encoding="utf-8").strip() if final.exists() else ""
        citacoes = sorted({int(n) for n in _CITACAO.findall(texto) if 1 <= int(n) <= len(dados)})
        completar = [l for l in feitas if l["nome"] == "caso_completar" and not l.get("erro")]
        ultima = (completar[-1].get("argumentos") or {}) if completar else {}
        pesquisas = [l for l in feitas if l["nome"] == "caso_pesquisar" and not l.get("erro")]
        modo = bool(((pesquisas[-1].get("argumentos") or {}) if pesquisas else {}).get("profissional"))
        ess = [(e["documento"], e["artigo"]) for e in c["resposta"]["artigos_essenciais"]]
        no_fim = {(d, ch) for _, d, ch, _ in dados}
        fora = {tuple(v) for l in feitas for v in l.get("vistos") or []}
        entradas.append({"id": c["id"], "data_referencia": c["data_referencia"], "pedido": mensagem(c),
                         "rotulos": [r for *_, r in dados], "chaves": [[d, ch] for _, d, ch, _ in dados]})
        saidas.append({"id": c["id"], "responde": bool(texto) and not _NAO_SEI.match(texto), "analise": texto, "citacoes": citacoes})
        chamadas.append({"id": c["id"], "chamadas": [{"nome": l["nome"], "argumentos": l["argumentos"], "erro": l.get("erro"),
                                                        "segundos": l["segundos"], "caracteres": l.get("caracteres")} for l in feitas]})
        por_caso.append({
            "id": c["id"], "area": c["area"], "ferramentas": [l["nome"] for l in feitas], "profissional": modo,
            "seguiu_o_fluxo": bool(pesquisas), "completou": bool(completar),
            "consultas": len(((pesquisas[-1].get("argumentos") or {}) if pesquisas else {}).get("consultas") or []),
            "falta": len(ultima.get("falta") or []), "contas_pedidas": len(ultima.get("contas") or []),
            "artigos_no_fim": len(dados), "palavras": len(texto.split()), "respondeu": bool(texto),
            "essenciais": len(ess), "essenciais_antes": sum(e in {(d, ch) for _, d, ch, _ in primeira} for e in ess),
            "essenciais_depois": sum(e in no_fim for e in ess), "essenciais_vistos_fora_do_fluxo": sum(e in fora and e not in no_fim for e in ess),
        })
    pasta_llm.mkdir(parents=True, exist_ok=True)
    for i in range(0, len(entradas), 10):
        for prefixo, linhas in (("entrada", entradas), ("saida", saidas), ("chamadas", chamadas)):
            (pasta_llm / f"{prefixo}-{i // 10 + 1:02d}.jsonl").write_text(
                "".join(json.dumps(x, ensure_ascii=False) + "\n" for x in linhas[i:i + 10]), encoding="utf-8")
    n = len(por_caso)
    resumo = {
        "casos": n, "responderam": sum(p["respondeu"] for p in por_caso), "seguiram_o_fluxo": sum(p["seguiu_o_fluxo"] for p in por_caso),
        "modo_profissional": sum(p["profissional"] for p in por_caso), "completaram": sum(p["completou"] for p in por_caso),
        "consultas": sum(p["consultas"] for p in por_caso), "consultas_em_falta": sum(p["falta"] for p in por_caso),
        "contas_pedidas": sum(p["contas_pedidas"] for p in por_caso), "casos_com_contas": sum(bool(p["contas_pedidas"]) for p in por_caso),
        "chamadas_por_ferramenta": {f: sum(p["ferramentas"].count(f) for p in por_caso) for f in sorted({f for p in por_caso for f in p["ferramentas"]})},
        "essenciais": sum(p["essenciais"] for p in por_caso), "essenciais_antes": sum(p["essenciais_antes"] for p in por_caso),
        "essenciais_depois": sum(p["essenciais_depois"] for p in por_caso),
        "essenciais_vistos_fora_do_fluxo": sum(p["essenciais_vistos_fora_do_fluxo"] for p in por_caso),
        "casos_com_todos_antes": sum(p["essenciais_antes"] == p["essenciais"] for p in por_caso),
        "casos_com_todos_depois": sum(p["essenciais_depois"] == p["essenciais"] for p in por_caso),
        "palavras_mediana": sorted(p["palavras"] for p in por_caso)[n // 2] if n else 0,
    }
    print(json.dumps(resumo, ensure_ascii=False, indent=1))
    if nome:
        (RAIZ / "rag" / "resultados" / f"{nome}.json").write_text(
            json.dumps({"resumo": resumo, "casos": por_caso}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="acao", required=True)
    sub.add_parser("servir").add_argument("pasta", type=Path)
    for acao, argumento in (("ligar", None), ("chamar", "ferramenta"), ("prompt", "nome")):
        p = sub.add_parser(acao)
        p.add_argument("--pasta", type=Path, default=Path(os.environ.get("PELO_MCP_PASTA", ".")))
        p.add_argument("--caso", required=True)
        if argumento:
            p.add_argument(argumento)
    p = sub.add_parser("pedidos")
    p.add_argument("casos", type=Path)
    p.add_argument("pasta", type=Path)
    p.add_argument("--sem-declaracao", action="store_true", help="A mensagem sem «Sou advogado…», para ver se o modo fica o público.")
    p = sub.add_parser("juntar")
    p.add_argument("casos", type=Path)
    p.add_argument("pasta", type=Path)
    p.add_argument("pasta_llm", type=Path)
    p.add_argument("--nome")
    a = parser.parse_args(argv)
    if a.acao == "servir":
        return servir(a.pasta)
    if a.acao == "ligar":
        return ligar(a.pasta, a.caso)
    if a.acao == "chamar":
        return chamar(a.pasta, a.caso, a.ferramenta)
    if a.acao == "prompt":
        return prompt(a.pasta, a.caso, a.nome)
    if a.acao == "pedidos":
        return pedidos(a.casos, a.pasta, declaracao=not a.sem_declaracao)
    return juntar(a.casos, a.pasta, a.pasta_llm, a.nome)


if __name__ == "__main__":
    sys.exit(main())
