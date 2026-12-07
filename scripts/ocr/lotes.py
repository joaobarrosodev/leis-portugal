"""Lotes para a correção por visão (`avaliacao/ocr-dre/CORRIGIR.md`), a partir do manifesto de `preparar.py`.

    python scripts/ocr/lotes.py .cache/ocr-dre/corrida --reclamar [tamanho]

Com `--reclamar`, cria um lote novo com os próximos rascunhos prontos que não têm texto corrigido nem estão
noutro lote, e imprime o caminho. Os agentes do workflow chamam-no ao mesmo tempo: um trinco no ficheiro
garante que dois lotes nunca têm o mesmo diploma. Imprime `NADA` se não houver rascunhos novos, ou `FIM` se
também o `preparar.py` já acabou (então o último lote pode vir incompleto).

Os 63 da amostra de 1/12, já corrigidos e verificados (`avaliacao/ocr-dre/textos-visao/`), passam diretos.
Os ids em `<corrida>/excluidos.txt` (por exemplo, os que o DRE dá como revogados na nota) ficam de fora.
Um lote é um ficheiro JSONL com `id`, `titulo`, `numero`, `pdf`, `rascunho` e `saida`.
"""

from __future__ import annotations

import fcntl
import json
import shutil
import sys
from pathlib import Path


SAMPLE = Path(__file__).resolve().parents[2] / "avaliacao" / "ocr-dre"


def safe(record_id: str) -> str:
    return record_id.replace(":", "_")


def _copy_sample(corrected: Path) -> None:
    for line in (SAMPLE / "amostra-2026-12-01-visao.jsonl").open(encoding="utf-8"):
        row = json.loads(line)
        source, target = SAMPLE / "textos-visao" / f"{row['n']:03d}.md", corrected / f"{safe(row['id'])}.md"
        if source.exists() and not target.exists():
            shutil.copyfile(source, target)


def excluded(run: Path) -> set[str]:
    """Os ids em `excluidos.txt` (um por linha, com o motivo a seguir a um tab): não entram em lotes nem nos registos."""
    path = run / "excluidos.txt"
    if not path.exists():
        return set()
    return {line.split("\t", 1)[0].strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()}


def claim(run: Path, size: int) -> str:
    corrected, lots = run / "corrigido", run / "lotes"
    corrected.mkdir(exist_ok=True)
    lots.mkdir(exist_ok=True)
    with (run / "lotes.trinco").open("w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        _copy_sample(corrected)
        assigned = {json.loads(line)["id"] for lot in lots.glob("lote-*.jsonl") for line in lot.open(encoding="utf-8") if line.strip()}
        assigned |= excluded(run)
        ready = []
        for line in (run / "manifesto.jsonl").open(encoding="utf-8"):
            entry = json.loads(line)
            if "rascunho" not in entry or entry["id"] in assigned:
                continue
            target = corrected / f"{safe(entry['id'])}.md"
            if target.exists():
                continue
            ready.append({
                "id": entry["id"], "titulo": entry["titulo"], "numero": entry["numero"], "pdf": entry["pdf"],
                "rascunho": entry["rascunho"], "saida": str(target.resolve()),
            })
            if len(ready) == size:
                break
        finished = "FIM-PREPARAR" in (run.parent / "preparar.log").read_text(encoding="utf-8", errors="replace")
        if not ready or (len(ready) < size and not finished):
            return "FIM" if finished and not ready else "NADA"
        numbers = [int(lot.stem.split("-")[1]) for lot in lots.glob("lote-*.jsonl")]
        path = lots / f"lote-{max(numbers, default=0) + 1:04d}.jsonl"
        path.write_text("".join(json.dumps(item, ensure_ascii=False) + "\n" for item in ready), encoding="utf-8")
        return str(path.resolve())


def main() -> None:
    run = Path(sys.argv[1])
    size = int(next((a for a in sys.argv[3:] if a.isdigit()), "10"))
    if "--reclamar" in sys.argv:
        print(claim(run, size))


if __name__ == "__main__":
    main()
