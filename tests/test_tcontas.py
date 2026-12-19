"""Coletor do Tribunal de Contas: API do SharePoint, títulos, cabeçalho do PDF e retoma."""

from __future__ import annotations

import json

import pytest

from leis_portugal.errors import FetchError, MetadataError
from leis_portugal.sources import pdftext, tcontas
from leis_portugal.sources.recolha_local import JsonlStore


PAGE_1 = {
    "value": [
        {
            "Id": 452, "Titulo": "Sentença nº 28/2025 − 3ª S<br>de 2025-05-29", "Resumo": "Município de Exemplo",
            "DocumentoCategoria": "Efetivação de Responsabilidades", "DataHora": "2026-12-11T00:00:00Z",
            "FileRef": "/pt-pt/ProdutosTC/Sentencas/3s/Documents/2025/st028-2025-3s.pdf", "Modified": "2026-12-11T17:27:35Z",
        },
        {"Id": 450, "FSObjType": 1, "Title": "2026", "FileRef": "/pt-pt/ProdutosTC/Sentencas/3s/Documents/2026"},
    ],
    "odata.nextLink": "https://www.tcontas.pt/next",
}
PAGE_2 = {
    "value": [
        {
            "Id": 9, "Titulo": "Sentença 10/2002<br>Direção-Geral dos Impostos", "DataHora": "2002-04-19T23:00:00Z",
            "FileRef": "/pt-pt/ProdutosTC/Sentencas/3s/Documents/2002/st010-2002-3s.pdf",
        }
    ]
}
TEXT = (
    "SENTENÇA Nº 28/2025\nSecção – 3.ªS\nData: 29/5/2025\nProcesso n.º 42/2024 - JRF\nRELATOR: Juiz Um Exemplo\n"
    "I. Relatório\nO Ministério Público requereu o julgamento de AA, contacto 912 345 678.\n"
)


@pytest.fixture(autouse=True)
def fake_pdf(monkeypatch):
    monkeypatch.setattr(pdftext, "extract", lambda content, **kwargs: pdftext.PdfText(text=TEXT))


def test_titulos_recentes_e_antigos():
    assert tcontas.parse_title("Acórdão nº 02/2026 - 1ª S/PL<br>de 2026-02-03") == {
        "tipo": "Acórdão", "numero": "02/2026", "seccao": "1ª S/PL", "data": "2026-02-03", "entidade": None,
    }
    old = tcontas.parse_title("Sentença 10/2002<br>Direção-Geral dos Impostos")
    assert old["numero"] == "10/2002" and old["data"] is None and old["entidade"] == "Direção-Geral dos Impostos"
    assert tcontas.parse_title("Decisão 0397/2018")["numero"] == "0397/2018"


def test_data_hora_em_utc_passa_a_dia_de_lisboa():
    assert tcontas.local_date("2018-04-19T23:00:00Z") == "2018-04-20"
    assert tcontas.local_date("2026-12-11T00:00:00Z") == "2026-12-11"


def test_listagem_salta_pastas_e_segue_a_pagina_seguinte():
    items, following = tcontas.parse_items(PAGE_1, "sentencas-3s")
    assert [item.item_id for item in items] == [452]
    assert following == "https://www.tcontas.pt/next"
    assert items[0].url == "https://www.tcontas.pt/pt-pt/ProdutosTC/Sentencas/3s/Documents/2025/st028-2025-3s.pdf"
    assert "GetList('/pt-pt/ProdutosTC/Sentencas/3s/Documents')" in tcontas.COLLECTIONS["sentencas-3s"].items_url


def test_cabecalho_do_pdf():
    assert tcontas.head_fields(TEXT) == ("42/2024 - JRF", "Juiz Um Exemplo")
    assert tcontas.head_fields("Acórdão nº 7/2026\nRecurso Ordinário nº 1/2026\nJuiz Conselheiro: Outro Juiz\n") == (
        "1/2026", "Outro Juiz",
    )
    # «processo» no corpo do texto sem número não é o processo
    assert tcontas.head_fields("Resulta do processo o seguinte:\n")[0] is None


def test_registo_com_alertas_e_texto_como_vem():
    items, _ = tcontas.parse_items(PAGE_1, "sentencas-3s")
    decision = tcontas.to_decision(items[0], b"%PDF-1.7", retrieved_at="2026-12-19T12:00:00+00:00")
    assert decision.id == "pt:tcontas:sentencas-3s:452"
    assert (decision.tipo, decision.numero, decision.data) == ("Sentença", "28/2025", "2025-05-29")
    assert decision.entidade == "Município de Exemplo"
    assert decision.processo == "42/2024 - JRF" and decision.relator == "Juiz Um Exemplo"
    assert decision.alertas_dados_pessoais == {"telefone": 1}
    assert "912 345 678" in decision.texto  # só se assinala: a limpeza é um passo à parte
    with pytest.raises(MetadataError):
        tcontas.to_decision(items[0], b"<html>erro</html>")


class FakeClient(tcontas.TcontasClient):
    def __init__(self, failing: frozenset[int] = frozenset()) -> None:
        self.failing = failing
        self.documents: list[int] = []

    def _json(self, url):
        return PAGE_2 if url.endswith("/next") else PAGE_1

    def document(self, listed):
        self.documents.append(listed.item_id)
        if listed.item_id in self.failing:
            raise FetchError("HTTP 500")
        return b"%PDF-1.7"


def test_recolha_retoma_e_regista_falhas(tmp_path):
    store = JsonlStore(tmp_path, key="item_id")
    first = tcontas.collect(FakeClient(), store, ["sentencas-3s"], limit=1)
    assert first.saved == 1
    client = FakeClient()
    second = tcontas.collect(client, store, ["sentencas-3s"])
    assert second.skipped == 1 and second.saved == 1 and client.documents == [9]
    lines = [json.loads(line) for line in store.path("sentencas-3s").read_text(encoding="utf-8").splitlines()]
    assert [line["item_id"] for line in lines] == [452, 9]
    assert lines[1]["data"] == "2002-04-20" and lines[1]["entidade"] == "Direção-Geral dos Impostos"

    failing = tcontas.collect(FakeClient(failing=frozenset({452})), JsonlStore(tmp_path / "b", key="item_id"), ["sentencas-3s"])
    assert failing.failed == 1 and failing.saved == 1
