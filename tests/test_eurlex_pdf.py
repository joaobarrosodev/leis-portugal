"""Texto dos atos da UE a partir das linhas dos PDF do Jornal Oficial."""

from __future__ import annotations

from leis_portugal.sources.eurlex.batch import ReplayCellarClient
from leis_portugal.sources.eurlex.pdf import act_text, cut_act, page_text, to_markdown
from leis_portugal.sources.eurlex.source import EurLexSource


def _page(*lines):
    return {"width": 600, "height": 850, "lines": [[x0, y, x1, y + 9, text] for x0, x1, y, text in lines]}


# Página desalinhada: a coluna da direita começa a 282, à esquerda do meio (300).
TWO_COLUMNS = _page(
    (40, 80, 40, "Nº L 108/14"), (200, 400, 40, "Jornal Oficial das Comunidades Europeias"), (500, 560, 40, "28 . 4. 90"),
    (150, 450, 100, "REGULAMENTO (CEE) N? 1059/90 DA COMISSÃO"),
    (40, 270, 130, "A COMISSÃO DAS COMUNIDADES EUROPEIAS,"), (282, 510, 130, "corrigida pelo coeficiente do seu represen \u00ad"),
    (40, 270, 142, "Tendo em conta o Tratado que institui a"), (282, 303, 142, "tante."),
    (40, 100, 154, "Comunidade,"), (282, 510, 154, "Considerando que os prémios devem ser"),
    (282, 510, 166, "alterados nos termos do anexo,"),
    (260, 330, 200, "Artigo 1?"),
    (40, 510, 212, "São fixados os prémios constantes do anexo do presente regulamento, em toda a Comunidade."),
    (40, 90, 240, "1107 10 11"), (200, 210, 240, "0"), (300, 330, 240, "22,34"),
    (40, 90, 252, "1107 10 19"), (200, 210, 252, "0"), (300, 330, 252, "16,69"),
)  # fmt: skip


def test_columns_are_read_one_after_the_other_and_short_lines_stay_in_theirs():
    lines = page_text(TWO_COLUMNS)
    assert lines[0].startswith("REGULAMENTO")  # sem o cabeçalho do jornal
    assert lines.index("Comunidade,") < lines.index("corrigida pelo coeficiente do seu represen \u00ad")
    assert lines[lines.index("tante.") - 1].endswith("represen \u00ad")
    assert "1107 10 11 | 0 | 22,34" in lines


def test_markdown_joins_broken_words_and_marks_articles_and_tables():
    cut = act_text([TWO_COLUMNS], year=1990, number=1059)
    markdown, articles = to_markdown(cut.lines)
    assert cut.start_found and not cut.next_act_cut
    assert "do seu representante." in markdown
    assert articles == 1 and "\n\n###### Artigo 1.º\n\nSão fixados" in markdown
    assert "| 1107 10 11 | 0 | 22,34 |\n| --- | --- | --- |\n| 1107 10 19 | 0 | 16,69 |" in markdown


def test_the_act_is_cut_from_its_title_to_the_next_one():
    body = [f"linha {number} do texto" for number in range(15)]
    lines = ["fim do ato anterior", "COMMISSION REGULATION (EEC) No 226/76", *body, "HAS ADOPTED THIS REGULATION :", "Article 1", "COMMISSION REGULATION (EEC) No 227/76", "outro"]
    cut = cut_act(lines, year=1976, number=226)
    assert (cut.start_found, cut.next_act_cut) == (True, True)
    assert cut.lines[0].endswith("226/76") and cut.lines[-1] == "Article 1"


def test_decisions_carry_the_number_below_the_title():
    lines = ["DECISÃO DA COMISSÃO", "de 1 de Outubro", *["texto"] * 14, "DECISÃO DO CONSELHO", "de 31 de Outubro de 1973", "relativa ao Comité", "(73 /427/CEE)", "O CONSELHO"]
    assert cut_act(lines, year=1973, number=427).lines[0] == "DECISÃO DO CONSELHO"
    # Dois títulos e nenhum com o número: não se adivinha.
    assert not cut_act(lines, year=1973, number=500).start_found


def test_old_acts_are_found_by_the_words_of_the_title():
    body = [f"linha {number} do texto" for number in range(15)]
    lines = ["RÈGLEMENT N0 51 DU CONSEIL", "portant fixation des prélèvements pour le porc vivant", *body,
             "RÈGLEMENT | N0 52 | DU CONSEIL", "portant fixation des prélèvements pour le porc vivant", *body, "RÈGLEMENT N0 53 DU CONSEIL", "autre"]  # fmt: skip
    title = "Règlement n° 52 du Conseil portant fixation des prélèvements pour le porc vivant"
    cut = cut_act(lines, year=1962, number=52, title=title)
    assert (cut.start_found, cut.next_act_cut, len(cut.lines)) == (True, True, 17) and "52" in cut.lines[0]
    # Uma citação no início de uma linha não é o título do ato seguinte.
    lines = ["COMMISSION REGULATION | EEC | No 907/82", "of 21 April 1982", "fixing the levies for eggs", *body, "Regulation (EEC) No 2771/75 must be", "fixed quarterly"]
    assert not cut_act(lines, year=1982, number=907, title="Commission Regulation (EEC) No 907/82 of 21 April 1982 fixing the levies for eggs").next_act_cut
    # A mesma decisão duas vezes, para dois destinatários: não se adivinha.
    twice = ["DÉCISION DE LA COMMISSION", "du 11 juin 1963", "autorisant la perception de taxes", *body] * 2
    assert not cut_act(twice, year=1963, number=384, title="Décision de la Commission, du 11 juin 1963, autorisant la perception de taxes").start_found


def test_replay_gives_a_record_with_the_text_and_the_reading_warning():
    def entry(number: int) -> dict:
        celex = f"31990R{number}"
        rows = [{"expr": "http://c/x", "title": f"Regulamento (CEE) n.º {number}/90 da Comissão, de 27 de Abril de 1990", "mtype": "pdfa1b", "item": "http://c/p"}]
        return {"celex": celex, "expressions": {f"{celex}:por": rows}, "work": [{"work": "http://c/w", "in_force": "0"}], "relations": [],
                "eurovoc": [], "consolidations": [], "texts": {}, "pdf": {"url": "http://c/p", "sha256": "ab" * 32, "pages": [TWO_COLUMNS]}}  # fmt: skip

    document = EurLexSource(ReplayCellarClient(entry(1059))).collect("31990R1059")
    assert "São fixados os prémios" in document.body and "http://c/p" in document.body
    assert document.record.article_structure.article_count == 1
    assert document.warnings and "reconhecimento" in document.warnings[0]
    assert not any("liga apenas ao PDF oficial" in warning for warning in document.warnings)
