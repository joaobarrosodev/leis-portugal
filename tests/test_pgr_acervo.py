"""Pareceres da PGR no acervo: só os limpos e sem texto integral. Todos os nomes são inventados."""

from __future__ import annotations

from pathlib import Path

import pytest

from leis_portugal.infrastructure.markdown import read_markdown_record
from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.pgr_acervo import NotCleaned, save_all, to_record


def item(**overrides) -> dict:
    base = {
        "id": "pt:pgr:77",
        "node_id": "77",
        "url": "https://www.ministeriopublico.pt/pareceres-pgr/77",
        "titulo_original": "12/1961, de 13.03.1961",
        "processo": "12/1961, de 13.03.1961",
        "data": "1961-03-13",
        "tipo": "Parecer",
        "votacao": "Unanimidade",
        "iniciativa": "Governo",
        "entidade": "Ministério das Finanças",
        "relator": "RITA LEMOS",
        "votantes": None,
        "descritores": ["APOSENTAÇÃO", "TEMPO DE SERVIÇO", "APOSENTAÇÃO"],
        "sumario": "1 - O tempo conta.\n2 - (...) tem direito.",
        "texto": None,
        "legislacao": "D 16669 DE 1929/03/27 ART15.",
        "jurisprudencia": None,
        "referencias_complementares": None,
        "outros_campos": {},
        "sha256": "a" * 64,
        "recolhido_em": "2026-12-24T17:00:00+00:00",
        "anonimizacao": {"ner": True, "substituicoes": 1},
    }
    return base | overrides


@pytest.mark.parametrize("cleaning", [None, {"ner": False, "substituicoes": 0}])
def test_recusa_o_que_nao_passou_pela_limpeza(cleaning) -> None:
    with pytest.raises(NotCleaned):
        to_record(item(anonimizacao=cleaning))


def test_grava_so_os_pareceres_sem_texto_integral(repo_root: Path) -> None:
    with pytest.raises(NotCleaned):
        to_record(item(texto="Senhor Ministro"))
    summary = save_all(Acervo(repo_root), [item(), item(id="pt:pgr:78", texto="Senhor Ministro")])
    assert (summary.read, summary.with_full_text, summary.written) == (2, 1, 1)
    metadata, body = read_markdown_record(repo_root / "data/entidades/pgr/pareceres/1961/parecer-12-1961-77.md")
    assert metadata["official_number"] == "12/1961" and metadata["official_date"] == "1961-03-13"
    assert metadata["subjects"] == ["APOSENTAÇÃO", "TEMPO DE SERVIÇO"]
    assert any("não tem o texto integral" in note for note in metadata["notes"])
    assert "## Conclusões\n\n1 - O tempo conta." in body and "- D 16669 DE 1929/03/27 ART15." in body


def test_o_mesmo_numero_e_a_falta_de_data_nao_colidem(repo_root: Path) -> None:
    summary = save_all(
        Acervo(repo_root),
        [item(), item(id="pt:pgr:79"), item(id="pt:pgr:80", processo="4", data=None, sumario=None, descritores=[])],
    )
    assert summary.written == 3 and len({result.path for result in summary.results}) == 3
    assert (repo_root / "data/entidades/pgr/pareceres/sem-ano/parecer-4-80.md").exists()
