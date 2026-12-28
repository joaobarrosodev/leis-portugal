"""Coletor dos pareceres da PGR: lista, campos da página, retoma e paragem quando o site bloqueia."""

from __future__ import annotations

import json

import pytest

from leis_portugal.errors import FetchError, MetadataError
from leis_portugal.sources import pgr
from leis_portugal.sources.recolha_local import JsonlStore


def list_page(ids, last):
    links = "".join(f'<a href="/pareceres-pgr/{i}">{i}/2025, de 26.06.2025</a>' for i in ids)
    return f'<main><a href="/pareceres-pgr?mid=3575">Pareceres</a>{links}<a href="?page={last}">Última</a></main>'


def field(label, value):
    return f'<div class="field"><div class="field__label">{label}</div><div class="field__value">{value}</div></div>'


def opinion_page(number="20/2025, de 26.06.2025", extra=""):
    return (
        '<main><div class="parecer-detail">'
        + field("Número do Parecer", number)
        + field("Data do Parecer", "26-06-2025")
        + field("Relator", "Relator de Exemplo")
        + field("Descritores", "GREVE <br/> SERVIÇOS MÍNIMOS<br/>")
        + field("Conclusões", "1.ª A greve\né um direito;<br/>2.ª Há serviços mínimos. ###")
        + field("Número de sessões", "1")
        + extra
        + "</div></main>"
    ).encode()


class FakeHttp:
    def __init__(self, pages):
        self.pages, self.asked = pages, []

    def get(self, url):
        self.asked.append(url)
        value = self.pages[url]
        if isinstance(value, Exception):
            raise value
        return type("Response", (), {"content": value if isinstance(value, bytes) else value.encode()})()


def site(documents):
    pages = {f"{pgr.LIST_URL}?page=0": list_page([1, 2], 1), f"{pgr.LIST_URL}?page=1": list_page([2, 3], 1)}
    return FakeHttp(pages | {f"{pgr.LIST_URL}/{i}": page for i, page in documents.items()})


def test_lista_le_os_pareceres_e_a_ultima_pagina():
    last, items = pgr.parse_list(list_page([9498, 9499], 233))
    assert last == 233
    assert [item.node_id for item in items] == ["9498", "9499"]
    assert items[0].url == "https://www.ministeriopublico.pt/pareceres-pgr/9498"


def test_campos_do_parecer():
    listed = pgr.Listed("9498", "20/2025, de 26.06.2025")
    opinion = pgr.to_opinion(listed, opinion_page(extra=field("Texto Integral", "<p>Senhor Ministro,</p><p>Cumpre emitir parecer.</p>")))
    assert opinion.id == "pt:pgr:9498" and opinion.data == "2025-06-26"
    assert opinion.descritores == ["GREVE", "SERVIÇOS MÍNIMOS"]
    assert opinion.sumario == "1.ª A greve é um direito;\n2.ª Há serviços mínimos."
    assert opinion.texto == "Senhor Ministro,\n\nCumpre emitir parecer."
    assert opinion.outros_campos == {"Número de sessões": "1"}


def test_parecer_antigo_sem_texto_e_sem_data():
    page = b'<div class="parecer-detail">' + field("Número do Parecer", "381/1940, de 00.00.0000").encode() + field(
        "Data do Parecer", "00-00-0000"
    ).encode() + b"</div>"
    opinion = pgr.to_opinion(pgr.Listed("2276", "381/1940"), page)
    assert opinion.data is None and opinion.texto is None and opinion.sumario is None


def test_pagina_sem_parecer_e_erro():
    with pytest.raises(MetadataError):
        pgr.to_opinion(pgr.Listed("1", "x"), b"<h1>Access Denied</h1>")


def test_recolha_grava_retoma_e_nao_repete(tmp_path):
    store = JsonlStore(tmp_path, key="node_id")
    http = site({1: opinion_page(), 2: FetchError("HTTP 500"), 3: opinion_page()})
    first = pgr.collect(pgr.PgrClient(http), store)
    assert (first.listed, first.saved, first.failed) == (3, 2, 1)
    http = site({2: opinion_page()})
    second = pgr.collect(pgr.PgrClient(http), store)
    assert (second.skipped, second.saved) == (2, 1)
    lines = store.path(pgr.COLLECTION).read_text(encoding="utf-8").splitlines()
    assert [json.loads(line)["node_id"] for line in lines] == ["1", "3", "2"]


def test_para_ao_fim_de_varias_falhas_seguidas(tmp_path):
    ids = list(range(1, 11))
    http = FakeHttp({f"{pgr.LIST_URL}?page=0": list_page(ids, 0)} | {f"{pgr.LIST_URL}/{i}": "Access Denied" for i in ids})
    with pytest.raises(pgr.BlockedError):
        pgr.collect(pgr.PgrClient(http), JsonlStore(tmp_path, key="node_id"))
    assert len(http.asked) == 1 + pgr.MAX_CONSECUTIVE_FAILURES


def test_lista_vazia_conta_como_bloqueio():
    with pytest.raises(pgr.BlockedError):
        list(pgr.PgrClient(FakeHttp({f"{pgr.LIST_URL}?page=0": "Access Denied"})).listing())


def test_contagem_com_dois_pedidos():
    http = site({})
    assert pgr.PgrClient(http).total() == 4
    assert len(http.asked) == 2
