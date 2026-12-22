"""Coletor dos números do Jornal Oficial dos Açores: referências, endereços, retoma e paragem quando o site bloqueia."""

from __future__ import annotations

import json

import pytest

from leis_portugal.errors import FetchError
from leis_portugal.sources import joacores
from leis_portugal.sources.joacores import Issue, parse_reference
from leis_portugal.sources.recolha_local import JsonlStore


@pytest.mark.parametrize(
    ("numero", "ano", "chave"),
    [
        ("Nº 18, de 1978-07-13, Pág. 243", 1978, "I-1978-018-S0"),
        ("Nº 78/2019, de 2019-07-04, Pág. 2051 - 2082", 2019, "I-2019-078-S0"),
        ("Nº 36-Supl, de 2006-09-07, Pág. 2272-(2)", 2006, "I-2006-036-S1"),
        ("Nº 41-2Supl, de 1978-12-29, Pág. 461-(11)", 1978, "I-1978-041-S2"),
        ("Nº 43-5.º Supl, de 1980-12-31, Pág. 508-(28)", 1980, "I-1980-043-S5"),
        ("Nº 41(SUPL), de 1978-12-29, Pág. 461 (2)", 1978, "I-1978-041-S1"),
        ("Nº 9-2.Supl, de 1989-02-28, Pág. 66-(4)", 1989, "I-1989-009-S2"),
        ("Nº 12 (Supl.), de 2005-03-24, Pág. 226-(2)", 2005, "I-2005-012-S1"),
        ("Nº 1202019, de 2019-10-10, Pág. 1", 2019, "I-2019-120-S0"),
    ],
)
def test_referencias_do_dre(numero, ano, chave):
    issue = joacores.parse_reference(f"JORNAL OFICIAL DOS AÇORES - 1.ª SÉRIE, {numero}")
    assert issue is not None
    assert (issue.year, issue.key) == (ano, chave)


def test_segunda_serie_e_referencia_sem_numero():
    issue = joacores.parse_reference("JORNAL OFICIAL DOS AÇORES - 2.ª SÉRIE, Nº 10, de 1985-03-05, Pág. 3")
    assert issue is not None and issue.url == "https://jo.azores.gov.pt/pdf/jornais/II-1985-010-S0.pdf"
    assert joacores.parse_reference("JORNAL OFICIAL DOS AÇORES - 1.ª SÉRIE") is None
    assert joacores.parse_reference(None) is None


def _registo(pasta, nome, aviso):
    (pasta / nome).write_text(
        "---\nid: pt:dre:" + nome[0] + ":por\npublication:\n  gazette: Jornal Oficial dos Açores\n"
        "  reference: JORNAL OFICIAL DOS AÇORES - 1.ª SÉRIE, Nº 3, de 2005-01-20, Pág. 28\n"
        f"validation:\n  warnings:\n  - {aviso}\n---\n\n# Ato\n",
        encoding="utf-8",
    )


def test_so_pede_numeros_com_atos_sem_texto(tmp_path):
    _registo(tmp_path, "1.md", "Sem texto e sem PDF no DRE; registo só com os metadados.")
    _registo(tmp_path, "2.md", "Sem TextoFormatado; usado o texto simples do DRE.")
    assert joacores.missing_issues(tmp_path) == ({Issue(2005, "I", 3): ["pt:dre:1:por"]}, [])


class _Http:
    def __init__(self, respostas):
        self.respostas, self.pedidos = respostas, []

    def get(self, url):
        self.pedidos.append(url)
        resposta = self.respostas[url.rsplit("/", 1)[1]]
        if isinstance(resposta, Exception):
            raise resposta
        return type("Resposta", (), {"content": resposta})()


A, B, C = Issue(2005, "I", 3), Issue(2004, "I", 1), Issue(2003, "I", 9)


def test_grava_retoma_e_regista_falhas(tmp_path):
    http = _Http({f"{A.key}.pdf": b"%PDF-1", f"{B.key}.pdf": FetchError("HTTP 404 para x"), f"{C.key}.pdf": b"%PDF-2"})
    store = JsonlStore(tmp_path, key="chave")
    summary = joacores.collect(joacores.JoAcoresClient(http), store, [B, C, A])
    assert (summary.saved, summary.failed, summary.blocked) == (2, [B.key], None)
    assert (tmp_path / "pdf" / f"{A.key}.pdf").read_bytes() == b"%PDF-1"
    assert [json.loads(line)["chave"] for line in store.path("numeros").open()] == [A.key, C.key]
    again = joacores.collect(joacores.JoAcoresClient(_Http({f"{B.key}.pdf": b"%PDF"})), store, [A, B, C])
    assert (again.skipped, again.saved) == (2, 1)


@pytest.mark.parametrize("resposta", [FetchError("HTTP 403 para x"), b"<html><title>Just a moment...</title>"])
def test_para_quando_o_site_bloqueia(tmp_path, resposta):
    http = _Http({f"{A.key}.pdf": resposta})
    summary = joacores.collect(joacores.JoAcoresClient(http), JsonlStore(tmp_path, key="chave"), [A, B, C])
    assert summary.blocked and len(http.pedidos) == 1


def test_ano_com_o_seculo_trocado():
    issue = parse_reference("JORNAL OFICIAL DOS AÇORES - 1.ª SÉRIE, Nº 64, de 1914-05-30, Pág. 1134")
    assert issue is not None and issue.key == "I-2014-064-S0"
