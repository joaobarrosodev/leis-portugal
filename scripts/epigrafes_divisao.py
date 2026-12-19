"""Epígrafes de artigo que o conversor do DRE transformou em título de divisão (só leitura do `data/`).

Antes da correção de 18/12/2026 em `src/leis_portugal/sources/dre/html.py`, a epígrafe de um artigo que começa
pela palavra de uma divisão («Livro de reclamações», «Título executivo», «Divisão de Informática») não se juntava
ao «Artigo N.º» e ficava como título (`## Livro de reclamações`). Este script procura, em todo o `data/`, um
`###### Artigo …` sem epígrafe seguido logo de um título de nível 2 a 5, e separa com a regra do conversor
(`DreHtmlConverter._division_like_epigraph`) as epígrafes das divisões verdadeiras («TÍTULO II», «ANEXO I»).

Escreve:
- `reports/epigrafes-divisao-reconverter.jsonl`: os registos do texto publicado do DRE a recolher de novo, com
  `leis-portugal collect dre --refs` (um por linha, com `dre_path` e os artigos);
- `reports/epigrafes-divisao-consolidados.jsonl`: os consolidados do leis-portugal (`consolidacao/`) com o mesmo
  defeito, que uma recolha do DRE não muda (o consolidado tem precedência sobre o texto publicado);
- a contagem por fonte e por palavra inicial, na saída.

Uso: PYTHONPATH=src python scripts/epigrafes_divisao.py [--workers 4]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

from leis_portugal.sources.dre.html import DreHtmlConverter


RAIZ = Path(__file__).resolve().parents[1]
_ARTIGO = re.compile(r"^###### ((?:Artigo|Base)\s+\S.*)$")
_TITULO = re.compile(r"^#{2,5} (.+)$")


def _campo(cabecalho: str, padrao: str) -> str | None:
    match = re.search(padrao, cabecalho, re.MULTILINE)
    return match.group(1).strip("'") if match else None


def ler(caminho: str) -> dict | None:
    try:
        texto = Path(caminho).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    if "###### " not in texto:
        return None
    fim = texto.find("\n---", 4)
    cabecalho, linhas = texto[:fim], texto[fim:].split("\n")
    if _campo(cabecalho, r"^source:\n  id: (\S+)") != "dre":
        return None
    epigrafes, divisoes = [], []
    for i, linha in enumerate(linhas):
        artigo = _ARTIGO.match(linha)
        if not artigo or " — " in artigo.group(1):
            continue
        j = i + 1
        while j < len(linhas) and not linhas[j].strip():
            j += 1
        titulo = _TITULO.match(linhas[j]) if j < len(linhas) else None
        if not titulo:
            continue
        par = {"artigo": artigo.group(1), "epigrafe": titulo.group(1)}
        (epigrafes if DreHtmlConverter._division_like_epigraph(titulo.group(1)) else divisoes).append(par)
    if not epigrafes and not divisoes:
        return None
    return {
        "path": os.path.relpath(caminho, RAIZ),
        "id": _campo(cabecalho, r"^id: (\S+)"),
        "dre_path": _campo(cabecalho, r"^  dre_path: (\S+)"),
        "document_type": _campo(cabecalho, r"^document_type: (\S+)"),
        "retrieved_at": _campo(cabecalho, r"^  retrieved_at: (\S+)"),
        "fonte": "consolidado-leis-portugal" if _campo(cabecalho, r"^version:\n  kind: (\S+)") == "consolidated" else "dre-texto-publicado",
        "artigos": epigrafes,
        "divisoes": divisoes,
    }


def _ficheiros():
    for pasta, _, nomes in os.walk(RAIZ / "data"):
        for nome in nomes:
            if nome.endswith(".md"):
                yield os.path.join(pasta, nome)


def _palavra(texto: str) -> str:
    return re.sub(r"[^A-ZÇÃÍ]", "", texto.split()[0].upper())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    sys.path.insert(0, str(RAIZ))
    from rag.indice import fora_por_omissao

    with Pool(args.workers) as pool:
        registos = [r for r in pool.imap_unordered(ler, _ficheiros(), chunksize=200) if r]
    registos.sort(key=lambda r: r["path"])
    artigos, com, divisoes = Counter(), Counter(), Counter()
    saidas = {"dre-texto-publicado": [], "consolidado-leis-portugal": []}
    for r in registos:
        for par in r["artigos"]:
            artigos[(r["fonte"], _palavra(par["epigrafe"]))] += 1
        for palavra in {_palavra(par["epigrafe"]) for par in r["artigos"]}:
            com[(r["fonte"], palavra)] += 1
        for par in r["divisoes"]:
            divisoes[(r["fonte"], _palavra(par["epigrafe"]))] += 1
        if r["artigos"]:
            r["indice"] = "so_referencia" if fora_por_omissao(r["document_type"] or "", r["retrieved_at"]) else "indice"
            saidas[r["fonte"]].append({k: r[k] for k in ("path", "id", "dre_path", "document_type", "indice", "artigos")})
    for nome, fonte in (("epigrafes-divisao-reconverter.jsonl", "dre-texto-publicado"), ("epigrafes-divisao-consolidados.jsonl", "consolidado-leis-portugal")):
        with (RAIZ / "reports" / nome).open("w", encoding="utf-8") as saida:
            for r in saidas[fonte]:
                saida.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("fonte | palavra | artigos com a epígrafe como título | registos")
    for chave in sorted(artigos):
        print(f"{chave[0]} | {chave[1]} | {artigos[chave]} | {com[chave]}")
    print("\nficam divisões (logo a seguir a um artigo sem epígrafe):")
    for chave in sorted(divisoes):
        print(f"{chave[0]} | {chave[1]} | {divisoes[chave]}")
    for fonte, lista in saidas.items():
        por_indice = Counter()
        for r in lista:
            por_indice[r["indice"]] += len(r["artigos"])
        print(f"\n{fonte}: {len(lista)} registos, {sum(len(r['artigos']) for r in lista)} artigos; no índice {dict(por_indice)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
