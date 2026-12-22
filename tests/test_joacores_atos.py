"""Corte de um número do Jornal Oficial dos Açores nos seus atos."""

from __future__ import annotations

from leis_portugal.services.joacores_atos import Expected, clean_lines, cut_issue, normalize_number, titles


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
    cortes = cut_issue(NUMERO, 2005, [Expected("portaria", "SRAS/80/1", 1), Expected("edital", "", 1), Expected("portaria", "18/2005", 215)])
    assert [bool(corte.text) for corte in cortes] == [False, False, True]
