"""O que se corta dos atos da 2.ª Série e o que fica (nomes, moradas e contactos inventados)."""

from __future__ import annotations

from pathlib import Path

import pytest

from leis_portugal.services import anonimizacao, atos_com_pessoas


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(autouse=True)
def _listas(monkeypatch):
    # As listas ficam só neste teste: as outras regras de limpeza partilham-nas.
    monkeypatch.setattr(anonimizacao, "EXTRA_FIRST_NAMES", set())
    monkeypatch.setattr(anonimizacao, "SURNAMES", set())
    monkeypatch.setattr(atos_com_pessoas, "COMMON_WORDS", set())
    monkeypatch.setattr(atos_com_pessoas, "INSTITUTIONAL_WORDS", set())
    atos_com_pessoas.load_lists(ROOT)


def _body(text: str, signature: str = "4 de julho de 2026. - O Diretor-Geral, Rui Manuel Xarepe Pereira.") -> str:
    return f"\n# Declaração de Retificação n.º 1/2026/2\n\n{text}\n\n{signature}\n\n319912345\n"


@pytest.mark.parametrize(
    "text",
    [
        "Onde se lê «30 postos de trabalho» deve ler-se «47 postos de trabalho».",
        "Fica a Unidade Local de Saúde de São José, E. P. E., autorizada a assumir o encargo de 912 345 678,00 €.",
        "Obras na Escola Secundária João de Barros e no Hospital Garcia de Orta.",
        "Autoriza o Instituto Português de Oncologia do Porto Francisco Gentil, E. P. E., a repartir os encargos.",
        "As candidaturas seguem para recrutamento@exemplo.pt.",
        "O Centro Hospitalar Universitário Cova da Beira, E. P. E., e a Junta de Freguesia de Armação de Pêra.",
        "Altera a [Portaria n.º 1/2026](https://diariodarepublica.pt/dr/detalhe/portaria/1-2026-1), de 2 de janeiro.",
    ],
)
def test_ato_sem_particulares_fica_igual(text):
    assert atos_com_pessoas.clean(_body(text)) == (_body(text), [])


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Contrato celebrado com Ana Costa, na categoria de assistente.", "Contrato celebrado com A... C..., na categoria de assistente."),
        ("Conta a antiguidade de Rui da Costa Pereira desde janeiro.", "Conta a antiguidade de R... C... P... desde janeiro."),
        ("Onde se lê «MARIA JOÃO GUIMARÃES» deve ler-se outra coisa.", "Onde se lê «M... J... G...» deve ler-se outra coisa."),
        # não está em nenhuma lista
        ("O posto foi ocupado por Zornitsa Angelova Ilieva.", "O posto foi ocupado por Z... A... I...."),
        ("c) Altamiro da Costa Pereira, Universidade do Porto;", "c) A... C... P..., Universidade do Porto;"),
        # a seguir a um nome, uma terra ou uma palavra comum ainda é apelido
        ("Contrato com Ana Lopes da Cruz Braga, em Faro.", "Contrato com A... L... C... B..., em Faro."),
        ("Transita Ana Lopes Costa Vila Franca, da carreira de técnico.", "Transita A... L... C... V... F..., da carreira de técnico."),
        # um cargo no meio do texto não chega
        ("Por delegação do Presidente da Câmara, António Manuel Silva.", "Por delegação do Presidente da Câmara, A... M... S...."),
        ("Louvo o 12345678, Major INF Ana Costa, pelo desempenho.", "Louvo o ..., Major INF A... C..., pelo desempenho."),
        ("Exonerar a 5652, assistente técnica Ana Costa, do cargo.", "Exonerar a ..., assistente técnica A... C..., do cargo."),
        ("Contacto: 912 345 678.", "Contacto: ...."),
        ("Contacto: ana.exemplo@exemplo.pt", "Contacto: ..."),
        ("| Nome | Categoria |\n| --- | --- |\n| Xpto | Técnico |", "| Nome | Categoria |\n| --- | --- |\n| X... | Técnico |"),
        (
            "| Nome | Data de nascimento |\n| --- | --- |\n| Ana Costa | 01/02/1980 |",
            "| Nome | Data de nascimento |\n| --- | --- |\n| A... C... | ... |",
        ),
    ],
)
def test_corta_so_o_que_e_da_pessoa(text, expected):
    cleaned, kinds = atos_com_pessoas.clean(_body(text))
    assert cleaned == _body(expected)
    assert kinds and atos_com_pessoas.leftovers(cleaned) == []


def test_identificadores_e_morada():
    cleaned, _ = atos_com_pessoas.clean(_body("Ana Costa, NIF 212 345 678, residente na Rua das Flores, n.º 12, 3.º esquerdo, 1000-001 Lisboa."))
    for value in ("Costa", "212", "Flores", "esquerdo", "1000-001"):
        assert value not in cleaned


def test_o_apelido_sozinho_mais_abaixo_tambem_sai():
    cleaned, _ = atos_com_pessoas.clean(_body("Louvo o Sargento Rui Xarepe. O Sargento Xarepe mostrou zelo."))
    assert "O Sargento X... mostrou zelo." in cleaned
    assert cleaned.count("Xarepe") == 1  # a de quem assina


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        # Um apelido que também é uma palavra, sozinho depois do posto.
        ("Louvo a primeiro-tenente Rita Ramos. A primeiro-tenente Ramos demonstrou zelo.", "Louvo a primeiro-tenente R... R.... A primeiro-tenente R... demonstrou zelo."),
        ("O Capitão Campos cumpriu a missão.", "O Capitão C... cumpriu a missão."),
        # O número de um militar, sem o nome ao lado.
        ("Louvo o 12345678 Sargento-Mor de Comunicações [...] e o Cabo 9234567, da Marinha.", "Louvo o ... Sargento-Mor de Comunicações [...] e o Cabo ..., da Marinha."),
        ("Nomeia a 199365-B 1CAB SAS Lucinda Xarepe para o cargo.", "Nomeia a ... 1CAB SAS L... X... para o cargo."),
        ("Onde se lê «Lucinda Xarepe, agente principal, 199178».", "Onde se lê «L... X..., agente principal, ...»."),
        ("Número: 36199\n\nNOME: Lucinda Xarepe\n\nN.º Ordem: 413/2022", "Número: ...\n\nNOME: L... X...\n\nN.º Ordem: ..."),
        ("Lucinda Xarepe, Agente Coordenadora M/137999 da PSP.", "L... X..., Agente Coordenadora M/... da PSP."),
        ("Substitui a Dr.ª Zulmirana Braga, diretora clínica.", "Substitui a Dr.ª Z... B..., diretora clínica."),
        ("Presidente: Doutor Salvino Vila Verde Pires Trigo, reitor.", "Presidente: Doutor S... V... V... P... T..., reitor."),
        # Uma terra colada ao nome é apelido.
        ("10 - Lucinda Xarepe Barcelos - 15,05 valores.", "10 - L... X... B... - 15,05 valores."),
        # O número de um registo profissional.
        (
            "Representada pelo Dr. Rui Xarepe, revisor oficial de contas n.º 9675, registado na CMVM com o n.º 20991285.",
            "Representada pelo Dr. R... X..., revisor oficial de contas n.º ..., registado na CMVM com o n.º ....",
        ),
        # Nomes colados pela composição do Diário.
        ("Designo o diretor adjunto, José PauloGarcia Xarepe, meu suplente.", "Designo o diretor adjunto, J... P... X..., meu suplente."),
    ],
)
def test_apelidos_que_sao_palavras_numeros_de_militares_e_nomes_colados(text, expected):
    assert atos_com_pessoas.clean(_body(text))[0] == _body(expected)


def test_uma_terra_com_nome_de_posto_ou_de_apelido_fica():
    text = "A segurança em Cabo Delgado e a União das Freguesias de Algés, Linda-a-Velha e Cruz Quebrada-Dafundo.\n\n| Guarda | 11 255 |"
    assert atos_com_pessoas.clean(_body(text)) == (_body(text), [])


def test_a_nota_curricular_sai_inteira_e_a_assinatura_fica():
    signature = "4 de julho de 2026. - O Diretor-Geral, Rui Manuel Pereira."
    cleaned, kinds = atos_com_pessoas.clean(f"Designo a técnica.\n\nNota curricular\n\nNasceu em 1980.\n\nTrabalhou na Empresa X.\n\n{signature}\n")
    assert cleaned == f"Designo a técnica.\n\nNota curricular\n\n[…]\n\n{signature}\n"
    assert "currículo" in kinds


@pytest.mark.parametrize(
    "signature",
    [
        "4 de julho de 2026. - O Presidente do Conselho Diretivo da APA, I. P., Rui Manuel Pereira.",
        "4 de julho de 2026. - A Secretária de Estado da Saúde, Ana d’Ávila Costa. - O Ministro da Economia, Rui Costa.",
        "4 de julho de 2026. - O Chefe do Estado-Maior, Rui da Costa Pereira, General.",
    ],
)
def test_fica_quem_assina_no_cargo(signature):
    body = _body("Onde se lê «a» deve ler-se «b».", signature)
    assert atos_com_pessoas.clean(body) == (body, [])


def test_quem_assina_sem_cargo_conhecido_sai():
    cleaned, _ = atos_com_pessoas.clean(_body("Texto.", "4 de julho de 2026. - O Trabalhador, Rui Manuel Pereira."))
    assert "O Trabalhador, R... M... P...." in cleaned


def test_o_que_se_diz_do_corte_nao_diz_o_nome():
    assert sorted(set(atos_com_pessoas.clean("Contrato com Ana Costa, telefone 912 345 678.")[1])) == ["nome", "telefone"]


def test_texto_vazio():
    assert atos_com_pessoas.clean(None) == ("", [])


def test_sem_as_listas_da_erro(tmp_path):
    with pytest.raises(FileNotFoundError):
        atos_com_pessoas.load_lists(tmp_path)


def test_um_cabecalho_com_iva_nao_e_um_nome():
    text = "| Entidades | 2024 |\n| --- | --- |\n| Sem IVA | Com IVA |"
    assert atos_com_pessoas.clean(text) == (text, [])
