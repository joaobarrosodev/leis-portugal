"""OCR dos diplomas do Diário do Governo que o DRE só tem em PDF."""

from __future__ import annotations

from pathlib import Path

from conftest import record_dict
from leis_portugal.domain.record import LegalRecord
from leis_portugal.infrastructure.repository import OCR_NOTE_PREFIX, OCR_WARNING, Acervo
from leis_portugal.services import dre_ocr
from leis_portugal.sources.dre import ocr


def _tsv(rows: list[tuple]) -> str:
    """(página, x0, y0, x1, y1, texto) -> o formato de `pdftext --caixas`."""
    return "".join(f"{page}\t{x0}\t{y0}\t{x1}\t{y1}\t{text}\n" for page, x0, y0, x1, y1, text in rows)


# Uma 1.ª página do Diário: o título, as caixas por baixo, o sumário, e o diploma que começa no fim
# da coluna da esquerda e continua no cimo da da direita; depois, o cabeçalho do diploma seguinte.
PAGE = _tsv([
    (1, 0.05, 0.02, 0.32, 0.04, "Quarta-feira 29 de Outubro de 1952"),
    (1, 0.21, 0.07, 0.95, 0.15, "DIÁRIO DO GOVERNO"),
    (1, 0.68, 0.18, 0.94, 0.19, "O preço dos anúncios (pagamento adiantado)"),
    (1, 0.68, 0.21, 0.94, 0.22, "Dezembro de 1949, têm a redução de 40 por cento."),
    (1, 0.19, 0.26, 0.34, 0.28, "SUMÁRIO"),
    (1, 0.05, 0.30, 0.49, 0.31, "Decreto-Lei n.° 38 973 - Dá nova redacção à regra 7.ª do ar-"),
    (1, 0.20, 0.50, 0.35, 0.51, "MINISTÉRIO DA JUSTIÇA"),
    (1, 0.18, 0.55, 0.36, 0.56, "Deoreto-Lei n.° 38 973"),
    (1, 0.07, 0.58, 0.49, 0.59, "Convindo actualizar e esclarecer a regra 7.ª do ar-"),
    (1, 0.05, 0.59, 0.49, 0.60, "tigo 504.° do Estatuto Judiciário, o Governo decreta"),
    (1, 0.05, 0.60, 0.30, 0.61, "o seguinte:"),
    (1, 0.07, 0.62, 0.49, 0.63, "Artigo único. Passa a ter a seguinte redacção o De-"),
    (1, 0.05, 0.63, 0.49, 0.64, "creto-Lei n.° 33 547, de 23 de Fevereiro de 1944, e o Decreto-"),
    (1, 0.55, 0.26, 0.95, 0.27, "-Lei n.° 20 260, e não se deduz o tempo de exercício em"),
    (1, 0.55, 0.27, 0.80, 0.28, "comissão de serviço."),
    (1, 0.57, 0.29, 0.95, 0.30, "Publique-se e cumpra-se como nele se contém."),
    (1, 0.60, 0.40, 0.90, 0.41, "MINISTÉRIO DO ULTRAMAR"),
    (1, 0.62, 0.42, 0.88, 0.43, "Direcção-Geral de Administração"),
    (1, 0.70, 0.45, 0.80, 0.46, "Portaria n.° 14 142"),
    (1, 0.57, 0.48, 0.95, 0.49, "Manda o Governo da República Portuguesa, pelo Mi-"),
])


def test_reading_order_drops_the_masthead_and_reads_the_left_column_first():
    texts = [line.text for line in ocr.reading_order(ocr.parse(PAGE))]
    assert "O preço dos anúncios (pagamento adiantado)" not in texts
    assert texts.index("creto-Lei n.° 33 547, de 23 de Fevereiro de 1944, e o Decreto-") < texts.index(
        "-Lei n.° 20 260, e não se deduz o tempo de exercício em"
    )


def test_title_number_accepts_ocr_misreadings_but_not_a_summary_line():
    assert ocr.title_number("Deoreto-lel n.° 23:481") == "23481"
    assert ocr.title_number("LEI N.° 270") == "270"
    assert ocr.title_number("Decreto-Lei n.° 38 973 - Dá nova redacção") is None
    assert ocr.title_number("Decreto-Lei n.° 42 435:") is None
    assert ocr.title_number("passa a ter a seguinte redacção n.° 3") is None
    # restos do OCR à volta do título (Tesseract): aceita-se, o número tem de bater certo
    assert ocr.title_number("Ler n.º 812.") == "812"
    assert ocr.title_number("Le! n.º 1:502") == "1502"
    assert ocr.title_number("Lei n.º 1:767 -") == "1767"
    assert ocr.title_number('" Portaria n.º 1:635') == "1635"
    assert ocr.title_number("Lei n.º 1:502— Autoriza o Govêrno") is None


def test_diploma_text_cuts_from_the_title_to_the_next_diploma_and_joins_the_lines():
    text = ocr.diploma_text(PAGE, "38973")
    assert text is not None
    paragraphs = text.split("\n\n")
    assert paragraphs[0] == (
        "Convindo actualizar e esclarecer a regra 7.ª do artigo 504.º do Estatuto Judiciário, o Governo decreta o seguinte:"
    )
    # «De-» + «creto» junta-se; «Decreto-» + «-Lei» fica com um só hífen; a coluna da direita continua a frase.
    assert paragraphs[1] == (
        "Artigo único. Passa a ter a seguinte redacção o Decreto-Lei n.º 33 547, de 23 de Fevereiro de 1944, e o "
        "Decreto-Lei n.º 20 260, e não se deduz o tempo de exercício em comissão de serviço."
    )
    assert paragraphs[-1] == "Publique-se e cumpra-se como nele se contém."
    assert "MINISTÉRIO DO ULTRAMAR" not in text and "Manda o Governo" not in text


def test_diploma_text_without_the_title_is_none():
    assert ocr.diploma_text(PAGE, "38974") is None


def test_three_column_pages_are_rejected():
    rows = [(1, 0.18, 0.05, 0.36, 0.06, "Decreto-Lei n.° 42 435")]
    for index in range(12):
        y = 0.1 + index * 0.02
        rows += [
            (1, 0.06, y, 0.35, y + 0.01, f"texte français numéro {index}"),
            (1, 0.37, y, 0.65, y + 0.01, f"english text number {index}"),
            (1, 0.67, y, 0.95, y + 0.01, f"texto português número {index}"),
        ]
    assert ocr.diploma_text(_tsv(rows), "42435") is None


def _pdf_only_record(path_id: str = "pt:dre:415231:por") -> LegalRecord:
    return LegalRecord.from_dict(record_dict(
        path_id, title="Decreto-Lei n.º 38973", official_number="38973",
        publication={"pdf_url": "https://files.diariodarepublica.pt/1s/1952/10/24300/11011101.pdf"},
        validation={"status": "validated", "checked_at": "2026-10-21T00:00:00Z",
                    "warnings": ["Sem texto eletrónico no DRE; o registo liga apenas ao PDF oficial."]},
    ))


def test_apply_text_marks_the_record_as_ocr():
    record = _pdf_only_record()
    body = dre_ocr.apply_text(record, "Artigo único. Texto.", pdf_url=record.publication.pdf_url, pdf_sha256="b" * 64, pages=1, today="2026-11-30")
    assert body.startswith("# Decreto-Lei n.º 38973\n\n> Texto obtido por OCR do PDF oficial")
    assert record.validation.warnings == [OCR_WARNING]
    assert any(note.startswith(OCR_NOTE_PREFIX) for note in record.notes)
    assert record.integrity.source_sha256 == "b" * 64
    assert record.source.content_url == record.publication.pdf_url


def test_a_new_collection_with_only_the_pdf_link_keeps_the_ocr_text(repo_root: Path):
    acervo = Acervo(repo_root)
    record = _pdf_only_record()
    body = dre_ocr.apply_text(record, "Artigo único. Texto.", pdf_url=record.publication.pdf_url, pdf_sha256="b" * 64, pages=1, today="2026-11-30")
    target = acervo.resolve_target(record)
    acervo.save(record, body, target=target)

    again = _pdf_only_record()
    acervo.save(again, "# Decreto-Lei n.º 38973\n\n> O texto deste diploma não está disponível em formato eletrónico.", target=target)
    saved, saved_body = acervo.read(target)
    assert "Artigo único. Texto." in saved_body
    assert saved.validation.warnings == [OCR_WARNING]
    assert saved.integrity.source_sha256 == "b" * 64


def test_fix_escudos_only_where_the_digit_groups_prove_it():
    assert ocr.fix_escudos("30.0008 o primeiro, 20.0005 o segundo, 30.000% e 12:000.000» por ano") == (
        "30.000$ o primeiro, 20.000$ o segundo, 30.000$ e 12:000.000$ por ano"
    )
    # sem separadores, ou com os grupos certos, não se toca
    assert ocr.fix_escudos("a pensão de 1008 e o decreto n.º 20:619, de 1935, e 1.000 homens") == (
        "a pensão de 1008 e o decreto n.º 20:619, de 1935, e 1.000 homens"
    )


def test_a_subtitle_in_lowercase_ends_the_diploma_only_after_its_closing():
    rows = [
        (1, 0.18, 0.05, 0.36, 0.06, "Decreto n.° 22 257"),
        (1, 0.07, 0.08, 0.49, 0.09, "Art. 13.º O Tribunal de Contas tem um capítulo do orçamento."),
        (1, 0.21, 0.11, 0.33, 0.12, "Secretaria Geral"),
        (1, 0.07, 0.14, 0.49, 0.15, "Art. 14.º Os trabalhos ficam a cargo de uma secretaria."),
        (1, 0.07, 0.16, 0.49, 0.17, "Paços do Govêrno da República, 25 de Fevereiro de 1933."),
        (1, 0.05, 0.17, 0.30, 0.18, "- António de Oliveira Salazar."),
        (1, 0.21, 0.20, 0.33, 0.21, "Tabela n.º 1"),
        (1, 0.23, 0.22, 0.31, 0.23, "Tribunal"),
        (1, 0.07, 0.24, 0.49, 0.25, "1 presidente 48.000$."),
        (1, 0.05, 0.27, 0.49, 0.28, "............................................"),
        (1, 0.12, 0.30, 0.42, 0.31, "• 10.ª Repartição da Direcção Geral"),
        (1, 0.07, 0.33, 0.49, 0.34, "De harmonia com as disposições do artigo 7.º se publica."),
    ]
    text = ocr.diploma_text(_tsv(rows), "22257")
    assert text is not None
    assert "Art. 14.º" in text and "48.000$" in text
    assert "De harmonia" not in text


def test_without_an_annex_the_lowercase_header_after_the_closing_ends_the_diploma():
    rows = [
        (1, 0.18, 0.05, 0.36, 0.06, "Decreto n.° 22 257"),
        (1, 0.07, 0.08, 0.49, 0.09, "Art. 13.º O Tribunal de Contas tem um capítulo do orçamento."),
        (1, 0.21, 0.11, 0.33, 0.12, "Secretaria Geral"),
        (1, 0.07, 0.14, 0.49, 0.15, "Art. 14.º Os trabalhos ficam a cargo de uma secretaria."),
        (1, 0.07, 0.16, 0.49, 0.17, "Paços do Govêrno da República, 25 de Fevereiro de 1933."),
        (1, 0.05, 0.17, 0.30, 0.18, "- António de Oliveira Salazar."),
        (1, 0.12, 0.20, 0.42, 0.21, "• 10.ª Repartição da Direcção Geral"),
        (1, 0.07, 0.23, 0.49, 0.24, "De harmonia com as disposições do artigo 7.º se publica."),
    ]
    text = ocr.diploma_text(_tsv(rows), "22257")
    assert text is not None
    assert "Art. 14.º" in text and text.rstrip().endswith("Salazar.")


def test_fix_escudos_with_an_extra_digit_a_currency_sign_or_the_cents():
    assert ocr.fix_escudos("10.0000, 2:600.0006, 5.000€, 7.908฿ e 1.044500; 1.050.$00 e 31.000&.") == (
        "10.000$, 2:600.000$, 5.000$, 7.908$ e 1.044$00; 1.050$00 e 31.000$."
    )
    assert ocr.fix_escudos("1.050$00 e 20:619, de 1935") == "1.050$00 e 20:619, de 1935"
