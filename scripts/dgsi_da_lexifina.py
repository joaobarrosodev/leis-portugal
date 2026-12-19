"""Converte os acórdãos da DGSI do repositório lexifina/portugal-law para recolhas/dgsi/<base>.jsonl.

Os textos são os do dgsi.pt (IGFEJ), tal como a lexifina os leu; a lexifina dedica ao domínio público (CC0) só o seu
próprio trabalho. Cada registo guarda o commit da lexifina, o caminho e a página de origem com o sha256.
Os registos que já estão em recolhas/dgsi/ (recolhidos pelo `collect dgsi`) não se repetem.
Depois corre-se `leis-portugal anonimizar` sobre a pasta; nada disto vai para o git nem sai do computador.

Uso:
    git clone --filter=blob:none --no-checkout https://github.com/lexifina/portugal-law ~/lexifina-portugal-law
    cd ~/lexifina-portugal-law && git sparse-checkout set --no-cone 'jurisprudencia/j*/' 'jurisprudencia/cajp/' \\
        && git checkout main && cd -
    python scripts/dgsi_da_lexifina.py ~/lexifina-portugal-law [--saida recolhas/dgsi] [--bases jstj,jtre]
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


BASES = ["jstj", "jtrp", "jtrl", "jtrc", "jtrg", "jtre", "jsta", "jtca", "jtcn", "jcon", "cajp"]


def section(markdown: str, title: str) -> str | None:
    match = re.search(rf"^## {title}\n(.*?)(?=^## |\Z)", markdown, re.S | re.M)
    return match.group(1).strip() if match else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("lexifina", type=Path, help="Pasta do clone de lexifina/portugal-law.")
    parser.add_argument("--saida", type=Path, default=Path("recolhas/dgsi"))
    parser.add_argument("--bases", default=",".join(BASES))
    args = parser.parse_args()
    commit = subprocess.run(
        ["git", "-C", str(args.lexifina), "rev-parse", "HEAD"], capture_output=True, text=True, check=True
    ).stdout.strip()
    args.saida.mkdir(parents=True, exist_ok=True)
    for base in args.bases.split(","):
        target = args.saida / f"{base}.jsonl"
        known: set[str] = set()
        if target.exists():
            with target.open(encoding="utf-8") as handle:
                known = {json.loads(line)["id"] for line in handle if line.strip()}
        written = 0
        with target.open("a", encoding="utf-8") as out:
            for record_path in sorted((args.lexifina / "jurisprudencia" / base).glob("*/*/*/record.json")):
                record = json.loads(record_path.read_text(encoding="utf-8"))
                unid = record["source_id"].split("/", 1)[1].upper()
                identifier = f"pt:dgsi:{base}:{unid}"
                if identifier in known:
                    continue
                markdown = (record_path.parent / "acordao.md").read_text(encoding="utf-8")
                out.write(
                    json.dumps(
                        {
                            "id": identifier,
                            "base": base,
                            "unid": unid,
                            "tribunal": record.get("court"),
                            "processo": record.get("process"),
                            "relator": record.get("rapporteur"),
                            "data": record.get("decision_day"),
                            "descritores": [item for item in (record.get("descriptors") or "").split("\n") if item.strip()],
                            "sumario": section(markdown, "Sumário"),
                            "texto": section(markdown, "Decisão Texto Integral"),
                            "outros_campos": {},
                            "proveniencia": {
                                "origem": "lexifina/portugal-law",
                                "commit": commit,
                                "caminho": record.get("path"),
                                "fonte": record.get("source"),
                                "source_sha256": record.get("source_sha256"),
                                "anonimizado_por": record.get("anonymised_by"),
                            },
                        },
                        ensure_ascii=False,
                    )
                    + "\n"
                )
                written += 1
        print(f"{base}: {written} novos (já havia {len(known)})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
