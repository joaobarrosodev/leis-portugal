"""Medir a reprodução da pesquisa da lexifina nas perguntas públicas e pô-la ao lado da nossa.

    python avaliacao/lexifina/medir.py a        # variante a: a pergunta tal como está, nos dois modos
    python avaliacao/lexifina/medir.py b        # variante b: as saídas dos agentes (lexifina e nossa)
    python avaliacao/lexifina/medir.py resumo   # junta tudo em rag/resultados/lexifina-2026-12-01.json

Só as perguntas públicas (`avaliacao/perguntas.jsonl` e `avaliacao/perguntas-serie-ii.jsonl`); as da UE ficam de
fora, porque a lexifina não tem direito da UE. O critério é o do `rag.avaliar`: «artigo@k» quer dizer que o
artigo da fonte está nos k primeiros (nas compostas, todos os artigos da fonte); «texto@k», que além disso o texto
tem o excerto da fonte. «Certa» sem LLM é o texto@1, como no `rag.avaliar`.
"""

from __future__ import annotations

import json
import random
import sys
from collections import defaultdict

from corresponder import ato, caminho_do_artigo, corresponde, diploma_existe, tem_excerto
from pesquisa import COPIA, RAIZ, Pesquisa


COPIA_TXT = COPIA / "commits.txt"

PERGUNTAS = [RAIZ / "avaliacao" / "perguntas.jsonl", RAIZ / "avaliacao" / "perguntas-serie-ii.jsonl"]
SAIDA = RAIZ / "avaliacao" / "lexifina" / "saidas"
# As nossas medições com o `rag.avaliar` (configuração da 0.1.2, sem LLM): a amostra e o resto da 2.ª série.
NOSSA = ("lexifina-nossa-amostra", "lexifina-nossa-s2-resto")
KS = (1, 5, 10)
TIPOS = ("literal", "serie_ii", "temporal", "texto_alterado", "composta", "revogada", "premissa_errada", "sem_resposta")


def perguntas() -> list[dict]:
    """As perguntas públicas, com as chaves dos artigos acertadas ao leitor de hoje, como no `rag.avaliar`
    (`rag.fontes.acertar_fontes`; a chave antiga fica em `artigo_antes`)."""
    if str(RAIZ) not in sys.path:
        sys.path[:0] = [str(RAIZ), str(RAIZ / "src")]
    from rag.fontes import acertar_fontes

    saida = []
    for f in PERGUNTAS:
        for linha in f.read_text(encoding="utf-8").splitlines():
            if linha.strip():
                p = json.loads(linha)
                p["grupo"] = "serie_ii" if p["id"].startswith("s2-") else p["tipo"]
                saida.append(p)
    return acertar_fontes(saida, RAIZ)


def alvos(p: dict) -> list[tuple[list[str], str | None]]:
    """(chaves, excerto) de cada artigo da fonte: a chave de hoje e, se mudou, a antiga (do lado da lexifina
    conta qualquer das duas)."""
    f = p.get("fonte")
    if not f:
        return []
    chaves = lambda a: [a["artigo"]] + ([a["artigo_antes"]] if a.get("artigo_antes") else [])  # noqa: E731
    if "artigos" in f:
        exc = p.get("excerto") or []
        return [(chaves(a), exc[i] if i < len(exc) else None) for i, a in enumerate(f["artigos"])]
    return [(chaves(f), p.get("excerto"))]


def posicoes(p: dict, caminhos: list[str]) -> dict:
    """O lugar do artigo certo e o do texto certo na lista (nas compostas, o do último a aparecer).

    `posicao_artigo` e `posicao_texto`: critério estrito (o ficheiro é o artigo). `posicao_ato_inteiro`: conta
    também o `texto.md` do ato certo que tem o excerto da fonte."""
    ts = alvos(p)
    if not ts:
        return {"posicao_artigo": None, "posicao_texto": None, "posicao_ato_inteiro": None}
    f = p["fonte"]
    doc, titulo = f.get("documento"), f["titulo"]
    pa: list[int | None] = [None] * len(ts)
    pt: list[int | None] = [None] * len(ts)
    pi: list[int | None] = [None] * len(ts)
    for n, c in enumerate(caminhos, 1):
        for i, (chaves, exc) in enumerate(ts):
            if any(corresponde(c, doc, titulo, k, exc) for k in chaves):
                pa[i] = pa[i] or n
                if tem_excerto(c, exc):
                    pt[i] = pt[i] or n
            if pi[i] is None and any(corresponde(c, doc, titulo, k, exc) or corresponde(c, doc, titulo, k, exc, ato_inteiro=True)
                                     for k in chaves):
                pi[i] = n
    m = lambda xs: max(xs) if all(xs) else None  # noqa: E731
    return {"posicao_artigo": m(pa), "posicao_texto": m(pt), "posicao_ato_inteiro": m(pi)}


def cobertura(p: dict) -> dict:
    ts = alvos(p)
    if not ts:
        return {"diploma": None, "artigo": None}
    f = p["fonte"]
    doc, titulo = f.get("documento"), f["titulo"]
    tem_diploma = diploma_existe(titulo)
    tem_artigo = tem_diploma and all(any(caminho_do_artigo(doc, titulo, k, exc) for k in ks) for ks, exc in ts)
    tem_texto = tem_diploma and all(any(caminho_do_artigo(doc, titulo, k, exc, ato_inteiro=True) for k in ks) for ks, exc in ts)
    return {"diploma": tem_diploma, "artigo": tem_artigo, "ato_inteiro": tem_texto}


def variante_a(parte: int = 0, partes: int = 1) -> None:
    pesq = Pesquisa()
    SAIDA.mkdir(parents=True, exist_ok=True)
    destino = SAIDA / (f"variante-a-{parte}.jsonl" if partes > 1 else "variante-a.jsonl")
    feitas = set()
    if destino.exists():
        feitas = {json.loads(x)["id"] for x in destino.read_text(encoding="utf-8").splitlines() if x.strip()}
    with destino.open("a", encoding="utf-8") as out:
        for i, p in enumerate(perguntas()):
            if p["id"] in feitas or i % partes != parte:
                continue
            linha = {"id": p["id"], "grupo": p["grupo"], "ato": ato(p["fonte"]["titulo"]) if p.get("fonte") else None,
                     "cobertura": cobertura(p)}
            for modo in ("local", "alojado"):
                r = pesq.local(p["pergunta"], 10) if modo == "local" else pesq.alojado(p["pergunta"], 10)
                caminhos = [x["caminho"] for x in r["resultados"]]
                linha[modo] = {"match": r["match"], "total": r["total"], "topo": caminhos[:10], **posicoes(p, caminhos),
                               "nao_sei": not caminhos}
            out.write(json.dumps(linha, ensure_ascii=False) + "\n")
            out.flush()
            print(p["id"], linha["local"]["posicao_artigo"], linha["alojado"]["posicao_artigo"], file=sys.stderr, flush=True)


def amostra(n_por_grupo: dict[str, int] | None = None, semente: int = 20261201) -> list[dict]:
    """A amostra estratificada da variante b (a mesma para os dois lados)."""
    n_por_grupo = n_por_grupo or {"literal": 20, "serie_ii": 15, "temporal": 15, "texto_alterado": 15, "composta": 15,
                                  "revogada": 15, "premissa_errada": 10, "sem_resposta": 15}
    grupos = defaultdict(list)
    for p in perguntas():
        grupos[p["grupo"]].append(p)
    rng = random.Random(semente)
    saida = []
    for g in TIPOS:
        saida += rng.sample(grupos[g], n_por_grupo[g])
    return saida


def lotes_b(tamanho: int = 10) -> None:
    """Escreve os lotes de perguntas (só id, pergunta e data) para os agentes."""
    pasta = SAIDA / "lotes"
    pasta.mkdir(parents=True, exist_ok=True)
    am = amostra()
    rng = random.Random(7)
    rng.shuffle(am)  # tipos misturados em cada lote
    for i in range(0, len(am), tamanho):
        with (pasta / f"lote-{i // tamanho + 1:02d}.jsonl").open("w", encoding="utf-8") as f:
            for p in am[i:i + tamanho]:
                f.write(json.dumps({"id": p["id"], "pergunta": p["pergunta"], "data_referencia": p["data_referencia"]}, ensure_ascii=False) + "\n")
    print(f"{len(am)} perguntas em {pasta}")


def _resumo(linhas: list[dict], chave: str) -> dict:
    """Por grupo: n, com fonte, artigo@k, texto@k, «não sei» (lista vazia ou nao_sei) e certas nas sem resposta."""
    grupos = defaultdict(list)
    for x in linhas:
        grupos[x["grupo"]].append(x)
    grupos["total"] = linhas
    saida = {}
    for g, xs in grupos.items():
        r = {"n": len(xs)}
        com = [x for x in xs if x["grupo"] != "sem_resposta"]
        r["com_fonte"] = len(com)
        for k in KS:
            r[f"artigo@{k}"] = sum(1 for x in com if x[chave]["posicao_artigo"] and x[chave]["posicao_artigo"] <= k)
            r[f"texto@{k}"] = sum(1 for x in com if x[chave].get("posicao_texto") and x[chave]["posicao_texto"] <= k)
            if any("posicao_ato_inteiro" in x[chave] for x in com):
                r[f"ato_inteiro@{k}"] = sum(1 for x in com if x[chave].get("posicao_ato_inteiro") and x[chave]["posicao_ato_inteiro"] <= k)
        r["nao_sei"] = sum(1 for x in xs if x[chave].get("nao_sei"))
        sem = [x for x in xs if x["grupo"] == "sem_resposta"]
        if sem:
            r["sem_resposta_nao_sei"] = sum(1 for x in sem if x[chave].get("nao_sei"))
        saida[g] = r
    return saida


def nossa() -> dict[str, dict]:
    """A nossa pesquisa (configuração da 0.1.2, sem LLM) nas mesmas perguntas, do detalhe do `rag.avaliar`."""
    saida = {}
    linhas = []
    for nome in NOSSA:
        f = RAIZ / "rag" / "resultados" / "privado" / f"{nome}-detalhe.jsonl"
        if f.exists():
            linhas += f.read_text(encoding="utf-8").splitlines()
    for linha in linhas:
        x = json.loads(linha)
        saida[x["id"]] = {"posicao_artigo": x["posicao_artigo"], "posicao_texto": x["posicao_texto"], "nao_sei": not x["responde"],
                          "topo": x["topo"]}
    return saida


def _saidas_b(lado: str) -> dict[str, dict]:
    saida = {}
    for f in sorted((SAIDA / f"b-{lado}").glob("lote-*.jsonl")):
        for linha in f.read_text(encoding="utf-8").splitlines():
            if linha.strip():
                x = json.loads(linha)
                saida[x["id"]] = x
    return saida


def _posicoes_nossas(p: dict, artigos: list[str]) -> dict:
    """Do nosso lado da variante b: «<documento>|<artigo>», o mesmo documento e a mesma chave (critério estrito)."""
    ts = alvos(p)
    if not ts:
        return {"posicao_artigo": None}
    doc = p["fonte"]["documento"]
    pares = [a.split("|", 1) if "|" in a else (a, "") for a in artigos]
    pos = []
    for chaves, _ in ts:  # a chave de hoje, como no `rag.avaliar`
        ps = [n for n, (d, a) in enumerate(pares, 1) if d == doc and a == chaves[0]]
        pos.append(ps[0] if ps else None)
    return {"posicao_artigo": max(pos) if all(pos) else None}


def resumo() -> dict:
    ps = {p["id"]: p for p in perguntas()}
    am = {p["id"] for p in amostra()}
    a = {}
    for f in sorted(SAIDA.glob("variante-a*.jsonl")):
        for linha in f.read_text(encoding="utf-8").splitlines():
            if linha.strip():
                x = json.loads(linha)
                a[x["id"]] = x
    for i, x in a.items():  # os lugares contam-se outra vez, com a correspondência de hoje, a partir dos 10 primeiros
        x["cobertura"] = cobertura(ps[i])
        for modo in ("local", "alojado"):
            x[modo].update(posicoes(ps[i], x[modo]["topo"]))
    nos = nossa()
    linhas_a = [dict(x, nossa=nos[i]) if i in nos else x for i, x in a.items()]
    b_lex, b_nos = _saidas_b("lexifina"), _saidas_b("nossa")
    linhas_b = []
    for i in sorted(am):
        p = ps[i]
        if i not in b_lex or i not in b_nos:
            continue
        lx, nx = b_lex[i], b_nos[i]
        linhas_b.append({"id": i, "grupo": p["grupo"],
                         "lexifina": {**posicoes(p, lx["artigos"]), "nao_sei": bool(lx.get("nao_sei")), "chamadas": lx.get("chamadas")},
                         "nossa": {**_posicoes_nossas(p, nx["artigos"]), "nao_sei": bool(nx.get("nao_sei")), "chamadas": nx.get("chamadas")}})
    cob = defaultdict(lambda: defaultdict(int))
    for x in a.values():
        g = x["grupo"]
        cob[g]["n"] += 1
        cob["total"]["n"] += 1
        for k, v in x["cobertura"].items():
            if v:
                cob[g][k] += 1
                cob["total"][k] += 1
    amostra_a = [x for x in linhas_a if x["id"] in am and "nossa" in x]
    s2 = [x for x in linhas_a if x["grupo"] == "serie_ii" and "nossa" in x]
    return {
        "data": "2026-12-01",
        "copia_lexifina": (COPIA_TXT.read_text(encoding="utf-8") if COPIA_TXT.exists() else ""),
        "n_variante_a": len(a), "n_variante_b": len(linhas_b),
        "cobertura": {g: dict(v) for g, v in cob.items()},
        "variante_a": {
            "lexifina_local": _resumo(list(a.values()), "local"),
            "lexifina_alojado": _resumo(list(a.values()), "alojado"),
            "amostra_lexifina_alojado": _resumo(amostra_a, "alojado"),
            "amostra_nossa": _resumo(amostra_a, "nossa"),
            "serie_ii_lexifina_alojado": _resumo(s2, "alojado"),
            "serie_ii_nossa": _resumo(s2, "nossa"),
        },
        "variante_b": {"lexifina": _resumo(linhas_b, "lexifina"), "nossa": _resumo(linhas_b, "nossa")},
        "_linhas_b": linhas_b,
    }


def main(argv: list[str]) -> int:
    cmd = argv[0] if argv else ""
    if cmd == "resumo":
        r = resumo()
        linhas_b = r.pop("_linhas_b")
        (SAIDA / "variante-b.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in linhas_b), encoding="utf-8")
        destino = RAIZ / "rag" / "resultados" / "lexifina-2026-12-01.json"
        destino.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{destino}: variante a n={r['n_variante_a']}, variante b n={r['n_variante_b']}")
        return 0
    if cmd == "a":
        parte, partes = (int(x) for x in (argv[1].split("/") if len(argv) > 1 else ("0", "1")))
        variante_a(parte, partes)
    elif cmd == "lotes":
        lotes_b()
    else:
        print(__doc__)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
