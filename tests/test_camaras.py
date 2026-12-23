"""Coletor dos regulamentos das câmaras: pastas, paginação, condições do site e retoma."""

from __future__ import annotations

import json

import pytest

from leis_portugal.errors import FetchError
from leis_portugal.sources import camaras, pdftext
from leis_portugal.sources.recolha_local import JsonlStore


BASE = "https://www.cm-exemplo.pt"
LISTA = f"{BASE}/municipe/regulamentos"
SITE = camaras.Site("exemplo", "Município de Exemplo", LISTA)
RAIZ = """
<nav><a href="/cmexemplo/uploads/document/file/1/menu.pdf">Do menu</a></nav>
<ul class="folders"><li><a class="folder" href="/municipe/regulamentos?folders_list_7_folder_id=10"> Taxas </a></li>
<li><a class="folder" href="/municipe/regulamentos?folders_list_7_folder_id=11">Regulamentos em consulta pública</a></li></ul>
<a href="/municipe/regulamentos/cemiterio">Cemitério</a>
<a href="/noticias?folder_id=99">Outra página</a>
<a href="https://outro.pt/cmoutro/uploads/document/file/5/x.pdf">Outro site</a>
<a href="/cmexemplo/uploads/writer_file/document/20/feiras.pdf"><span>Regulamento das Feiras</span></a>
"""
TAXAS = """
<a class="folder" href="/municipe/regulamentos?folders_list_7_folder_id=9">Regulamentos</a>
<a href="/cmexemplo/uploads/document/file/20/taxas.pdf">Tabela de Taxas</a>
<a href="/726?folder_id=10&amp;list_of=documents&amp;page_documents=2&amp;page_folders=1">2</a>
"""
TAXAS_2 = '<a href="/cmexemplo/uploads/document/file/21/agua.pdf">Tarifário da Água</a>'
CONSULTA = '<a href="/cmexemplo/uploads/document/file/22/novo.pdf">Regulamento do Cemitério</a>'
CEMITERIO = '<a href="/cmexemplo/uploads/document/file/22/novo.pdf">Regulamento do Cemitério</a><a href="/cmexemplo/uploads/document/file/23/crematorio.pdf">Regulamento do Crematório</a>'
PAGINAS = {
    f"{BASE}/municipe/regulamentos/cemiterio": CEMITERIO,
    f"{BASE}/robots.txt": "# User-agent: *\n# Disallow: /",
    LISTA: RAIZ,
    f"{LISTA}?folders_list_7_folder_id=10": TAXAS,
    f"{LISTA}?folders_list_7_folder_id=11": CONSULTA,
    f"{LISTA}?folders_list_7_folder_id=9": RAIZ,
    f"{BASE}/726?folder_id=10&list_of=documents&page_documents=2&page_folders=1": TAXAS_2,
}


class Resposta:
    def __init__(self, texto: str) -> None:
        self.text = texto
        self.content = texto.encode()


class FakeHttp:
    def __init__(self, paginas: dict[str, str]) -> None:
        self.paginas = paginas
        self.pedidos: list[str] = []

    def get(self, url: str, **kwargs):
        self.pedidos.append(url)
        if "/uploads/" in url:
            return Resposta("%PDF-1.4")
        if url not in self.paginas:
            raise FetchError(f"HTTP 404 para {url}")
        return Resposta(self.paginas[url])


@pytest.fixture(autouse=True)
def fake_pdf(monkeypatch):
    texto = "Diário da República, 2.ª série — N.º 9 — 13 de janeiro de 2022\nTelefone 258 123 456"
    monkeypatch.setattr(pdftext, "extract", lambda content, **kwargs: pdftext.PdfText(text=texto))
    monkeypatch.setitem(camaras.SITES, "exemplo", SITE)


def test_percorre_pastas_e_paginacao_sem_sair_da_lista():
    http = FakeHttp(PAGINAS)
    listados = {item.doc_id: item for item in camaras.CamarasClient(http).listing(SITE)}
    assert set(listados) == {"writer_file/20", "document/20", "document/21", "document/22", "document/23"}
    assert listados["writer_file/20"].titulo == "Regulamento das Feiras" and listados["writer_file/20"].pasta is None
    assert listados["document/20"].pasta == "Taxas"
    assert listados["document/21"].pasta == "Taxas"  # a página seguinte herda a pasta
    assert not any("noticias" in url for url in http.pedidos)
    assert len(http.pedidos) == len(set(http.pedidos))


def test_robots_que_proibe_trava_a_recolha(tmp_path):
    http = FakeHttp({**PAGINAS, f"{BASE}/robots.txt": "User-agent: *\nDisallow: /"})
    store = JsonlStore(tmp_path, key="doc_id")
    resumo = camaras.collect(camaras.CamarasClient(http), store, ["exemplo"])
    assert resumo.saved == 0 and resumo.failed == 1
    assert http.pedidos == [f"{BASE}/robots.txt"]
    assert "robots.txt" in store.failures_path("exemplo").read_text(encoding="utf-8")


def test_sem_robots_recolhe_mas_com_robots_inacessivel_nao():
    sem = FakeHttp({key: value for key, value in PAGINAS.items() if "robots" not in key})
    assert camaras.CamarasClient(sem).allowed(LISTA)

    class Bloqueado(FakeHttp):
        def get(self, url: str, **kwargs):
            raise FetchError(f"HTTP 403 para {url}")

    with pytest.raises(FetchError):
        camaras.CamarasClient(Bloqueado({})).allowed(LISTA)


def test_camara_com_impedimento_nao_recebe_pedidos(tmp_path):
    http = FakeHttp({})
    avisos: list[str] = []
    camaras.collect(camaras.CamarasClient(http), JsonlStore(tmp_path, key="doc_id"), ["guimaraes"], progress=avisos.append)
    assert http.pedidos == [] and "autorização" in avisos[0]


def test_grava_marca_e_retoma(tmp_path):
    store = JsonlStore(tmp_path, key="doc_id")
    primeiro = camaras.collect(camaras.CamarasClient(FakeHttp(PAGINAS)), store, ["exemplo"], limit=2)
    segundo = camaras.collect(camaras.CamarasClient(FakeHttp(PAGINAS)), store, ["exemplo"])
    assert (primeiro.saved, segundo.saved, segundo.skipped) == (2, 3, 2)
    registos = {r["doc_id"]: r for r in map(json.loads, store.path("exemplo").read_text(encoding="utf-8").splitlines())}
    assert registos["document/22"]["projeto"] and not registos["document/20"]["projeto"]
    assert registos["document/20"]["pagina_do_dr"] and registos["document/20"]["alertas_dados_pessoais"]
    assert registos["document/20"]["id"] == "pt:camara:exemplo:document/20"


def test_paginacao_dentro_de_nav_tambem_se_segue():
    """Peniche, Murtosa e Santa Cruz da Graciosa têm as páginas seguintes num `<nav>`."""
    seguinte = f"{LISTA}?folder_id=202&list_of=documents&page_documents=2&page_folders=1"
    paginas = {
        f"{BASE}/robots.txt": "",
        LISTA: f'<nav><a href="/outra">Menu</a></nav><nav class="pagination"><a href="{seguinte}"></a></nav>',
        seguinte: TAXAS_2,
    }
    http = FakeHttp(paginas)
    assert [item.doc_id for item in camaras.CamarasClient(http).listing(SITE)] == ["document/21"]
    assert not any("outra" in url for url in http.pedidos)


def test_lista_que_e_uma_pasta_so_desce_e_junta_as_outras_paginas():
    """Vagos, Mogadouro e Vimioso: a pasta de cima tem atas e concursos, que não se recolhem."""
    pasta, outra = f"{BASE}/documentos?folders_list_8_folder_id=62", f"{BASE}/pages/9"
    paginas = {
        f"{BASE}/robots.txt": "",
        pasta: """<a href="/documentos?folders_list_8_folder_id=57">Voltar</a><a href="/documentos/atas">Atas</a>
        <a class="folder" href="/documentos?folders_list_8_folder_id=65">Mercado</a>
        <a class="folder" href="/documentos?folders_list_29_folder_id=789">Atas 2025</a>""",
        f"{BASE}/documentos?folders_list_8_folder_id=65": TAXAS_2,
        outra: CONSULTA,
    }
    site = camaras.Site("exemplo", "Município de Exemplo", pasta, outras=(outra,))
    http = FakeHttp(paginas)
    listados = {item.doc_id: item.pasta for item in camaras.CamarasClient(http).listing(site)}
    assert listados == {"document/22": None, "document/21": "Mercado"}
