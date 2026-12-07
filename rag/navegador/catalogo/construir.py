"""O catálogo para a pesquisa de diplomas no browser: título, número, data, tipo, estado, fonte oficial e sumário.

Protótipo de 01/12/2026 (`reports/usar-sem-instalar.md`), **não publicado**: a página `index.html` desta pasta não
está ligada a partir do site. Escreve `dados/catalogo.tsv.gz` (fora do git), uma linha por diploma:

    id \t título \t número oficial \t data \t tipo \t estado (i, n, r, p, u) \t ligação oficial \t sumário \t chave

- Sem `--export`, lê o índice mestre (`exports/catalogo.jsonl.gz`), que não tem o sumário: só se procura no título e
  no número, e os títulos portugueses («Lei n.º 6/2006, de 27 de fevereiro») não dizem o tema.
- Com `--export exports/leis-portugal.sqlite`, junta o sumário («Aprova o Novo Regime do Arrendamento Urbano»), e a
  pesquisa por palavras passa a encontrar os diplomas pelo tema. O ficheiro fica maior (ver a proposta).

A chave é o título e o número, um «#», e o sumário, já normalizados (`normalizar`, igual ao `normalizar` de `procurar.mjs`):
normalizar no browser levava segundos e centenas de MB, e aqui faz-se uma vez.

    python rag/navegador/catalogo/construir.py [--catalogo exports/catalogo.jsonl.gz | --export exports/leis-portugal.sqlite]
"""

from __future__ import annotations

import argparse
import gzip
import json
import re
import sqlite3
import unicodedata
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[3]
SAIDA = Path(__file__).resolve().parent / "dados" / "catalogo.tsv.gz"
_NUMERO_ORDINAL = re.compile(r"\bn\.? *[º°o]\.? *(?=\d)")
_HIFEN = re.compile(r"(?<![0-9])-")
_OUTROS = re.compile(r"[^a-z0-9/\-]+")


def normalizar(texto: str) -> str:
    """Sem acentos, minúsculas, sem «n.º», só letras, algarismos, «/» e o hífen dos números, com um espaço em cada ponta."""
    texto = "".join(c for c in unicodedata.normalize("NFD", texto.replace("\n", " ")) if not unicodedata.combining(c)).lower()
    texto = _OUTROS.sub(" ", _HIFEN.sub(" ", _NUMERO_ORDINAL.sub(" ", texto)))
    return f" {re.sub(' +', ' ', texto).strip()} "


def linha(d: dict) -> str:
    campos = [d.get("id") or "", d.get("title") or "", d.get("official_number") or "", (d.get("publication_date") or "")[:10],
              d.get("document_type") or "", (d.get("legal_status") or "u")[:1], d.get("official_url") or "", d.get("summary") or ""]
    campos = [" ".join(c.replace("\t", " ").split("\n")).strip() if i == 7 else c.replace("\t", " ").replace("\n", " ")
              for i, c in enumerate(campos)]
    # «#» separa o título e o número do sumário (o `normalizar` nunca o produz): o diploma cujo título tem as palavras
    # todas vem antes dos que só as têm no sumário («altera a Lei n.º 7/2009»).
    return "\t".join([*campos, normalizar(campos[1] + " " + campos[2]) + "#" + normalizar(campos[7])])


COLUNAS_EXPORT = ("id", "title", "official_number", "publication_date", "document_type", "legal_status", "official_url", "summary")


def registos(catalogo: Path | None = None, export: Path | None = None):
    if export:
        con = sqlite3.connect(f"file:{export}?mode=ro", uri=True)
        for valores in con.execute(f"SELECT {', '.join(COLUNAS_EXPORT)} FROM documentos ORDER BY id"):
            yield dict(zip(COLUNAS_EXPORT, valores, strict=True))
        con.close()
        return
    with gzip.open(catalogo, "rt", encoding="utf-8") as f:
        for x in f:
            if x.strip():
                yield json.loads(x)


def construir(catalogo: Path | None, saida: Path, export: Path | None = None) -> tuple[int, int]:
    linhas = [linha(d) for d in registos(catalogo, export)]
    texto = "\n".join(linhas).encode("utf-8")
    saida.parent.mkdir(parents=True, exist_ok=True)
    saida.write_bytes(gzip.compress(texto, 9, mtime=0))
    return len(linhas), saida.stat().st_size


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--catalogo", type=Path, default=RAIZ / "exports" / "catalogo.jsonl.gz")
    ap.add_argument("--export", type=Path, help="o export SQLite (exports/leis-portugal.sqlite): junta o sumário")
    ap.add_argument("--saida", type=Path, default=SAIDA)
    a = ap.parse_args()
    n, tamanho = construir(a.catalogo, a.saida, a.export)
    print(f"{n} diplomas, {tamanho / 1e6:.2f} MB em {a.saida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
