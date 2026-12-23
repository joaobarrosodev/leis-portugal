"""O que faz um ato do Jornal Oficial dos Açores ficar por rever (nomes inventados)."""

from __future__ import annotations

import pytest

from leis_portugal.services import anonimizacao
from leis_portugal.services.joacores_nomes import joined, known_holders, private_only, scan


@pytest.fixture(autouse=True)
def _apelidos(monkeypatch):
    monkeypatch.setattr(anonimizacao, "SURNAMES", {"Silva", "Pereira", "Costa"})


def _kinds(text: str) -> list[tuple[str, str]]:
    return [(finding.kind, finding.value) for finding in scan(text, [])[0]]


def test_quem_assina_no_cargo_nao_e_particular():
    text = "Aprovada em Conselho, Horta, 2 de Maio de 1997. - O Presidente do Governo, António Silva Pereira."
    findings, holders = scan(text, [])
    assert findings == []
    assert holders == {"antónio silva pereira"}


def test_a_quem_o_governo_da_alguma_coisa_e_particular():
    text = "O Governo Regional resolve conceder a António Silva Pereira um subsídio de 100 contos."
    assert _kinds(text) == [("nome", "António Silva Pereira")]


def test_escola_rua_e_empresa_nao_sao_particulares():
    assert _kinds("Obras na Escola Secundária António Silva Pereira e na Rua Manuel Silva.") == []
    assert _kinds("Adjudicar a empreitada à firma António Silva & Filhos, Lda.") == []


def test_contactos_so_os_das_pessoas():
    assert _kinds("Informações: geral@azores.gov.pt, telefone 295 000 000.") == []
    assert _kinds("Contacto: alguem@gmail.com") == [("email", "alguem@gmail.com")]
    assert _kinds("NIF 212 345 678 e NIPC 512 345 678") == [("nif", "212 345 678")]


def test_titular_conhecido_em_tres_atos():
    findings, _ = scan("Delegar em António Silva Pereira os poderes. Conceder a Manuel Costa Silva um prazo.", [])
    holders = known_holders([{"antónio silva pereira"}] * 3 + [{"manuel costa silva"}])
    assert {finding.value for finding in private_only(findings, holders)} == {"Manuel Costa Silva"}


def test_nome_colado_a_morada_numa_tabela():
    assert _kinds("Rústico - 2 Maria Costa Silva Rua Direita, n.º 14 9500-181 Ponta Delgada") == [("nome", "Maria Costa Silva")]


def test_presidente_de_associacao_e_particular():
    assert _kinds("Pelo sindicato, o Presidente da Direcção, António Silva Pereira.") == [("nome", "António Silva Pereira")]
    assert _kinds("O Presidente da Câmara Municipal, António Silva Pereira.") == []


def test_dono_de_um_predio_e_particular_sem_nenhum_nome_nas_listas():
    assert _kinds("O moinho de vento propriedade de Zulmo Xarepe, situado na vila.") == [("nome", "Zulmo Xarepe")]
    assert _kinds("O prédio confronta a norte com Zulmo Xarepe e a sul com Caminho Velho.") == [("nome", "Zulmo Xarepe")]


def test_nome_sem_apelido_conhecido():
    assert _kinds("Conceder a António Xarepe do Zambujo um prazo.") == [("nome", "António Xarepe do Zambujo")]
    assert _kinds("Portaria de 30 de Março\n\nConsiderando que são BENS NÃO DURADOUROS.") == []


def test_nome_partido_no_fim_da_linha():
    assert joined("Conceder a Antó-\nnio Sil-\n va Pereira") == "Conceder a António Silva Pereira"
    assert joined("Angra -\nHorta") == "Angra -\nHorta"


def test_quem_assina_pelo_sindicato_nao_tem_o_cargo_do_governante():
    text = "O Presidente do Governo Regional, Manuel Costa Silva. - Pela Associação Sindical: António Silva Pereira, mandatário."
    assert _kinds(text) == [("nome", "António Silva Pereira")]


def test_dados_pessoais_de_quem_tem_cargo():
    assert [kind for kind, _ in _kinds("O Presidente do Governo, António Silva Pereira, titular do bilhete de identidade")] == [
        "identificacao"
    ]
    assert [kind for kind, _ in _kinds("Atribui ao Secretário Regional, Dr. António Silva Pereira, a habitação sita na Rua Nova.")] == [
        "residencia"
    ]


def test_casa_atribuida_a_alguem():
    assert ("residencia" in [kind for kind, _ in _kinds("Atribuir ao Licenciado Zulmo Xarepe o apartamento T2, 3.º Esquerdo.")]) is True
    assert _kinds("Atribuir à Câmara Municipal da Horta uma habitação para a escola.") == []
