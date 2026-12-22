"""O que faz um ato do Jornal Oficial dos Açores ficar por rever (nomes inventados)."""

from __future__ import annotations

import pytest

from leis_portugal.services import anonimizacao
from leis_portugal.services.joacores_nomes import known_holders, private_only, scan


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
