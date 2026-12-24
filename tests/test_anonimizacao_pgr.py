"""Limpeza dos pareceres da PGR: corta particulares e deixa magistrados, autores e deputados. Todos os nomes são inventados."""

from __future__ import annotations

import json

import pytest

from leis_portugal.cli import main
from leis_portugal.cli.anonimizar_pgr import CONFIG
from leis_portugal.services import anonimizacao as comum
from leis_portugal.services.anonimizacao_pgr import Vocabulary, cited_names, clean, mentions, officials_of


@pytest.fixture(scope="module")
def vocabulary():
    comum.load_first_names(CONFIG / "nomes-proprios.txt")
    comum.load_surnames(CONFIG / "apelidos.txt")
    return Vocabulary.load(CONFIG / "palavras-comuns.txt", CONFIG / "palavras-institucionais.txt")


@pytest.fixture
def limpa(vocabulary):
    return lambda text, officials=(): clean(text, vocabulary=vocabulary, public=set(officials), officials=set(officials))[0]


@pytest.mark.parametrize(
    ("text", "left"),
    [
        ("O exequente Joaquim Tavares Mendonça pediu a penhora. O Mendonça recorreu.", ["Joaquim", "Tavares", "Mendonça"]),
        ("Foi ouvido o 2.º Sarg. Mendonça, em serviço.", ["Mendonça"]),
        ("O soldado RT, com o diagnóstico de surdez.", ["RT"]),
        ("Veio pedir a reforma Joaquim Tavares Mendonça, em 1990.", ["Joaquim", "Tavares", "Mendonça"]),
        ("Ficaram feridos os guardas Joaquim Mendonça e Zulmar Xiquelim.", ["Mendonça", "Zulmar", "Xiquelim"]),
        ("Agrediu o guarda n.º 1234/567 na esquadra.", ["1234"]),
        ("São requerentes: Joaquim Mendonça; Rita Tavares; Ant\ufffdnio Lemos.", ["Mendonça", "Tavares", "Lemos"]),
        ("Morreu a vítima (...) Mendonça no local.", ["Mendonça"]),
        ("O referido Joaquim Mendonça foi punido.", ["Mendonça"]),
        ("A Joaquim Mendonça, Lda. faliu. Pediu-o Joaquim Mendonça ontem.", ["Pediu-o Joaquim"]),
        ("Mora na Rua das Camélias, n.º 12, Lisboa. A casa das Camélias, 12, foi penhorada.", ["Camélias, 12"]),
        ("A credora Maria Manuela Flores Ferreira reclamou.", ["Manuela", "Flores", "Ferreira"]),
    ],
)
def test_corta_os_particulares(limpa, text, left):
    clean_text = limpa(text)
    assert not [name for name in left if name in clean_text]
    assert "(...)" in clean_text


@pytest.mark.parametrize(
    "text",
    [
        "Como ensina JOAQUIM TAVARES MENDONÇA, Direito Administrativo, Almedina, 1999, pág. 30.",
        "Disse o Deputado Joaquim Mendonça (PS) no debate.",
        "Neste sentido JOAQUIM TAVARES MENDONÇA12, Direito Administrativo, Almedina, 1999, pág. 30.",
        "Falou Joaquim Mendonça, Ministro da Justiça, no debate.",
        "O Ministro Joaquim Mendonça homologou o parecer.",
        "A verba destina-se a estudantes residentes no País e na Região Autónoma.",
        "A Rua Joaquim Mendonça pertence ao domínio público.",
    ],
)
def test_deixa_os_nomes_publicos(limpa, text):
    assert limpa(text) == text


def test_nome_parecido_com_um_autor_de_outro_parecer_nao_fica(vocabulary):
    public = {"Joaquim Tavares Mendonça"}
    text = clean("Adoeceu Joaquim Mendonça. Leia-se Tavares Mendonça.", vocabulary=vocabulary, public=public, officials=set())[0]
    assert text == "Adoeceu (...). Leia-se Tavares Mendonça."


def test_magistrado_fica_e_o_particular_com_papel_perde_a_citacao(limpa, vocabulary):
    officials = officials_of({"relator": "Joaquim Mendonça", "votantes": "Rita Tavares Lemos\nVotou em conformidade"})
    assert officials == {"Joaquim Mendonça", "Rita Tavares Lemos"}
    assert limpa("Lisboa, 2 de maio. Joaquim Mendonça, Rita Tavares Lemos.", officials).count("(...)") == 0
    text = "O arguido Joaquim Mendonça foi punido."
    assert cited_names(text, mentions(text, vocabulary)) == (set(), {"Joaquim Mendonça"})


def test_comando_grava_o_limpo_noutra_pasta(tmp_path):
    source = tmp_path / "pgr" / "pareceres.jsonl"
    source.parent.mkdir()
    record = {"id": "1", "relator": "Rita Lemos", "votantes": None, "sumario": None, "texto": "A viúva Maria Tavares pediu a pensão.", "descritores": ["PENSÃO"]}
    source.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
    assert main(["anonimizar-pgr", "--entrada", str(source), "--saida", str(tmp_path / "limpo"), "--sem-ner"]) == 0
    saved = json.loads((tmp_path / "limpo" / "pareceres.jsonl").read_text(encoding="utf-8"))
    assert saved["texto"] == "A viúva (...) pediu a pensão."
    assert saved["sumario"] is None and saved["descritores"] == ["PENSÃO"]
    with pytest.raises(SystemExit):
        main(["anonimizar-pgr", "--entrada", str(source), "--saida", str(source.parent), "--sem-ner"])
