"""Corte dos dados de particulares no OCR do Diário do Governo (`scripts/ocr/cortar_nomes.py`). Os nomes são inventados."""

import json
import sys
from pathlib import Path

import pytest


PASTA = Path(__file__).resolve().parents[1] / "scripts" / "ocr"
if not (PASTA / "cortar_nomes.py").exists():
    pytest.skip("scripts/ não está nesta cópia", allow_module_level=True)
sys.path.insert(0, str(PASTA))

import aplicar_lidos  # noqa: E402
import cortar_nomes  # noqa: E402


PUBLIC = cortar_nomes.Public(["antónio oliveira salazar", "duarte pacheco"])
WORDS = {"obras", "contrato", "decreto", "ministro", "construção"}


def _cut(text, *names, values=()):
    return cortar_nomes.cut_text(text, list(names), list(values), WORDS, PUBLIC)[0]


def test_only_the_name_goes_and_the_act_stays():
    text = "Considerando que foi adjudicada a Joaquim Xarepe a construção de uma ponte, pela importância de 10.000$."
    assert _cut(text, "Joaquim Xarepe") == text.replace("Joaquim Xarepe", "J... X...")


def test_a_name_broken_by_the_line_and_the_surname_alone_also_go():
    text = "requereu Joaquim Xa-\nrepe; considerando que o referido Xarepe provou"
    assert "arepe" not in _cut(text, "Joaquim Xarepe") and "repe;" not in _cut(text, "Joaquim Xarepe")


def test_where_the_person_lives_goes_with_the_name():
    clean = _cut("concedida a Joaquim Xarepe, residente em Alguidares, a licença", "Joaquim Xarepe")
    assert "Alguidares" not in clean and clean.endswith("a licença")


def test_the_place_right_after_the_name_goes_but_the_institution_stays():
    assert (
        _cut("é recorrente Joaquim Xarepe, de S. Pedro- da Tôrre, e recorrido", "Joaquim Xarepe")
        == "é recorrente J... X..., de ..., e recorrido"
    )
    text = "Joaquim Xarepe, da Escola Naval, requereu"
    assert _cut(text, "Joaquim Xarepe").endswith(", da Escola Naval, requereu")


def test_the_next_act_glued_to_the_signature_is_not_part_of_it():
    text = (
        "Paços do Govêrno da República, em 10 de Maio de 1912.== Manuel de Arriaga = Silvestre Falcão. o ,\n\n"
        "Sendo-me presente a consulta acêrca do recurso em que é recorrente Joaquim Xarepe, de S. Pedro- da Tôrre, de que foi relator o vogal."
    )
    assert "Xarepe" not in "".join(match[0] for match in cortar_nomes.partes._SIGNATURE.finditer(text))
    assert "J... X..." in _cut(text, "Joaquim Xarepe")


def test_a_rule_about_residents_is_not_cut():
    text = "Os portugueses residentes na Conchinchina têm direito a transporte." + " " * 5
    assert _cut(text + "x" * 300 + " Joaquim Xarepe", "Joaquim Xarepe").startswith(text)


def test_who_signs_and_the_name_of_a_school_stay():
    text = "a Escola de Joaquim Xarepe foi criada. Ministério do Interior, 3 de Maio de 1935. — O Director Geral, Joaquim Xarepe."
    assert _cut(text, "Joaquim Xarepe") == text


@pytest.mark.parametrize(
    "text",
    [
        "em que é recorrente Joaquim Xarepe, escrivão",
        "adjudicadas a J. Xarepe Antunes as obras",
        "a professora Joaquina Xarepe Antunes é para ambos os sexos",
        "prédio pertencente a Manuel Antunes, inscrito na matriz",
    ],
)
def test_the_word_before_tells_a_private_person(text):
    assert cortar_nomes._titled(text, PUBLIC, set())


def test_an_institution_after_the_same_word_is_not_a_person():
    assert not cortar_nomes._titled("um professor do Liceu Antunes de Xarepe", PUBLIC, set())
    assert not cortar_nomes._titled("nomeado Sub-Secretário de Estado o Dr.", PUBLIC, set())


def test_a_common_name_is_not_the_minister_with_a_longer_one():
    assert "antónio oliveira" in PUBLIC and not PUBLIC.exactly("antónio oliveira")


def test_a_summary_with_a_person_goes_to_the_list_with_a_mark(tmp_path):
    (tmp_path / "reports").mkdir()
    acts = [{"id": "pt:dre:1:por", "sumario_limpo": "Concede a J... X... da A... uma licença"}, {"id": "pt:dre:2:por"}]
    assert aplicar_lidos.add_summaries(tmp_path, acts) == 1
    line = json.loads((tmp_path / "reports" / "sumarios-sem-particulares.jsonl").read_text(encoding="utf-8"))
    assert line == {"id": "pt:dre:1:por", "sumario": "Concede a [nome] uma licença"}
    assert aplicar_lidos.add_summaries(tmp_path, acts) == 0


def _lists(text):
    return cortar_nomes._in_lists(text, PUBLIC, set())


def test_in_a_list_the_end_of_a_surname_is_not_the_s_of_a_saint():
    # «Tavares. Joaquim»: o «s.» do fim do apelido não faz de Joaquim uma terra («S. Joaquim»).
    assert _lists("Segundos oficiais: Manuel Xarepe Tavares. Joaquim Xarepe Antunes. Servente.") == [
        "Manuel Xarepe Tavares",
        "Joaquim Xarepe Antunes",
    ]


def test_a_first_name_out_of_the_list_still_counts_with_two_surnames():
    assert _lists("e a segunda a D: Xarepina Figueiredo de Miranda. A renda") == ["Xarepina Figueiredo de Miranda"]


def test_schools_kings_and_who_governs_stay_in_the_lists():
    assert not _lists("professor da Escola Industrial de Joaquim Xarepe")
    assert not _lists("no reinado de D. Pedro II e de D. Manuel II")
    assert not _lists("nomear Presidente o cidadão Duarte Pachecu")


def test_a_different_last_name_is_not_the_minister_badly_read():
    public = cortar_nomes.Public(["manuel rodrigues júnior"])
    assert cortar_nomes._known("manuel rodrigues júnlor", public) and not cortar_nomes._known("manuel rodrigues xarepe", public)


def test_inside_the_signature_only_who_does_not_sign_is_cut():
    text = "Paços do Govêrno da República, em 10 de Maio de 1912. == Silvestre Xarepe == Joaquim Xarepe Antunes, nomeado ajudante do pôsto."
    clean = cortar_nomes.cut_text(text, ["Joaquim Xarepe Antunes"], [], WORDS, PUBLIC, True)[0]
    assert "Silvestre Xarepe" in clean and "Joaquim" not in clean


def test_a_name_confirmed_by_a_reader_goes_everywhere():
    text = "a Escola de Joaquim Xarepe foi criada. Ministério do Interior, 3 de Maio de 1935. — O Director Geral, Joaquim Xarepe."
    assert "Xarepe" not in cortar_nomes.cut_text(text, [], [], WORDS, PUBLIC, True, ("Joaquim Xarepe",))[0]


def test_a_title_identifies_a_person_but_a_street_or_a_historic_figure_stays():
    text = "legado pelo Visconde de Xarepões, na Rua do Conde de Xarepinho, segundo o Marquês de Pombal"
    assert cortar_nomes._nobles(text) == ["Visconde de Xarepões"]


def test_the_address_next_to_a_person_is_cut():
    text = "autorizado Joaquim Xarepe Antunes, com loja na Rua do Alecrim, 14, 2.º, em Lisboa."
    clean = cortar_nomes.cut_text(text, ["Joaquim Xarepe Antunes"], [], WORDS, PUBLIC, True)[0]
    assert "Alecrim" not in clean and "Lisboa" in clean


def test_a_teacher_between_dashes_does_not_sign():
    text = "— Joaquim Xarepe Antunes, professor da escola de Alguidares — concedida licença de trinta dias."
    assert "Xarepe" not in cortar_nomes.cut_text(text, ["Joaquim Xarepe Antunes"], [], WORDS, PUBLIC, True)[0]


def _broken(text):
    return cortar_nomes._broken(text, PUBLIC, set(), WORDS)


def test_names_split_or_misread_by_the_ocr_are_found():
    assert _broken("foi nomeado Joaquim. dos Santos para o lugar") == ["Joaquim. dos Santos"]
    assert _broken("a importância devida a Josó Coelho pelos serviços") == ["Josó Coelho"]


def test_a_name_left_alone_between_initials_is_found():
    assert _broken("os seguintes: A... B..., Xarepino Alguidar, C... D..., E... F...") == ["Xarepino Alguidar"]


def test_ministers_and_places_misread_by_the_ocr_stay():
    assert not _broken("Paços do Govêrno da República, 3 de Maio de 1924. — Duarte Pacheco — Josó Coelho — Joaguim Pereira.")
    assert not _broken("com sede na circunscrição da Maganja da Costa")


def test_who_is_named_or_dismissed_is_found_even_next_to_a_signature():
    text = "O Ministro, António Macieira. Xarepina Rozeira, professora da escola mista — licença. Pagos foros a J. J. Xarepe Martins."
    assert cortar_nomes._told_about(text, PUBLIC) == ["Xarepina Rozeira", "J. J. Xarepe Martins"]


def test_ranks_places_and_offices_are_not_people():
    assert not cortar_nomes._told_about("juiz em Vila Viçosa — transferido; Brigada Sargento ajudante; J. J. Martins & C.ª", PUBLIC)


def test_the_parish_of_a_home_goes_too():
    text = "pertencem a J... X..., residente no ..., freguesia de Alguidares de Baixo, concelho de Xarepa, filha de"
    assert cortar_nomes._hide_home(text) == "pertencem a J... X..., residente no ..., filha de"
    assert cortar_nomes._hide_home("terreno na freguesia de Alguidares ...") == "terreno na freguesia de Alguidares ..."
