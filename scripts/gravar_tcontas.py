"""Grava no acervo um lote limpo do Tribunal de Contas (`services/tcontas_acervo.py`).

    python scripts/gravar_tcontas.py PASTA_LIMPA

PASTA_LIMPA tem os `<coleção>.jsonl` que passaram pelo corte dos dados de particulares; um registo sem a
marca `anonimizacao.corte_duro` faz parar a gravação. Grava em `data/jurisprudencia/tribunal-contas/`.
"""

from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.tcontas_acervo import read_items, save_all
from leis_portugal.sources.tcontas import COLLECTIONS

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    folder = Path(sys.argv[1])
    paths = [folder / f"{slug}.jsonl" for slug in COLLECTIONS if (folder / f"{slug}.jsonl").exists()]
    summary = save_all(Acervo(ROOT), read_items(paths), progress=print)
    actions = Counter(result.action for result in summary.results)
    print(f"lidos: {summary.read}; sem texto (ficam de fora): {summary.without_text}; {dict(actions)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
