"""O que se corta dos atos da 2.ª Série e o que fica (nomes, moradas e contactos inventados)."""

from __future__ import annotations

import re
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
        ("Contrato celebrado com Ana Costa, na categoria de assistente.", "Contrato celebrado com [nome], na categoria de assistente."),
        ("Conta a antiguidade de Rui da Costa Pereira desde janeiro.", "Conta a antiguidade de [nome] desde janeiro."),
        ("Onde se lê «MARIA JOÃO GUIMARÃES» deve ler-se outra coisa.", "Onde se lê «[nome]» deve ler-se outra coisa."),
        # não está em nenhuma lista
        ("O posto foi ocupado por Zorniva Anguelina Xareva.", "O posto foi ocupado por [nome]."),
        ("c) Altamirando da Costa Lopes, Universidade do Porto;", "c) [nome], Universidade do Porto;"),
        # a seguir a um nome, uma terra ou uma palavra comum ainda é apelido
        ("Contrato com Ana Lopes da Cruz Braga, em Faro.", "Contrato com [nome], em Faro."),
        ("Transita Ana Lopes Costa Vila Franca, da carreira de técnico.", "Transita [nome], da carreira de técnico."),
        # um cargo no meio do texto não chega
        ("Por delegação do Presidente da Câmara, António Manuel Silva.", "Por delegação do Presidente da Câmara, [nome]."),
        ("Louvo o 12345678, Major INF Ana Costa, pelo desempenho.", "Louvo o [número], Major INF [nome], pelo desempenho."),
        ("Exonerar a 5652, assistente técnica Ana Costa, do cargo.", "Exonerar a [número], assistente técnica [nome], do cargo."),
        ("Contacto: 912 345 678.", "Contacto: [número]."),
        ("Contacto: ana.exemplo@exemplo.pt", "Contacto: [número]"),
        ("| Nome | Categoria |\n| --- | --- |\n| Xpto | Técnico |", "| Nome | Categoria |\n| --- | --- |\n| [nome] | Técnico |"),
        (
            "| Nome | Data de nascimento |\n| --- | --- |\n| Ana Costa | 01/02/1980 |",
            "| Nome | Data de nascimento |\n| --- | --- |\n| [nome] | [data] |",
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
    assert "O Sargento [nome] mostrou zelo." in cleaned
    assert cleaned.count("Xarepe") == 1  # a de quem assina


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        # Um apelido que também é uma palavra, sozinho depois do posto.
        ("Louvo a primeiro-tenente Rita Ramos. A primeiro-tenente Ramos demonstrou zelo.", "Louvo a primeiro-tenente [nome]. A primeiro-tenente [nome] demonstrou zelo."),
        ("O Capitão Campos cumpriu a missão.", "O Capitão [nome] cumpriu a missão."),
        # O número de um militar, sem o nome ao lado.
        ("Louvo o 12345678 Sargento-Mor de Comunicações [...] e o Cabo 9234567, da Marinha.", "Louvo o [número] Sargento-Mor de Comunicações [...] e o Cabo [número], da Marinha."),
        ("Nomeia a 199365-B 1CAB SAS Lucinda Xarepe para o cargo.", "Nomeia a [número] 1CAB SAS [nome] para o cargo."),
        ("Onde se lê «Lucinda Xarepe, agente principal, 123456».", "Onde se lê «[nome], agente principal, [número]»."),
        ("Número: 36199\n\nNOME: Lucinda Xarepe\n\nN.º Ordem: 413/2022", "Número: [número]\n\nNOME: [nome]\n\nN.º Ordem: [número]"),
        ("Lucinda Xarepe, Agente Coordenadora M/137999 da PSP.", "[nome], Agente Coordenadora M/[número] da PSP."),
        ("Substitui a Dr.ª Zulmirana Braga, diretora clínica.", "Substitui a Dr.ª [nome], diretora clínica."),
        ("Presidente: Doutor Salvirino Vila Verde Lopes Trigo, professor.", "Presidente: Doutor [nome], professor."),
        # Uma terra colada ao nome é apelido.
        ("10 - Lucinda Xarepe Barcelos - 15,05 valores.", "10 - [nome] - 15,05 valores."),
        # O número de um registo profissional.
        (
            "Representada pelo Dr. Rui Xarepe, revisor oficial de contas n.º 9675, registado na CMVM com o n.º 20991285.",
            "Representada pelo Dr. [nome], revisor oficial de contas n.º [número], registado na CMVM com o n.º [número].",
        ),
        # Nomes colados pela composição do Diário.
        ("Designo o diretor adjunto, José PauloGarcia Xarepe, meu suplente.", "Designo o diretor adjunto, [nome], meu suplente."),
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
    assert "O Trabalhador, [nome]." in cleaned


def test_o_que_se_diz_do_corte_nao_diz_o_nome():
    assert sorted(set(atos_com_pessoas.clean("Contrato com Ana Costa, telefone 912 345 678.")[1])) == ["nome", "telefone"]


def test_texto_vazio():
    assert atos_com_pessoas.clean(None) == ("", [])


def test_sem_as_listas_da_erro(tmp_path, monkeypatch):
    monkeypatch.setattr(atos_com_pessoas, "COMMON_WORDS", set())
    with pytest.raises(FileNotFoundError):
        atos_com_pessoas.load_lists(tmp_path)


def test_um_cabecalho_com_iva_nao_e_um_nome():
    text = "| Entidades | 2024 |\n| --- | --- |\n| Sem IVA | Com IVA |"
    assert atos_com_pessoas.clean(text) == (text, [])


def _table(*rows: str) -> str:
    return "\n".join(rows) + "\n"


def test_numa_lista_o_que_esta_junto_dos_nomes_tambem_e_um_nome():
    text = "Júri:\n\nPresidente:\n\nAna Costa, professora;\n\nSumirana da Silva, professora;\n\nRui Pereira, professor."
    assert atos_com_pessoas.clean(text)[0] == "Júri:\n\nPresidente:\n\n[nome], professora;\n\n[nome], professora;\n\n[nome], professor."


def test_o_que_sobra_a_volta_de_um_nome_cortado():
    for text in ("Vogal - Dr.ª Ana Costa Maio - assistente.", "Doutor Rui Costa Y Xarepiño - autorizado.", "Vogal: Ana Costa -Branco, técnica."):
        cleaned, _ = atos_com_pessoas.clean(text)
        assert "[nome]" in cleaned
        assert not any(word in cleaned for word in ("Maio", "Xarep", "Branco"))


def test_lista_de_aposentados_numa_tabela():
    rows = ["ANA COSTA M SANTOS", "RUI PEREIRA", "MARIA D’ASSUNÇÃO COSTA F REIS", "JUSTO DA COSTA LEAL", "JOÃO B LOPES PARREIRA", "TERESA GOMES"]
    text = _table("| Nome do pessoal | Categoria | Serviço |", "| --- | --- | --- |", "| INFRAESTRUTURAS E HABITAÇÃO |  |  |", *(f"| {name} | SARGENTO-MOR | 012345-A |" for name in rows))
    cleaned, _ = atos_com_pessoas.clean(text)
    assert cleaned.count("| [nome] | SARGENTO-MOR | [número] |") == len(rows)
    assert "| INFRAESTRUTURAS E HABITAÇÃO |" in cleaned
    assert atos_com_pessoas.leftovers(cleaned) == []


def test_mapa_de_expropriacoes_sem_nomes_nem_moradas():
    text = "Parcelas a expropriar.\n\n" + _table(
        "| Parcela | Proprietário | Morada | Matriz | Freguesia |",
        "| --- | --- | --- | --- | --- |",
        "| 1 | Ana Costa | R do Adro 6, 1000-001 Lisboa | R-12 | Santa Joana |",
        "| Rui Pereira | P | Rua Nova, 4 |  |  |",
        "| 2 | Teresa Gomes | Caracas, Venezuela | R-13 | Santa Joana |",
        "| 3 | Exemplo Minerais, S. A. | Av. Central, 5 | R-14 | Santa Joana |",
    )
    cleaned, _ = atos_com_pessoas.clean(text)
    assert not any(word in cleaned for word in ("Costa", "Pereira", "Gomes", "Adro", "Rua Nova", "Caracas"))
    assert "Exemplo Minerais, S. A." in cleaned and "| R-13 | Santa Joana |" in cleaned


def test_um_telefone_num_inventario_nao_e_uma_coluna_de_telefones():
    text = _table("| Artigo | Sala |", "| --- | --- |", "| Cadeira | Receção |", "| Telefone | Receção |", "| Mesa grande | Receção |")
    assert atos_com_pessoas.clean(text) == (text, [])


@pytest.mark.parametrize(
    "opening",
    [
        "Ana Lopes Xarepe, Presidente da Câmara Municipal de Faro, torna público que o regulamento foi aprovado.",
        "O Presidente da Junta de Freguesia de Faro, Rui Lopes Xarepe: Faz público que o regulamento foi aprovado.",
    ],
)
def test_fica_quem_abre_o_ato_no_cargo(opening):
    assert atos_com_pessoas.clean(opening) == (opening, [])


@pytest.mark.parametrize("signature", ["2026-07-04. - O Presidente da Câmara, Rui Manuel Pereira.", "4 de julho de 2026. ― O Presidente da Câmara, Rui Manuel Pereira."])
def test_assinaturas_com_outra_data_ou_outro_traco(signature):
    assert atos_com_pessoas.clean(signature) == (signature, [])


def test_um_formulario_por_preencher_fica():
    text = _table("| Nome: | Morada: |", "| --- | --- |", "| Nome completo: | Telefone: |")
    assert atos_com_pessoas.clean(text) == (text, [])


def test_limpar_duas_vezes_da_o_mesmo():
    cleaned, _ = atos_com_pessoas.clean(_body("Louvo o 12345678, Major Rui Xarepe, residente na Rua das Flores, n.º 12, 1000-001 Lisboa."))
    assert atos_com_pessoas.clean(cleaned) == (cleaned, [])


@pytest.mark.parametrize(
    "text",
    [
        "Limpeza das freguesias de Arrentela e Aldeia de Paio Pires.",
        "O concelho de S. Pedro do Sul e a freguesia de Olival Basto.",
        "| NÃO URBANOS-ESPAÇOS FLORESTAIS-PRODUÇÃO | 2 |",
        "Princípio da Não Discriminação e abono de Família e Menores.",
        "Frequência de Francês II e de Alemão IV.",
        "Os doentes da USF Gago Coutinho e da Escola Almeida Garrett.",
        "Edital n.º 3/2003 (2.ª série) - AP. - Ana Xarepe Costa, presidente da Câmara Municipal de Faro: Faz público o seguinte.",
        "Regulamento do Município de Faro\nAna Xarepe Costa, Presidente da Câmara Municipal de Faro, aprova o regulamento.",
        "Fica revogado o anterior. 6 de maio de 2004. - O Primeiro-Ministro, Rui Xarepe Costa.",
        "Fica revogado o anterior. 6 de maio de 2004. - A Vereadora, Ana Xarepe Costa, Dr.ª",
        "6 de maio de 2004. - O Conselho de Administração: Ana Xarepe Costa, presidente - Rui Faria Lopes, vogal.",
    ],
)
def test_lugares_expressoes_e_titulares_de_cargos_ficam(text):
    assert atos_com_pessoas.clean(text) == (text, [])


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Nomeio Rui Paio Pires para o lugar.", "Nomeio [nome] para o lugar."),
        ("Promoção do MAJ INF 12345678, Rui Xarepe Costa.", "Promoção do MAJ INF [número], [nome]."),
        ("Reside na freguesia de Olival Basto, Ana Xarepe Costa.", "Reside na freguesia de Olival Basto, [nome]."),
        (
            "Requerimento ao Presidente da Câmara Municipal de Faro, Ana Xarepe Costa, residente em Faro.",
            "Requerimento ao Presidente da Câmara Municipal de Faro, [nome], residente em Faro.",
        ),
    ],
)
def test_quem_nao_exerce_o_cargo_sai(text, expected):
    assert atos_com_pessoas.clean(text)[0] == expected


@pytest.mark.parametrize(
    "text",
    [
        "| Cão de Companhia | 5,00 € |\n| Cão Potencialmente Perigoso | 10,00 € |",
        "| Sábados, Domingos e Feriados | 7,00 € |",
        "| Nome | |\n| --- | --- |\n| Código Postal | |\n| Validade do CC: | |",
        "| ASSISTENTE TÉCNICA | AGRUP ESC BELMIRO QUINTELA | 900,00 € |",
    ],
)
def test_expressoes_de_tabelas_que_parecem_nomes_ficam(text: str) -> None:
    assert atos_com_pessoas.clean(text)[0] == text


def test_o_nome_da_linha_de_cima_nao_se_junta_ao_do_titular_do_cargo() -> None:
    text = "Voto de louvor - Zulmira Xarepe\nBelmiro Quintela, Presidente da Câmara Municipal de Beja, torna público."
    assert atos_com_pessoas.clean(text)[0] == text.replace("Zulmira Xarepe", "[nome]")


def test_o_curriculo_pedido_numa_lista_de_documentos_nao_corta_o_resto_do_ato() -> None:
    text = "2 - O pedido leva:\nCurriculum vitae;\nCertidão de habilitações.\n\nArtigo 3.º\n\nPrazo de dez dias."
    assert atos_com_pessoas.clean(text)[0] == text


def test_o_percurso_sai_ate_ao_anexo_seguinte() -> None:
    text = "## ANEXO I — Nota curricular\n\nLicenciatura em Direito.\n\n## ANEXO II — Quadro\n\nValor da taxa."
    assert atos_com_pessoas.clean(text)[0] == text.replace("Licenciatura em Direito.", "[…]")


@pytest.mark.parametrize(
    "text",
    [
        "Aprova o Regulamento da Horta Comunitária do Município de Santarém.",
        "Aprova o Regulamento de Tarifas da Marina do Porto da Figueira da Foz.",
        "As zonas industriais da Pereira e de Vale Marelo têm lotes para venda.",
        "a) Zona Nascente: Lomba de S. Pedro, Fenais da Ajuda e Maia;",
        "Nome completo: ___\nN.º de Cartão de Cidadão ou outro documento de identificação: ___",
        "2 - A habitação permanente dos residentes em Esposende tem isenção.",
    ],
)
def test_nomes_de_coisas_e_de_terras_que_parecem_de_pessoas_ficam(text: str) -> None:
    assert atos_com_pessoas.clean(text)[0] == text


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Autoriza a licença de Marina do Carmo Quintela.", "Autoriza a licença de [nome]."),
        ("Zulmira Xarepe e Belmiro Quintela, residentes em Esposende.", "[nome], residentes em [morada]."),
    ],
)
def test_as_pessoas_com_palavras_iguais_continuam_a_sair(text: str, expected: str) -> None:
    assert atos_com_pessoas.clean(text)[0] == expected


LOTEAMENTO = (
    "Torna-se público o pedido de alteração ao alvará de loteamento n.º 12/98, que consiste em alterar o lote 7, sito no lugar da Fontinha, "
    "freguesia de Aldeia Nova, descrito na Conservatória do Registo Predial sob o n.º 01234/050607 e inscrito na matriz sob o artigo 4321, "
    "a que respeita o processo n.º 55/2007, em que é requerente {}. O processo pode ser consultado na Divisão de Obras, sita na Praça do Município, 1."
)


def test_loteamento_de_um_particular_sai_o_que_leva_a_ele() -> None:
    result, kinds = atos_com_pessoas.clean(LOTEAMENTO.format("Zulmira Xarepe Quintela"))
    for gone in ("12/98", "lote 7", "Fontinha", "01234", "4321", "55/2007", "Zulmira", "Xarepe"):
        assert gone not in result
    for kept in ("freguesia de Aldeia Nova", "Divisão de Obras, sita na Praça do Município, 1", "alterar o lote [número]"):
        assert kept in result
    assert {"nome", "número do prédio", "morada"} <= set(kinds)
    assert atos_com_pessoas.leftovers(result) == []


@pytest.mark.parametrize("company", ["Construções Xarepe & Filhos, Lda.", "Xarepe Quintela - Imobiliária, S. A.", "Município de Faro"])
def test_loteamento_de_uma_empresa_ou_entidade_fica(company: str) -> None:
    text = LOTEAMENTO.format(company)
    assert atos_com_pessoas.clean(text) == (text, [])


@pytest.mark.parametrize(
    "applicants", ["Construções Quintela, Lda., e Zulmira Xarepe Costa", "Zorniva Xpralto Alvar", "Rui Xarepe Costa e outros"]
)
def test_na_duvida_o_loteamento_e_de_um_particular(applicants: str) -> None:
    result, _ = atos_com_pessoas.clean(LOTEAMENTO.format(applicants))
    assert "lote 7" not in result and "Fontinha" not in result and "55/2007" not in result


def test_o_titulo_de_um_loteamento_de_particular_tambem_se_limpa() -> None:
    body = LOTEAMENTO.format("Zulmira Xarepe Quintela")
    assert atos_com_pessoas.is_private_works(body)
    assert not atos_com_pessoas.is_private_works(LOTEAMENTO.format("Construções Xarepe, Lda."))
    title = "Alteração ao lote 7 do loteamento n.º 12/98"
    assert atos_com_pessoas.clean(title)[0] == title
    assert atos_com_pessoas.clean(title, private_works=True)[0] == "Alteração ao lote [número] do loteamento n.º [número]"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Promove o soldado 20999Zulmira Xarepe ao posto seguinte.", "Promove o soldado [número] ao posto seguinte."),
        (
            "Rui Costa Quintela - BI n.º 5043210 de 01/02/2005 - Porto Ana Paula Xarepe Costa - CC n.º 085077777 9 ZZ8",
            "[nome] - BI n.º [número] de 01/02/2005 - Porto [nome] - CC n.º [número]",
        ),
        (
            "Ana Xarepe Costa, casada, residente na Rua Dr. Rui Quintela, n.º 13, 2.º E, na qualidade de requerente.",
            "[nome], casada, residente na [morada], na qualidade de requerente.",
        ),
        ("Ana Xarepe Costa, titular do número de identificação civil 1234567, casada.", "[nome], titular do número de identificação civil [número], casada."),
        ("Nome: Ana Xarepe Costa. Data de nascimento: 31 de fevereiro de 1901. Natural de Faro (Fontinha).", "Nome: [nome]. Data de nascimento: [data]. Natural de [morada]."),
        ("Ana Xarepe Costa, residente na Urb. Xilreira, Lote 77, 3.º Z em Faro.", "[nome], residente na [morada]."),
        ("Ana Xarepe Costa, residente em Fontinha, Outeiro Novo, Faro, casada.", "[nome], residente em [morada], casada."),
        ("Ana Xarepe Costa, residente no Bairro da Xilreira, freguesia de Aldeia Nova.", "[nome], residente no [morada]."),
    ],
)
def test_numeros_colados_identificacao_e_moradas_saem(text: str, expected: str) -> None:
    assert atos_com_pessoas.clean(text)[0] == expected


def test_lista_de_pessoal_com_apelido_primeiro_e_nomes_estrangeiros() -> None:
    names = ["Xarepe, Ana", "Quintela, Rui", "Vorschnik, Zdravka", "Costa, Maria", "Oduyaxi, Temilola", "Faria, José"]
    result, _ = atos_com_pessoas.clean("Pessoal docente:\n\n" + "\n\n".join(names) + "\n\nFim da lista.")
    assert not any(part in result for name in names for part in name.split(", "))
    assert "Pessoal docente" in result and "Fim da lista." in result


def test_numa_lista_o_cargo_depois_do_nome_fica() -> None:
    lines = [f"{name}, Juíza de Direito;" for name in ("Ana Xarepe", "Rui Quintela", "Zulmira Costa", "Maria Xarepe", "José Faria", "Inês Costa")]
    assert atos_com_pessoas.clean("Júri:\n" + "\n".join(lines))[0].count("Juíza de Direito") == 6


@pytest.mark.parametrize(
    "text",
    [
        "Elaboração do Plano de Pormenor de Vale de Xarepe, em Faro.",
        "A sessão decorre na Escola Superior de Saúde Zulmira Xarepe e no Parque Natural da Serra Alta.",
        "Regulamento do Prémio Literário Zulmira Xarepe Quintela.",
        "O processo está disponível na Junta de Freguesia, sita na Rua Zulmira Xarepe, n.º 5, 1234-567 Aldeia Nova, telefone 212 345 678.",
        "Envie as sugestões para zulmira.xarepe@cm-exemplo.pt ou para o fax 212 345 679.",
        "Declaro que sou residente na Rua ___, n.º ___, em ___.",
        "Os contentores são propriedade da Entidade Gestora, que faz a alteração.",
        "Delegar na Vogal do Conselho Diretivo, Dr.ª Zulmira Xarepe Costa, a gestão do pessoal.",
        "4 de julho de 2009. - Pelo Diretor-Geral, a Chefe de Secção, Zulmira Xarepe. 201234567",
        "4 de julho de 2009. - A Vereadora das Fontes, Jardins e Miradouros, Zulmira Xarepe Costa, Arq.ta 300000007",
        "A proposta teve os votos a favor dos Vereadores Zulmira Xarepe, Rui Quintela e Ana Costa.",
        "O conselho delega competências no Diretor do DXZ, Prof. Rui Quintela Costa, e na Chefe do Departamento de Obras, Zulmira Xarepe Costa.",
        "O Externato Rui Quintela Costa e o Centro de Estudos Zulmira Xarepe recebem alunos na Sala de Leitura Ana Costa.",
        "A empresa Xarepe - Têxteis, Lda., pretende ampliar o prédio inscrito na matriz predial sob o artigo n.º 201.",
    ],
)
def test_nomes_de_coisas_contactos_de_servicos_e_titulares_ficam(text: str) -> None:
    assert atos_com_pessoas.clean(text)[0] == text


@pytest.mark.parametrize(
    "text",
    [
        "Nomeio Zulmira Xarepe Costa, Diretora do Departamento de Obras.",
        "Contactar zulmira.xarepe@gmail.com.",
        "Concede a uma enfermeira do quadro desta Maternidade Zulmira Xarepe Costa a licença pedida.",
        "4 de julho de 2009. - A Requerente, Zulmira Xarepe Costa.",
    ],
)
def test_quem_ainda_nao_exerce_ou_age_por_si_sai(text: str) -> None:
    assert "xarepe" not in atos_com_pessoas.clean(text)[0].lower()


def test_a_lista_de_predios_do_mesmo_dono_sai_inteira() -> None:
    text = (
        "Zulmira Xarepe Costa requereu a delimitação dos prédios descritos na Conservatória do Registo Predial, com os n.os 101/20010203, "
        "102/20010203 e 103/20010203 e inscritos na matriz predial da União de Freguesias de Fontinha e Outeiro Novo sob os artigos n.os "
        "201-rústico e 202-urbano, em 2015."
    )
    result = atos_com_pessoas.clean(text)[0]
    assert not any(number in result for number in ("101", "102", "103", "201-", "202", "rústico"))
    assert "Fontinha e Outeiro Novo" in result and result.endswith("em 2015.")


def test_o_posto_abreviado_com_o_numero_e_so_o_apelido() -> None:
    assert atos_com_pessoas.clean("Referente à promoção do 1 SAR ZZX 012345-Z, Quintela")[0] == "Referente à promoção do 1 SAR ZZX [número], [nome]"


def test_quem_delega_competencias_fica_mas_o_tecnico_sai() -> None:
    text = "Delegação de competências na Vogal, Dr.ª Zulmira Xarepe Costa. O assistente técnico, Rui Quintela Costa, deixa o serviço."
    result = atos_com_pessoas.clean(text)[0]
    assert "Zulmira Xarepe Costa" in result and "Rui Quintela" not in result


@pytest.mark.parametrize(
    "summary",
    [
        "Discussão pública sobre alteração ao lote 91, em Xilreira do Texugo, freguesia de Fontinha, Braga, em nome de Zulmira Xarepe Costa",
        "Discussão pública sobre alteração ao lote 91 na Encosta da Xilreira, freguesia de Fontinha, em nome de Zulmira Xarepe Costa",
        "Discussão pública sobre alteração aos lotes 91, 92 e 93 B, em Xilreira ou Texugal, freguesia de Fontinha",
    ],
)
def test_no_sumario_de_um_loteamento_o_sitio_do_lote_tambem_sai(summary: str) -> None:
    result = atos_com_pessoas.clean(summary, private_works=True)[0]
    assert not re.search(r"Xilreira|Texug|Xarepe|9[123]|\bB\b", result)
    assert "freguesia de Fontinha" in result


def test_o_segundo_artigo_da_matriz_tambem_sai() -> None:
    text = "Loteamento requerido por Zulmira Xarepe Costa, que incide sobre o prédio inscrito na matriz com o artigo urbano 501 e rústico 502, com 80 m2."
    result = atos_com_pessoas.clean(text)[0]
    assert "501" not in result and "502" not in result and "80 m2" in result


@pytest.mark.parametrize(
    "summary",
    [
        "Discussão pública das alterações do Lot-12/79",
        "Discussão pública - processo n.º 12L.79",
        "Aviso de discussão pública - processo n.º 1212/07 927/04",
        "Discussão pública sobre alteração aos lotes S1.2, S1.2 e S1.12, no Parque Industrial",
    ],
)
def test_os_numeros_de_processo_fora_do_comum_tambem_saem(summary: str) -> None:
    assert not re.search(r"12|79|04|S1", atos_com_pessoas.clean(summary, private_works=True)[0])


def test_uma_empreitada_em_lotes_nao_perde_nada() -> None:
    text = "Empreitada de pintura de bancos de jardim (2 LOTES)"
    assert atos_com_pessoas.clean(text, private_works=True)[0] == text


@pytest.mark.parametrize(
    "text",
    [
        "Autor da rectificação do anúncio: Rui Baltasar Faria (Presidente da Câmara)",
        "IDENTIFICAÇÃO DO AUTOR DO ANÚNCIO\nNome: Rui Baltasar Faria\nCargo: Presidente da Câmara Municipal",
        "Delegação de competências e pelouros\na) Dr. Rui Baltasar Faria, Vogal: Direção Financeira;",
        "As sugestões enviam-se para div-tecnica@mun-fontinha.pt ou regulamentonovo@aefontinha.pt.",
        "Artigo 43.º (Anterior artigo 41.º)",
        "Mestrado em Química (Erasmus Mundus)",
        "| Bombeiros | 291000000 |\n| Emergência | 112 |",
    ],
)
def test_quem_assina_anuncios_e_os_contactos_de_servicos_ficam(text: str) -> None:
    assert atos_com_pessoas.clean(text)[0] == text


def test_a_categoria_de_um_medico_nao_e_um_cargo() -> None:
    text = "Foram autorizadas as acumulações: Rui Baltasar Faria, Chefe de Serviço de Dermatologia, para dar aulas."
    assert "Faria" not in atos_com_pessoas.clean(text)[0]


def test_o_segundo_artigo_da_matriz_sai_tambem_com_o_tipo_entre_parenteses() -> None:
    text = "Loteamento requerido por Ana Costa, do prédio descrito na Conservatória sob o n.º 101, com os artigos 201 (urbano) e 502 (rústico)."
    assert "502" not in atos_com_pessoas.clean(text, private_works=True)[0]


def test_uma_lista_de_pessoal_reposicionado_nao_e_quem_exerce_o_cargo() -> None:
    text = "Lista nominativa:\nAna Baltasar Faria, chefe de secção, posicionada no escalão 9, índice 999."
    assert "Faria" not in atos_com_pessoas.clean(text)[0]


def test_o_numero_de_um_militar_retificado_sai_mesmo_sem_nome() -> None:
    act = "Retifica-se que onde se lê «{}» deve ler-se «{}». 1 de março de 2031. - {}, Rui Baltasar Faria."
    military = atos_com_pessoas.clean(act.format("99999901", "99999902", "O Chefe do Estado-Maior do Exército"))[0]
    assert "9999990" not in military
    other = act.format("99999901", "99999902", "O Presidente da Câmara Municipal")
    assert atos_com_pessoas.clean(other)[0] == other
