"""Segunda passagem nas traduções da UE: só fica o nome que se prova público. Todos os nomes de pessoas são inventados."""

from __future__ import annotations

from pathlib import Path

import pytest

from leis_portugal.services import anonimizacao_tjue as limpeza
from leis_portugal.services import nomes_publicos_ue as publicos


CONFIG = Path(__file__).resolve().parents[1] / "config"
WORDS = "processo acórdão demandante professor comissão juiz advogado residente sociedade recorrente segundo relatório tribunal contra".split()


@pytest.fixture
def public() -> publicos.PublicNames:
    lexicon = limpeza.Lexicon({word: 5000 for word in WORDS}, {"Maria", "Otokar"})
    lexicon.add_officers({("lenaertsen", "K"): 9, ("kokottin", "J"): 9, ("mengozzo", "P"): 9})
    lexicon.add_person("61990CJ0010", "Hans Zoetervlam")
    lexicon.add_person("61990CJ0011", "Hans Lagoverde")
    return publicos.PublicNames(lexicon, {"Euratom", "Jean Monnet", "Lagoverde"}, {"Vilalonga", "Pontalva", "Ribamar"}, {word: 50 for word in ("campo", "dado", "zoetervlam", *WORDS)})


@pytest.mark.parametrize(
    ("text", "gone"),
    [
        ("No processo 12/80, Quintavella, Recueil 1980", "Quintavella"),
        ("segundo o relatório Vossbergh", "Vossbergh"),
        ("o professor A... Zoetervlam, assistido", "Zoetervlam"),  # apelido que também é palavra, depois de uma inicial cortada
        ("a demandante Otokar Campo, e", "Campo"),  # idem, depois de um nome próprio
        ("entre X... Y..., J. M. Dado, e outros", "Dado"),  # idem, depois de duas iniciais
        ("(despacho de 22 de junho, Kokottin/Comissão, C-1/03)", "Kokottin"),  # apelido de um juiz a dar nome a um processo
        ("o recorrente Kokottin, residente", "Kokottin"),
        ("sob a presidência do Sr. Campo, então diretor", "Campo"),  # idem, depois de um tratamento
        ("o senhor Campo está disposto", "Campo"),
        ("a testemunha Campo afirmou", "Campo"),
        ("o grossista aprovado Campo, em Pontalva", "Campo"),
        ("no processo principal, M. Dado, agente", "Dado"),
        ("o caso Zoetervlam não foi provado", "Zoetervlam"),  # apelido raro como palavra: só passa se estiver na lista revista
        ("no processo 12/75, Campo, o Tribunal", "Campo"),  # o nome de um processo citado
        ("(processo C‑12/95 P, Campo, já referido)", "Campo"),
        ("em Campo v Quintavella [1964] A. C. 40", "Campo"),
        ("no acórdão Dado o Tribunal decidiu", "Dado"),
        ("a demandante A... Lagoverde, residente", "Lagoverde"),  # apelido que está na lista revista, depois de uma inicial cortada
        ("o gerente Otokar Lagoverde nomeou", "Lagoverde"),  # e depois de um cargo e de um nome próprio
        ("a demandante A... Lagoverde del Campo, residente", "Campo"),
        ("ouvido o advogado-geral, Quintavella alegou", "Quintavella"),
    ],
)
def test_o_que_nao_se_prova_sai(public, text, gone):
    result, changes = public.clean(text, "61999CJ0001")
    assert gone not in result
    assert f"{gone[0]}..." in result
    assert gone in {change.original for change in changes}


@pytest.mark.parametrize(
    "text",
    [
        "o Tratado Euratom",
        "edifício Jean Monnet",
        "o juiz Kokottin",
        "composto por J. Kokottin e K. Lenaertsen",
        "Kokottin Lenaertsen Mengozzo",  # as assinaturas
        "as conclusões do advogado-geral Quintavella",
        "## Conclusões da advogada‑geral\n\n## Otokar Quintavella",
        "Acrescentaríamos que é assim. Afastarei a acusação. Baseastes a decisão. Releiamo-lo",
        "a Quintavella GmbH",
        "a marca «Quintavella»",
        "o município de Quintavella",
        "as aglomerações Vilalonga, Pontalva, Quintavella, Ribamar",
        "a República Francesa e a Comissão",
        "«A. Campo cultivado; B. Dado estatístico»",  # alíneas, e não iniciais
        "no processo 12/75, Campo GmbH contra Comissão",
        "a Lagoverde alega que",
    ],
)
def test_o_que_e_publico_fica(public, text):
    assert public.clean(text, "61999CJ0001")[0].strip() == text


def test_a_expressao_revista_so_vale_inteira(public):
    assert "Monnet" not in public.clean("a testemunha Monnet declarou", "61999CJ0001")[0]


def test_as_listas_nao_tem_apelidos_de_config():
    surnames = {limpeza.key(name) for name in publicos.read_list((CONFIG / "apelidos.txt").read_text(encoding="utf-8"))}
    places = publicos.read_list((CONFIG / "terras-ue.txt").read_text(encoding="utf-8"))
    assert places and not {limpeza.key(place) for place in places} & surnames


def test_private_names_read_by_hand_are_cut_despite_the_proof(public):
    text = "Em Pontalva, o Sr. Lagoverde, da Euratom"
    assert public.clean(text, "61990CC0099")[0] == text
    public.private = publicos.read_private("# nota\n61990CC0099\tPontalva\n*\tLagoverde\n")
    assert public.clean(text, "61990CC0099")[0] == "Em P..., o Sr. L..., da Euratom"
    assert public.clean(text, "61990CC0100")[0] == "Em Pontalva, o Sr. L..., da Euratom"


def test_private_list_needs_celex_and_word():
    with pytest.raises(ValueError, match="celex"):
        publicos.read_private("Lagoverde\n")


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("a recorrente nasceu em 1922 em Bruxelas e casou", "a recorrente nasceu em 1922 em ... e casou"),
        ("vivia com a mãe em Bruxelas desde 1970", "vivia com a mãe em ... desde 1970"),
        ("reside em Bruxelas (Bélgica)", "reside em ... (Bélgica)"),
        ("nasceu em França", "nasceu em França"),
        ("nascido em Agosto de 1914, trabalhou", "nascido em Agosto de 1914, trabalhou"),
        ("situações nascidas antes da entrada em vigor do Regulamento", "situações nascidas antes da entrada em vigor do Regulamento"),
        ("reside em Estados-Membros diferentes", "reside em Estados-Membros diferentes"),
        ("votou em Bruxelas", "votou em Bruxelas"),
    ],
)
def test_the_town_where_someone_was_born_or_lives_is_cut(public, text, expected):
    assert public.clean(text, "61990CC0099")[0] == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("no escritório de A... B..., 84, Grand-Rue, recorrente", "no escritório de A... B..., ..., recorrente"),
        ("no escritório de A... B..., 34/B/IV Centre Louvigny, rue Philippe-II, recorrente", "no escritório de A... B..., ..., ..., recorrente"),
        ("no escritório de A... B..., 22 Côte-d'Eich, recorrido", "no escritório de A... B..., ..., recorrido"),
        ("no escritório de A... B..., 8, avenue de l'Arsenal, recorrido", "no escritório de A... B..., ..., recorrido"),
        ("o advogado seguiu até à rue des Quatre-Bras ou voltou", "o advogado seguiu até à rue des Quatre-Bras ou voltou"),
        ("a sociedade, com sede em 84, Grand-Rue, recorrente", "a sociedade, com sede em 84, Grand-Rue, recorrente"),
        ("o advogado sustenta que, no decurso do prazo, a rue não conta", "o advogado sustenta que, no decurso do prazo, a rue não conta"),
    ],
)
def test_the_address_of_a_lawyers_office_is_cut(public, text, expected):
    public.reviewed |= {"Grand-Rue", "Louvigny", "Centre", "Philippe-II", "Côte-d'Eich", "Arsenal", "Quatre-Bras"}
    assert public.clean(text, "61990CC0099")[0] == expected
