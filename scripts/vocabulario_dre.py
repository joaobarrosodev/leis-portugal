#!/usr/bin/env python3
"""Gera `config/palavras-comuns.txt`: as palavras que os atos da 2.ª Série já no acervo escrevem com minúscula.

Serve o filtro da recolha diária (`services/atos_com_pessoas.py`). Duas palavras seguidas com maiúscula que não estejam
aqui nem nas listas de nomes podem ser um nome estrangeiro que nenhuma lista conhece, e o ato fica retido.

Uso: python3 scripts/vocabulario_dre.py [--minimo 20]"""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
# Só anos anteriores aos da amostra em que o filtro se mediu (2026).
YEARS = [str(year) for year in range(2015, 2026)]
_WORD = re.compile(r"(?<![\w@./-])[a-zß-öø-ÿ]{3,}(?:-[a-zß-öø-ÿ]+)*(?![\w@/])")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--minimo", type=int, default=20, help="Em quantos atos a palavra tem de aparecer (por omissão: 20).")
    args = parser.parse_args()
    counts: Counter[str] = Counter()
    acts = 0
    for year in YEARS:
        for path in ROOT.glob(f"data/portugal/serie-ii/*/{year}/*.md"):
            body = re.sub(r"\]\([^)\s]*\)", "]", path.read_text(encoding="utf-8").split("\n---", 1)[-1])
            counts.update({piece for word in _WORD.findall(body) for piece in {word, *word.split("-")} if len(piece) >= 3})
            acts += 1
    words = sorted(word for word, total in counts.items() if total >= args.minimo)
    target = ROOT / "config" / "palavras-comuns.txt"
    target.write_text(
        f"# Palavras escritas com minúscula em pelo menos {args.minimo} de {acts} atos da 2.ª Série ({YEARS[0]}-{YEARS[-1]}).\n"
        "# Geradas por scripts/vocabulario_dre.py; não editar à mão.\n" + "\n".join(words) + "\n",
        encoding="utf-8",
    )
    print(f"{len(words)} palavras de {acts} atos em {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
