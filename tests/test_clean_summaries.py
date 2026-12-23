"""Sumários sem dados de particulares: a recolha não volta a pôr o que se cortou. Os nomes são inventados."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from conftest import record_dict
from leis_portugal.domain.record import LegalRecord
from leis_portugal.errors import StorageError
from leis_portugal.infrastructure.clean_summaries import (
    CLEAN_NOTE,
    CLEAN_SUMMARIES_FILE,
    apply_clean_summary,
    load_clean_summaries,
    removed_data,
)
from leis_portugal.infrastructure.repository import Acervo


ID = "pt:dre:304721:por"
SERVIDO = "Atribui a Zulmo Xarepe e Fulgêncio Xarepe Ventura a casa sita na Rua Inventada, n.º 7, na Horta. \0"
LIMPO = "Atribui a [nome] a casa [morada], na Horta."
TEXTO = "# Resolução n.º 1/82\n\nÉ atribuída a ZULMO  XAREPE e a Fulgêncio Xarepe\nVentura a casa sita na Rua Inventada, n.º 7.\n"


def _record() -> LegalRecord:
    return LegalRecord.from_dict(record_dict(ID, summary=SERVIDO, identifiers={"dre": "304721", "internal": ID}))


def _lista(root: Path, *entries: dict) -> None:
    (root / "reports").mkdir(exist_ok=True)
    (root / CLEAN_SUMMARIES_FILE).write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in entries), encoding="utf-8")


def test_a_recolha_grava_o_sumario_limpo_e_tira_o_mesmo_do_texto(repo_root: Path):
    _lista(repo_root, {"id": ID, "sumario": LIMPO})
    acervo = Acervo(repo_root)
    path = acervo.save(_record(), TEXTO).path
    record, body = acervo.read(path)
    assert record.summary == LIMPO
    assert body.strip() == "# Resolução n.º 1/82\n\nÉ atribuída a [nome] e a [nome] a casa [morada]."
    assert record.notes.count(CLEAN_NOTE) == 1

    # A fonte continua a servir os nomes: uma nova recolha não muda nada, e uma gravação direta também não.
    assert acervo.save(_record(), TEXTO).action == "unchanged"
    assert acervo.write(*acervo.read(path), path) is False


def test_write_limpa_um_registo_que_ja_estava_gravado(repo_root: Path):
    path = Acervo(repo_root).save(_record(), TEXTO).path
    assert "Xarepe" in path.read_text(encoding="utf-8")
    _lista(repo_root, {"id": ID, "sumario": LIMPO})
    acervo = Acervo(repo_root)
    assert acervo.write(*acervo.read(path), path)
    assert "xarepe" not in path.read_text(encoding="utf-8").lower()


def test_o_nome_por_inteiro_tambem_sai_do_texto(repo_root: Path):
    _lista(repo_root, {"id": ID, "sumario": LIMPO})
    acervo = Acervo(repo_root)
    texto = "# Resolução n.º 1/82\n\nZulmo António da Silva Xarepe Ventura, técnico, cessa funções. O Diretor, António Silva Pereira.\n"
    body = acervo.read(acervo.save(_record(), texto).path)[1]
    assert body.strip().endswith("[nome], técnico, cessa funções. O Diretor, António Silva Pereira.")


def test_o_nome_sem_acentos_no_sumario_sai_do_texto_que_os_tem():
    record = _record()
    record.summary = "Nomeia Fulgencio Xarepe e o Dr. Zulmo Ventura."
    body = apply_clean_summary(record, "O Dr. Fulgêncio Xarepe Dr. Zulmo Ventura\n\nHorta", {ID: "Nomeia [nome] e o Dr. [nome]."})
    assert body == "O Dr. [nome] Dr. [nome]\n\nHorta"


def test_um_registo_fora_da_lista_fica_como_esta(repo_root: Path):
    _lista(repo_root, {"id": "pt:dre:1:por", "sumario": LIMPO})
    acervo = Acervo(repo_root)
    record, _ = acervo.read(acervo.save(_record(), TEXTO).path)
    assert "Zulmo Xarepe" in record.summary and CLEAN_NOTE not in record.notes


def test_se_a_fonte_mudar_o_sumario_fica_o_limpo(repo_root: Path):
    assert removed_data("Outro sumário de Zulmo Xarepe.", LIMPO) == []
    assert removed_data(LIMPO, LIMPO) == []
    _lista(repo_root, {"id": ID, "sumario": LIMPO})
    record = _record()
    record.summary = "Outro sumário de Zulmo Xarepe."
    acervo = Acervo(repo_root)
    assert acervo.read(acervo.save(record, TEXTO).path)[0].summary == LIMPO


@pytest.mark.parametrize("entry", [{"id": ID}, {"id": ID, "sumario": "Sem marca nenhuma."}, {"sumario": LIMPO}])
def test_uma_linha_mal_formada_e_um_erro(repo_root: Path, entry: dict):
    _lista(repo_root, entry)
    with pytest.raises(StorageError):
        load_clean_summaries(repo_root)


def test_um_id_repetido_e_um_erro(repo_root: Path):
    _lista(repo_root, {"id": ID, "sumario": LIMPO}, {"id": ID, "sumario": LIMPO})
    with pytest.raises(StorageError):
        load_clean_summaries(repo_root)


def test_a_lista_do_repositorio_carrega():
    root = Path(__file__).resolve().parents[1]
    if (root / CLEAN_SUMMARIES_FILE).exists():
        assert load_clean_summaries(root)
