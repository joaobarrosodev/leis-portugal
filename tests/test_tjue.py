"""Coletor dos tribunais da UE: catálogo do CELLAR, conversão, escolha da língua e retoma."""

from __future__ import annotations

import json

import pytest

from leis_portugal.errors import FetchError
from leis_portugal.sources import tjue
from leis_portugal.sources.recolha_local import JsonlStore


LANG = "http://publications.europa.eu/resource/authority/language/"
SUMMARY = """<html><head><title>x</title></head><body>
<p class="sum-title-1">ACÓRDÃO DO TRIBUNAL DE JUSTIÇA</p><p class="normal">No processo 1/70,</p>
<p class="title-grseq-1">Objecto:</p><p class="normal">Pedido sobre o artigo 30.<span class="super">o</span> do Tratado.</p>
<p class="title-grseq-1">Decisão:</p><p class="normal">É negado provimento ao recurso.</p></body></html>"""


def full(heading: str, size: int = 9000) -> str:
    return f'<html><body><h2 class="rech">{heading}</h2><p>1 {"palavra " * (size // 8)}</p></body></html>'


class FakeHttp:
    def __init__(self, files: dict[str, str]) -> None:
        self.files = files
        self.asked: list[str] = []

    def get(self, url, **kwargs):
        self.asked.append(url)
        name = url.rsplit("/", 2)[-2]
        if name not in self.files:
            raise FetchError(f"HTTP 404 para {url}")
        return type("Response", (), {"content": self.files[name].encode()})()


class FakeCellar:
    """Responde às consultas com as línguas dadas: {celex: {língua: texto}}."""

    def __init__(self, documents: dict[str, dict[str, str]], *, missing_rows: int = 0) -> None:
        self.documents = documents
        self.missing_rows = missing_rows
        self.http = FakeHttp({f"{celex}.{lang}": text for celex, langs in documents.items() for lang, text in langs.items()})

    def _rows(self, query: str) -> list[dict[str, str]]:
        if "?proc" in query:
            return [{"celex": celex, "date": "1970-05-06", "ecli": f"ECLI:{celex}", "proc": f"{LANG}FRA"} for celex in self.documents]
        if "?title" in query:
            return [{"celex": celex, "lang": f"{LANG}POR", "title": "Acórdão do Tribunal.#A contra B."} for celex in self.documents]
        everything = "VALUES ?celex" in query
        return [
            {"celex": celex, "lang": LANG + lang, "mtype": "xhtml", "item": f"http://publications.europa.eu/resource/cellar/{celex}.{lang}/DOC_1"}
            for celex, langs in self.documents.items()
            for lang in langs
            if (everything and f'"{celex}"' in query) or (not everything and lang in ("POR", "ENG"))
        ]

    def sparql(self, query: str) -> list[dict[str, str]]:
        rows = self._rows(query)
        if "COUNT(*)" in query:
            return [{"n": str(len(rows))}]
        return rows[: len(rows) - self.missing_rows] if self.missing_rows else rows


def document(langs: dict[str, str]) -> tjue.Document:
    client = tjue.TjueClient(FakeCellar({"61970CJ0001": langs}))
    [entry] = client.catalogue("CJ", 1970)
    return tjue.to_document(entry, tjue.KINDS["CJ"], *tjue.choose(entry, client))


def test_portugues_completo_nao_pede_outra_lingua():
    client = tjue.TjueClient(FakeCellar({"61970CJ0001": {"POR": full("Fundamentação jurídica do acórdão"), "ENG": full("Grounds")}}))
    [entry] = client.catalogue("CJ", 1970)
    chosen, summary = tjue.choose(entry, client)
    assert chosen.language == "POR" and summary is None
    assert len(client.cellar.http.asked) == 1


def test_resumo_portugues_cede_ao_ingles_e_fica_guardado():
    found = document({"POR": SUMMARY, "ENG": full("Grounds")})
    assert (found.lingua, found.estado, found.precisa_traducao) == ("ENG", "integral", True)
    assert "negado provimento" in found.resumo_pt
    assert found.titulo.startswith("Acórdão do Tribunal")


def test_acordao_curto_mas_completo_em_portugues_fica_em_portugues():
    found = document({"POR": full("Fundamentos", 4000), "ENG": full("Grounds", 4100)})
    assert (found.lingua, found.precisa_traducao, found.resumo_pt) == ("POR", False, None)


def test_sem_portugues_nem_ingles_usa_a_lingua_do_processo():
    found = document({"FRA": full("Motifs de l'arrêt"), "ITA": full("Motivazione")})
    assert (found.lingua, found.precisa_traducao) == ("FRA", True)


def test_abreviado_em_todas_as_linguas_fica_marcado():
    found = document({"POR": SUMMARY, "ENG": SUMMARY, "FRA": SUMMARY})
    assert (found.lingua, found.estado, found.precisa_traducao) == ("POR", "abreviado", False)


def test_sem_ficheiros_fica_registado_sem_texto():
    found = document({})
    assert (found.estado, found.texto, found.precisa_traducao) == ("sem_texto", None, False)


def test_conversao_junta_o_numero_do_ponto_e_os_ordinais_e_tira_o_indice():
    content = """<html><head><title>fora</title></head><body><p><a href="#I1">Partes</a><br/><a href="#MO">Fundamentos</a></p>
    <h2 class="rech">Partes</h2><p>No processo n.<span class="coj-super">o</span> 1, a M<sup>me</sup> X</p>
    <table><tr><td><p class="coj-count">12</p></td><td><p class="coj-normal">O <span>Tribunal</span> decide.</p></td></tr></table></body></html>"""
    text, annexes = tjue.to_text([(content.encode(), "xhtml")])
    assert text == "## Partes\n\nNo processo n.º 1, a Mme X\n\n12 O Tribunal decide."
    assert annexes == {}


def test_relatorio_e_conclusoes_ficam_a_parte():
    report = "<html><body><p class='sum-title-1'>RELATÓRIO PARA AUDIÊNCIA</p><p>apresentado no processo</p></body></html>"
    judgment = (
        "<html><body><p class='sum-title-1'>ACÓRDÃO DO TRIBUNAL</p><p>decide</p>"
        "<h2 class='rech'>Opinion of the Advocate-General</h2><p>My Lords</p></body></html>"
    )
    text, annexes = tjue.to_text([(report.encode(), "xhtml"), (judgment.encode(), "xhtml")])
    assert text == "## ACÓRDÃO DO TRIBUNAL\n\ndecide"
    assert "apresentado no processo" in annexes["relatorio_audiencia"] and "My Lords" in annexes["conclusoes"]


def test_formex_guarda_o_titulo():
    content = b"<JUDGMENT><TITLE><TI><P>JUDGMENT OF THE COURT</P></TI></TITLE><P>says <QUOT.START ID='1'/>no<QUOT.END ID='2'/></P></JUDGMENT>"
    assert tjue.to_text([(content, "fmx4")])[0].endswith("JUDGMENT OF THE COURT\n\nsays «no»")


def test_resposta_incompleta_do_sparql_e_falha():
    client = tjue.TjueClient(FakeCellar({"61970CJ0001": {"POR": SUMMARY}}, missing_rows=1))
    with pytest.raises(FetchError):
        client.catalogue("CJ", 1970)


def test_uma_so_manifestacao_por_formato_com_os_ficheiros_por_ordem():
    rows = [
        {"celex": "A", "lang": LANG + "POR", "mtype": "xhtml", "item": f"http://x/{item}"}
        for item in ("b.01/DOC_10", "b.01/DOC_2", "a.01/DOC_1")
    ]
    assert tjue.group_items(rows) == {"A": {"POR": {"xhtml": ["http://x/b.01/DOC_2", "http://x/b.01/DOC_10"]}}}


def test_recolha_retoma_guarda_o_bruto_e_conta(tmp_path):
    cellar = FakeCellar({"61970CJ0001": {"POR": SUMMARY, "ENG": full("Grounds")}, "61970CJ0002": {"POR": full("Fundamentos")}})
    store = JsonlStore(tmp_path, key="celex")

    def run():
        return tjue.collect(lambda: tjue.TjueClient(cellar, raw=tmp_path / "bruto"), store, ["CJ"], [1970], workers=2)

    first = run()
    assert dict(first.states) == {"integral ENG": 1, "integral POR": 1} and first.failed == 0
    asked = len(cellar.http.asked)
    assert run().skipped == 2 and len(cellar.http.asked) == asked
    # Converter de novo lê o que já se recebeu.
    store.path("CJ").unlink()
    assert run().saved == 2 and len(cellar.http.asked) == asked
    rows = [json.loads(line) for line in store.path("CJ").read_text(encoding="utf-8").splitlines()]
    counted = tjue.report(store, ["CJ"])["CJ"]
    assert counted["caracteres_a_traduzir"] == {"ENG": len(next(row for row in rows if row["lingua"] == "ENG")["texto"])}


def test_falha_de_um_documento_nao_para_a_recolha(tmp_path):
    cellar = FakeCellar({"61970CJ0001": {"POR": SUMMARY}, "61970CJ0002": {"POR": full("Fundamentos")}})
    del cellar.http.files["61970CJ0001.POR"]
    store = JsonlStore(tmp_path, key="celex")
    summary = tjue.collect(lambda: tjue.TjueClient(cellar), store, ["CJ"], [1970])
    assert (summary.saved, summary.failed) == (1, 1)
    assert "61970CJ0001" in store.failures_path("CJ").read_text(encoding="utf-8")


def test_para_quando_a_fonte_recusa_as_listagens(tmp_path):
    cellar = FakeCellar({"61970CJ0001": {"POR": SUMMARY}}, missing_rows=1)
    summary = tjue.collect(lambda: tjue.TjueClient(cellar), JsonlStore(tmp_path, key="celex"), ["CJ"], range(1970, 1990))
    assert summary.failed == tjue.MAX_LISTING_FAILURES


def test_o_catalogo_guardado_poupa_as_listagens(tmp_path):
    cellar = FakeCellar({"61970CJ0001": {"POR": full("Fundamentos")}})
    first = tjue.TjueClient(cellar, raw=tmp_path / "bruto").catalogue("CJ", 1970)
    cellar.sparql = None
    assert tjue.TjueClient(cellar, raw=tmp_path / "bruto").catalogue("CJ", 1970) == first


def test_sumarios_e_resumos_nao_contam_como_acordaos():
    cellar = FakeCellar({name: {"POR": SUMMARY} for name in ("62014CJ0274", "62014CJ0274(01)", "62014CJ0274_SUM", "62014CJ0274_RES")})
    assert [entry.celex for entry in tjue.TjueClient(cellar).catalogue("CJ", 2014)] == ["62014CJ0274", "62014CJ0274(01)"]
