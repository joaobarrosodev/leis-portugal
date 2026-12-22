"""Mede o que os acórdãos acrescentam: perguntas do tipo «como é que os tribunais costumam decidir isto?».

    python avaliacao/jurisprudencia/medir.py verificar
    python avaliacao/jurisprudencia/medir.py cobertura --recolha recolhas/dgsi
    python avaliacao/jurisprudencia/medir.py pesquisa --respostas depois.jsonl --antes antes.jsonl
    python avaliacao/jurisprudencia/medir.py por-julgar --respostas depois.jsonl --saida por-julgar.jsonl
    python avaliacao/jurisprudencia/medir.py juizes --a juiz-a.jsonl --b juiz-b.jsonl

O sistema medido grava uma linha por pergunta: `{"id": "jur-001", "acordaos": ["pt:dgsi:jstj:…", …],
"resposta": "…"}`, com os acórdãos pela ordem em que os encontrou. O que cada número quer dizer está no README.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from math import comb, sqrt
from pathlib import Path


PASTA = Path(__file__).resolve().parent
PERGUNTAS = PASTA / "perguntas.jsonl"
TIPOS = ("orientacao", "divergencia", "premissa_errada", "sem_resposta")
KS = (1, 5, 10)
VEREDICTOS = ("certa", "parcial", "errada", "recusa")

CAMPOS = {"id", "tipo", "area", "pergunta", "data_referencia", "resposta", "pontos", "acordaos", "notas"}
CAMPOS_ACORDAO = {"id", "tribunal", "processo", "data", "url", "no_dr"}
_ID = re.compile(r"pt:dgsi:([a-z]+):([0-9A-F]{32})")
_DR = re.compile(r"pt:dre:\d+:por")
# O que nunca pode estar no conjunto: contactos e identificadores de pessoas, e a pseudonimização dos acórdãos (AA, BB…),
# que só apareceria se se tivesse copiado texto.
_PESSOAIS = {
    "correio eletrónico": re.compile(r"[\w.+-]+@[\w-]+\.\w+"),
    "número de 9 algarismos": re.compile(r"(?<!\d)\d{3}\s?\d{3}\s?\d{3}(?!\d)"),
    "matrícula": re.compile(r"\b(?:[A-Z]{2}-\d{2}-(?:\d{2}|[A-Z]{2})|\d{2}-(?:[A-Z]{2}-\d{2}|\d{2}-[A-Z]{2}))\b"),
    "parte pseudonimizada": re.compile(r"\b([A-Z])\1\b"),
}


def ler(caminho: Path) -> list[dict]:
    with Path(caminho).open(encoding="utf-8") as f:
        return [json.loads(linha) for linha in f if linha.strip()]


def por_id(linhas: list[dict], caminho: Path | str, ids: set[str]) -> dict[str, dict]:
    """As linhas por pergunta. Uma pergunta em falta, repetida ou desconhecida pára a medição: mudava o n sem se ver."""
    contagem = Counter(x["id"] for x in linhas)
    problemas = [f"repetida {i}" for i, n in contagem.items() if n > 1]
    problemas += [f"em falta {i}" for i in sorted(ids - set(contagem))] + [f"desconhecida {i}" for i in sorted(set(contagem) - ids)]
    if problemas:
        raise SystemExit(f"{caminho}: " + "; ".join(problemas))
    return {x["id"]: x for x in linhas}


# ------------------------------------------------------------------ verificar


def erros(perguntas: list[dict]) -> list[str]:
    saida: list[str] = []
    vistos: set[str] = set()
    for p in perguntas:
        i = p.get("id", "?")
        if i in vistos:
            saida.append(f"{i}: id repetido")
        vistos.add(i)
        if extra := set(p) - CAMPOS:
            saida.append(f"{i}: campos a mais {sorted(extra)}")
        if falta := CAMPOS - {"notas"} - set(p):
            saida.append(f"{i}: campos em falta {sorted(falta)}")
            continue
        if p["tipo"] not in TIPOS:
            saida.append(f"{i}: tipo desconhecido {p['tipo']}")
        if not p["pontos"]:
            saida.append(f"{i}: sem pontos essenciais")
        if (p["tipo"] == "sem_resposta") == bool(p["acordaos"]):
            saida.append(f"{i}: só as perguntas sem resposta ficam sem acórdãos")
        if p["tipo"] == "divergencia" and len(p["acordaos"]) < 2:
            saida.append(f"{i}: uma divergência precisa de dois acórdãos")
        for a in p["acordaos"]:
            m = _ID.fullmatch(a.get("id", ""))
            if not m:
                saida.append(f"{i}: id de acórdão inválido {a.get('id')}")
                continue
            if extra := set(a) - CAMPOS_ACORDAO:
                saida.append(f"{i}: o acórdão só leva processo, tribunal, data e ligação; a mais {sorted(extra)}")
            if f"/{m[1]}.nsf/" not in a["url"] or f"/{m[2].lower()}?" not in a["url"].lower():
                saida.append(f"{i}: a ligação não é a do acórdão {a['id']}")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", a["data"]) or a["data"] > p["data_referencia"]:
                saida.append(f"{i}: data do acórdão {a['data']}")
            if "no_dr" in a and not _DR.fullmatch(a["no_dr"]):
                saida.append(f"{i}: no_dr inválido {a['no_dr']}")
        if len({a.get("id") for a in p["acordaos"]}) != len(p["acordaos"]):
            saida.append(f"{i}: acórdão repetido")
        texto = "\n".join([p["pergunta"], p["resposta"], p.get("notas", ""), *p["pontos"]])
        saida += [f"{i}: {nome} no texto" for nome, padrao in _PESSOAIS.items() if padrao.search(texto)]
    return saida


# ------------------------------------------------------------------ pesquisa


def servem(p: dict, julgados: dict[str, set[str]]) -> set[str]:
    """Os acórdãos que contam como certos: os esperados (também pelo id do DR) e os que os dois juízes aceitaram."""
    return {a[c] for a in p["acordaos"] for c in ("id", "no_dr") if c in a} | julgados.get(p["id"], set())


def pontuar(p: dict, encontrados: list[str], julgados: dict[str, set[str]]) -> dict:
    certos = servem(p, julgados)
    posicao = next((n for n, a in enumerate(encontrados, 1) if a in certos), None)
    dez = set(encontrados[:10])
    achados = sum(bool({a["id"], a.get("no_dr")} & dez) for a in p["acordaos"])
    return {"id": p["id"], "tipo": p["tipo"], "posicao": posicao, "esperados": len(p["acordaos"]), "achados_10": achados}


def wilson(k: int, n: int) -> tuple[float, float]:
    """Intervalo de 95 % para k em n (Wilson), em percentagem."""
    if not n:
        return 0.0, 0.0
    z, f = 1.96, k / n
    centro, raio = f + z * z / (2 * n), z * sqrt(f * (1 - f) / n + z * z / (4 * n * n))
    return 100 * (centro - raio) / (1 + z * z / n), 100 * (centro + raio) / (1 + z * z / n)


def mcnemar(ganhos: int, perdas: int) -> float:
    """O p bilateral exato de ganhos e perdas emparelhados."""
    n = ganhos + perdas
    return min(1.0, 2 * sum(comb(n, i) for i in range(min(ganhos, perdas) + 1)) / 2**n) if n else 1.0


def acerta(linha: dict, k: int) -> bool:
    return linha["posicao"] is not None and linha["posicao"] <= k


def resumo_pesquisa(linhas: list[dict]) -> dict[str, dict]:
    grupos: dict[str, list[dict]] = defaultdict(list)
    for x in linhas:
        grupos[x["tipo"]].append(x)
        grupos["total"].append(x)
    return {
        nome: {
            "n": len(g),
            **{f"acordao@{k}": sum(acerta(x, k) for x in g) for k in KS},
            "esperados": sum(x["esperados"] for x in g),
            "esperados@10": sum(x["achados_10"] for x in g),
        }
        for nome, g in grupos.items()
    }


def ler_julgados(caminhos: list[Path] | None) -> dict[str, set[str]]:
    """Os acórdãos fora da lista que os dois juízes disseram que servem. Com um só juiz não conta nenhum."""
    if not caminhos:
        return {}
    if len(caminhos) != 2:
        raise SystemExit("--julgados precisa dos ficheiros dos dois juízes")
    aceites = [{(x["id"], x["acordao"]) for x in ler(c) if x["serve"] is True} for c in caminhos]
    saida: dict[str, set[str]] = defaultdict(set)
    for pergunta, acordao in aceites[0] & aceites[1]:
        saida[pergunta].add(acordao)
    return saida


def medir_pesquisa(perguntas: list[dict], respostas: Path, julgados: dict[str, set[str]]) -> list[dict]:
    lidas = por_id(ler(respostas), respostas, {p["id"] for p in perguntas})
    return [pontuar(p, lidas[p["id"]].get("acordaos") or [], julgados) for p in perguntas if p["tipo"] != "sem_resposta"]


def por_julgar(perguntas: list[dict], ficheiros: list[Path], julgados: dict[str, set[str]]) -> list[dict]:
    """Os acórdãos dos 10 primeiros que não estão na lista, de todas as corridas juntas e sem dizer de qual vieram."""
    novos: dict[str, set[str]] = defaultdict(set)
    ids = {p["id"] for p in perguntas}
    for ficheiro in ficheiros:
        for i, x in por_id(ler(ficheiro), ficheiro, ids).items():
            novos[i].update((x.get("acordaos") or [])[:10])
    return [
        {"id": p["id"], "pergunta": p["pergunta"], "resposta": p["resposta"], "pontos": p["pontos"], "acordao": a}
        for p in perguntas
        if p["tipo"] != "sem_resposta"
        for a in sorted(novos[p["id"]] - servem(p, julgados))
    ]


# ------------------------------------------------------------------ juízes


def juntar_juizes(perguntas: list[dict], a: dict[str, dict], b: dict[str, dict]) -> dict[str, dict]:
    """Certa só com os dois juízes; errada (ou com um acórdão inventado) basta um."""
    grupos: dict[str, Counter] = defaultdict(Counter)
    for p in perguntas:
        dois = [a[p["id"]], b[p["id"]]]
        for x in dois:
            if x["veredicto"] not in VEREDICTOS:
                raise SystemExit(f"{p['id']}: veredicto desconhecido {x['veredicto']}")
        inventado = any(x.get("acordao_inventado") for x in dois)
        vs = [x["veredicto"] for x in dois]
        if "errada" in vs or inventado:
            final = "errada"
        elif vs[0] == vs[1]:
            final = vs[0]
        else:
            final = "parcial"
        for nome in (p["tipo"], "total"):
            grupos[nome].update({"n": 1, final: 1, "acordao_inventado": int(inventado), "discordancias": int(vs[0] != vs[1])})
    return {nome: {c: g[c] for c in ("n", *VEREDICTOS, "acordao_inventado", "discordancias")} for nome, g in grupos.items()}


# ------------------------------------------------------------------ comandos


def _pesquisa(args, perguntas: list[dict]) -> int:
    julgados = ler_julgados(args.julgados)
    linhas = medir_pesquisa(perguntas, args.respostas, julgados)
    resumo = resumo_pesquisa(linhas)
    print("| Tipo | n | acórdão@1 | acórdão@5 | acórdão@10 | IC 95 % do @10 | esperados nos 10 |\n|---|--:|--:|--:|--:|--:|--:|")
    for nome in (*TIPOS[:3], "total"):
        if r := resumo.get(nome):
            baixo, alto = wilson(r["acordao@10"], r["n"])
            print(f"| {nome} | {r['n']} | {r['acordao@1']} | {r['acordao@5']} | {r['acordao@10']} | {baixo:.0f}–{alto:.0f} % "
                  f"| {r['esperados@10']} de {r['esperados']} |")
    if args.antes:
        antes = {x["id"]: x for x in medir_pesquisa(perguntas, args.antes, julgados)}
        for k in KS:
            ganhos = [x["id"] for x in linhas if acerta(x, k) and not acerta(antes[x["id"]], k)]
            perdas = [x["id"] for x in linhas if not acerta(x, k) and acerta(antes[x["id"]], k)]
            print(f"\n@{k}: {len(ganhos)} ganhos, {len(perdas)} perdas (p = {mcnemar(len(ganhos), len(perdas)):.3f})"
                  + (f"; perdas: {', '.join(perdas)}" if perdas else ""))
    faltam = len(por_julgar(perguntas, [args.respostas], julgados))
    print(f"\n{faltam} acórdãos nos 10 primeiros fora da lista: até os dois juízes os verem, estes números são um mínimo.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--perguntas", type=Path, default=PERGUNTAS)
    comandos = parser.add_subparsers(dest="comando", required=True)
    comandos.add_parser("verificar", help="a forma do conjunto e o que não pode lá estar")
    c = comandos.add_parser("cobertura", help="que acórdãos esperados já estão na recolha local")
    c.add_argument("--recolha", type=Path, required=True, help="a pasta com os <base>.jsonl do `collect dgsi`")
    c = comandos.add_parser("pesquisa", help="os acórdãos encontrados contra os esperados")
    c.add_argument("--respostas", type=Path, required=True)
    c.add_argument("--antes", type=Path, help="outra corrida, para os ganhos e as perdas")
    c.add_argument("--julgados", type=Path, nargs=2, help="os ficheiros dos dois juízes de relevância")
    c = comandos.add_parser("por-julgar", help="os acórdãos fora da lista, para os juízes de relevância")
    c.add_argument("--respostas", type=Path, nargs="+", required=True)
    c.add_argument("--julgados", type=Path, nargs=2)
    c.add_argument("--saida", type=Path, required=True)
    c = comandos.add_parser("juizes", help="junta os veredictos dos dois juízes das respostas")
    c.add_argument("--a", type=Path, required=True)
    c.add_argument("--b", type=Path, required=True)
    args = parser.parse_args(argv)
    perguntas = ler(args.perguntas)
    ids = {p["id"] for p in perguntas}

    if args.comando == "verificar":
        lista = erros(perguntas)
        print("\n".join(lista) or "0 erros")
        print(f"{len(perguntas)} perguntas:", ", ".join(f"{n} {t}" for t, n in Counter(p["tipo"] for p in perguntas).items()))
        return 1 if lista else 0
    if args.comando == "cobertura":
        esperados = {a["id"]: p["id"] for p in perguntas for a in p["acordaos"]}
        achados: set[str] = set()
        for ficheiro in sorted(args.recolha.glob("*.jsonl")):
            if ficheiro.name.endswith(".falhas.jsonl"):
                continue
            with ficheiro.open(encoding="utf-8") as f:
                for linha in f:
                    # Só se lê o id: os ficheiros têm gigabytes de texto.
                    if (m := _ID.search(linha[:200])) and m[0] in esperados:
                        achados.add(m[0])
        print(f"{len(achados)} de {len(esperados)} acórdãos esperados na recolha")
        for a in sorted(set(esperados) - achados):
            print(f"  falta {a} ({esperados[a]})")
        return 0
    if args.comando == "pesquisa":
        return _pesquisa(args, perguntas)
    if args.comando == "por-julgar":
        linhas = por_julgar(perguntas, args.respostas, ler_julgados(args.julgados))
        args.saida.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in linhas), encoding="utf-8")
        print(f"{len(linhas)} pares pergunta e acórdão por julgar")
        return 0
    resumo = juntar_juizes(perguntas, por_id(ler(args.a), args.a, ids), por_id(ler(args.b), args.b, ids))
    print(json.dumps(resumo, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
