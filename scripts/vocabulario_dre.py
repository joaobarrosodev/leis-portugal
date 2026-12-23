#!/usr/bin/env python3
"""Gera as duas listas de palavras do DRE que o corte de dados de particulares usa (`services/atos_com_pessoas.py`):

- `config/palavras-comuns.txt`: as que os atos da 2.ª Série já no acervo escrevem com minúscula;
- `config/palavras-institucionais.txt`: as que aparecem com maiúscula em vários atos e não estão na outra nem nas listas
  de nomes (siglas, terras, missões, marcas).

Duas palavras seguidas com maiúscula que não estejam em nenhuma podem ser um nome estrangeiro que nenhuma lista conhece,
e são cortadas.

Uso: python3 scripts/vocabulario_dre.py [--minimo 20] [--minimo-institucionais 5]"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from leis_portugal.services import anonimizacao, atos_com_pessoas  # noqa: E402


# Só anos anteriores aos da amostra em que o filtro se mediu (2026).
YEARS = [str(year) for year in range(2015, 2026)]
_WORD = re.compile(r"(?<![\w@./-])[a-zß-öø-ÿ]{3,}(?:-[a-zß-öø-ÿ]+)*(?![\w@/])")
_CAPITALIZED = re.compile(r"(?<![\w@./-])[A-ZÀ-Þ][\wÀ-ÿ]{2,}(?:[-'’][\wÀ-ÿ]+)*(?![\w@/])")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--minimo", type=int, default=20, help="Em quantos atos a palavra tem de aparecer (por omissão: 20).")
    parser.add_argument("--minimo-institucionais", type=int, default=5, help="O mesmo para as que só aparecem com maiúscula (por omissão: 5).")
    args = parser.parse_args()
    counts: Counter[str] = Counter()
    capitalized: Counter[str] = Counter()
    acts = 0
    for year in YEARS:
        for path in ROOT.glob(f"data/portugal/serie-ii/*/{year}/*.md"):
            body = re.sub(r"\]\([^)\s]*\)", "]", path.read_text(encoding="utf-8").split("\n---", 1)[-1])
            counts.update({piece for word in _WORD.findall(body) for piece in {word, *word.split("-")} if len(piece) >= 3})
            capitalized.update({word.capitalize() for word in _CAPITALIZED.findall(body)})
            acts += 1
    period = f"{acts} atos da 2.ª Série ({YEARS[0]}-{YEARS[-1]})"
    words = sorted(word for word, total in counts.items() if total >= args.minimo)
    _write("palavras-comuns.txt", f"Palavras escritas com minúscula em pelo menos {args.minimo} de {period}.", words)

    anonimizacao.load_first_names(ROOT / "config" / "nomes-proprios.txt")
    anonimizacao.load_surnames(ROOT / "config" / "apelidos.txt")
    atos_com_pessoas.COMMON_WORDS.update(words)
    institutional = sorted(
        word.lower() for word, total in capitalized.items() if total >= args.minimo_institucionais and atos_com_pessoas.is_unlisted(word)
    )
    _write(
        "palavras-institucionais.txt",
        f"Palavras com maiúscula em pelo menos {args.minimo_institucionais} de {period}, fora das palavras comuns e das listas de nomes.",
        institutional,
    )
    print(f"{len(words)} palavras comuns e {len(institutional)} institucionais, de {period}")


def _write(name: str, description: str, words: list[str]) -> None:
    lines = [f"# {description}", "# Geradas por scripts/vocabulario_dre.py; não editar à mão.", *words]
    (ROOT / "config" / name).write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
