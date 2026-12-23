"""As contagens do site, do README e do COMUNICACAO.md acertam-se sozinhas pelo relatório da cobertura."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from leis_portugal.cli import main
from leis_portugal.services.public_counts import MENTIONS, rounded


RAIZ = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize(
    ("written", "actual", "options", "expected"),
    [
        ("364 mil", 377_782, {}, "378 mil"),
        ("364 mil", 364_900, {}, "364 mil"),  # menos de uma unidade: fica
        ("374 mil", 373_200, {}, "374 mil"),
        ("27 mil", 15_007, {}, "15 mil"),
        ("1,42 milhões", 1_425_069, {}, "1,42 milhões"),
        ("1,42 milhões", 1_436_000, {}, "1,44 milhões"),
        ("1,4 milhões", 2_010_000, {}, "2,0 milhões"),
        ("460 mil", 462_391, {"step": 10_000}, "460 mil"),
        ("460 mil", 471_000, {"step": 10_000, "floor": True}, "470 mil"),
        ("460 mil", 459_999, {"step": 10_000, "floor": True}, "450 mil"),  # «mais de» nunca passa do real
        ("460", 479_999, {"step": 10_000, "floor": True}, "470"),
    ],
)
def test_arredondamento(written, actual, options, expected):
    assert rounded(written, actual, **options) == expected


def test_cada_contagem_esta_no_seu_ficheiro():
    # Se alguém reescrever a frase, a contagem deixava de se acertar sem ninguém dar por isso.
    for mention in MENTIONS:
        path = RAIZ / mention.file
        if not path.exists():
            pytest.skip(f"{mention.file} não está nesta cópia")
        assert re.search(mention.pattern, path.read_text(encoding="utf-8")), f"{mention.file}: {mention.pattern}"


def test_o_comando_acerta_os_ficheiros_e_a_segunda_vez_nao_muda_nada(repo_root, capsys):
    if not (RAIZ / "pages").exists():
        pytest.skip("pages/ não está nesta cópia")
    for file in ("README.md", "COMUNICACAO.md", "pages/index.html", "pages/dados/index.html"):
        (repo_root / file).parent.mkdir(parents=True, exist_ok=True)
        (repo_root / file).write_text((RAIZ / file).read_text(encoding="utf-8"), encoding="utf-8")
    (repo_root / "reports").mkdir(exist_ok=True)
    coverage = {
        "totals": {"documents": 712_345},
        "by_jurisdiction": {"portugal": 500_100, "european_union": 180_200, "regional": 32_045},
        "by_text_quality": {"texto": 640_000, "pdf": 60_000, "metadados": 12_345},
        "by_legal_status": {"unknown": 300_400},
        "relationships_by_type": {"cites": 2_000_000, "amends": 310_000},
    }
    (repo_root / "reports" / "coverage.json").write_text(json.dumps(coverage), encoding="utf-8")

    assert main(["--root", str(repo_root), "contagens"]) == 0
    assert "Contagens acertadas" in capsys.readouterr().out
    page = (repo_root / "pages" / "dados" / "index.html").read_text(encoding="utf-8")
    assert '<span data-conta="com-texto">640 mil</span>' in page
    assert '<b data-conta="relacoes">2,3 milhões</b>' in page
    readme = (repo_root / "README.md").read_text(encoding="utf-8")
    assert "| Registos | ~710 mil: ~500 mil da legislação nacional" in readme
    assert "~640 mil com texto pesquisável; ~60 mil só com o PDF oficial" in readme
    assert "~2,31 milhões de relações" in readme
    communication = (repo_root / "COMUNICACAO.md").read_text(encoding="utf-8")
    assert "mais de 710 mil diplomas e atos" in communication
    assert "more than 710,000 records" in communication

    assert main(["--root", str(repo_root), "contagens"]) == 0
    assert "já estavam certas" in capsys.readouterr().out
