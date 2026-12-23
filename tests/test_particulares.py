"""Cortes de dados de particulares por tipo de ato. Todos os nomes, números e moradas são inventados."""

from __future__ import annotations

from pathlib import Path

from conftest import record_dict
from leis_portugal.domain.record import LegalRecord
from leis_portugal.infrastructure.particulares import limpar, repor_cortes
from leis_portugal.infrastructure.repository import CUTS_KEPT_WARNING, Acervo


NOMES = {"zulmira", "fulgêncio", "jorge"}
ID = "pt:dre:304721:por"
INDULTO = (
    "A pena residual de prisão aplicada a Zulmira Xarepe Ventura, de 41 anos de idade, no processo n.º 999/01.2ABCDE do 1.º Juízo "
    "Criminal do Tribunal Judicial da Comarca de Santa Maria da Feira é reduzida, por indulto, em um ano.\n\n"
    "Assinado em 22 de Dezembro de 1999.\n\nPublique-se.\n\nO Presidente da República, JORGE INVENTADO."
)


def test_indulto_corta_o_nome_e_o_processo_e_deixa_o_resto():
    texto = limpar(INDULTO, "indulto", NOMES).texto
    assert "aplicada a [nome], de 41 anos de idade, no processo n.º [número] do 1.º Juízo" in texto
    assert "Comarca de Santa Maria da Feira" in texto
    assert texto.endswith("O Presidente da República, JORGE INVENTADO.")


def test_indulto_sem_nome_fica_por_rever():
    resultado = limpar("Decreto indultando vários réus constantes da relação anexa", "indulto", NOMES)
    assert resultado.por_rever and not resultado.cortes


def test_edital_corta_nome_profissional_cedula_e_domicilio():
    texto = limpar(
        "Jorge Inventado, Presidente do Conselho de Deontologia, faz saber que foi aplicada ao Sr. Dr. Fulgêncio Xarepe, que também "
        "usa o nome profissional de Fulgêncio X. Ventura, portador da cédula profissional n.º 99999L, com último domicílio profissional "
        "conhecido na Av. D. Inventada, n.º 7, 2.º Dt.º, em Lisboa, a pena disciplinar de multa, no processo disciplinar n.º 1/2000-L/D.\n\n"
        "1 de março de 2004. - O Presidente do Conselho de Deontologia, Jorge Inventado.",
        "inscricao",
        NOMES,
    ).texto
    assert "Xarepe" not in texto and "Ventura" not in texto and "99999" not in texto and "Inventada" not in texto and "1/2000" not in texto
    assert texto.startswith("Jorge Inventado, Presidente") and texto.endswith("Jorge Inventado.")
    assert "[morada], a pena disciplinar de multa" in texto


def test_repor_cortes_tira_o_que_a_fonte_volta_a_servir():
    limpo = "# Ato\n\nFoi vítima [nome], de Lisboa.\n\nOutra linha."
    servido = "# Ato\n\nFoi vítima Zulmira Xarepe, de Lisboa.\n\nOutra linha, agora com Zulmira Xarepe."
    assert repor_cortes(servido, limpo) == "# Ato\n\nFoi vítima [nome], de Lisboa.\n\nOutra linha, agora com [nome]."


def test_repor_cortes_sem_a_linha_certa_nao_adivinha():
    assert repor_cortes("Texto novo com Zulmira Xarepe.", "Foi vítima [nome].") is None
    assert repor_cortes("Texto novo.", "Texto sem cortes.") == "Texto novo."


def test_repor_cortes_aceita_um_texto_com_mais_cortes():
    mais = "Foi vítima [nome], residente na [morada]."
    assert repor_cortes(mais, "Foi vítima [nome], residente na Rua Inventada, 7.") == mais


def _record() -> LegalRecord:
    return LegalRecord.from_dict(record_dict(ID, identifiers={"dre": "304721", "internal": ID}))


def test_nova_recolha_nao_volta_a_por_o_nome(repo_root: Path):
    acervo = Acervo(repo_root)
    path = acervo.save(_record(), "# Ato\n\nFoi vítima [nome], de Lisboa.\n").path
    acervo.save(_record(), "# Ato\n\nFoi vítima Zulmira Xarepe, de Lisboa.\n\nUma linha nova.\n")
    texto = path.read_text(encoding="utf-8")
    assert "Xarepe" not in texto and "Uma linha nova." in texto


def test_se_os_cortes_nao_encaixam_fica_o_texto_anterior_e_um_aviso(repo_root: Path):
    acervo = Acervo(repo_root)
    path = acervo.save(_record(), "# Ato\n\nFoi vítima [nome], de Lisboa.\n").path
    resultado = acervo.save(_record(), "# Ato\n\nRedação diferente, com Zulmira Xarepe.\n")
    assert "Xarepe" not in path.read_text(encoding="utf-8")
    assert CUTS_KEPT_WARNING in resultado.warnings


def test_nova_recolha_nao_repoe_o_nome_no_titulo_nem_nos_rotulos(repo_root: Path):
    def record(nome: str) -> LegalRecord:
        relation = {"type": "amends", "target": "pt:dre:1", "label": f"Contrato com {nome}, professora"}
        dados = record_dict(ID, title=f"Contrato com {nome}, professora", summary=f"Nomeia {nome}, professora", relationships=[relation])
        return LegalRecord.from_dict(dados)

    acervo = Acervo(repo_root)
    path = acervo.save(record("[nome]"), "# Ato\n\nNomeia [nome], professora.\n").path
    acervo.save(record("Zulmira Xarepe"), "# Ato\n\nNomeia Zulmira Xarepe, professora.\n")
    assert "Xarepe" not in path.read_text(encoding="utf-8")


def test_novo_historico_nao_repoe_o_nome(repo_root: Path):
    acervo = Acervo(repo_root)
    path = acervo.save(_record(), "# Ato\n\nTexto.\n").path

    def historico(texto: str) -> dict:
        return {"id": ID, "versions": [], "fragments": {"1": {"heading": "Ato", "markdown": texto}}}

    acervo.write_history(path, historico("Nomeia [nome], professora."))
    acervo.write_history(path, historico("Nomeia Zulmira Xarepe, professora."))
    assert "Xarepe" not in acervo.history_path(path).read_text(encoding="utf-8")


def test_uma_nota_curricular_cortada_inteira_nao_volta():
    assert repor_cortes("Nomeia.\n\nNasceu em 1970 e estudou.\n", "Nomeia.\n\n[…]\n") is None


def test_repor_cortes_em_linhas_iguais_fora_das_marcas():
    servido = "Zulmira Xarepe, vogal.\nBelmiro Quintela, vogal.\na) Um critério\n\nO Presidente, Zulmira Xarepe."
    limpo = "[nome], vogal.\n[nome], vogal.\na) Um critério\n\nO Presidente, Zulmira Xarepe."
    assert repor_cortes(servido, limpo) == limpo


def test_repor_cortes_procura_a_partir_do_sitio_onde_vai():
    servido = "a) Um critério\nJúri:\na) Zulmira Xarepe"
    assert repor_cortes(servido, "a) Um critério\nJúri:\na) [nome]") == "a) Um critério\nJúri:\na) [nome]"


def test_um_corte_maior_por_cima_de_outro_fica():
    assert repor_cortes("Nomeia.\n\n[…]\n", "Nomeia.\n\nNasceu a [data] e estudou.\n") == "Nomeia.\n\n[…]\n"
