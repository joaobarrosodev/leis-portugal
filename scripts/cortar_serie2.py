"""Corta os dados de particulares nos atos da 2.ª Série já gravados, e nos históricos deles. Só no checkout principal.

Usa a mesma regra das recolhas (`services.limpeza_serie2`). Um ato em que a limpeza ainda encontre alguma coisa não é gravado,
e o identificador dele sai na lista final. Correr outra vez não muda nada. Escreve só contagens: nunca o que cortou.

    python scripts/cortar_serie2.py [--root PASTA] [--simular] [--processos N] PASTA_DE_DADOS..."""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from functools import cache, partial
from multiprocessing import Pool
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from leis_portugal.infrastructure.markdown import render_markdown, write_if_changed  # noqa: E402
from leis_portugal.infrastructure.repository import Acervo  # noqa: E402
from leis_portugal.services import atos_com_pessoas  # noqa: E402
from leis_portugal.services.limpeza_serie2 import clean_history, clean_record, is_series2  # noqa: E402


@cache
def _repository(root: Path) -> Acervo:
    """Um por processo: as listas de nomes leem-se uma só vez."""
    atos_com_pessoas.load_lists(root)
    return Acervo(root)


def clean_file(path: Path, *, root: Path, write: bool) -> tuple[str, str]:
    """O que aconteceu ao ato («limpo», «cortado», «por limpar», «outra série») e o identificador dele."""
    repository = _repository(root)
    record, body = repository.read(path)
    if not is_series2(record):
        return "outra série", record.id
    clean, cut, left = clean_record(record, body)
    history = repository.read_history(path)
    in_history = clean_history(root, history) if history else Counter()
    if left:
        return "por limpar", record.id
    if write and cut:
        # Sem passar por `write`: comparava com o texto gravado, e um corte maior por cima de outro parecia-lhe um corte perdido.
        repository.validate(record)
        write_if_changed(path, render_markdown(record.to_dict(), clean))
    if write and in_history:
        repository.write_history(path, history)
    return ("cortado" if cut or in_history else "limpo"), record.id


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("pastas", type=Path, nargs="+", help="Pastas de dados, ou ficheiros de registos.")
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--processos", type=int, default=4)
    parser.add_argument("--simular", action="store_true", help="Conta, sem gravar.")
    args = parser.parse_args()
    paths = [path for folder in args.pastas for path in ([args.root / folder] if folder.suffix == ".md" else sorted((args.root / folder).rglob("*.md")))]
    outcome: Counter[str] = Counter()
    left: list[str] = []
    with Pool(args.processos) as pool:
        for done, (result, record_id) in enumerate(pool.imap_unordered(partial(clean_file, root=args.root, write=not args.simular), paths, chunksize=50), 1):
            outcome[result] += 1
            if result == "por limpar":
                left.append(record_id)
            if done % 5000 == 0:
                print(f"{done} de {len(paths)}", flush=True)
    print("\n".join(f"{name}: {count}" for name, count in sorted(outcome.items())))
    print("\n".join(left))
    return 0


if __name__ == "__main__":
    sys.exit(main())
