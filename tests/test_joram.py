"""Coletor da I Série do JORAM: listagem do Apache, nomes dos PDF, atos e retoma."""

from __future__ import annotations

import json

import pytest

from leis_portugal.errors import FetchError
from leis_portugal.sources import joram, pdftext
from leis_portugal.sources.recolha_local import JsonlStore


ROOT = (
    '<a href="?C=N;O=A">Nome</a><a href="/joram/">Parent</a><a href="COVID%20-%2019%20Lista%20de%20atos/">COVID</a>'
    '<a href="Ano%20de%202026/">Ano de 2026/</a><a href="Ano%20de%201990/">Ano de 1990/</a>'
)
YEAR = (
    '<a href="?C=S;O=A">Size</a><a href="/joram/1serie/">Parent</a>'
    '<a href="ISerie-228-2026-12-18sup5.pdf">a</a><a href="ISerie-228-2026-12-18.pdf">b</a><a href="Thumbs.db">c</a>'
)
TEXT = (
    "REGIÃO AUTÓNOMA DA MADEIRA\nJORNAL OFICIAL\nSumário\nPortaria n.º 727/2026\nAltera a Portaria n.º 10/2015.\n"
    "SECRETARIA REGIONAL\nPortaria n.º 727/2026\nde 17 de dezembro\nTexto:\n"
    "Decreto Legislativo Regional n.º 7/2012/M, de 1 de março, …\nResolução n.º 1287/2026\n"
)


@pytest.fixture(autouse=True)
def fake_pdf(monkeypatch):
    monkeypatch.setattr(pdftext, "extract", lambda content, **kwargs: pdftext.PdfText(text=TEXT))


def test_anos_e_ficheiros_da_listagem():
    assert joram.parse_years(ROOT) == [2026, 1990]
    names = [name for name in joram.parse_index(YEAR) if name.endswith(".pdf")]
    assert names == ["ISerie-228-2026-12-18sup5.pdf", "ISerie-228-2026-12-18.pdf"]


def test_nomes_dos_pdf():
    assert joram.parse_filename("ISerie-228-2026-12-18sup5.pdf") == {"numero": 228, "data": "2026-12-18", "suplemento": 5}
    assert joram.parse_filename("ISerie-058-2026-04-01sup.pdf")["suplemento"] == 1
    assert joram.parse_filename("ISerie-217-1990-12-31supl8.pdf")["suplemento"] == 8
    assert joram.parse_filename("ISerie-001-2026-01-05.pdf")["suplemento"] == 0
    assert joram.parse_filename("IISerie-228-2026-12-18Supl2.pdf") == {"numero": 228, "data": "2026-12-18", "suplemento": 2}
    assert joram.parse_filename("IIISerie-24-1990-12-17Supl.pdf")["suplemento"] == 1
    assert joram.parse_filename("IVSerie-063-2018-11-19.pdf")["numero"] == 63
    # nomes irregulares que existem no site
    assert joram.parse_filename("III Serie-04-1992-02-17.pdf")["data"] == "1992-02-17"
    assert joram.parse_filename("ISerie-016-2004-02-12-2sup.pdf")["suplemento"] == 2
    assert joram.parse_filename("IISerie-200-1989-27-11.pdf")["data"] == "1989-11-27"
    assert joram.parse_filename("Separata-01-2024-09-25.pdf")["data"] == "2024-09-25"
    assert joram.parse_filename("outro.pdf")["numero"] is None


def test_atos_do_ano_sem_os_citados():
    assert joram.acts(TEXT, 2026) == ["Portaria n.º 727/2026", "Resolução n.º 1287/2026"]
    assert "Decreto Legislativo Regional n.º 7/2012/M" in joram.acts(TEXT)
    assert joram.acts("Portaria n.º 303/90\n", 1990) == ["Portaria n.º 303/90"]
    assert joram.acts("Portaria de extensão n.º 49/2026 - Portaria de extensão do acordo…\n", 2026) == [
        "Portaria de extensão n.º 49/2026"
    ]


def test_url_com_espacos():
    listed = joram.Listed("1serie", 2026, "ISerie-228-2026-12-18.pdf")
    assert listed.url == "https://joram.madeira.gov.pt/joram/1serie/Ano%20de%202026/ISerie-228-2026-12-18.pdf"


class FakeClient(joram.JoramClient):
    def __init__(self, failing: frozenset[str] = frozenset()) -> None:
        self.failing = failing
        self.documents: list[str] = []

    def years(self, series):
        return joram.parse_years(ROOT)

    def files(self, series, year):
        if year != 2026:
            return []
        return [joram.Listed(series, year, name) for name in joram.parse_index(YEAR) if name.endswith(".pdf")]

    def document(self, listed):
        self.documents.append(listed.key)
        if listed.key in self.failing:
            raise FetchError("HTTP 404")
        return b"%PDF-1.4"


def test_recolha_retoma(tmp_path):
    store = JsonlStore(tmp_path, key="chave")
    assert joram.collect(FakeClient(), store, "1serie", [2026, 1990], limit=1).saved == 1
    client = FakeClient()
    second = joram.collect(client, store, "1serie", [2026, 1990])
    assert second.skipped == 1 and client.documents == ["ISerie-228-2026-12-18"]
    record = json.loads(store.path("1serie").read_text(encoding="utf-8").splitlines()[0])
    assert record["id"] == "pt:joram:1serie:ISerie-228-2026-12-18sup5"
    assert record["serie"] == "I Série" and record["suplemento"] == 5 and record["digitalizado"] is False
    failing = joram.collect(FakeClient(failing=frozenset({"ISerie-228-2026-12-18"})), JsonlStore(tmp_path / "b", key="chave"), "1serie", [2026])
    assert failing.failed == 1 and failing.saved == 1


def test_pdf_antigo_em_macbinary():
    pdf = b"%PDF-1.2 conteudo"
    header = bytearray(128)
    header[1] = 24
    header[2:26] = b"ISerie-024-1982-08-19.pdf"[:24]
    header[65:73] = b"PDF CARO"
    header[83:87] = len(pdf).to_bytes(4, "big")
    wrapped = bytes(header) + pdf + b"\0" * 20
    assert joram.unwrap_macbinary(wrapped) == pdf
    assert joram.unwrap_macbinary(pdf) == pdf
    issue = joram.to_issue(joram.Listed("1serie", 1982, "ISerie-024-1982-08-19.pdf"), wrapped)
    assert issue.numero == 24


def test_digitalizacao_sem_ocr_fica_sem_texto(monkeypatch):
    note = "PDF Elaborado pela DATAJURIS\nImagem de acordo com original"
    monkeypatch.setattr(pdftext, "extract", lambda content, **kwargs: pdftext.PdfText(text=note))
    issue = joram.to_issue(joram.Listed("1serie", 1982, "ISerie-024-1982-08-19.pdf"), b"%PDF-1.2")
    assert issue.digitalizado is True and issue.texto is None


def test_letras_espacadas():
    assert joram.join_spaced_letters("J... A n t ó n i o\nFernandes e S... A b r e u ,") == "J... António\nFernandes e S... Abreu ,"
    assert joram.join_spaced_letters("VIA RÁPIDA M A C H I C O / C A N I Ç A L") == "VIA RÁPIDA MACHICO / CANIÇAL"
    assert joram.join_spaced_letters("a e o processo; artigo 5 e 6") == "a e o processo; artigo 5 e 6"
