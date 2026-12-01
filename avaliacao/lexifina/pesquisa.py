"""Reprodução local da pesquisa `search_law` da lexifina, sobre uma cópia dos seus repositórios de Portugal.

Não é o serviço alojado. Não se corre código da lexifina: o código deles (`tools/mcp_server.py` do
`lexifina/global-law`, CC0) leu-se como texto, e o que faz reproduz-se aqui. Há dois modos:

- `local`: o que o código CC0 faz sem o índice privado do servidor alojado (`search_index` é `None`).
  `git grep -E -i` da frase, com os traços, as aspas e os espaços em qualquer das formas (`loose_pattern`),
  em partes de palavras, e os ficheiros pela ordem dos caminhos, corpus a corpus.
- `alojado`: o que a documentação (`MCP.md`) e a descrição da ferramenta dizem do servidor alojado, que tem
  um índice próprio e privado. A frase como palavras inteiras, sem olhar a maiúsculas nem acentos. Quando
  nenhum ficheiro a tem, os ficheiros com todas as palavras; quando nenhum as tem todas, os que têm mais
  palavras («most_words»). Por omissão (`order: relevance`), «as disposições em que as palavras aparecem
  mais vêm primeiro». Como o índice deles ordena de facto não está publicado: aqui ordena-se pelo número de
  palavras diferentes da consulta que o ficheiro tem, depois pelas ocorrências, depois pelo caminho.

Os ficheiros que contam são os do `search_law`: `.md`, fora de `NOT_LAW` (README, LICENSE, `data/`,
`tools/` e afins). Entra a jurisprudência que está dentro do `portugal-law`, como no código deles.

    python avaliacao/lexifina/pesquisa.py indexar              # uma vez: .cache/lexifina/indice.sqlite
    python avaliacao/lexifina/pesquisa.py procurar "prazo de reclamação" [--modo local] [-n 30]
    python avaliacao/lexifina/pesquisa.py ler portugal/national/acts/codigos/codigo-civil/artigo-1022.md
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import sys
import unicodedata
from collections import Counter
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[2]
COPIA = Path(os.environ.get("LEXIFINA_COPIA", RAIZ / ".cache" / "lexifina"))
INDICE = COPIA / "indice.sqlite"
CORPORA = ("portugal/azores/acts", "portugal/madeira/acts", "portugal/national/acts")  # a ordem servida: sorted()

# tools/mcp_server.py, NOT_LAW (global-law 061f4db, 2026-12-01)
NOT_LAW = re.compile(r'(^|/)(README|LICENSE|REPRODUCE|KORREKTUREN|CHANGELOG|RESEARCH)[^/]*$|(^|/)(tools|tests|data|build|\.github)/'
                     r'|^(AGENTS|CLAUDE|ACTS|SOURCES|CONTRIBUTING|SECURITY|NOTICE|CITATION)\.md$'
                     r'|(^|/)acts/tribunais/|^tribunais/')
# tools/mcp_server.py, VARIANTS (traços, aspas e espaços nas suas formas tipográficas), reduzido ao que o português usa.
TRACOS = "-‐‑‒–—―−"
ASPAS = "\"“”„«»"
APOSTROFOS = "'‘’‚`´"


def conta(rel: str) -> bool:
    """Se o `search_law` conta o ficheiro (caminho dentro do corpus): `indexed_file` do código deles."""
    return rel.endswith(".md") and not NOT_LAW.search(rel) and not rel.startswith(":")


def palavras(texto: str) -> list[str]:
    """As palavras como o índice alojado as compara: sem maiúsculas nem acentos, inteiras (unicode61 do SQLite)."""
    sem = "".join(c for c in unicodedata.normalize("NFKD", texto) if not unicodedata.combining(c))
    return re.findall(r"[^\W_]+", sem.lower())


def padrao_solto(texto: str) -> re.Pattern:
    """`loose_pattern` do código deles, para o modo local: a frase em partes de palavras, maiúsculas indiferentes."""
    partes = []
    for ch in re.sub(r"\s+", " ", texto):
        if ch in TRACOS:
            partes.append("[" + re.escape(TRACOS) + "]")
        elif ch in ASPAS:
            partes.append("[" + re.escape(ASPAS) + "]")
        elif ch in APOSTROFOS:
            partes.append("[" + re.escape(APOSTROFOS) + "]")
        elif ch == " ":
            partes.append(" ")  # git grep por linha: um espaço é um espaço (o padrão não junta linhas)
        else:
            partes.append(re.escape(ch))
    return re.compile("".join(partes), re.IGNORECASE)


def ficheiros():
    for corpus in CORPORA:
        base = COPIA / corpus
        for pasta, subpastas, nomes in os.walk(base):
            subpastas.sort()
            for nome in sorted(nomes):
                rel = os.path.relpath(os.path.join(pasta, nome), base)
                if conta(rel.replace(os.sep, "/")):
                    yield corpus, rel.replace(os.sep, "/")


def indexar() -> None:
    tmp = INDICE.with_suffix(".tmp")
    tmp.unlink(missing_ok=True)
    con = sqlite3.connect(tmp)
    con.execute("CREATE TABLE ficheiros (id INTEGER PRIMARY KEY, caminho TEXT UNIQUE, corpus TEXT, titulo TEXT)")
    con.execute("CREATE VIRTUAL TABLE fts USING fts5(texto, content='', tokenize='unicode61 remove_diacritics 2')")
    n = 0
    lote = []
    for corpus, rel in ficheiros():
        caminho = f"{corpus}/{rel}"
        texto = (COPIA / caminho).read_text(encoding="utf-8", errors="replace")
        titulo = next((linha.lstrip("# ").strip() for linha in texto.splitlines() if linha.startswith("#")), "")
        n += 1
        lote.append((n, caminho, corpus, titulo, texto))
        if len(lote) >= 5000:
            _gravar(con, lote)
            lote = []
            print(f"{n} ficheiros", file=sys.stderr, flush=True)
    _gravar(con, lote)
    con.commit()
    con.close()
    os.replace(tmp, INDICE)
    print(f"{n} ficheiros em {INDICE}", file=sys.stderr)


def _gravar(con, lote) -> None:
    con.executemany("INSERT INTO ficheiros VALUES (?, ?, ?, ?)", [(i, c, co, t) for i, c, co, t, _ in lote])
    con.executemany("INSERT INTO fts(rowid, texto) VALUES (?, ?)", [(i, tx) for i, _, _, _, tx in lote])


class Pesquisa:
    def __init__(self, indice: Path = INDICE):
        self.con = sqlite3.connect(f"file:{indice}?mode=ro", uri=True)
        self.con.execute("CREATE VIRTUAL TABLE temp.vocab USING fts5vocab(main, fts, instance)")
        self._cache: dict[str, frozenset] = {}

    def caminho(self, rowid: int) -> str:
        return self.con.execute("SELECT caminho FROM ficheiros WHERE id = ?", (rowid,)).fetchone()[0]

    def _match(self, expr: str) -> list[int]:
        return [r for (r,) in self.con.execute("SELECT rowid FROM fts WHERE fts MATCH ?", (expr,))]

    def _palavra(self, p: str) -> frozenset:
        if p not in self._cache:
            if len(self._cache) > 60:
                self._cache.clear()
            self._cache[p] = frozenset(self._match(f'"{p}"'))
        return self._cache[p]

    def _texto(self, rowid: int) -> str:
        return (COPIA / self.caminho(rowid)).read_text(encoding="utf-8", errors="replace")

    def local(self, consulta: str, n: int = 30) -> dict:
        """O código CC0 sem índice: a frase (partes de palavras, maiúsculas indiferentes), pela ordem dos caminhos."""
        ps = palavras(consulta)
        if not ps:
            return {"modo": "local", "match": None, "total": 0, "resultados": []}
        # Candidatos pela frase de palavras inteiras sem a primeira e a última (podem ser partes de palavras):
        # quem tem a frase em partes de palavras tem estas no meio, inteiras. Depois confirma-se com o padrão.
        meio = ps[1:-1] if len(ps) > 2 else []
        cands = self._match('"' + " ".join(meio) + '"') if meio else None
        padrao = padrao_solto(consulta)
        achados = []
        if cands is None:  # uma ou duas palavras: lê-se tudo o que tem as partes (caro, só para consultas curtas)
            cands = [r for (r,) in self.con.execute("SELECT id FROM ficheiros")]
        for r in sorted(cands, key=lambda r: self.caminho(r).encode()):
            if any(padrao.search(linha) for linha in self._texto(r).splitlines()):
                achados.append(self.caminho(r))
        return {"modo": "local", "match": "phrase" if achados else None, "total": len(achados),
                "resultados": [{"caminho": c} for c in achados[:n]]}

    def alojado(self, consulta: str, n: int = 30) -> dict:
        """O que a documentação diz do servidor alojado (frase → todas as palavras → mais palavras), por relevância."""
        ps = palavras(consulta)
        if not ps:
            return {"modo": "alojado", "match": None, "total": 0, "resultados": []}
        unicas = list(dict.fromkeys(ps))
        match, cands = "phrase", self._match('"' + " ".join(ps) + '"')
        if not cands:
            match = "all_words"
            conjuntos = sorted((self._palavra(p) for p in unicas), key=len)
            comuns = set(conjuntos[0]).intersection(*conjuntos[1:]) if conjuntos else set()
            cands = list(comuns)
        cands = list(set(cands) - self._fora())
        quantas: Counter = Counter()
        if not cands:
            match = "most_words"
            fora = self._fora()
            for p in unicas:
                quantas.update(r for r in self._palavra(p) if r not in fora)
            if not quantas:
                return {"modo": "alojado", "match": None, "total": 0, "resultados": []}
            melhor = max(quantas.values())
            cands = [r for r, q in quantas.items() if q == melhor]
        if not cands:
            return {"modo": "alojado", "match": None, "total": 0, "resultados": []}
        # A ordem: mais palavras diferentes da consulta, depois mais ocorrências, depois o caminho. As ocorrências
        # contam-se no índice (fts5vocab), só das palavras que estão em menos de 20 % dos ficheiros: «de», «a», «o»
        # estão em quase todos e só dariam a vantagem aos textos compridos. É aqui que esta reprodução mais pode
        # divergir do índice deles, que não está publicado.
        cset = set(cands) - self._fora()
        if not cset:
            return {"modo": "alojado", "match": None, "total": 0, "resultados": []}
        palavras_tem: Counter = Counter()
        for p in unicas:
            palavras_tem.update(r for r in self._palavra(p) if r in cset)
        ocorr: Counter = Counter()
        for p in unicas:
            if len(self._palavra(p)) <= 0.2 * self._n_ficheiros():
                for (doc,) in self.con.execute("SELECT doc FROM temp.vocab WHERE term = ?", (p,)):
                    if doc in cset:
                        ocorr[doc] += 1
        pontos = sorted((-palavras_tem[r], -ocorr[r], r) for r in cset)
        topo = [(a, b, r) for a, b, r in pontos[: max(n, 200)]]
        topo.sort(key=lambda x: (x[0], x[1], self.caminho(x[2]).encode()))
        return {"modo": "alojado", "match": match, "total": len(cset),
                "palavras_no_melhor": -topo[0][0] if topo else 0, "de_palavras": len(unicas),
                "resultados": [{"caminho": self.caminho(r), "palavras": -a, "ocorrencias": -b} for a, b, r in topo[:n]]}

    def _fora(self) -> frozenset:
        """No modo alojado, a jurisprudência e os debates do parlamento que estão dentro do `portugal-law` ficam de fora:
        a documentação diz que o `search_law` pesquisa a lei e deixa a jurisprudência de fora («leave case law out»)."""
        if not hasattr(self, "_fora_ids"):
            self._fora_ids = frozenset(r for (r,) in self.con.execute(
                "SELECT id FROM ficheiros WHERE caminho LIKE 'portugal/national/acts/jurisprudencia/%' "
                "OR caminho LIKE 'portugal/national/acts/parlamento/%'"))
        return self._fora_ids

    def _n_ficheiros(self) -> int:
        if not hasattr(self, "_n"):
            self._n = self.con.execute("SELECT count(*) FROM ficheiros").fetchone()[0]
        return self._n


def excerto(caminho: str, consulta: str, linhas: int = 3) -> list[str]:
    alvo = set(palavras(consulta))
    texto = (COPIA / caminho).read_text(encoding="utf-8", errors="replace").splitlines()
    pont = sorted(((-len(alvo & set(palavras(linha))), i) for i, linha in enumerate(texto) if linha.strip()), key=lambda x: x)
    return [texto[i].strip()[:400] for _, i in sorted(pont[:linhas], key=lambda x: x[1])]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("indexar")
    a = sub.add_parser("procurar")
    a.add_argument("consulta")
    a.add_argument("--modo", choices=("alojado", "local"), default="alojado")
    a.add_argument("-n", type=int, default=30)
    b = sub.add_parser("ler")
    b.add_argument("caminho")
    args = ap.parse_args(argv)
    if args.cmd == "indexar":
        indexar()
        return 0
    if args.cmd == "ler":
        rel = args.caminho.strip().lstrip("/")
        alvo = (COPIA / rel).resolve()
        if not str(alvo).startswith(str(COPIA.resolve()) + os.sep) or not any(rel.startswith(c) for c in CORPORA):
            print("Caminho fora da cópia da lexifina.")
            return 1
        if alvo.is_dir():
            alvo = alvo / "README.md"
        if not alvo.exists():
            print(f"Não existe: {rel}")
            return 1
        texto = alvo.read_text(encoding="utf-8", errors="replace")
        print(texto[:12000] + ("\n[…]" if len(texto) > 12000 else ""))
        return 0
    p = Pesquisa()
    r = p.alojado(args.consulta, args.n) if args.modo == "alojado" else p.local(args.consulta, args.n)
    for x in r["resultados"]:
        x["titulo"] = p.con.execute("SELECT titulo FROM ficheiros WHERE caminho = ?", (x["caminho"],)).fetchone()[0]
        x["excerto"] = excerto(x["caminho"], args.consulta)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
