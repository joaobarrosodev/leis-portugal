"""Corte de um diploma do Diário do Governo com o título mal lido pelo OCR."""

from __future__ import annotations

from leis_portugal.sources.dre import corte


SUMMARY = "Lei n.º 568, reintegrando na sua antiga paróquia civil de Miranda do Corvo a povoação de Tábuas"


def _tsv(texts: list[tuple[float, float, str]]) -> str:
    """Linhas na coluna da esquerda, de cima para baixo: (x0, x1, texto)."""
    return "".join(f"1\t{x0}\t{0.3 + i * 0.02:.3f}\t{x1}\t{0.31 + i * 0.02:.3f}\t{text}\n" for i, (x0, x1, text) in enumerate(texts))


def _page(title: str, following: str = "Lu: x.º 569") -> str:
    return _tsv([
        (0.05, 0.48, "Texto do diploma anterior, que não interessa para nada aqui."),
        (0.21, 0.31, title),
        (0.07, 0.48, "Em nome da Nação, o Congresso da República decreta, e eu"),
        (0.05, 0.48, "promulgo, a lei seguinte: É reintegrada na sua antiga paróquia"),
        (0.05, 0.48, "civil de Miranda do Corvo a povoação de Tábuas."),
        (0.07, 0.48, "Paços do Govêrno da República, 8 de Junho de 1916."),
        (0.21, 0.31, following),
        (0.07, 0.48, "Em nome da Nação, o Congresso da República decreta, e eu"),
        (0.05, 0.48, "promulgo, a lei seguinte: É criada no concelho de Góis uma"),
        (0.05, 0.48, "nova assemblea eleitoral, com sede na freguesia de Alvares."),
    ])  # fmt: skip


def test_loose_title():
    assert corte.loose_title("Le: n.º 476") == "476"
    assert corte.loose_title("LrI N.º 595") == "595"
    assert corte.loose_title("Lrer x.º 339") == "339"
    assert corte.loose_title("| Lei n.º 915 '") == "915"
    assert corte.loose_title("Decreto-lei n.º 24:043") == "24043"
    assert corte.loose_title("Lei n.º 595, autorizando a Câmara Municipal de Condeixa a ven-") is None
    assert corte.loose_title("artigo n.º 12") is None


def test_the_cut_stops_at_a_misread_title():
    result, _ = corte.cut(_page("Ler: n.º 568"), "568", SUMMARY)
    assert result and result.how == "número"
    assert "Tábuas" in result.text and "Góis" not in result.text and "anterior" not in result.text


def test_a_wrong_digit_is_accepted_only_when_the_summary_agrees():
    result, _ = corte.cut(_page("Lei n.º 563"), "568", SUMMARY)
    assert result and result.how == "número parecido"
    result, reason = corte.cut(_page("Lei n.º 563"), "568", "Fixa a lotação do transporte Gil Eanes em tempo de guerra")
    assert result is None and reason


def test_the_neighbour_with_a_similar_number_is_not_taken():
    # O título do 568 não se leu; o 569 está a um algarismo de distância, mas não é o diploma.
    result, _ = corte.cut(_page("ilegível", "Lei n.º 569"), "568", SUMMARY)
    assert result is None or "Góis" not in result.text


def test_without_a_number_the_summary_decides():
    result, _ = corte.cut(_page("DECLARAÇÃO"), None, SUMMARY)
    assert result and result.how == "sumário" and "Góis" not in result.text


def test_the_same_number_of_another_kind_is_another_act():
    result, _ = corte.cut(_page("Lei n.º 568"), "568", "Nomeando o delegado técnico aos trabalhos de Madrid", "portaria")
    assert result is None


def test_the_paragraph_sign():
    assert (
        corte._text(corte.ocr.parse(_tsv([(0.07, 0.48, "$ único. Custa 20$50 e 10$ 2.º lugar.")])))
        == "§ único. Custa 20$50 e 10$ 2.º lugar."
    )
