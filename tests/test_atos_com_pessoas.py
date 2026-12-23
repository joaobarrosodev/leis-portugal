"""O que faz um ato da 2.ª Série ficar retido (nomes, moradas e contactos inventados)."""

from __future__ import annotations

from pathlib import Path

import pytest

from leis_portugal.services import anonimizacao, atos_com_pessoas


@pytest.fixture(autouse=True)
def _listas(monkeypatch):
    # As listas ficam só neste teste: as outras regras de limpeza partilham-nas.
    monkeypatch.setattr(anonimizacao, "EXTRA_FIRST_NAMES", set())
    monkeypatch.setattr(anonimizacao, "SURNAMES", set())
    monkeypatch.setattr(atos_com_pessoas, "COMMON_WORDS", set())
    atos_com_pessoas.load_lists(Path(__file__).resolve().parents[1])


def _body(text: str, signature: str = "4 de julho de 2026. - O Diretor-Geral, Rui Manuel Xarepe Pereira.") -> str:
    return f"\n# Declaração de Retificação n.º 1/2026/2\n\n{text}\n\n{signature}\n\n319912345\n"


PLAIN = "Retifica o Aviso n.º 1/2026/2, publicado no Diário da República, 2.ª série, n.º 3, de 6 de janeiro de 2026."


@pytest.mark.parametrize(
    "text",
    [
        "Onde se lê «30 postos de trabalho» deve ler-se «47 postos de trabalho».",
        "Fica a Unidade Local de Saúde de São José, E. P. E., autorizada a assumir o encargo de 912 345 678,00 €.",
        "Obras na Escola Secundária João de Barros e no Hospital Garcia de Orta.",
        "Autoriza o Instituto Português de Oncologia do Porto Francisco Gentil, E. P. E., a repartir os encargos.",
        "As candidaturas seguem para recrutamento@exemplo.pt.",
    ],
)
def test_ato_sem_particulares_passa(text):
    assert atos_com_pessoas.reasons(PLAIN, _body(text)) == []


@pytest.mark.parametrize(
    "text",
    [
        "Contrato celebrado com Ana Costa, na categoria de assistente.",
        "Conta a antiguidade de Rui da Costa Pereira desde janeiro.",  # «Costa» também é uma palavra comum
        "Onde se lê «MARIA JOÃO GUIMARÃES» deve ler-se outra coisa.",
        "O posto foi ocupado por Zornitsa Angelova Ilieva.",  # não está em nenhuma lista
        "Por despacho, J. Silva passa a exercer funções.",
        "Delega no Prof. Doutor Pereira os poderes.",
        "Por delegação do Presidente da Câmara, António Manuel Silva.",  # um cargo no meio do texto não chega
        "O NIF 212 345 678 do interessado.",
        "Contacto: 912 345 678.",
        "Contacto: ana.exemplo@exemplo.pt",
        "Imóvel sito na Rua das Flores, n.º 12, 3.º esquerdo.",
        "| Nome | Categoria |\n| --- | --- |\n| Xpto | Técnico |",
        "1.º vogal efetivo: a designar.",
        "Na nota curricular, onde se lê «2014» deve ler-se «2015».",
    ],
)
def test_na_duvida_fica_retido(text):
    assert atos_com_pessoas.reasons(PLAIN, _body(text))


@pytest.mark.parametrize(
    "signature",
    [
        "4 de julho de 2026. - O Presidente do Conselho Diretivo da APA, I. P., Rui Manuel Pereira.",
        "4 de julho de 2026. - A Secretária de Estado da Saúde, Ana d’Ávila Costa. - O Ministro da Economia, Rui Costa.",
        "4 de julho de 2026. - O Chefe do Estado-Maior, Rui da Costa Pereira, General.",
    ],
)
def test_so_a_assinatura_no_cargo_pode_ter_nome(signature):
    assert atos_com_pessoas.reasons(PLAIN, _body("Onde se lê «a» deve ler-se «b».", signature)) == []


def test_quem_assina_sem_cargo_conhecido_faz_reter():
    signature = "4 de julho de 2026. - O Trabalhador, Rui Manuel Pereira."
    assert atos_com_pessoas.reasons(PLAIN, _body("Onde se lê «a» deve ler-se «b».", signature)) == ["nome"]


def test_sumario_de_louvor_ou_nomeacao():
    assert "ato sobre uma pessoa" in atos_com_pessoas.reasons("Louva e concede a Medalha da Defesa Nacional a um militar.", _body("Texto."))


def test_o_motivo_nao_diz_o_nome():
    assert atos_com_pessoas.reasons(PLAIN, _body("Contrato com Ana Costa, telefone 912 345 678.")) == ["nome", "telefone"]


def test_sem_as_listas_da_erro(tmp_path):
    with pytest.raises(FileNotFoundError):
        atos_com_pessoas.load_lists(tmp_path)
