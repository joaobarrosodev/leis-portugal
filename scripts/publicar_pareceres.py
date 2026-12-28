"""Grava em `data/entidades/` os pareceres da CADA e da CITE já limpos de dados de particulares.

    python scripts/publicar_pareceres.py limpos.jsonl.gz [--root .]

O ficheiro de entrada não está no repositório. Só pode ter pareceres dados como limpos: este script não os limpa. Da CITE só grava a parte jurídica.
"""

from __future__ import annotations

import argparse
import gzip
import json
from pathlib import Path

from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.pareceres_registos import publish


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entrada", type=Path)
    parser.add_argument("--root", type=Path, default=Path("."))
    args = parser.parse_args()
    opener = gzip.open if args.entrada.suffix == ".gz" else open
    with opener(args.entrada, "rt", encoding="utf-8") as lines:
        outcome = publish(Acervo(args.root, index={}), (json.loads(line) for line in lines))
    print(dict(outcome))


if __name__ == "__main__":
    main()
