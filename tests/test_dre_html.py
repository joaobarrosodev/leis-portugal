from __future__ import annotations

import json

from conftest import FIXTURES
from leis_portugal.sources.dre.html import DreHtmlConverter


def _converted():
    detail = json.loads((FIXTURES / "dre" / "detail_decreto_lei.json").read_text(encoding="utf-8"))
    return DreHtmlConverter().convert(detail["TextoFormatado"])


def test_title_divisions_and_articles_with_epigraphs():
    markdown = _converted().markdown
    assert markdown.startswith("# Decreto-Lei n.º 202/2026\n\nde 20 de outubro")
    assert "### CAPÍTULO I — Disposições gerais" in markdown
    assert "###### Artigo 1.º — Objeto" in markdown
    assert "###### Artigo 3.º — Entrada em vigor" in markdown


def test_quoted_articles_are_not_headings():
    markdown = _converted().markdown
    assert "###### Artigo 10.º" not in markdown
    assert "###### Artigo 11.º" not in markdown
    assert "«Artigo 10.º" in markdown
    assert markdown.count("###### Artigo") == 3


def test_links_become_absolute_and_are_recorded_as_citations():
    conversion = _converted()
    assert "[Decreto-Lei n.º 40-A/2026](https://diariodarepublica.pt/dr/detalhe/decreto-lei/40-a-2026-1050874165)" in conversion.markdown
    assert conversion.cited_dre_ids == ["1050874165"]


def test_tables_are_converted_and_pipes_escaped():
    markdown = _converted().markdown
    assert "| Coluna A | Coluna B |\n| --- | --- |\n| 1 | 2 \\| 3 |" in markdown


def test_table_styles_are_not_converted_to_text():
    html = (
        "<p>O júri é composto por três membros.</p>"
        "<table><tr><td>Cargo</td><td>Nome</td></tr></table>"
        "<p>319176535</p>"
        "<style>.Tbl2 { min-height:26px; } .Tbl3 { border-bottom-color:rgb(0,0,0); }</style>"
        "<div><p>Fim.</p><style>.Tbl4 { text-align:center; }</style></div>"
    )
    markdown = DreHtmlConverter().convert(html).markdown
    assert ".Tbl" not in markdown and "min-height" not in markdown
    assert markdown.endswith("319176535\n\nFim.")


def test_loose_link_does_not_split_the_sentence():
    # CCP, art. 5.º: uma ligação solta no meio do texto, fora de um parágrafo, partia a frase em três.
    html = (
        "<p>1 - O presente Código não se aplica:</p>"
        'e) Aos serviços na aceção da <a href="https://data.europa.eu/eli/dir/2014/65/oj"><u>Diretiva 2014/65/UE</u></a>'
        ", do Parlamento Europeu e do Conselho;<br>f) Aos contratos de trabalho."
    )
    markdown = DreHtmlConverter().convert(html).markdown
    assert markdown == (
        "1 - O presente Código não se aplica:\n\n"
        "e) Aos serviços na aceção da [Diretiva 2014/65/UE](https://data.europa.eu/eli/dir/2014/65/oj)"
        ", do Parlamento Europeu e do Conselho;\n\nf) Aos contratos de trabalho."
    )


def test_text_only_and_single_tags_keep_their_blocks():
    # Sem mistura de texto e etiquetas, um bloco por texto e por etiqueta, como antes.
    html = 'Primeiro.<br>Segundo.<span class="paragraph-center">Artigo 2.º</span>'
    assert DreHtmlConverter().convert(html).markdown == "Primeiro.\n\nSegundo.\n\n###### Artigo 2.º"


def test_line_break_at_the_start_of_a_span_is_kept():
    # LTFP, anexo: «decisão.<span><br>Elaboração» dava «decisão.Elaboração».
    html = "<table><tr><td>Grau</td><td><span>preparam a decisão.</span><span><br>Elaboração de pareceres.</span></td></tr></table>"
    markdown = DreHtmlConverter().convert(html).markdown
    assert "| preparam a decisão.<br>Elaboração de pareceres. |" in markdown
    assert "decisão.Elaboração" not in markdown
