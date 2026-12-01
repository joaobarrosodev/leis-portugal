"""Cobertura pelos sitemaps do DRE: o mesmo identificador com mais de uma chave.

Caso real (30/11/2026): `regimento/0-2010-31944875` vem vazia e `regimento/1-2010-31944875`
é a certa. A cobertura ficava com a primeira chave e a segunda nunca era tentada."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from leis_portugal.cli import main
from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.coverage import sitemap_coverage
from leis_portugal.services.dre import DreIngestion
from leis_portugal.sources.dre.client import DreClient
from leis_portugal.sources.dre.source import DreSource
from test_dre_sitemap import _urlset, _with_record
from test_dre_source import FakeSession


BASE = "https://files.diariodarepublica.pt/sitemap"
INDEX = f"""<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<sitemap><loc>{BASE}/decreto-lei-sitemap-1.xml</loc></sitemap>
<sitemap><loc>{BASE}/decreto-lei-sitemap-2.xml</loc></sitemap>
</sitemapindex>""".encode()

EMPTY_FIRST = "/dr/detalhe/decreto-lei/0-2026-1183482554"  # chave errada: o DRE devolve o registo vazio
RIGHT = "/dr/detalhe/decreto-lei/202-2026-1183482554"
SINGLE_EMPTY = "/dr/detalhe/decreto-lei/31838-1942-138871"  # só uma chave, e vazia
SITEMAPS = {
    f"{BASE}/decreto-lei-sitemap-1.xml": _urlset(EMPTY_FIRST, SINGLE_EMPTY, "/dr/detalhe/decreto-lei/140-2009-494543"),
    # A segunda chave do mesmo identificador vem noutro ficheiro, e a primeira repete-se.
    f"{BASE}/decreto-lei-sitemap-2.xml": _urlset(RIGHT, EMPTY_FIRST, "/dr/detalhe/decreto-lei/140-a-2009-494543"),
}


class EmptyKeysSession(FakeSession):
    """O detalhe do DL 202/2026 para a chave certa; o registo «por omissão» para as outras."""

    def call(self, action: str, variables: dict[str, Any]) -> dict[str, Any]:
        if action == "published_detail" and variables["Key"] != "202-2026-1183482554":
            self.calls.append((action, variables))
            return {"DetalheConteudo": {"Id": 0, "Numero": "", "DataPublicacao": "1900-01-01"}}
        return super().call(action, variables)


class SitemapClient(DreClient):
    def __init__(self, session: FakeSession | None = None) -> None:
        super().__init__(session or EmptyKeysSession())

    def sitemap_index(self) -> bytes:
        return INDEX

    def sitemap(self, url: str) -> bytes:
        return SITEMAPS[url]


def test_coverage_keeps_the_other_keys_of_a_missing_identifier(repo_root: Path):
    _with_record(repo_root, "494543")
    (entry,) = sitemap_coverage(Acervo(repo_root), SitemapClient())
    # As contagens e os caminhos em falta são os de antes: cada identificador conta uma vez, com a primeira chave.
    assert (entry.listed, entry.present) == (3, 1)
    assert entry.missing == [EMPTY_FIRST, SINGLE_EMPTY]
    # Só o identificador em falta com outra chave tem alternativas (a repetição da mesma chave não conta).
    # O DL 140/2009 também tem duas chaves, mas está no acervo.
    assert entry.alternatives == {EMPTY_FIRST: [RIGHT]}


def _fake_service(monkeypatch, session: FakeSession) -> None:
    monkeypatch.setattr(
        "leis_portugal.cli.collect.DreIngestion",
        lambda acervo, **options: DreIngestion(acervo, source_factory=lambda: DreSource(acervo.types, SitemapClient(session)), **options),
    )


def _detail_keys(session: FakeSession) -> list[str]:
    return [variables["Key"] for action, variables in session.calls if action == "published_detail"]


def test_missing_tries_the_other_key_when_the_first_is_empty(repo_root: Path, monkeypatch, capsys):
    session = EmptyKeysSession()
    _fake_service(monkeypatch, session)
    _with_record(repo_root, "494543")
    assert main(["--root", str(repo_root), "collect", "dre", "--missing", "--no-subjects"]) == 0
    out = capsys.readouterr().out
    assert "A recolher: 2 (1 com outra chave no sitemap)" in out
    assert "gravados: 1" in out and "falhas: 1" in out
    assert (repo_root / "data" / "portugal" / "decretos-leis" / "2026" / "decreto-lei-202-2026.md").exists()
    assert sorted(_detail_keys(session)) == ["0-2026-1183482554", "202-2026-1183482554", "31838-1942-138871"]
    # O identificador com uma só chave falha como antes, com o seu caminho; o que tinha a outra chave não falha.
    failures = [json.loads(line) for line in (repo_root / "reports" / "dre_missing_failures.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [item["ref"] for item in failures] == [SINGLE_EMPTY]
    assert "registo vazio" in failures[0]["error"]


def test_missing_keeps_the_first_key_in_the_failure_when_every_key_is_empty(repo_root: Path):
    class AllEmpty(EmptyKeysSession):
        def call(self, action: str, variables: dict[str, Any]) -> dict[str, Any]:
            if action == "published_detail":
                self.calls.append((action, variables))
                return {"DetalheConteudo": {"Id": 0}}
            return super().call(action, variables)

    session = AllEmpty()
    acervo = Acervo(repo_root)
    service = DreIngestion(acervo, source_factory=lambda: DreSource(acervo.types, SitemapClient(session)))
    summary = service.ingest_many([EMPTY_FIRST], alternatives={EMPTY_FIRST: [RIGHT]})
    assert not summary.documents
    assert [item["ref"] for item in summary.failures] == [EMPTY_FIRST]  # a nota da lista de falhas continua a bater certo
    assert EMPTY_FIRST in summary.failures[0]["error"]
    assert _detail_keys(session) == ["0-2026-1183482554", "202-2026-1183482554"]


def test_without_alternatives_only_the_listed_key_is_tried(repo_root: Path):
    session = EmptyKeysSession()
    acervo = Acervo(repo_root)
    service = DreIngestion(acervo, source_factory=lambda: DreSource(acervo.types, SitemapClient(session)))
    summary = service.ingest_many([EMPTY_FIRST, RIGHT])
    assert [item["ref"] for item in summary.failures] == [EMPTY_FIRST]
    assert len(summary.documents) == 1
    assert sorted(_detail_keys(session)) == ["0-2026-1183482554", "202-2026-1183482554"]
