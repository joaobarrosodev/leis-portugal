"""Saída comum dos comandos."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

from leis_portugal.infrastructure.repository import Acervo


def acervo(args) -> Acervo:
    return Acervo(args.root)


def progress(message: str) -> None:
    print(message, file=sys.stderr)


def warn(message: str) -> None:
    """Aviso que não muda o código de saída; no GitHub Actions fica como anotação da execução."""
    if os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::warning::{message}", flush=True)
    else:
        print(f"Aviso: {message}", file=sys.stderr)


def read_failures(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_failures(path: Path, failures: list[dict[str, Any]], *, sort_key: str | None = None) -> None:
    """Relatório JSONL de falhas (vazio quando não há falhas)."""
    items = sorted(failures, key=lambda item: item[sort_key]) if sort_key else failures
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(item, ensure_ascii=False) + "\n" for item in items), encoding="utf-8")
