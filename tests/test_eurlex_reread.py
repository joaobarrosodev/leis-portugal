"""A recolha diária dos atos da UE não deixa atos para trás.

Os casos vêm das execuções de 1 a 22/12/2026: a fonte listava atos ainda sem texto português
(30/11 e 9/12) e respondeu com a lista vazia, sem erro, no dia 4/12."""

from __future__ import annotations

import json
from datetime import date, timedelta

from leis_portugal.cli import main
from leis_portugal.errors import NoSourceText
from leis_portugal.services.eurlex import EurLexIngestion
from leis_portugal.sources.eurlex.source import EurLexSource
from test_eurlex import FakeCellar


DIRECTIVE, REGULATION = "32022L2555", "32022R2554"
OPTIONS = ("--reread-days", "30", "--source-grace", "7")


class Cellar(FakeCellar):
    """Lista por datas (`listed`: CELEX -> data) e atos que a fonte ainda não entrega (`not_ready`)."""

    listed: dict[str, str] = {}
    not_ready: set[str] = set()
    asked: list[str] = []

    def discover(self, start, end, *, types="RLD"):
        return [(celex, day) for celex, day in self.listed.items() if start.isoformat() <= day <= end.isoformat()]

    def expression(self, celex, *, language="por"):
        if not celex.startswith("0"):
            self.asked.append(celex)
        if celex in self.not_ready:
            raise NoSourceText(f"Sem expressão na língua {language} para CELEX {celex}.")
        return super().expression(celex, language=language)


def _setup(monkeypatch, listed, not_ready=()):
    client = type("Client", (Cellar,), {"listed": dict(listed), "not_ready": set(not_ready), "asked": []})
    monkeypatch.setattr(
        "leis_portugal.cli.collect.EurLexIngestion",
        lambda acervo, **options: EurLexIngestion(acervo, source_factory=lambda: EurLexSource(client()), **options),
    )
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    return client


def _collect(root, day: str, *options: str) -> int:
    return main(["--root", str(root), "collect", "eurlex", "--from", day, "--to", day, *options])


def _report(root):
    path = root / "reports" / "eurlex_dates_failures.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def _set_since(root, days: int, **fields) -> None:
    [entry] = _report(root)
    entry.update(desde=(date.today() - timedelta(days=days)).isoformat(), **fields)
    (root / "reports" / "eurlex_dates_failures.jsonl").write_text(json.dumps(entry) + "\n", encoding="utf-8")


def test_an_act_missing_from_the_list_is_collected_on_a_later_day(repo_root, monkeypatch):
    client = _setup(monkeypatch, {})
    assert _collect(repo_root, "2022-12-27", *OPTIONS) == 0  # lista vazia, sem erro
    client.listed = {DIRECTIVE: "2022-12-27"}
    assert _collect(repo_root, "2022-12-28", *OPTIONS) == 0
    assert client.asked == [DIRECTIVE]
    # Já no acervo: a releitura não o volta a pedir.
    assert _collect(repo_root, "2022-12-29", *OPTIONS) == 0
    assert client.asked == [DIRECTIVE]


def test_without_reread_only_the_requested_days_are_listed(repo_root, monkeypatch):
    client = _setup(monkeypatch, {DIRECTIVE: "2022-12-27"})
    assert _collect(repo_root, "2022-12-28") == 0
    assert client.asked == []


def test_a_partial_failure_is_a_failure(repo_root, monkeypatch, capsys):
    _setup(monkeypatch, {DIRECTIVE: "2022-12-27", REGULATION: "2022-12-27"}, {REGULATION})
    assert _collect(repo_root, "2022-12-27") == 1
    assert "Atos recolhidos: 1; alterados: 1; falhas: 1\n" in capsys.readouterr().out
    [entry] = _report(repo_root)
    assert (entry["celex"], entry["motivo"], entry["desde"]) == (REGULATION, "sem_texto_na_fonte", date.today().isoformat())


def test_an_act_not_ready_is_a_warning_and_then_a_failure(repo_root, monkeypatch, capsys):
    _setup(monkeypatch, {DIRECTIVE: "2022-12-27", REGULATION: "2022-12-27"}, {REGULATION})
    assert _collect(repo_root, "2022-12-27", *OPTIONS) == 0
    assert f"Aviso: EUR-Lex: 1 ato(s) que a fonte lista e ainda não se conseguiu recolher ({REGULATION})" in capsys.readouterr().err
    _set_since(repo_root, 6)
    assert _collect(repo_root, "2022-12-28", *OPTIONS) == 0
    _set_since(repo_root, 7)
    assert _collect(repo_root, "2022-12-28", *OPTIONS) == 1
    assert _report(repo_root)[0]["desde"] == (date.today() - timedelta(days=7)).isoformat()
    # Conferido à mão: continua a ser pedido, mas já não é coisa a tratar.
    _set_since(repo_root, 7, nota="só existe em inglês")
    assert _collect(repo_root, "2022-12-28", *OPTIONS) == 0
    assert _report(repo_root)[0]["nota"] == "só existe em inglês"


def test_a_failed_act_is_retried_after_leaving_the_reread_days(repo_root, monkeypatch):
    client = _setup(monkeypatch, {REGULATION: "2022-12-27"}, {REGULATION})
    assert _collect(repo_root, "2022-12-27", *OPTIONS) == 0
    client.not_ready.clear()
    client.asked.clear()
    assert _collect(repo_root, "2023-06-01", *OPTIONS) == 0
    assert client.asked == [REGULATION]
    assert _report(repo_root) == []


def test_a_manual_run_keeps_the_failures_it_did_not_try(repo_root, monkeypatch):
    _setup(monkeypatch, {REGULATION: "2022-12-27", DIRECTIVE: "2023-06-01"}, {REGULATION})
    assert _collect(repo_root, "2022-12-27", *OPTIONS) == 0
    assert _collect(repo_root, "2023-06-01") == 0
    assert [item["celex"] for item in _report(repo_root)] == [REGULATION]
