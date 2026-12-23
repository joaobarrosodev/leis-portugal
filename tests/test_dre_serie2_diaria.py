"""Recolha diária da 2.ª Série: o que grava, o que corta e o que volta a tentar."""

from __future__ import annotations

import json
from datetime import date
from types import SimpleNamespace

import pytest

from conftest import record_dict
from leis_portugal.cli import collect, main
from leis_portugal.domain.record import LegalRecord
from leis_portugal.errors import FetchError, NoSourceText
from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services import anonimizacao, atos_com_pessoas, dre_serie2_diaria
from leis_portugal.sources.content import SourceDocument


CLEAN, NAMED, NOTICE = "/dr/detalhe/portaria/1-2026-101", "/dr/detalhe/declaracao-retificacao/2-2026-102", "/dr/detalhe/aviso/3-2026-103"
SCAN = "/dr/detalhe/portaria/4-2026-104"
TEXTS = {
    CLEAN: "Fica a entidade autorizada a repartir os encargos.",
    NAMED: "Onde se lê «Ana Costa» deve ler-se «Ana Pereira Costa».",
}


@pytest.fixture(autouse=True)
def _listas(monkeypatch):
    monkeypatch.setattr(anonimizacao, "EXTRA_FIRST_NAMES", set())
    monkeypatch.setattr(anonimizacao, "SURNAMES", set())
    monkeypatch.setattr(atos_com_pessoas, "COMMON_WORDS", set())
    monkeypatch.setattr(atos_com_pessoas, "INSTITUTIONAL_WORDS", set())


class FakeSource:
    def __init__(self, days, *, broken=()):
        self.days, self.broken, self.asked = days, set(broken), []
        self.client = SimpleNamespace(series2_issues=self._issues, issue_acts=lambda issue: [{"LinkSitemap": ref} for ref in self.days[issue]])

    def _issues(self, day):
        if day in self.broken:
            raise FetchError("sem resposta")
        return [{"id": day}] if day in self.days else []

    def collect(self, ref):
        self.asked.append(ref)
        if ref in self.broken:
            raise FetchError("sem resposta")
        number = ref.rsplit("-", 1)[-1]
        data = record_dict(
            f"pt:dre:{number}:por", document_type=ref.split("/")[3], title=f"Ato n.º {number}", summary="Contrato de Ana Costa." if ref == SCAN else None, publication_date="2026-12-22",
            official_number=f"{number}/2026", publication={"gazette": "Diário da República", "series": "II"},
        )
        document = SourceDocument(LegalRecord.from_dict(data), f"\n# Ato n.º {number}\n\n{TEXTS.get(ref, '')}\n")
        if ref == SCAN:
            raise NoSourceText("sem texto", document=document)
        return document


def _held(root):
    path = root / dre_serie2_diaria.HELD_REPORT
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()] if path.exists() else []


def _published(root):
    return {path.name: path.read_text(encoding="utf-8") for path in root.glob("data/**/*.md")}


def test_grava_todos_os_atos_sem_os_dados_de_particulares(repo_root):
    source = FakeSource({"2026-12-22": [CLEAN, NAMED, NOTICE, SCAN]})
    messages: list[str] = []
    summary = dre_serie2_diaria.DailySeries2(Acervo(repo_root), source).run(date(2026, 12, 22), date(2026, 12, 22), progress=messages.append)
    assert (summary.listed, len(summary.saved), summary.cut, summary.held, summary.failures) == (3, 3, 2, [], [])
    assert NOTICE not in source.asked  # os avisos não entram por aqui
    published = _published(repo_root)
    assert len(published) == 3
    plain = next(text for text in published.values() if "Ato n.º 101" in text)
    named = next(text for text in published.values() if "Ato n.º 102" in text)
    scan = next(text for text in published.values() if "Ato n.º 104" in text)
    assert TEXTS[CLEAN] in plain and dre_serie2_diaria.CUT_NOTE[:40] not in plain
    assert "Onde se lê «A... C...» deve ler-se «A... P... C...»." in named and dre_serie2_diaria.CUT_NOTE[:40] in named
    assert "Contrato de A... C..." in scan  # só com o PDF, o sumário também se limpa
    assert "Costa" not in "".join(published.values()) + "".join(messages)
    assert _held(repo_root) == []


def test_o_que_nao_se_consegue_limpar_fica_retido(repo_root, monkeypatch):
    monkeypatch.setattr(atos_com_pessoas, "leftovers", lambda text: ["nome"] if "Onde se lê" in text else [])
    summary = dre_serie2_diaria.DailySeries2(Acervo(repo_root), FakeSource({"2026-12-22": [CLEAN, NAMED]})).run(date(2026, 12, 22), date(2026, 12, 22))
    assert (len(summary.saved), len(summary.held)) == (1, 1)
    assert [(item["dre_path"], item["motivo"]) for item in _held(repo_root)] == [(NAMED, "por limpar: nome")]


def test_nao_volta_a_pedir_o_que_ja_tratou(repo_root):
    days = {"2026-12-22": [CLEAN, NAMED]}
    dre_serie2_diaria.DailySeries2(Acervo(repo_root), FakeSource(days)).run(date(2026, 12, 22), date(2026, 12, 22))
    again = FakeSource(days)
    summary = dre_serie2_diaria.DailySeries2(Acervo(repo_root), again).run(date(2026, 12, 23), date(2026, 12, 23), reread_days=7)
    assert (again.asked, summary.present) == ([], 2)


def test_o_que_falha_volta_a_ser_tentado(repo_root, monkeypatch):
    path = repo_root / dre_serie2_diaria.FAILURES_REPORT
    arguments = ["--root", str(repo_root), "collect", "dre-serie2-diaria", "--from", "2026-12-22", "--to", "2026-12-22"]
    days = {"2026-12-21": [CLEAN], "2026-12-22": [CLEAN]}

    def run(source, *extra):
        monkeypatch.setattr(dre_serie2_diaria, "DreSource", lambda types: source)
        return main([*arguments, *extra])

    assert run(FakeSource(days, broken=[CLEAN])) == 1
    assert run(FakeSource(days, broken=["2026-12-22", CLEAN]), "--source-grace", "7") == 0
    assert [json.loads(line)["ref"] for line in path.read_text(encoding="utf-8").splitlines()] == [CLEAN, "dia 2026-12-22"]
    assert run(FakeSource(days)) == 0
    assert path.read_text(encoding="utf-8") == ""
    assert len(list(repo_root.glob("data/**/*.md"))) == 1


def test_as_outras_recolhas_nao_trazem_os_retidos(repo_root):
    assert collect.dre_serie2_diaria.without_held(repo_root, [CLEAN, NAMED]) == [CLEAN, NAMED]
    dre_serie2_diaria._append_held(repo_root, {"dre_path": NAMED})
    assert collect.dre_serie2_diaria.without_held(repo_root, [CLEAN, NAMED]) == [CLEAN]
