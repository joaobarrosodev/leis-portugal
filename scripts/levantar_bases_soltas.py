"""Levanta os registos com «Base N» solta no texto (em vigor ou de vigência desconhecida) e classifica cada um.

Só lê: parte de `reports/inventario-camada-1/leitura-fora-dos-artigos.jsonl` (o inventário da camada 1) e dos
ficheiros de `data/`, e escreve `reports/bases-soltas/registos.jsonl`. Não muda o `data/` nem o índice.

Grupos (por expressões regulares sobre o markdown; é um teto, não uma verificação):

1. uma só numeração, de I a N, sem citações e sem artigos de alteração (no anexo: `1-anexo`; no texto: `1-texto`);
2. uma só numeração, sem citações, mas com falhas ou a começar depois de I (`2-anexo`, `2-texto`);
3. só redação nova citada dentro de artigos de alteração, sem anexo;
4. redação citada nos artigos e bases num `## Anexo`: com uma só numeração de I a N no anexo (`4-anexo-uma-numeracao`)
   ou com várias (`4-anexo-varias-numeracoes`);
5. várias numerações sem citações.
"""

from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path


RAIZ = Path(__file__).resolve().parent.parent
# A mesma forma do `_SOLTA` de `scripts/inventario_camada_1.py`, mais as aspas de abertura de uma citação.
SOLTA = re.compile(r"^(?:\*\*)?(«|\")?Base +([IVXLC]+|\d+)\.?[ªº]?\.?(?:\*\*)?$", re.I)
ALTERACAO = re.compile(r"altera|adita|modifica", re.I)
CONCESSAO = re.compile(r"concess", re.I)
EM_VIGOR_OU_DESCONHECIDA = ("in_force", "partially_in_force", "unknown")
ROMANOS = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}


def numero(s: str) -> int:
    if s.isdigit():
        return int(s)
    s = s.upper()
    return sum(-ROMANOS[c] if i + 1 < len(s) and ROMANOS[s[i + 1]] > ROMANOS[c] else ROMANOS[c] for i, c in enumerate(s))


def numeracoes(ns: list[int]) -> int:
    return (1 + sum(1 for a, b in zip(ns, ns[1:], strict=False) if b <= a)) if ns else 0


def de_1_a_n(ns: list[int]) -> bool:
    return bool(ns) and ns == list(range(1, len(ns) + 1))


def ficheiros_por_id(raiz: Path, ids: set[str]) -> dict[str, str]:
    achados: dict[str, str] = {}
    for topo in ("data/portugal", "data/regional"):
        for pasta, _, nomes in os.walk(raiz / topo):
            for nome in nomes:
                if not nome.endswith(".md"):
                    continue
                caminho = os.path.join(pasta, nome)
                with open(caminho, "rb") as f:
                    m = re.search(r"^id: (\S+)", f.read(800).decode("utf8", "ignore"), re.M)
                if m and m.group(1) in ids:
                    achados[m.group(1)] = os.path.relpath(caminho, raiz)
    return achados


def ler_bases(texto: str) -> list[dict]:
    corpo = texto.split("\n---\n", 1)[1] if texto.startswith("---") else texto
    seccao, artigo, bases = "antes", None, []
    for linha in corpo.split("\n"):
        s = linha.strip()
        if s.startswith("## "):
            if re.match(r"## +anexo", s, re.I):
                seccao, artigo = "anexo", None
            continue
        if s.startswith("###### "):
            artigo = s[7:]
            continue
        m = SOLTA.match(s)
        if m:
            bases.append({"n": numero(m.group(2)), "citada": bool(m.group(1)), "anexo": seccao == "anexo",
                          "em_alteracao": bool(artigo and ALTERACAO.search(artigo))})
    return bases


def grupo(bases: list[dict]) -> str:
    ns = [b["n"] for b in bases]
    no_anexo = [b["n"] for b in bases if b["anexo"]]
    citadas = any(b["citada"] or b["em_alteracao"] for b in bases)
    todas_no_anexo = len(no_anexo) == len(bases)
    if not citadas and numeracoes(ns) == 1:
        return ("1" if de_1_a_n(ns) else "2") + ("-anexo" if todas_no_anexo else "-texto")
    if citadas and not no_anexo:
        return "3"
    if citadas:
        return "4-anexo-uma-numeracao" if de_1_a_n(no_anexo) else "4-anexo-varias-numeracoes"
    return "5"


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--raiz", default=str(RAIZ))
    p.add_argument("--saida", default=None)
    a = p.parse_args(argv)
    raiz = Path(a.raiz)
    linhas = [json.loads(l) for l in open(raiz / "reports/inventario-camada-1/leitura-fora-dos-artigos.jsonl", encoding="utf8")]
    linhas = [r for r in linhas if "Base (solta)" in r["unidades"] and r["estado"] in EM_VIGOR_OU_DESCONHECIDA]
    caminhos = ficheiros_por_id(raiz, {r["id"] for r in linhas})
    saida = []
    for r in linhas:
        bases = ler_bases((raiz / caminhos[r["id"]]).read_text(encoding="utf8"))
        ns = [b["n"] for b in bases]
        no_anexo = [b["n"] for b in bases if b["anexo"]]
        saida.append({
            "id": r["id"], "titulo": r["titulo"], "data": r["data"], "tipo": r["tipo"], "estado": r["estado"],
            "no_indice": r["no_indice"], "sumario": (r.get("sumario") or "")[:160], "ficheiro": caminhos[r["id"]],
            "bases_inventario": r["unidades"]["Base (solta)"], "destino": r["destino"].get("Base (solta)", {}),
            "bases_lidas": len(bases), "numeracoes": numeracoes(ns), "citadas": sum(b["citada"] for b in bases),
            "em_artigo_de_alteracao": sum(b["em_alteracao"] for b in bases), "em_anexo": len(no_anexo),
            "numeracoes_no_anexo": numeracoes(no_anexo), "contigua_de_1_a_n": de_1_a_n(ns),
            "anexo_contiguo_de_1_a_n": de_1_a_n(no_anexo),
            "concessao": bool(CONCESSAO.search((r.get("sumario") or "") + " " + r["titulo"])),
            "citado_por_vigentes": r["citado_por_vigentes"], "grupo": grupo(bases)})
    saida.sort(key=lambda x: (x["grupo"], x["data"] or "", x["titulo"]))
    destino = Path(a.saida) if a.saida else raiz / "reports/bases-soltas/registos.jsonl"
    destino.parent.mkdir(parents=True, exist_ok=True)
    with open(destino, "w", encoding="utf8") as f:
        for x in saida:
            f.write(json.dumps(x, ensure_ascii=False) + "\n")
    print(f"{len(saida)} registos, {sum(x['bases_inventario'] for x in saida)} bases no inventário → {destino}")


if __name__ == "__main__":
    main()
