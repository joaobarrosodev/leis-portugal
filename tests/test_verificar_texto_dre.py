"""Comparação do texto em vigor com a legislação consolidada do DRE (`scripts/verificar_texto_dre.py`)."""

import sys
from pathlib import Path

import pytest


PASTA = Path(__file__).resolve().parents[1] / "scripts"
if not (PASTA / "verificar_texto_dre.py").exists():
    pytest.skip("scripts/ não está nesta cópia", allow_module_level=True)
sys.path.insert(0, str(PASTA))

from verificar_texto_dre import (  # noqa: E402
    agrupar,
    blocos_por_fragmento,
    diferencas,
    linhas_html,
    linhas_markdown,
    normalizar,
    sem_etiquetas,
)


def palavras_md(texto):
    return normalizar(linhas_markdown(texto))


def palavras_html(texto):
    return normalizar(linhas_html(texto))


def test_so_a_forma_se_normaliza():
    # Aspas tipográficas, espaço rígido, espaços repetidos e marcadores de lista: forma.
    assert normalizar(["«Prazo» de  30 dias", "- a) o ‘termo’"]) == ['"Prazo"', "de", "30", "dias", "a)", "o", "'termo'"]
    # Pontuação, maiúsculas e travessões contam.
    assert normalizar(["Prazo, de 30 dias."]) != normalizar(["prazo de 30 dias"])


def test_markdown_do_acervo_sem_marcacao():
    md = (
        "###### Artigo 5.º — Objeto\n\n"
        "1 - Nos termos da [Lei n.º 7/2009](https://diariodarepublica.pt/dr/x) e do **n.º 2**, *ad hoc*.\n\n"
        "> Nota: alterado pelo Decreto-Lei n.º 1/2020\n\n"
        "| Escalão | Taxa |\n| --- | --- |\n| até 10\\|20 | 5%<br>(*) |\n\n"
        "![quadro](https://exemplo/imagem.png)"
    )
    assert palavras_md(md) == [
        "Artigo", "5.º", "Objeto", "1", "-", "Nos", "termos", "da", "Lei", "n.º", "7/2009", "e", "do", "n.º", "2,",
        "ad", "hoc.", "Escalão", "Taxa", "até", "10|20", "5%", "(*)",
    ]


def test_so_sai_o_primeiro_travessao_do_titulo():
    # O « — » entre o número e a epígrafe é do acervo; o da epígrafe é do DRE.
    assert palavras_md("## Título I — Parte geral — disposições") == ["Título", "I", "Parte", "geral", "—", "disposições"]


def test_html_do_dre_em_linhas_e_celulas():
    texto = "<p>1 - Prazo<br>de 30 dias.</p><table><tr><td>A</td><td>B</td></tr></table><style>.x{}</style><img src='a.png'>"
    assert palavras_html(texto) == ["1", "-", "Prazo", "de", "30", "dias.", "A", "B"]
    # Texto sem etiquetas (o DRE manda-o assim em muitos fragmentos), com entidades.
    assert palavras_html("1 - O d&#39;água\r\n2 - Fim") == ["1", "-", "O", "d'água", "2", "-", "Fim"]


def test_os_dois_lados_dao_as_mesmas_palavras_do_mesmo_texto():
    dre = "<p>Artigo 2.º</p><p>«Diretiva <a href='/x'>2014/65/UE</a>, do Conselho»</p>"
    acervo = "Artigo 2.º\n\n«Diretiva [2014/65/UE](https://diariodarepublica.pt/x), do Conselho»"
    assert palavras_html(dre) == palavras_md(acervo)


def test_unidades_por_tipo_de_fragmento():
    unidades = agrupar([
        ("1", "v1", 15, "", "preâmbulo"),  # sem título: preâmbulo
        ("2", "v2", 11, "Artigo 1.º", "Artigo 1.º"),
        ("3", "v3", 17, "", "1 - número"),  # sem título: fica no artigo anterior
        ("4", "v4", 1, "Capítulo I", "Capítulo I"),
    ])
    assert [(u.chave, u.versoes) for u in unidades] == [("preâmbulo", ["v1"]), ("2", ["v2", "v3"]), ("4", ["v4"])]


def test_blocos_do_md_repartidos_pelos_fragmentos():
    fragmentos = [("a", "###### Artigo 1.º — Objeto\n\nTexto um."), ("b", "###### Artigo 2.º — Fim\r\n\r\nTexto dois.")]
    corpo = "# Lei n.º 1/2020\n\n###### Artigo 1.º-A — Objeto\n\nTexto um.\n\nBloco a mais.\n\n###### Artigo 2.º — Fim\n\nTexto dois.\n"
    repartidos, sem_par = blocos_por_fragmento(corpo, fragmentos)
    # O título mudado fica no seu fragmento; o bloco a mais fica no fragmento anterior; \r\n é forma.
    assert repartidos == {
        "a": ["###### Artigo 1.º-A — Objeto", "Texto um.", "Bloco a mais."],
        "b": ["###### Artigo 2.º — Fim", "Texto dois."],
    }
    assert sem_par == 2


def test_palavras_diferentes():
    assert diferencas(["a", "b", "c"], ["a", "b", "c"]) == (0, [])
    n, trechos = diferencas(["o", "prazo", "de", "30", "dias"], ["o", "prazo", "de", "60", "dias", "úteis"])
    assert n == 2
    assert trechos[0] == {"acervo": "o prazo de 30 dias", "dre": "o prazo de 60 dias úteis"}


def test_html_por_converter_mesmo_mal_formado():
    # IRC, art. 95.º: o DRE fecha mal o atributo `title`; cortado à letra, os dois lados dão o mesmo.
    bruto = 'Diretiva n.º <a href="eurlex.asp?id=1" title="Link!�2011/96/CE</a>, do Conselho.\n4 - Restituição.'
    assert sem_etiquetas(bruto) == sem_etiquetas(bruto.replace("\n", "\n\n"))
    assert sem_etiquetas('Diretiva <a href="x">2011/96/UE</a>, do Conselho.') == ["Diretiva", "2011/96/UE", ",", "do", "Conselho."]
