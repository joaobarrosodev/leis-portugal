"""Histórico git das versões consolidadas: um ficheiro por artigo e um commit por versão.

Gera, numa pasta fora do git do leis-portugal, um repositório em que `git blame` diz que
ato escreveu cada linha de um artigo e `git log --follow` lista todas as versões dele. As
regras estão em `src/leis_portugal/services/git_history.py`; os números, em
`reports/historico-git.md`.

Uso:
    python scripts/historico_git.py gerar --saida historico-git [--diploma data/…/lei-7-2009.md …]
    python scripts/historico_git.py verificar --saida historico-git [--diploma …]

`--ate AAAA-MM-DD` (por omissão, hoje): as versões com data posterior ficam de fora.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import date
from pathlib import Path

from leis_portugal.services.git_history import generate, verify


ROOT = Path(__file__).resolve().parents[1]
README_TEMPLATE = ROOT / "scripts" / "historico_git_README.md"


def _progress(message: str) -> None:
    print(f"[{time.strftime('%H:%M:%S')}] {message}", file=sys.stderr, flush=True)


def derived(stats: dict[str, int]) -> dict[str, int]:
    """As contagens do relatório que se tiram das outras, para o total, Portugal (`pt_`) e UE (`ue_`)."""
    out = dict(stats)
    for prefix in ("", "pt_", "ue_"):
        get = lambda key, prefix=prefix: stats.get(prefix + key, 0)  # noqa: E731
        out[prefix + "versoes_no_repositorio"] = get("versoes") - get("versoes_futuras")
        out[prefix + "versoes_com_ato"] = get("autor_ato") + get("autor_atos")
        out[prefix + "versoes_so_editor_depois"] = get("autor_sem_ato") + get("autor_mudanca_de_estrutura")
        out[prefix + "versoes_so_editor"] = out[prefix + "versoes_so_editor_depois"] + get("autor_inicio_consolidado")
        out[prefix + "versoes_depois_da_primeira"] = out[prefix + "versoes_no_repositorio"] - get("autor_original") - get("autor_inicio_consolidado")
    return out


def _number(value: int) -> str:
    return f"{value:,}".replace(",", " ")


def _percent(part: int, whole: int) -> str:
    return f"{100 * part / whole:.1f}".replace(".", ",") + " %" if whole else "—"


def _readme(until: str, data_commit: str):
    def render(stats) -> str:
        counts = derived(stats)
        values = {key: _number(value) for key, value in counts.items()}
        for prefix in ("", "pt_", "ue_"):
            later = counts.get(prefix + "versoes_depois_da_primeira", 0)
            values[prefix + "pct_com_ato"] = _percent(counts.get(prefix + "versoes_com_ato", 0), later)
            values[prefix + "pct_so_editor"] = _percent(counts.get(prefix + "versoes_so_editor_depois", 0), later)
        return README_TEMPLATE.read_text(encoding="utf-8").format_map(_Defaults(values, ate=until, dados=data_commit))

    return render


class _Defaults(dict):
    def __init__(self, values: dict[str, str], **extra: str) -> None:
        super().__init__(values, **extra)

    def __missing__(self, key: str) -> str:
        return "0"


def _data_commit(data_root: Path) -> str:
    import subprocess

    result = subprocess.run(["git", "-C", str(data_root), "log", "-1", "--format=%h (%cs)", "--", "."], capture_output=True, text=True)
    return result.stdout.strip() or "desconhecido"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("acao", choices=["gerar", "verificar"])
    parser.add_argument("--data", type=Path, default=ROOT / "data", help="Pasta data/ do leis-portugal.")
    parser.add_argument("--saida", type=Path, required=True, help="Pasta do repositório gerado.")
    parser.add_argument("--diploma", action="append", help="Só este diploma (registo .md ou pasta); repete-se.")
    parser.add_argument("--ate", default=date.today().isoformat(), help="Data limite das versões (AAAA-MM-DD).")
    parser.add_argument("--processos", type=int, default=6)
    parser.add_argument("--sem-checkout", action="store_true", help="Não preencher a pasta de trabalho (só o .git).")
    parser.add_argument("--relatorio", type=Path, help="Grava as contagens em JSON.")
    args = parser.parse_args(argv)
    data_root = args.data.resolve()
    start = time.monotonic()
    if args.acao == "gerar":
        stats = generate(
            data_root,
            args.saida,
            until=args.ate,
            only=args.diploma,
            workers=args.processos,
            readme=_readme(args.ate, _data_commit(data_root)),
            checkout=not args.sem_checkout,
            progress=_progress,
        )
        failures: list[str] = []
    else:
        stats, failures = verify(args.saida, data_root, until=args.ate, only=args.diploma, progress=_progress)
    stats["segundos"] = round(time.monotonic() - start)
    if args.acao == "gerar":
        stats = derived(stats)
    output = {"acao": args.acao, "ate": args.ate, "contagens": dict(sorted(stats.items())), "falhas": failures[:200], "n_falhas": len(failures)}
    text = json.dumps(output, ensure_ascii=False, indent=1)
    if args.relatorio:
        args.relatorio.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
