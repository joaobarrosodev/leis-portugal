"""Cortes de números, moradas e datas de nascimento. Todos os nomes, números e moradas são inventados."""

from __future__ import annotations

import pytest

from leis_portugal.infrastructure.identificadores import cortar_identificadores


NOMES = {"zulmira", "fulgêncio", "jorge"}


def _corta(texto: str, *, decisao: bool = False) -> str:
    return cortar_identificadores(texto, NOMES, decisao=decisao).texto


def test_zona_de_caca_corta_o_particular_e_deixa_a_zona():
    texto = _corta(
        "É concessionada, pelo período de 12 anos, a Zulmira Xarepe Ventura, com o número de identificação fiscal 199999999 e sede na "
        "Rua Inventada, 7, 9999-999 Lugar Nenhum, a zona de caça turística da Herdade do Exemplo (processo n.º 9999-AFN)."
    )
    assert texto == (
        "É concessionada, pelo período de 12 anos, a [nome], com o número de identificação fiscal [número] e sede na [morada], "
        "a zona de caça turística da Herdade do Exemplo (processo n.º 9999-AFN)."
    )


def test_nota_curricular_deixa_o_nome_de_quem_foi_nomeado():
    texto = _corta(
        "Nota curricular\n\nNome: Fulgêncio Xarepe Ventura.\n\nData de nascimento: 4 de maio de 1960.\n\nBilhete de identidade n.º 9999999, "
        "de Lisboa.\n\nTelefone: 999999999.\n\nLicenciado em Direito em 1984."
    )
    assert "Nome: Fulgêncio Xarepe Ventura." in texto and "Licenciado em Direito em 1984." in texto
    assert "1960" not in texto and "9999999" not in texto


def test_nota_curricular_corta_a_data_depois_do_lugar():
    assert _corta("Notas curriculares\n\nJorge Inventado, nascido no Porto, em 4 de maio de 1960.").endswith("nascido no Porto, em [data].")


@pytest.mark.parametrize(
    "texto",
    [
        "A Exemplo, Lda., pessoa coletiva n.º 599999999, com sede na Rua Inventada, 7, Lisboa.",
        "As observações são enviadas para a seguinte morada: Praça Inventada, n.º 5, 9999-999 Lugar Nenhum.",
        "O apoio destina-se à população residente na Vila do Exemplo, com mais de 65 anos.",
        "O regulamento aplica-se às crianças nascidas a partir de 1 de janeiro de 2026.",
        "Aprovação do ensaio clínico, protocolo BI n.º 9999.99.",
        "Fulgêncio Xarepe, que nasceu a 5 de março de 1858, dá o nome à escola.",
    ],
)
def test_o_que_nao_e_de_um_particular_fica(texto: str):
    assert _corta(texto) == texto


def test_decisao_com_iniciais_corta_a_morada_e_deixa_a_data():
    texto = _corta("O arguido A., nascido em 04.05.1960, residente na Rua Inventada, n.º 7, Lisboa, veio recorrer.", decisao=True)
    assert texto == "O arguido A., nascido em 04.05.1960, residente na [morada], veio recorrer."


def test_as_assinaturas_do_governo_ficam():
    texto = _corta(
        "a) A norte: Zulmira Xarepe Ventura, residente na Rua Inventada, 7, 9999-999 Lugar Nenhum;\n\nb) A sul: Jorge Xarepe Inventado.\n\n"
        "Fulgêncio Exemplo Ministro - Jorge Exemplo Secretário."
    )
    assert texto.endswith("Fulgêncio Exemplo Ministro - Jorge Exemplo Secretário.")
    assert "Zulmira" not in texto and "Rua Inventada" not in texto
