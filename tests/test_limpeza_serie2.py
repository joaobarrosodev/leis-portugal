"""A limpeza da 2.ª Série em todos os caminhos de recolha: diária, por referência e consolidados (nomes inventados)."""

from __future__ import annotations

import json

import pytest

from conftest import record_dict
from leis_portugal.domain.record import LegalRecord
from leis_portugal.errors import PrivateDataLeft
from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services import anonimizacao, atos_com_pessoas, limpeza_serie2
from leis_portugal.services.dre import DreIngestion
from leis_portugal.services.versions import apply_history, collect_history
from leis_portugal.sources.content import SourceDocument
from test_versions import ART1, ENTRY, PREAMBLE, FakeClient, _fragment


REF = "/dr/detalhe/deliberacao/9-2026-109"
TEXT = "Nomeia-se a licenciada Ana Pereira Costa para o júri."


@pytest.fixture(autouse=True)
def _listas(monkeypatch):
    monkeypatch.setattr(anonimizacao, "EXTRA_FIRST_NAMES", set())
    monkeypatch.setattr(anonimizacao, "SURNAMES", set())
    monkeypatch.setattr(atos_com_pessoas, "COMMON_WORDS", set())
    monkeypatch.setattr(atos_com_pessoas, "INSTITUTIONAL_WORDS", set())


def _document(series: str) -> SourceDocument:
    data = record_dict(
        "pt:dre:109:por", document_type="deliberacao", title="Deliberação n.º 9/2026", summary=TEXT, publication_date="2026-12-22", official_number="9/2026",
        identifiers={"dre": "109", "dre_path": REF, "eli": None}, publication={"gazette": "Diário da República", "series": series},
    )
    return SourceDocument(LegalRecord.from_dict(data), f"\n# Deliberação n.º 9/2026\n\n{TEXT}\n")


class OneDocument:
    def __init__(self, document):
        self.document = document

    def collect(self, ref, **_options):
        return self.document


def test_a_recolha_por_referencia_limpa_a_segunda_serie(repo_root):
    result = DreIngestion(Acervo(repo_root), OneDocument(_document("II"))).ingest(REF)
    saved = result.path.read_text(encoding="utf-8")
    assert saved.count("Nomeia-se a licenciada [nome] para o júri.") == 2  # sumário e texto
    assert "Costa" not in saved and limpeza_serie2.CUT_NOTE[:40] in saved


def test_a_primeira_serie_fica_como_vem(repo_root):
    result = DreIngestion(Acervo(repo_root), OneDocument(_document("I"))).ingest(REF)
    assert TEXT in result.path.read_text(encoding="utf-8")


def test_o_que_sobra_nao_se_grava_e_fica_na_lista(repo_root, monkeypatch):
    monkeypatch.setattr(atos_com_pessoas, "leftovers", lambda text: ["nome"])
    with pytest.raises(PrivateDataLeft):
        DreIngestion(Acervo(repo_root), OneDocument(_document("II"))).ingest(REF)
    assert not list(repo_root.glob("data/**/*109*.md"))
    held = [json.loads(line) for line in (repo_root / limpeza_serie2.HELD_REPORT).read_text(encoding="utf-8").splitlines()]
    assert [item["dre_path"] for item in held] == [REF]


def test_os_consolidados_da_segunda_serie_limpam_o_texto_e_as_versoes(repo_root):
    old = _fragment("103", "13", 11, "Artigo 2.º", "Júri", "É designada a licenciada Ana Pereira Costa.")
    new = _fragment("203", "13", 11, "Artigo 2.º", "Júri", "É designado o licenciado Rui Lopes Pereira.")

    class NamesClient(FakeClient):
        def consolidated_snapshot(self, tipo, ano, frag_id, legis_id, when, header):
            return [PREAMBLE, ART1, old if when < "2024-11-23" else new]

    acervo = Acervo(repo_root)
    data = record_dict(
        "pt:dre:494543:por", title="Despacho n.º 140/2009", official_number="140/2009", publication_date="2009-06-15",
        identifiers={"dre": "494543", "dre_path": "/dr/detalhe/decreto-lei/140-2009-494543", "eli": None},
        publication={"gazette": "Diário da República", "series": "II"},
    )
    record = LegalRecord.from_dict(data)
    path = acervo.resolve_target(record)
    acervo.write(record, "# Texto antigo", path)

    apply_history(collect_history(ENTRY, NamesClient(), today="2026-10-22"), acervo=acervo, dre_source=None, today="2026-10-22")
    published = path.read_text(encoding="utf-8") + acervo.history_path(path).read_text(encoding="utf-8")
    assert "licenciada [nome]" in published and "licenciado [nome]" in published
    assert "Costa" not in published and "Lopes" not in published
    again = apply_history(collect_history(ENTRY, NamesClient(), today="2026-10-22"), acervo=acervo, dre_source=None, today="2026-10-22")
    assert again[1] == "unchanged"
