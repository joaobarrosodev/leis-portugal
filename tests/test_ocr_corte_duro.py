"""Segundo corte de nomes no OCR do Diário do Governo (`scripts/ocr/corte_duro.py`)."""

import sys
from pathlib import Path

import pytest


PASTA = Path(__file__).resolve().parents[1] / "scripts" / "ocr"
if not (PASTA / "corte_duro.py").exists():
    pytest.skip("scripts/ não está nesta cópia", allow_module_level=True)
sys.path.insert(0, str(PASTA))

import corte_duro  # noqa: E402


COMMON = "considerando adjudicada empreitada escola liceu rua decreto governo republica artigo professor licenca concedida ministro obras publicas"


@pytest.fixture(autouse=True)
def _known():
    corte_duro.init(
        {
            "common": set(COMMON.split()),
            "sure": {"ministerio", "camara"},
            "frequent": set(COMMON.split()),
            "both": {"leal", "pessoa"},
            "places": {"santarem", "vila real"},
            "holders": ["antónio oliveira salazar", "duarte pacheco"],
            "patrons": {"josé falcão"},
        }
    )


def _cut(text):
    return corte_duro.harden({"texto": text})["texto"]


def test_a_name_nobody_proves_public_goes_to_initials():
    text = _cut("Licença concedida ao professor Joaquim Xarepe, da escola de Santarém.")
    assert "Joaquim" not in text and "Xarepe" not in text
    assert "da escola de Santarém" in text


def test_a_surname_left_beside_initials_goes_too():
    assert "Xarepe" not in _cut("Licença concedida a J... Xarepe, professor.")
    assert "Leal" not in _cut("Licença concedida a João Leal, professor.")


def test_the_patron_of_a_school_and_who_signs_stay():
    text = "O liceu de José Falcão. — O Ministro das Obras Públicas, Duarte Pacheco."
    assert _cut(text) == text


def test_the_act_says_how_many_cuts_it_had():
    assert corte_duro.harden({"texto": "Decreto do governo."})["cortes_duros"] == 0
    assert corte_duro.harden({"texto": "Licença concedida a Joaquim Xarepe."})["cortes_duros"] == 1


def test_new_cuts_count_for_the_warning_and_the_overcut_summary_is_dropped() -> None:
    act = {"id": "x", "texto": "Licença concedida a Joaquim Xarepe.", "cortes": 2, "sumario_limpo": "a mais"}
    done = corte_duro.harden(act)
    assert done["cortes"] == 3
    assert "sumario_limpo" not in done
