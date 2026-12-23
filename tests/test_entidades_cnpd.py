"""Decisões da CNPD pedidas por uma pessoa. Todos os nomes e moradas são inventados."""

from __future__ import annotations

import pytest

from leis_portugal.infrastructure.entidades_cnpd import limpar_entidade, pessoa


NOMES = {"zulmira", "fulgêncio", "jorge", "maria"}
APELIDOS = {"xarepe", "ventura", "silva"}


@pytest.mark.parametrize("entidade", ["ZULMIRA XAREPE VENTURA", "Maria Zulmira da Silva Xarepe"])
def test_reconhece_o_nome_de_uma_pessoa(entidade):
    assert pessoa(entidade, NOMES, APELIDOS)


@pytest.mark.parametrize(
    ("entidade", "nome"),
    [
        ("FARMÁCIA EXEMPLO (ZULMIRA XAREPE VENTURA)", "ZULMIRA XAREPE VENTURA"),
        ("Clínica Dentária Dr.ª Zulmira Xarepe", "Zulmira Xarepe"),
        ("ZULMIRA XAREPE VENTURA (JORGE BAR)", "ZULMIRA XAREPE VENTURA"),
    ],
)
def test_encontra_o_dono_ao_lado_do_nome_da_loja(entidade, nome):
    assert pessoa(entidade, NOMES, APELIDOS) == nome


@pytest.mark.parametrize(
    "entidade", ["Xarepe & Ventura, Lda", "Município de Lugar Nenhum", "Universidade do Exemplo", "Cáritas Diocesana do Exemplo"]
)
def test_uma_empresa_ou_entidade_publica_nao_e_uma_pessoa(entidade):
    assert not pessoa(entidade, NOMES, APELIDOS)


def test_corta_o_nome_e_a_morada_e_deixa_a_decisao():
    texto = limpar_entidade(
        "AUTORIZAÇÃO N.º 999/ 2014\n\nZulmira Xarepe Ventura, com a atividade de restauração, notificou um tratamento de videovigilância, "
        "no seu estabelecimento com a designação Café Xarepe e endereço Rua Inventada, 7 9999-999 Lugar Nenhum O sistema é composto por 2 câmaras.",
        "ZULMIRA XAREPE VENTURA",
    ).texto
    assert "Xarepe" not in texto and "Zulmira" not in texto and "Rua Inventada" not in texto
    assert "com a atividade de restauração, notificou um tratamento de videovigilância" in texto
    assert "O sistema é composto por 2 câmaras." in texto


def test_o_responsavel_escrito_de_outra_forma_tambem_sai():
    texto = limpar_entidade(
        "1. Responsável pelo tratamento - Jorge Fulgêncio Trota Xarepe.\n2. Finalidade - Proteção de bens.", "JORGE XAREPE"
    ).texto
    assert texto == "1. Responsável pelo tratamento - [nome].\n2. Finalidade - Proteção de bens."


def test_o_correio_eletronico_nao_e_uma_morada():
    frase = "São recolhidos o nome, o endereço de correio eletrónico, a data de nascimento e a morada."
    assert limpar_entidade(frase, "ZULMIRA XAREPE").texto == frase


def test_a_morada_da_cnpd_fica():
    frase = "Rua de São Bento, 148-3.º 1200-821 LISBOA"
    assert limpar_entidade(frase, "ZULMIRA XAREPE").texto == frase


def test_a_morada_de_contacto_e_a_do_acesso_as_imagens_saem():
    texto = limpar_entidade(
        "Por solicitação escrita/ ao responsável no seguinte endereço/contacto:Rua Inventada, 7 r/c\n9999-999 Lugar Nenhum\nComunicação das imagens\n"
        "A informação está num estabelecimento único, sendo acessível em Praceta do Exemplo, 3 9999-998 Lugar\nNão há Comissão de Trabalhadores.",
        "ZULMIRA XAREPE",
    ).texto
    assert texto == (
        "Por solicitação escrita/ ao responsável no seguinte endereço/contacto:[morada]\nComunicação das imagens\n"
        "A informação está num estabelecimento único, sendo acessível em [morada]\nNão há Comissão de Trabalhadores."
    )


def test_a_sede_de_uma_empresa_subcontratada_fica():
    frase = "Entidade subcontratante: Exemplo - Sistemas, S.A., com sede na Rua Inventada, 7, 9999-999 Lugar."
    assert limpar_entidade(frase, "ZULMIRA XAREPE").texto == frase
