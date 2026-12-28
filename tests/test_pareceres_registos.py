import pytest

from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.pareceres_registos import FACTS_NOTE, OCR_WARNING, legal_part, publish, record_from


BASE = {"sha256": "a" * 64, "recolhido_em": "2026-12-24T16:46:45Z", "paginas_ocr": 0, "paginas_vazias": 0}
CADA = {
    **BASE,
    "id": "pt:cada:2016:391",
    "fonte": "cada",
    "ano": 2016,
    "numero": 391,
    "url": "https://www.cada.pt/files/pareceres/2016/391.pdf",
    "texto": "Parecer n.º 391/2016\nI - Factos e pedido\n1. (A.) pediu cópia de um processo.\n" + "Texto do parecer.\n" * 30,
}
FACTS = "PARECER N.º 12/CITE/2020\nI – OBJETO\n1.1. A trabalhadora pediu o horário das 9 às 17.\n"
LEGAL = (
    "II – ENQUADRAMENTO JURÍDICO\n2.1. Dispõe o artigo 56.º do Código do Trabalho.\n"
    + "Mais texto da lei.\n" * 30
    + "III – CONCLUSÃO\nParecer favorável."
)
CITE = {
    **BASE,
    "id": "pt:cite:2020:0010",
    "fonte": "cite",
    "ano": "2020",
    "titulo": "Parecer n.º 12/CITE/2020",
    "descricao": "Horário flexível|Trabalhadora  Processo n.º 1-FH/2020",
    "url": "https://cite.gov.pt/documents/1/PP0012_2020.pdf",
    "texto": FACTS + LEGAL,
}


def test_cada_entra_inteira():
    record, body = record_from(CADA)
    assert (record.title, record.official_number, record.document_type) == ("Parecer da CADA n.º 391/2016", "391/2016", "parecer-cada")
    assert "pediu cópia" in body and CADA["url"] in body and FACTS_NOTE not in record.notes


def test_cite_entra_sem_a_exposicao_do_caso():
    record, body = record_from(CITE)
    assert (record.title, record.summary) == ("Parecer da CITE n.º 12/2020", "Horário flexível – Trabalhadora Processo n.º 1-FH/2020")
    assert FACTS_NOTE in record.notes
    assert "das 9 às 17" not in body and "artigo 56.º" in body and "CONCLUSÃO" in body


def test_conta_o_ultimo_titulo_porque_o_caso_cita_cartas():
    assert legal_part(FACTS + "II. Enquadramento jurídico\nCarta da empresa.\n" + LEGAL) == LEGAL


@pytest.mark.parametrize("entry", [{**CITE, "texto": FACTS + "1.2. Sem mais títulos.\n" * 40}, {**CADA, "texto": "Parecer"}])
def test_sem_parte_juridica_ou_sem_texto_fica_de_fora(entry):
    assert record_from(entry) is None


def test_pdf_trocado_na_lista_leva_o_numero_do_texto():
    record, _ = record_from({**CITE, "titulo": "Parecer n.º 11/CITE/2020"})
    assert record.official_number == "12/2020" and record.summary is None
    assert any("n.º 11/CITE/2020" in note for note in record.notes)


def test_resposta_a_reclamacao_nao_passa_por_parecer():
    record, _ = record_from({**CITE, "titulo": "Resposta à reclamação do parecer n.º 12/CITE/2020"})
    assert record.title.startswith("Resposta à reclamação") and record.official_number is None


def test_ocr_leva_aviso():
    record, _ = record_from({**CADA, "paginas_ocr": 2})
    assert OCR_WARNING in record.validation.warnings


@pytest.mark.parametrize("change", [{"sha256": ""}, {"id": "pt:cnpd:1"}, {"fonte": "cite"}])
def test_entrada_mal_formada_falha(change):
    with pytest.raises(ValueError, match="mal formada"):
        record_from({**CADA, **change})


def test_grava_uma_vez_e_separa_numeros_repetidos(repo_root):
    again = {**CITE, "id": "pt:cite:2020:0011", "titulo": "Parecer n.º 13/CITE/2020"}
    acervo = Acervo(repo_root, index={})
    assert publish(acervo, [CADA, CITE, again]) == {"gravados": 3}
    assert publish(acervo, [CADA, CITE, again]) == {"iguais": 3}
    names = sorted(str(path.relative_to(repo_root / "data/entidades")) for path in (repo_root / "data/entidades").rglob("parecer-*.md"))
    assert {"cada/2016/parecer-391-2016.md", "cite/2020/parecer-12-2020.md", "cite/2020/parecer-12-2020-0011.md"} <= set(names)
