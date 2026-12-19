"""Gravação local, fora do git e do `data/`, das recolhas de fontes novas (Tribunal de Contas, JORAM).

Um ficheiro JSONL por coleção (`<pasta>/<coleção>.jsonl`), um registo por linha, e as falhas em
`<coleção>.falhas.jsonl`. A recolha retoma onde parou: um registo cuja chave já está no ficheiro não
se volta a pedir. Uma linha cortada a meio (interrupção) não conta, e o registo recolhe-se de novo.

O que aqui se grava é o texto como a fonte o publica, só para uso local. Antes de qualquer
publicação passa pela limpeza de nomes, contactos e identificadores de pessoas singulares.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class JsonlStore:
    def __init__(self, folder: Path, *, key: str) -> None:
        self.folder = folder
        self.key = key

    def path(self, collection: str) -> Path:
        return self.folder / f"{collection}.jsonl"

    def failures_path(self, collection: str) -> Path:
        return self.folder / f"{collection}.falhas.jsonl"

    def collected(self, collection: str) -> set[str]:
        path = self.path(collection)
        if not path.exists():
            return set()
        found: set[str] = set()
        with path.open(encoding="utf-8") as handle:
            for line in handle:
                if not line.strip():
                    continue
                try:
                    found.add(str(json.loads(line)[self.key]))
                except (json.JSONDecodeError, KeyError):
                    continue
        return found

    def append(self, collection: str, record: dict[str, Any]) -> None:
        self.folder.mkdir(parents=True, exist_ok=True)
        path = self.path(collection)
        broken = False
        if path.exists() and path.stat().st_size:
            with path.open("rb") as handle:
                handle.seek(-1, 2)
                broken = handle.read(1) != b"\n"
        with path.open("a", encoding="utf-8") as handle:
            handle.write(("\n" if broken else "") + json.dumps(record, ensure_ascii=False) + "\n")

    def fail(self, collection: str, entry: dict[str, Any]) -> None:
        self.folder.mkdir(parents=True, exist_ok=True)
        with self.failures_path(collection).open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
