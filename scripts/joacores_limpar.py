"""Corta os nomes, contactos e moradas de particulares nos atos por rever do Jornal Oficial dos Açores.

Lê o `por_rever.jsonl` de `scripts/joacores_nomes.py`. Os atos com OCR mau não se limpam, porque um nome estragado não se
reconhece. Tudo fica fora do git: `limpos.jsonl` só se publica depois de medidas as fugas e com o sim de quem mantém o
projeto, e `retidos.jsonl` continua com os nomes.

    python scripts/joacores_limpar.py --por-rever recolhas/acores/limpo/por_rever.jsonl --prontos recolhas/acores/limpo/prontos.jsonl \\
        --saida recolhas/acores/limpo2 --processos 4"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "src"), str(ROOT / "scripts")]

import joacores_nomes as separar  # noqa: E402

from leis_portugal.services import anonimizacao as anon  # noqa: E402
from leis_portugal.services import joacores_nomes as nomes  # noqa: E402


UNREADABLE = {"ocr_mau", "por_ler"}


def _holders(line: str) -> set[str]:
    return separar._scan(line)[2]


_holders_kept: set[str] = set()
_pairs: set[tuple[str, str]] = set()


def _start(holders: set[str], pairs: set[tuple[str, str]]) -> None:
    global _holders_kept, _pairs
    separar._start()
    _holders_kept, _pairs = holders, pairs


def _clean(line: str) -> tuple[dict, str | None, int, bool]:
    act = json.loads(line)
    text, cuts = nomes.clean(act["texto"], lambda value: anon.person_entities(separar._nlp, value), _holders_kept, _pairs)
    return act, text, cuts, bool(text) and anon.ocr_noise(separar._nlp.vocab, text) > nomes.MAX_NOISE


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--por-rever", type=Path, required=True)
    parser.add_argument("--prontos", type=Path, required=True, help="Os atos prontos, para saber quem são os titulares de cargos.")
    parser.add_argument("--saida", type=Path, required=True)
    parser.add_argument("--processos", type=int, default=2)
    args = parser.parse_args()
    args.saida.mkdir(parents=True, exist_ok=True)

    known = args.saida / "titulares.json"
    if not known.exists():
        counts: Counter[str] = Counter()
        with args.prontos.open(encoding="utf-8") as file, Pool(args.processos, initializer=separar._start) as pool:
            for names in pool.imap_unordered(_holders, file, chunksize=16):
                counts.update(names)
        known.write_text(json.dumps(counts, ensure_ascii=False), encoding="utf-8")
    holders = nomes.exact_holders(json.loads(known.read_text(encoding="utf-8")))
    pairs: Counter[tuple[str, str]] = Counter()
    with args.prontos.open(encoding="utf-8") as file:
        for line in file:
            pairs.update(nomes.capital_pairs(json.loads(line)["texto"]))
    common = {pair for pair, acts in pairs.items() if acts >= nomes.KNOWN_PAIR_ACTS}
    with args.por_rever.open(encoding="utf-8") as file:
        lines = [line for line in file if not UNREADABLE & set(json.loads(line)["motivos"])]
    outcome: Counter[str] = Counter()
    with (
        Pool(args.processos, initializer=_start, initargs=(holders, common)) as pool,
        (args.saida / "limpos.jsonl").open("w", encoding="utf-8") as done,
        (args.saida / "retidos.jsonl").open("w", encoding="utf-8") as held,
    ):
        for act, text, cuts, noisy in pool.imap(_clean, lines, chunksize=8):
            if text is None or noisy:
                outcome["retidos"] += 1
                held.write(json.dumps(act, ensure_ascii=False) + "\n")
                continue
            outcome["limpos"] += 1
            kept = {key: value for key, value in act.items() if key not in {"motivos", "achados"}}
            done.write(json.dumps(kept | {"texto": text, "cortes": cuts}, ensure_ascii=False) + "\n")
    print(f"titulares: {len(holders)}; {dict(outcome)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
