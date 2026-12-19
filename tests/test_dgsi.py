"""Coletor do dgsi.pt: vista em XML, página do acórdão, dados pessoais e retoma."""

from __future__ import annotations

import json
from datetime import date

from leis_portugal.errors import FetchError
from leis_portugal.sources import dgsi


VIEW = """<?xml version="1.0" encoding="UTF-8"?>
<viewentries timestamp="20261219T114818,19Z" toplevelentries="3">
<viewentry position="1" unid="AAAA0000000000000000000000000001" noteid="1" siblings="3">
<entrydata columnnumber="0" name="$14"><datetime>20261216</datetime></entrydata>
<entrydata columnnumber="1" name="PROCESSO"><text>1/26.0T8PRT.P1</text></entrydata>
<entrydata columnnumber="2" name="RELATOR"><text>RELATOR UM</text></entrydata>
</viewentry>
<viewentry position="2" unid="AAAA0000000000000000000000000002" noteid="2" siblings="3">
<entrydata columnnumber="0" name="$14"><datetime>20250301</datetime></entrydata>
<entrydata columnnumber="1" name="PROCESSO"><text>2/25.0T8PRT.P1</text></entrydata>
</viewentry>
<viewentry position="3" unid="AAAA0000000000000000000000000003" noteid="3" siblings="3">
<entrydata columnnumber="0" name="$14"><datetime>20190101</datetime></entrydata>
<entrydata columnnumber="1" name="PROCESSO"><text>3/19.0T8PRT.P1</text></entrydata>
</viewentry>
</viewentries>"""


def row(label: str, value: str) -> str:
    return (
        f'<tr valign="top"><td width="26%" bgcolor="#71B2CF"><b><font size="2" color="#FFFFFF">{label}:</font></b></td>'
        f'<td width="74%" bgcolor="#E0F1FF"><b><font size="2" color="#000080">{value}</font></b></td></tr>'
    )


PAGE = (
    "<html><body><table>"
    + row("Processo", "1/26.0T8PRT.P1")
    + row("Relator", "RELATOR UM")
    + row("Descritores", "TÍTULO EXECUTIVO<br>\nÓNUS DA PROVA")
    + row("Data do Acordão", "12/16/2026")
    + row("Votação", "UNANIMIDADE")
    + row("Texto Integral", "S")
    + row("Meio Processual", "APELAÇÃO")
    + row("Decisão", "CONFIRMADA A DECISÃO")
    + row("Área Temática", ".")
    + row("Sumário", "I - Primeiro ponto.<br>\nII - Segundo ponto.")
    + row(
        "Decisão Texto Integral",
        "<p>Acordam os Juízes.</p><p>O réu AA, NIF 123 456 789, contacto aa@exemplo.pt.</p>"
        "<table><tr><td>Decisão:</td><td>texto de uma tabela do acórdão</td></tr></table>",
    )
    + "</table></body></html>"
).encode("cp1252")

# Página antiga do STA: um <font> entre as duas células e os nomes das partes em campos próprios.
OLD_STA = (
    "<html><body><table>"
    + row("Processo", "028608")
    + '<tr valign="top"><td width="25%" bgcolor="#71B2CF"><b><font size="2" color="#FFFFFF">Sumário:</font></b></td>'
    '<font size="2" color="#000080"><td width="75%" bgcolor="#E0F1FF">I - Sumário antigo.<br>\nII - Outro.</td></font></tr>'
    + row("Data do Acordão", "09/25/1990")
    + row("Recorrente", "APELIDO , NOME")
    + row("Recorrido 1", "ENTIDADE")
    + row("Objecto", "DESPACHO DE 1990/07/26.")
    + "</table></body></html>"
).encode("cp1252")


def listed(base: str = "jtrp", unid: str = "AAAA0000000000000000000000000001") -> dgsi.Listed:
    return dgsi.Listed(base=base, unid=unid, position=1, date="2026-12-16", process=None)


def test_vista_em_xml():
    total, items = dgsi.parse_view(VIEW, "jtrp")
    assert total == 3
    assert [item.date for item in items] == ["2026-12-16", "2025-03-01", "2019-01-01"]
    assert items[0].process == "1/26.0T8PRT.P1"
    assert items[0].url == (
        "https://www.dgsi.pt/jtrp.nsf/56a6e7121657f91e80257cda00381fdf/aaaa0000000000000000000000000001?OpenDocument"
    )


def test_pagina_do_acordao():
    judgment = dgsi.to_judgment(listed(), PAGE, retrieved_at="2026-12-19T12:00:00+00:00")
    assert judgment.id == "pt:dgsi:jtrp:AAAA0000000000000000000000000001"
    assert judgment.tribunal == "Tribunal da Relação do Porto"
    assert judgment.data == "2026-12-16"  # mês/dia/ano no site
    assert judgment.descritores == ["TÍTULO EXECUTIVO", "ÓNUS DA PROVA"]
    assert judgment.areas_tematicas == []  # o «.» do site não conta
    assert judgment.tem_texto_integral is True
    assert judgment.decisao == "CONFIRMADA A DECISÃO"  # não a da tabela dentro do texto
    assert judgment.sumario == "I - Primeiro ponto.\nII - Segundo ponto."
    assert judgment.texto.startswith("Acordam os Juízes.\n\nO réu AA")
    assert judgment.alertas_dados_pessoais == {"nif": 1, "email": 1}
    assert "AA, NIF 123 456 789" in judgment.texto  # só se assinala: o texto fica como vem


def test_pagina_antiga_do_sta_sem_as_partes():
    judgment = dgsi.to_judgment(listed("jsta"), OLD_STA)
    assert judgment.sumario == "I - Sumário antigo.\nII - Outro."
    assert judgment.data == "1990-09-25"
    assert judgment.campos_omitidos == ["Recorrente", "Recorrido 1"]
    assert "APELIDO" not in judgment.to_json()
    assert judgment.outros_campos == {"Objecto": "DESPACHO DE 1990/07/26."}


class FakeClient(dgsi.DgsiClient):
    def __init__(self, failing: set[str] = frozenset()) -> None:
        self.failing = failing
        self.documents: list[str] = []

    def view_page(self, base, start, count=dgsi.PAGE_SIZE):
        total, items = dgsi.parse_view(VIEW, base)
        return total, items[start - 1 : start - 1 + count]

    def document(self, item):
        self.documents.append(item.unid)
        if item.unid in self.failing:
            raise FetchError("HTTP 500")
        return PAGE


def test_recolha_retoma_e_para_na_data(tmp_path):
    store = dgsi.JsonlStore(tmp_path)
    first = dgsi.collect(FakeClient(), store, ["jtrp"], limit=1)
    assert first.saved == 1
    client = FakeClient()
    second = dgsi.collect(client, store, ["jtrp"], since=date(2020, 1, 1))
    assert second.skipped == 1 and second.saved == 1
    assert client.documents == ["AAAA0000000000000000000000000002"]  # o de 2019 fica de fora
    lines = [json.loads(line) for line in store.path("jtrp").read_text(encoding="utf-8").splitlines()]
    assert [line["unid"][-1] for line in lines] == ["1", "2"]


def test_falhas_a_parte_e_linha_cortada(tmp_path):
    store = dgsi.JsonlStore(tmp_path)
    store.folder.mkdir(parents=True, exist_ok=True)
    store.path("jtrp").write_text('{"unid": "AAAA0000000000000000000000000001"}\n{"unid": "AAA', encoding="utf-8")
    assert store.collected("jtrp") == {"AAAA0000000000000000000000000001"}
    summary = dgsi.collect(FakeClient(failing={"AAAA0000000000000000000000000002"}), store, ["jtrp"])
    assert summary.failed == 1 and summary.saved == 1
    failure = json.loads(store.failures_path("jtrp").read_text(encoding="utf-8"))
    assert failure["erro"] == "HTTP 500"
