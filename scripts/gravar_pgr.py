"""Grava no acervo os pareceres da PGR limpos e sem texto integral (`services/pgr_acervo.py`).

    python scripts/gravar_pgr.py recolhas/pgr-limpo/pareceres.jsonl

O ficheiro é o que sai de `leis-portugal anonimizar-pgr`; um registo que não passou por essa limpeza faz parar a
gravação. Os pareceres com texto integral ficam de fora. Grava em `data/entidades/pgr/pareceres/`.
"""

from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.pgr_acervo import save_all
from leis_portugal.services.tcontas_acervo import read_items


ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    summary = save_all(Acervo(ROOT), read_items([Path(sys.argv[1])]), progress=print)
    actions = Counter(result.action for result in summary.results)
    print(f"lidos: {summary.read}; com texto integral (ficam de fora): {summary.with_full_text}; {dict(actions)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
