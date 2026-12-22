"""Separa os atos cortados do Jornal Oficial dos Açores: prontos (sem dados de particulares) e por rever.

Precisa do extra `anonimizacao` (spaCy e pt_core_news_lg). Os dois ficheiros ficam fora do git: só depois de medidas as
fugas e com o sim de quem mantém o projeto é que os prontos podem ser publicados.

    python scripts/joacores_nomes.py --atos recolhas/acores/atos.jsonl --saida recolhas/acores/limpo --processos 4"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from leis_portugal.cli.anonimizar import _load_nlp  # noqa: E402
from leis_portugal.services import anonimizacao as anon  # noqa: E402
from leis_portugal.services import joacores_nomes as nomes  # noqa: E402


_nlp = None


def _start() -> None:
    global _nlp
    anon.load_first_names(ROOT / "config" / "nomes-proprios.txt")
    anon.load_surnames(ROOT / "config" / "apelidos.txt")
    _nlp = _load_nlp(False)


def _scan(line: str) -> tuple[str, list, set[str], float]:
    act = json.loads(line)
    text = nomes.joined(f"{act['sumario']}\n\n{act['texto']}")
    findings, holders = nomes.scan(text, anon.person_entities(_nlp, text))
    return line, findings, holders, anon.ocr_noise(_nlp.vocab, act["texto"])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--atos", type=Path, required=True)
    parser.add_argument("--saida", type=Path, required=True)
    parser.add_argument("--processos", type=int, default=2)
    args = parser.parse_args()
    args.saida.mkdir(parents=True, exist_ok=True)

    with args.atos.open(encoding="utf-8") as file, Pool(args.processos, initializer=_start) as pool:
        scanned = list(pool.imap(_scan, file, chunksize=8))
    holders = nomes.known_holders(item[2] for item in scanned)
    counts: Counter[str] = Counter()
    with (
        (args.saida / "prontos.jsonl").open("w", encoding="utf-8") as ready,
        (args.saida / "por_rever.jsonl").open("w", encoding="utf-8") as held,
    ):
        for line, findings, _, noise in scanned:
            private = nomes.private_only(findings, holders)
            reasons = sorted({finding.kind for finding in private}) + (["ocr_mau"] if noise > nomes.MAX_NOISE else [])
            if not reasons:
                counts["prontos"] += 1
                ready.write(line)
                continue
            counts.update(["por rever", *reasons])
            act = json.loads(line) | {"motivos": reasons, "achados": [[finding.kind, finding.value] for finding in private]}
            held.write(json.dumps(act, ensure_ascii=False) + "\n")
    print(f"titulares de cargos reconhecidos: {len(holders)}; {dict(counts)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
