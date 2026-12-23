"""Corta os nomes e números de particulares nos atos já gravados dos tipos que têm regra. Só no checkout principal.

Passa pelos registos das pastas dadas e grava, pelo `Acervo`, os que têm alguma coisa a cortar. Correr outra vez não muda
nada. Escreve só contagens: nunca o que cortou, nem o ato onde cortou.

    python scripts/cortar_particulares.py [--root PASTA] [--simular] PASTA_DE_DADOS..."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from leis_portugal.infrastructure.particulares import limpar_registo, tipo_de_ato  # noqa: E402
from leis_portugal.infrastructure.repository import Acervo  # noqa: E402


_HINT = re.compile(r"(?i)indult|comut|c[ée]dula|suspens|inscri[çc]|disciplin")


def _clean_history(path: Path, cuts: list[tuple[str, str]], write: bool) -> bool:
    """Tira do histórico de versões do ato o mesmo que saiu do texto."""
    text = path.read_text(encoding="utf-8")
    clean = text
    for kind, value in sorted(set(cuts), key=lambda cut: -len(cut[1])):
        clean = re.sub(rf"(?<!\w){re.escape(json.dumps(value, ensure_ascii=False)[1:-1])}(?!\w)", f"[{kind}]", clean)
    if write and clean != text:
        path.write_text(clean, encoding="utf-8")
    return clean != text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("pastas", type=Path, nargs="+")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--simular", action="store_true", help="Conta, sem gravar.")
    args = parser.parse_args()
    repository = Acervo(args.root)
    outcome: Counter[str] = Counter()
    for folder in args.pastas:
        for path in sorted((args.root / folder).rglob("*.md")):
            if not _HINT.search(path.read_text(encoding="utf-8")):
                continue
            record, body = repository.read(path)
            kind = tipo_de_ato(record, body)
            clean, result = limpar_registo(record, body, repository.first_names())
            if result is None:
                continue
            outcome[f"{kind}: vistos"] += 1
            if not result.cortes:
                continue
            outcome[f"{kind}: cortados"] += 1
            outcome[f"{kind}: sem nome encontrado"] += result.por_rever is not None
            history = repository.history_path(path)
            if history.exists():
                outcome[f"{kind}: históricos"] += _clean_history(history, result.cortes, not args.simular)
            if not args.simular:
                repository.write(record, clean, path)
    print("\n".join(f"{name}: {count}" for name, count in sorted(outcome.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
