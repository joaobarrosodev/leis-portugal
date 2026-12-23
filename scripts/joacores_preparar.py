"""Prepara a lista de textos do Jornal Oficial dos Açores para `leis-portugal collect joacores --aplicar`.

Dos atos prontos (`scripts/joacores_nomes.py`) tira os que o DRE entretanto passou a ter em texto (`--excluir`) e
junta o SHA-256 do PDF de cada número.

    python scripts/joacores_preparar.py --prontos recolhas/acores/limpo/prontos.jsonl --pdf recolhas/acores/pdf \\
        --excluir reports/acores-texto-novo-sem-cortes.jsonl reports/acores-texto-novo-por-rever.jsonl --saida textos.jsonl"""

from __future__ import annotations

import argparse
import hashlib
import json
from functools import cache
from pathlib import Path


KEPT = ("id", "registo", "jornal", "origem", "texto")


def _lines(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--prontos", type=Path, required=True)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--excluir", type=Path, nargs="*", default=[])
    parser.add_argument("--saida", type=Path, required=True)
    args = parser.parse_args()

    @cache
    def digest(issue: str) -> str:
        return hashlib.sha256((args.pdf / f"{issue}.pdf").read_bytes()).hexdigest()

    excluded = {entry["registo"] for path in args.excluir for entry in _lines(path)}
    acts = [act for act in _lines(args.prontos) if act["registo"] not in excluded]
    with args.saida.open("w", encoding="utf-8") as output:
        for act in acts:
            entry = {key: act[key] for key in KEPT} | {"pdf_sha256": digest(act["jornal"])}
            output.write(json.dumps(entry, ensure_ascii=False) + "\n")
    print(f"{len(acts)} textos em {args.saida}")


if __name__ == "__main__":
    main()
