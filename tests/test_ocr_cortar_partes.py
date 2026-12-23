"""Separação de nomes no OCR do Diário do Governo (`scripts/ocr/cortar_partes.py`)."""

import sys
from pathlib import Path

import pytest

from leis_portugal.services.joacores_nomes import Finding


PASTA = Path(__file__).resolve().parents[1] / "scripts" / "ocr"
if not (PASTA / "cortar_partes.py").exists():
    pytest.skip("scripts/ não está nesta cópia", allow_module_level=True)
sys.path.insert(0, str(PASTA))

import cortar_partes  # noqa: E402


def _names(*values):
    return [Finding("nome", value, 0, len(value)) for value in values]


def test_a_common_name_is_not_taken_for_a_minister_of_another_act():
    holders = {"antónio oliveira salazar", "duarte pacheco"}
    kept = cortar_partes._private(_names("António Oliveira", "Duarte Pacheco"), holders, set())
    assert [finding.value for finding in kept] == ["António Oliveira"]


def test_a_common_name_of_who_signs_this_act_is_public():
    assert not cortar_partes._private(_names("António Oliveira"), set(), {"antónio oliveira salazar"})


def test_smudges_go_and_words_stay():
    text = "Publique-se.\n\nSSSSSSSSSSSUSSSSOE!"
    assert cortar_partes._SMUDGE.sub("", text).strip() == "Publique-se."
    assert cortar_partes._SMUDGE.sub("", "Estabelecimentos\n10000000$00") == "Estabelecimentos\n10000000$00"


def test_the_second_pass_finds_a_contractor_and_leaves_places_and_signatures():
    def left(text):
        return [finding.value for finding in cortar_partes._leftovers(text, [])]

    assert left("Considerando que foi adjudicada a João da Costa a empreitada") == ["João da Costa"]
    assert left("transferência do escrivão do terceiro ofício, Honório de Almeida Soares") == ["Honório de Almeida Soares"]
    assert not left("com sede em Lourenço Marques e no Liceu de José Falcão")
    assert not left("Pública, 5 de Maio de 1944. — O Chete da Repartição, João de Brito Amorim.")
