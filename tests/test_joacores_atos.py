"""Corte de um número do Jornal Oficial dos Açores nos seus atos."""

from __future__ import annotations

from leis_portugal.services.joacores_atos import (
    Expected,
    clean_lines,
    cut_issue,
    is_signed,
    normalize_number,
    ocr_page,
    other_subject,
    titles,
)


CORPO = "Considerando que o regime em vigor precisa de ser alterado, o Governo Regional resolve o seguinte texto de exemplo.\n" * 3
NUMERO = f"""I SÉRIE - NÚMERO 12
QUINTA-FEIRA, 24 DE MARÇO DE 2005
SUMÁRIO
PRESIDÊNCIA DO GOVERNO
Resolução n.º 45/2005:
Cria um grupo de trabalho................ 214
Portaria n.º 18/2005:
Estabelece as regras.
PRESIDÊNCIA DO GOVERNO
Resolução n.º 45/2005
de 24 de Março
{CORPO}Altera a
Portaria n.º 3/2005, de 7 de Fevereiro, como segue.
214
O Presidente do Governo.
SECRETARIA REGIONAL DA AGRICULTURA
Portaria n.º 18/2005
{CORPO}Fim da portaria.
"""


def test_corta_do_titulo_ao_titulo_seguinte_sem_cabecalhos():
    resolucao, portaria = cut_issue(NUMERO, 2005, [Expected("resolucao", "45/2005", 214), Expected("portaria", "18/2005", 215)])
    assert resolucao.text.startswith("Resolução n.º 45/2005\nde 24 de Março")
    assert resolucao.text.endswith("O Presidente do Governo.")
    assert "\n214\n" not in resolucao.text and "Portaria n.º 3/2005" in resolucao.text
    assert portaria.text.endswith("Fim da portaria.")


def test_titulo_estragado_pelo_ocr_le_se_com_o_catalogo():
    texto = NUMERO.replace("AGRICULTURA\nPortaria n.º 18/2005", "AGRICULTURA\nPortaría N.º 1805")
    cortes = cut_issue(texto, 2005, [Expected("resolucao", "45/2005", 214), Expected("portaria", "18/2005", 215)])
    assert all(corte.text for corte in cortes)


def test_ato_que_falta_deixa_em_duvida_o_que_vem_antes():
    texto = NUMERO.replace("AGRICULTURA\nPortaria n.º 18/2005", "AGRICULTURA\nP0rt n. l8")
    resolucao, portaria = cut_issue(texto, 2005, [Expected("resolucao", "45/2005", 214), Expected("portaria", "18/2005", 215)])
    assert (resolucao.text, resolucao.problem) == (None, "pode_ter_outro_ato")
    assert portaria.problem == "titulo_nao_encontrado"


def test_numero_recente_com_data_no_sumario():
    numero = (
        "ÍNDICE\nSecretaria Regional das Finanças\nPortaria n.º 62/2025 de 23 de junho de 2025\nCria postos de trabalho.\n"
        f"Secretaria Regional das Finanças\nPortaria n.º 62/2025 de 23 de junho de 2025\n{CORPO}"
    )
    (corte,) = cut_issue(numero, 2025, [Expected("portaria", "62/2025", 3349)])
    assert corte.text.count("Considerando") == 3 and "Cria postos" not in corte.text


def test_numeros_e_anos():
    assert normalize_number("049-A/2001") == normalize_number("49-A/01") == "49-A/01"
    assert [title.number for title in titles(clean_lines("Portaria n.º 9/99\nPortaria n.º 75/2023"), 1999)] == ["9/99"]


def test_ficha_do_jornal_na_ultima_pagina_fica_de_fora():
    texto = NUMERO + "JORNAL OFICIAL\nToda a correspondência, quer oficial, quer relativa a\nanúncios\nPREÇO DESTE NÚMERO - 6,00\n"
    (corte,) = cut_issue(texto, 2005, [Expected("portaria", "18/2005", 215)])
    assert corte.text.endswith("Fim da portaria.")


def test_numero_estranho_no_catalogo_nao_parte_a_leitura():
    cortes = cut_issue(
        NUMERO, 2005, [Expected("portaria", "SRAS/80/1", 1), Expected("edital", "", 1), Expected("portaria", "18/2005", 215)]
    )
    assert [bool(corte.text) for corte in cortes] == [False, False, True]


def test_sumario_sem_dois_pontos_e_numero_trocado_pelo_ocr():
    body = (
        "O Governo Regional resolve o que consta do texto seguinte, com várias linhas de prosa a dizer coisas diferentes sobre o assunto. "
        * 2
    )
    lines = ["Resolução n.º 51/80", "Um sumário.", "Resolução n.º 52/80", "Outro sumário.", "Resolução n.º 53/80", "Mais um.", ""]
    for title in ("Resolução n.º 51/80", "Resolução n.º 5Z 8U", "Resolução n.º 53/80"):
        lines += [title, "", title[-5:] + body, ""]
    cuts = cut_issue("\n".join(lines), 1980, [Expected("resolucao", f"{number}/1980", 1) for number in (51, 52, 53)])
    assert [cut.problem for cut in cuts] == [None] * 3
    assert "5Z 8U" in cuts[1].text and "53/80" not in cuts[1].text


def test_declaracoes_sem_numero_pela_ordem():
    body = "Para os devidos efeitos se declara que o despacho saiu com inexatidões, que assim se retificam, como a seguir se indica. " * 2
    text = "\n".join(["Declaração", "", "Primeira. " + body, "", "Declaração", "", "Segunda. " + body])
    cuts = cut_issue(text, 1978, [Expected("declaracao", "8/1978", 1), Expected("declaracao", "7/1978", 1)])
    assert "Segunda" in cuts[0].text and "Primeira" in cuts[1].text


def test_linhas_que_juntam_as_duas_colunas():
    header = "level\tpage_num\tblock_num\tpar_num\tline_num\tword_num\tleft\ttop\twidth\theight\tconf\ttext"
    rows = [header, "1\t1\t0\t0\t0\t0\t0\t0\t1000\t1400\t-1\t"]
    for number, words in enumerate((["Ao", "abrigo", "são", "feitas"], ["da", "resolução", "as", "seguintes"]), 1):
        for index, (left, word) in enumerate(zip((100, 200, 550, 650), words, strict=True)):
            width = 90 if index != 1 else 260
            rows.append(f"5\t1\t1\t1\t{number}\t{index + 1}\t{left}\t{number * 20}\t{width}\t15\t90\t{word}")
    assert ocr_page("\n".join(rows)) == "Ao abrigo\nda resolução\nsão feitas\nas seguintes"


def test_titulo_de_outro_ato_perdido():
    """Falta um título: o ato vizinho só se corta se tiver uma única assinatura, no fim."""
    text = "O Governo Regional, reunido em plenário, resolve autorizar a transferência de verbas no orçamento da Secretaria Regional. " * 2
    signed = text + "\nPresidência do Governo, 2 de Maio de 1980. — O Presidente do Governo Regional, Fulano."
    expected = [Expected("resolucao", "10/80", 1), Expected("portaria", "7/80", 1)]
    alone, _ = cut_issue(f"Resolução n.º 10/80\n\n{signed}", 1980, expected)
    assert alone.problem is None
    glued, _ = cut_issue(f"Resolução n.º 10/80\n\n{signed}\n\nPoxxria\n\n{signed}", 1980, expected)
    assert glued.problem == "pode_ter_outro_ato"


def test_cabecalhos_lidos_pelo_ocr():
    assert clean_lines("366 (10) ISÉRIE NÚMERO 40\n28 DE JULHO DE 1981 196:(3)\n1 SÉRIE — NÚMERO 6\n1 de Maio de 1980") == [
        "1 de Maio de 1980"
    ]


def test_numero_trocado_nao_passa_para_o_seguinte():
    """O catálogo não tem a 292: a linha «29296» não pode ficar com o número da 293."""
    body = "O Governo Regional resolve autorizar a cedência do prédio urbano em causa, com as condições que constam do contrato. " * 2
    lines = ["Resolução n.º 291/96:", "Um.", "Resolução n.º 292/96:", "Dois.", "Resolução n.º 294/96:", "Quatro.", ""]
    for title in ("Resolução n.º 291/96", "Resolução n.º 29296", "Resolução n.º 294/96"):
        lines += [title, "", body, ""]
    cuts = cut_issue("\n".join(lines), 1996, [Expected("resolucao", f"{number}/96", 1) for number in (291, 293, 294)])
    assert cuts[1].text is None


def test_ficha_do_jornal_a_meio_do_ultimo_ato():
    body = "O Governo Regional resolve autorizar a cedência do prédio urbano em causa, com as condições que constam do contrato. " * 2
    text = f"Portaria n.º 9/99\n\n{body}\n\nToda a correspondência deve ser dirigida à Presidência.\n\nb) Atribuição de subsídios a fundo perdido;"
    assert cut_issue(text, 1999, [Expected("portaria", "9/99", 1)])[0].problem == "fim_duvidoso"


def test_texto_que_nao_fala_do_sumario():
    text = "Fixa as quotas leiteiras da campanha e o regime de transferência entre produtores."
    assert other_subject(
        [
            ("Regulamenta as quotas leiteiras e a transferência entre produtores.", text),
            ("Cede moradias aos funcionários das Capelas.", text),
        ]
    ) == {1}


def test_segunda_serie_acaba_no_extrato_seguinte():
    body = "Fixa os preços a pagar às associações de bombeiros pela comparência nos portos da Região. " * 3
    text = (
        f"Portaria n.º 124/2008 de 10 de Março de 2008\n{body}\n3 de Março de 2008. - O Secretário Regional, Fulano.\n"
        "D.R. DO DESPORTO\nExtracto de Despacho n.º 387/2008 de 10 de\nMarço de 2008\nPor despacho de ontem, é renovado o contrato.\n"
    )
    cuts = cut_issue(text, 2008, [Expected("portaria", "124/2008")], second_series=True)
    assert cuts[0].text.endswith("O Secretário Regional, Fulano.")
    loose = text.replace("Extracto de Despacho n.º 387/2008 de 10 de\nMarço de 2008", "Em despacho de 10 de Março de 2008:")
    assert cut_issue(loose, 2008, [Expected("portaria", "124/2008")], second_series=True)[0].problem == "pode_ter_outro_ato"


def test_ato_digitalizado_sem_o_fim():
    body = "Resolução n.º 74/81\n\nO Governo Regional reunido em 21 de Julho de 1981 resolveu autorizar as transferências de verbas"
    assert not is_signed(f"{body} no Orçamento da Secretaria Regional do Comércio.")
    assert is_signed(f"{body}.\n21 de Julho de 1981. — O Presi-\ndente do Governo Regional, Fulano.")
