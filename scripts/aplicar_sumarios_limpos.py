"""Grava os sumários sem dados de particulares nos registos que ainda os têm. Só no checkout principal.

Lê `reports/sumarios-sem-particulares.jsonl` e grava cada registo da lista pelo `Acervo`, que troca o sumário e tira do
texto o que o sumário dizia. Correr outra vez não muda nada. Não escreve no ecrã nenhum dado cortado.

    python scripts/aplicar_sumarios_limpos.py [--root PASTA]"""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from leis_portugal.infrastructure.clean_summaries import removed_data  # noqa: E402
from leis_portugal.infrastructure.repository import Acervo  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--root", type=Path, default=ROOT)
    repository = Acervo(parser.parse_args().root)
    outcome: Counter[str] = Counter()
    for record_id, clean in repository.clean_summaries().items():
        path = repository.find(record_id)
        if path is None:
            outcome["sem registo"] += 1
            print(f"sem registo: {record_id}", file=sys.stderr)
            continue
        record, body = repository.read(path)
        if record.summary != clean and not removed_data(record.summary or "", clean):
            outcome["sumário diferente do esperado"] += 1
            print(f"a fonte mudou o sumário: {record_id}", file=sys.stderr)
        outcome["mudados" if repository.write(record, body, path) else "iguais"] += 1
    print(", ".join(f"{name}: {count}" for name, count in sorted(outcome.items())))
    return 1 if outcome["sem registo"] or outcome["sumário diferente do esperado"] else 0


if __name__ == "__main__":
    sys.exit(main())
