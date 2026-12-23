import pytest

from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.camaras_registos import CUT_NOTE, DRAFT_NOTE, OCR_WARNING, TRIM_NOTE, municipal_type, publish, record_from


ENTRY = {
    "id": "pt:camara:gois:document/12",
    "municipio": "Município de Góis",
    "titulo": "Regulamento  do Mercado",
    "pasta": "Mercados",
    "url": "https://www.cm-gois.pt/cmgois/uploads/document/file/12/mercado.pdf",
    "lista": "https://www.cm-gois.pt/balcao-digital/regulamentos-municipais",
    "projeto": False,
    "sha256": "a" * 64,
    "recolhido_em": "2026-12-23T08:55:49+00:00",
    "metodo": "ocr",
    "texto": "# solto\nRequerente: [nome]\n\n\n\n* nota <b>",
}


def test_registo_diz_de_onde_vem_e_o_que_foi_cortado():
    record, body = record_from(ENTRY)
    assert (record.title, record.jurisdiction, record.document_type) == ("Regulamento do Mercado", "municipal", "regulamento-municipal")
    assert CUT_NOTE in record.notes and OCR_WARNING in record.validation.warnings
    assert ENTRY["url"] in body and "\\# solto" in body and "\\<b>" in body and "\n\n\n" not in body


@pytest.mark.parametrize(
    ("titulo", "projeto", "tipo"),
    [
        ("Tabela de Taxas 2024", False, "tabela-taxas-municipal"),
        ("PDM - 2015", False, "plano-municipal"),
        ("Edital 12", False, "documento-municipal"),
        ("Regulamento X", True, "projeto-regulamento-municipal"),
    ],
)
def test_tipo_pelo_titulo(titulo, projeto, tipo):
    assert municipal_type(titulo, draft=projeto)[0] == tipo


def test_projeto_e_pagina_aparada_levam_aviso():
    record, _ = record_from({**ENTRY, "projeto": True, "aparado": True})
    assert record.notes[0] == DRAFT_NOTE and TRIM_NOTE in record.notes


@pytest.mark.parametrize("mudanca", [{"texto": ""}, {"id": "pt:dre:1:por"}])
def test_entrada_mal_formada_falha(mudanca):
    with pytest.raises(ValueError, match="mal formada"):
        record_from({**ENTRY, **mudanca})


def test_grava_uma_vez_e_fica_igual(repo_root):
    outro = {**ENTRY, "id": "pt:camara:gois:writer_file/12"}
    acervo = Acervo(repo_root, index={})
    assert publish(acervo, [ENTRY, outro]) == {"gravados": 2}
    assert publish(acervo, [ENTRY, outro]) == {"iguais": 2}
    names = sorted(path.name for path in (repo_root / "data/municipios/gois").iterdir())
    assert names == ["regulamento-do-mercado-12.md", "regulamento-do-mercado-w12.md"]
