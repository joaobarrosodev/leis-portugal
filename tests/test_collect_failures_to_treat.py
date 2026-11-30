"""O código de saída da recolha: só dá 1 quando há mesmo uma falha a tratar.

As três situações vêm das execuções da atualização diária de 13 a 29/11/2026:
- decisões sumárias do TC cuja página não tem texto (4, todos os dias);
- um regulamento que o DRE lista no sitemap e devolve como ficha vazia (todos os dias);
- o site do TC a recusar a ligação aos servidores do GitHub (8 de 17 execuções).
"""

from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path

import pytest

from leis_portugal.cli import main
from leis_portugal.errors import FetchError
from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.common import confirmed_gap, failures_to_treat, within_access_grace
from leis_portugal.services.decisions import TcIngestion
from leis_portugal.services.dre import DreIngestion
from leis_portugal.sources import tc
from leis_portugal.sources.content import SourceContent
from leis_portugal.sources.dre.client import DreApiError
from leis_portugal.sources.dre.source import DreSource
from test_decisions import TC_LISTING, FakeTcClient
from test_dre_sitemap import SitemapClient, _urlset


# A página de uma decisão sem texto no site do Tribunal: o bloco do documento vem vazio.
EMPTY_PAGE = b'<html><body><div id="dsimport">\n</div></body></html>'
REFUSED = "Falha de acesso a https://www.tribunalconstitucional.pt/tc/acordaos/20240001-0100.html: Connection refused"
ID = "pt:tc:acordao:2024:401"


class WithoutText(FakeTcClient):
    def page(self, item):
        return SourceContent(url=item.url, content=EMPTY_PAGE, media_type="text/html", sha256="d" * 64)


class Refused(FakeTcClient):
    def listing(self, year, collection=tc.ACORDAOS):
        raise FetchError(REFUSED)


def _tc(monkeypatch, client) -> None:
    monkeypatch.setattr(
        "leis_portugal.cli.collect.TcIngestion",
        lambda acervo, **options: TcIngestion(acervo, client_factory=client, **options),
    )


def _collect_tc(root: Path, *options: str) -> int:
    return main(["--root", str(root), "collect", "tc", "--from-year", "2024", "--to-year", "2024", *options])


def _read(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def _write(path: Path, *items: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(item, ensure_ascii=False) + "\n" for item in items), encoding="utf-8")


def test_a_page_without_text_is_a_failure_until_someone_confirms_the_gap(repo_root: Path, monkeypatch, capsys):
    _tc(monkeypatch, WithoutText)
    report = repo_root / "reports" / "tc_failures.jsonl"

    # Primeira vez: ninguém conferiu ainda se é a fonte ou o leitor da página.
    assert _collect_tc(repo_root) == 1
    assert "falhas: 1\n" in capsys.readouterr().out
    [entry] = _read(report)
    assert (entry["id"], entry["motivo"]) == (ID, "sem_texto_na_fonte")
    assert "desde" not in entry  # o `desde` é só das falhas de acesso

    # Conferida à mão (a nota): volta a tentar-se, continua na lista, mas já não é coisa a tratar.
    _write(report, {**entry, "nota": "a página do Tribunal vem com o bloco do texto vazio (visto a 30/11/2026)"})
    assert _collect_tc(repo_root) == 0
    assert "falhas: 1 (lacunas da fonte já conferidas: 1)" in capsys.readouterr().out
    [again] = _read(report)
    assert again["nota"].startswith("a página do Tribunal") and again["motivo"] == "sem_texto_na_fonte"


def test_a_confirmed_gap_does_not_hide_another_failure(repo_root: Path, monkeypatch, capsys):
    class TwoWithoutText(WithoutText):
        def listing(self, year, collection=tc.ACORDAOS):
            return tc.parse_listing(TC_LISTING, year, collection)

    _tc(monkeypatch, TwoWithoutText)
    _write(repo_root / "reports" / "tc_failures.jsonl", {"id": ID, "motivo": "sem_texto_na_fonte", "error": "x", "nota": "conferida"})
    assert _collect_tc(repo_root) == 1
    assert "falhas: 2 (lacunas da fonte já conferidas: 1)" in capsys.readouterr().out


def test_tc_refusing_the_connection_counts_at_once_without_the_grace(repo_root: Path, monkeypatch, capsys):
    _tc(monkeypatch, Refused)
    assert _collect_tc(repo_root) == 1
    assert "falhas: 1\n" in capsys.readouterr().out
    [entry] = _read(repo_root / "reports" / "tc_failures.jsonl")
    assert (entry["listagem"], entry["motivo"], entry["desde"]) == ("2024", "erro_de_acesso", date.today().isoformat())


def test_tc_refusing_the_connection_is_tolerated_while_it_does_not_last(repo_root: Path, monkeypatch, capsys):
    _tc(monkeypatch, Refused)
    # No CI esta variável existe, e o aviso sai como anotação (o teste seguinte).
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    report = repo_root / "reports" / "tc_failures.jsonl"
    today = date.today()

    # 1.º dia: fica o aviso e a data, a execução não fica a vermelho.
    assert _collect_tc(repo_root, "--access-grace", "7") == 0
    out = capsys.readouterr()
    assert "falhas: 1 (de acesso, dentro da tolerância: 1)" in out.out
    assert f"Aviso: Tribunal Constitucional: a fonte não respondeu (1 falha(s) de acesso, desde {today.isoformat()})" in out.err
    assert _read(report)[0]["desde"] == today.isoformat()

    # 7.º dia seguido: ainda dentro da tolerância, e a data do primeiro dia não muda.
    sixth = (today - timedelta(days=6)).isoformat()
    _write(report, {"listagem": "2024", "motivo": "erro_de_acesso", "error": "x", "desde": sixth})
    assert _collect_tc(repo_root, "--access-grace", "7") == 0
    assert _read(report)[0]["desde"] == sixth
    capsys.readouterr()

    # 8.º dia seguido: é coisa a tratar.
    seventh = (today - timedelta(days=7)).isoformat()
    _write(report, {"listagem": "2024", "motivo": "erro_de_acesso", "error": "x", "desde": seventh})
    assert _collect_tc(repo_root, "--access-grace", "7") == 1
    out = capsys.readouterr()
    assert "falhas: 1\n" in out.out and "Aviso" not in out.err
    assert _read(report)[0]["desde"] == seventh


def test_the_warning_is_an_annotation_in_github_actions(repo_root: Path, monkeypatch, capsys):
    _tc(monkeypatch, Refused)
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    assert _collect_tc(repo_root, "--access-grace", "7") == 0
    assert "::warning::Tribunal Constitucional: a fonte não respondeu" in capsys.readouterr().out


def test_the_access_failure_date_starts_again_after_the_source_answers(repo_root: Path):
    report = repo_root / "reports" / "tc_failures.jsonl"
    acervo = Acervo(repo_root)

    def ingest(client, day: str):
        TcIngestion(acervo, client_factory=client, failures_path=report, today=date.fromisoformat(day)).ingest(years=[2024])
        return _read(report)

    assert [item["desde"] for item in ingest(Refused, "2026-11-19")] == ["2026-11-19"]
    assert [item["desde"] for item in ingest(Refused, "2026-11-20")] == ["2026-11-19"]
    assert ingest(FakeTcClient, "2026-11-21") == []  # respondeu: a falha sai da lista
    assert [item["desde"] for item in ingest(Refused, "2026-11-22")] == ["2026-11-22"]


def test_a_failure_of_another_kind_does_not_inherit_the_access_date(repo_root: Path):
    report = repo_root / "reports" / "tc_failures.jsonl"
    _write(report, {"id": ID, "motivo": "erro_de_acesso", "error": "x", "desde": "2026-11-01"})
    TcIngestion(Acervo(repo_root), client_factory=WithoutText, failures_path=report).ingest(years=[2024])
    [entry] = _read(report)
    assert entry["motivo"] == "sem_texto_na_fonte" and "desde" not in entry


@pytest.mark.parametrize(
    "item, days, expected",
    [
        ({"motivo": "erro_de_acesso", "desde": "2026-11-30"}, 7, True),
        ({"motivo": "erro_de_acesso", "desde": "2026-11-24"}, 7, True),
        ({"motivo": "erro_de_acesso", "desde": "2026-11-23"}, 7, False),
        ({"motivo": "erro_de_acesso", "desde": "2026-11-30"}, 0, False),  # sem tolerância pedida
        ({"motivo": "erro_de_acesso"}, 7, False),  # sem data não se sabe há quanto tempo dura
        ({"motivo": "erro_de_acesso", "desde": "ontem"}, 7, False),
        ({"motivo": "sem_texto_na_fonte", "desde": "2026-11-30"}, 7, False),  # só as falhas de acesso
    ],
)
def test_access_grace_boundaries(item: dict, days: int, expected: bool):
    assert within_access_grace(item, days=days, today=date(2026, 11, 30)) is expected


def test_failures_to_treat_leaves_out_confirmed_gaps_and_recent_access_failures():
    gap = {"id": "a", "motivo": "sem_texto_na_fonte", "nota": "conferida"}
    blank_note = {"id": "b", "motivo": "sem_texto_na_fonte", "nota": "  "}
    recent = {"listagem": "2026", "motivo": "erro_de_acesso", "desde": "2026-11-29"}
    lasting = {"listagem": "2025", "motivo": "erro_de_acesso", "desde": "2026-11-01"}
    assert confirmed_gap(gap) and not confirmed_gap(blank_note)
    failures = [gap, blank_note, recent, lasting]
    assert failures_to_treat(failures, access_grace=7, today=date(2026, 11, 30)) == [blank_note, lasting]
    assert failures_to_treat(failures, today=date(2026, 11, 30)) == [blank_note, recent, lasting]


# ---------------------------------------------------------------------------- DRE, --missing

COLLECTED_REF = "/dr/detalhe/decreto-lei/202-2026-1183482554"
EMPTY_REF = "/dr/detalhe/decreto-lei/31838-1942-138871"
OTHER_EMPTY_REF = "/dr/detalhe/decreto-lei/140-2009-494543"
NOTE = "o DRE lista o documento no sitemap mas devolve a ficha vazia"


class EmptyRecordClient(SitemapClient):
    """O DRE lista um documento no sitemap, mas a ficha vem vazia (como no Regulamento n.º 470-A/2015)."""

    empty = (EMPTY_REF,)

    def sitemap(self, url: str) -> bytes:
        listed = (COLLECTED_REF, *self.empty) if url.endswith("/decreto-lei-sitemap-1.xml") else ()
        return _urlset(*listed)

    def published_detail(self, ref: str):
        if ref in self.empty:
            raise DreApiError(f"published_detail devolveu um registo vazio para {ref}.")
        return super().published_detail(ref)


class TwoEmptyRecordsClient(EmptyRecordClient):
    empty = (EMPTY_REF, OTHER_EMPTY_REF)


def _dre(monkeypatch, client=EmptyRecordClient) -> None:
    monkeypatch.setattr(
        "leis_portugal.cli.collect.DreIngestion",
        lambda acervo, **options: DreIngestion(acervo, source_factory=lambda: DreSource(acervo.types, client()), **options),
    )


def _collect_missing(root: Path) -> int:
    return main(["--root", str(root), "collect", "dre", "--missing", "--types", "decreto-lei", "--no-subjects"])


def test_dre_missing_with_only_a_confirmed_empty_record_is_not_a_failure(repo_root: Path, monkeypatch, capsys):
    _dre(monkeypatch)
    report = repo_root / "reports" / "dre_missing_failures.jsonl"

    # 1.ª recolha: o DL 202/2026 entra e a ficha vazia falha (código 0 porque algo foi recolhido).
    assert _collect_missing(repo_root) == 0
    assert "A recolher: 2" in (out := capsys.readouterr().out) and "gravados: 1; ignorados: 0; falhas: 1\n" in out
    [entry] = _read(report)
    assert (entry["ref"], entry["motivo"]) == (EMPTY_REF, "erro_de_acesso")

    # Dia sem nada de novo: só a ficha vazia, que ninguém conferiu ainda.
    assert _collect_missing(repo_root) == 1
    assert "A recolher: 1" in (out := capsys.readouterr().out) and "falhas: 1\n" in out

    # Conferida à mão: a recolha volta a tentar, mantém a nota e já não dá código 1.
    _write(report, {**entry, "nota": NOTE})
    assert _collect_missing(repo_root) == 0
    assert "falhas: 1 (lacunas da fonte já conferidas: 1)" in capsys.readouterr().out
    assert _read(report) == [{**entry, "nota": NOTE}]


def test_dre_missing_still_fails_when_another_failure_is_new(repo_root: Path, monkeypatch, capsys):
    _dre(monkeypatch, TwoEmptyRecordsClient)
    report = repo_root / "reports" / "dre_missing_failures.jsonl"
    assert _collect_missing(repo_root) == 0
    capsys.readouterr()
    # Só uma das fichas vazias está conferida; a outra continua a ser coisa a tratar.
    _write(report, *({**item, "nota": NOTE} if item["ref"] == EMPTY_REF else item for item in _read(report)))
    assert _collect_missing(repo_root) == 1
    assert "falhas: 2 (lacunas da fonte já conferidas: 1)" in capsys.readouterr().out
    assert {item["ref"]: item.get("nota") for item in _read(report)} == {EMPTY_REF: NOTE, OTHER_EMPTY_REF: None}
