"""O que faz um ato do Jornal Oficial dos Açores ficar por rever (nomes inventados)."""

from __future__ import annotations

import pytest

from leis_portugal.services import anonimizacao
from leis_portugal.services import joacores_nomes as nomes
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
    # A regra comum («sita na…») e a do Jornal Oficial apanham a mesma casa: conta o tipo, não as vezes.
    assert {kind for kind, _ in _kinds("Atribui ao Secretário Regional, Dr. António Silva Pereira, a habitação sita na Rua Nova.")} == {
        "residencia"
    }


def test_casa_atribuida_a_alguem():
    assert ("residencia" in [kind for kind, _ in _kinds("Atribuir ao Licenciado Zulmo Xarepe o apartamento T2, 3.º Esquerdo.")]) is True
    assert _kinds("Atribuir à Câmara Municipal da Horta uma habitação para a escola.") == []


HOLDERS = {"fulgêncio xarepe ventura"}


def _clean(text: str, known: set[tuple[str, str]] = frozenset()) -> str | None:
    return nomes.clean(text, lambda _: [], HOLDERS, set(known))[0]


def test_limpeza_corta_o_particular_e_deixa_quem_assina():
    text = (
        "O Governo resolve ceder a António Silva Pereira, casado, residente na Rua do Zambujo, n.º 9, um lote de terreno.\n"
        "O Presidente do Governo Regional, Fulgêncio Xarepe Ventura."
    )
    # Os pares conhecidos vêm dos atos já prontos, que trazem quem assina. Sem eles, o resultado dependia de outro teste
    # ter carregado antes as listas de nomes.
    clean = _clean(text, {("fulgêncio", "xarepe"), ("xarepe", "ventura")})
    assert "A... S... P..." in clean
    assert "Silva" not in clean and "Zambujo" not in clean
    assert "Fulgêncio Xarepe Ventura" in clean


def test_limpeza_corta_o_nome_que_o_ocr_estragou():
    clean = _clean("É atribuído um subsídio a Zulrno Silva Costa, da Vila Franca.", {("vila", "franca")})
    assert "Silva" not in clean and "Costa" not in clean
    assert "Vila Franca" in clean


def test_limpeza_corta_o_apelido_em_maiusculas_ao_lado_das_iniciais():
    clean = _clean("DR. J... H... DE COSTA e M... Silva Pereira.")
    assert not {"COSTA", "Silva", "Pereira"} & set(clean.replace(".", " ").split())


def test_limpeza_corta_o_vizinho_com_o_apelido_em_minusculas():
    clean = _clean("Prédio de António Silva Pereira, a confrontar: Norte – Estrada Regional; Sul – António rocha Zambujo.")
    assert "Zambujo" not in clean and "Estrada Regional" in clean


def test_limpeza_corta_a_casa():
    clean = _clean("Vende-se a António Silva Pereira a moradia sita à Rua do Zambujo, n.º 9.")
    assert "Zambujo" not in clean


@pytest.mark.parametrize(
    "text",
    [
        "Titulares inscritos na matriz: António Silva Pereira.",
        "António Silva Pereira, 12 Zambujo Street, Lawrence.",
        "Lote 1: J o ã o X arepe; lote 2: M aria X arepe; lote 3: R ui Z ambujo.",
    ],
)
def test_mapas_de_proprietarios_e_letras_espacadas_ficam_retidos(text: str):
    assert _clean(text) is None


def test_curriculo_nao_se_limpa():
    assert _clean("Nomeia António Silva Pereira.\nEstado civil: solteiro\nLicenciado em Engenharia.") is None


def test_titulares_so_com_o_nome_completo():
    assert nomes.exact_holders({"fulgêncio xarepe ventura": 5, "fulgêncio xarepe": 9, "zulmo do xarepe": 2}) == HOLDERS
