"""Limpeza dos nomes de particulares na jurisprudência da UE. Todos os nomes de pessoas são inventados."""

from __future__ import annotations

import gzip
import json
from types import SimpleNamespace

import pytest

from leis_portugal.cli import anonimizar_tjue
from leis_portugal.services import anonimizacao_tjue as limpeza


FIRST_NAMES = {"Maria", "Hans", "Jean", "Noel", "José", "Manuel", "Primo"}
VOCABULARY = {"direito": 500, "Direito": 100, "tribunal": 900, "Tribunal": 900, "primo": 50, "Primo": 20, "estado": 900, "Estado": 900, "membro": 900, "Membro": 900}
COMPOSITION = "composto por: K. Lenaertsen, presidente de secção, e J. Kokottin, juízes,\n\nadvogado-geral: P. Mengozzo\n\n"


@pytest.fixture
def lexicon() -> limpeza.Lexicon:
    lexicon = limpeza.Lexicon(VOCABULARY, set(FIRST_NAMES))
    lexicon.add_officers({("lenaertsen", "K"): 9, ("kokottin", "J"): 9, ("mengozzo", "P"): 1})
    lexicon.add_person("61990CJ0010", "Hans Vossbergh")
    lexicon.add_person("61983CJ0063", "Maria Quintavella")
    lexicon.add_company("61991CJ0020", "Zimmerlin GmbH")
    return lexicon


def clean(text: str, lexicon: limpeza.Lexicon, celex: str = "61999CJ0001") -> str:
    return limpeza.anonymize_document({"texto": text}, lexicon, celex=celex)[0]["texto"]


def test_a_parte_sai_em_todo_o_documento_e_o_juiz_fica(lexicon):
    text = COMPOSITION + "No processo entre Hans Vossbergh e o Estado, Vossbergh alega que VOSSBERGH trabalhou. O juiz K. Lenaertsen foi relator."
    result = clean(text, lexicon, "61990CJ0010")
    assert "vossbergh" not in result.lower()
    assert "H... V..." in result
    assert result.count("K. Lenaertsen") == 2


@pytest.mark.parametrize(
    "text, surname",
    [
        ("representado por J. Tavernelli, advogado,", "Tavernelli"),
        ("patrocinado por Jean-Noël Brocquart, advogado,", "Brocquart"),
        ("représentée par MmeL. Lozanova, en qualité d’agent,", "Lozanova"),
        ("a [Sr.ª] Mennering compareceu na audiência.", "Mennering"),
        ("Ver acórdão de 1 de maio de 1991, Vossbergh (C‑10/90, Colect., p. I‑1).", "Vossbergh"),
        ("Ver acórdão de 5 de setembro de 2024, Jemerakis,C‑109/23, n.º 41.", "Jemerakis"),
        ("Joined Cases 63 and 64/83 Quintavella v Commission [1984] ECR 1.", "Quintavella"),
        ("TEDH, acórdão Lorenzetti c. Itália (CE:ECHR:2017:0629JUD006344613).", "Lorenzetti"),
        ("Urteil des EGMR vom 11. Februar 2014, Ziaunov/Republik Moldau", "Ziaunov"),
        ("de 26 de Setembro de 1995, Vogtmann (Série A, n.º 323, § 52)", "Vogtmann"),
        ("Le docteur Villemorin, médecin, a examiné la requérante.", "Villemorin"),
        ("Representada por Maria May, advogada no Luxemburgo.", "May"),
        ("présentée par MM. Kourtis, Sutilovic et Vendramel, parties", "Sutilovic"),
        ("arrêt du 8 novembre 2000, Quintavella e.a./Conseil, point 48", "Quintavella"),
        ("representados por Verena Jonasson, Equal Opportunities Commission, e por Brocquart na fase oral.", "Brocquart"),
        ("vertreten durch den Rechtsanwaltsanwärter S. Tavernelli,“.", "Tavernelli"),
        ("em representação do Reino Unido, por J. E. Lenaertsen, na qualidade de agente,", "Lenaertsen"),
        ("(v. despacho Notterbaum‑Boddel, já referido, n.º 26)", "Notterbaum"),
        ("de 25 de Julho de 1991, Quintavella e o., C-63/83, Colect., p. 1", "Quintavella"),
        ("acórdãos do TEDH Lorenzetti c. Países Baixos de 28 de novembro de 1996", "Lorenzetti"),
        ("El Corte Inglés v OHIM — Marlo Tavernelli and Ribeto Quendal (TamborTV)", "Quendal"),
        ("representada por Hans Wendelmoot, Hengelbert, Kurthmann e B. Wagenaar, advogados em Lille,", "Kurthmann"),
        ("representado por T. Lenaertsen, na qualidade de agente,", "Lenaertsen"),
        ("exames efetuados pelos doutores Callebout, Kleinert e Mengozzo.", "Mengozzo"),
        ("A... A..., em solteira Heirweghel, funcionária", "Heirweghel"),
        ("v. acórdão de 19 de março de 2013, In ’t Veldhoen/Comissão (T‑301/10)", "Veldhoen"),
        ("6. Hans Nijmanses, residente em Monteluzzo (Varenna), Itália,", "Nijmanses"),
        ("no processo 910/79, Tarnowell contra Insurance Officer, ECR 1980, p. 1445", "Tarnowell"),
        ("no gabinete de Van den Vossmeer, diretor do Serviço Jurídico", "Vossmeer"),
        ("Maria D’alveringen, residente no Luxemburgo, representada", "alveringen"),
        ("escritório dos advogados Loeschner e Wolterman, 8, Luxemburgo", "Wolterman"),
        ("Acórdão de 1 de maio de 1984, Quintavellá (63/83, Recueil, p. 1).", "Quintavell"),
    ],
)
def test_nomes_que_saem(lexicon, text, surname):
    assert surname not in clean(text, lexicon)


@pytest.mark.parametrize(
    "text",
    [
        "O Estado-Membro e a Zimmerlin GmbH pedem ao Tribunal que declare o direito.",
        "Ver acórdão de 1 de maio de 1992, Zimmerlin (C‑20/91, Colect., p. I‑1).",
        "Despacho do Tribunal de Justiça (T‑160/96).",
    ],
)
def test_empresas_e_instituicoes_ficam(lexicon, text):
    assert clean(text, lexicon) == text


def test_o_queixoso_do_tedh_sai_tambem_onde_so_se_repete(lexicon):
    text = "TEDH, acórdão Lorenzetti c. Itália (CE:ECHR:2017:0629JUD006344613). No caso Lorenzetti decidiu-se assim."
    assert "Lorenzetti" not in clean(text, lexicon)
    assert "Itália" in clean(text, lexicon)


def test_partes_do_titulo():
    title = "Acórdão do Tribunal de 1 de maio de 1991.#Hans Vossbergh contra Comissão Europeia.#Processo C-10/90."
    assert limpeza.title_parties(title) == ["Hans Vossbergh", "Comissão Europeia"]


def test_nome_proprio_que_tambem_e_palavra_conta_como_pessoa(lexicon):
    assert lexicon.is_person("Primo Agostinelli") is True


def test_uma_so_palavra_decide_se_pelo_texto(lexicon):
    assert limpeza.named_as_person("a sociedade Orkemia pede", "Orkemia") is False
    assert limpeza.named_as_person("Orkemia, com sede em Paris,", "Orkemia") is False
    assert limpeza.named_as_person("o Sr. Collinari pede", "Collinari") is True
    assert limpeza.named_as_person("segundo Collinari", "Collinari") is None
    # Sem indícios, na dúvida corta-se, a não ser que outro título a traga como firma.
    lexicon.add_doubtful("61986CJ0323", "Collinari")
    lexicon.add_doubtful("61986CJ0324", "Zimmerlin")
    assert limpeza.key("Collinari") in lexicon.surnames
    assert limpeza.key("Zimmerlin") not in lexicon.surnames


def test_substantivos_alemaes_nao_sao_nomes(lexicon):
    lexicon.add_german_nouns({"Umwandlung": 40, "Lenz": 40}, {"Lenz": 300})
    assert lexicon.common("Umwandlung")
    assert not lexicon.common("Lenz")


def test_contactos_e_nascimento(lexicon):
    result = clean("Nascida em 3 de maio de 1961, escreve de maria@example.org.", lexicon)
    assert "1961" not in result and "@" not in result


def test_processos_apensos_com_o_ano_so_no_fim():
    assert limpeza.cited_cases("processos apensos 63 e 64/79") == {("C", 63, 79), ("C", 64, 79)}


@pytest.mark.parametrize(
    "piece, name",
    [
        ("na qualidade de herdeira de Maria Quintavella contra Conselho", "Maria Quintavella"),
        ("Hans Vossbergh e.a. contra Comissão", "Hans Vossbergh"),
        ("Maria Lo Vossbergh contra Comissão", "Maria Lo Vossbergh"),
        ("Hans Marinovski contra Comissão", "Hans Marinovski"),
        ("Lord Vossbergh contra Parlamento", "Lord Vossbergh"),
    ],
)
def test_partes_do_titulo_que_sao_pessoas(lexicon, piece, name):
    parties = limpeza.title_parties(f"Acórdão.#{piece}.#Processo C-1/90.")
    assert parties[0] == name
    assert lexicon.is_person(name) is True


def test_uma_instituicao_nao_passa_por_pessoa(lexicon):
    assert lexicon.is_person("Comunidad Autónoma del Vossbergh") is False
    assert limpeza.title_parties("Acórdão.#Gemeente te Eindhoven contra X.#P.")[0] == "Gemeente te Eindhoven"


def _write(path, records):
    path.write_text("".join(json.dumps(record, ensure_ascii=False) + "\n" for record in records), encoding="utf-8")


def test_comando_limpa_para_outra_pasta(tmp_path):
    source, target = tmp_path / "tjue", tmp_path / "limpo"
    source.mkdir()
    record = {
        "celex": "61990CJ0010",
        "titulo": "Acórdão.#Hans Vossbergh contra Comissão Europeia.#Processo C-10/90.",
        "texto": "O Sr. Vossbergh recorreu.",
        "lingua": "POR",
        "alertas_dados_pessoais": {"nomes": 1},
    }
    _write(source / "CJ.jsonl", [record])
    before = (source / "CJ.jsonl").read_bytes()
    args = SimpleNamespace(entrada=source, saida=target, processos=1, sem_ner=True, traducoes=[])
    assert anonimizar_tjue.run(args) == 0
    clean_text = (target / "CJ.jsonl").read_text(encoding="utf-8")
    assert "Vossbergh" not in clean_text and "alertas_dados_pessoais" not in clean_text
    assert json.loads(clean_text)["anonimizacao"]["substituicoes"] >= 2
    assert (source / "CJ.jsonl").read_bytes() == before


def test_comando_recusa_escrever_sobre_os_originais(tmp_path):
    with pytest.raises(SystemExit, match="originais"):
        anonimizar_tjue.run(SimpleNamespace(entrada=tmp_path, saida=tmp_path, processos=1, sem_ner=True, traducoes=[]))


def test_a_pessoa_que_deu_o_nome_a_firma_sai(lexicon):
    lexicon.add_person("62012TJ9043", "Mohamad Belkharoun")
    lexicon.add_company("62012TJ9043", "Belkharoun International Ltd")
    assert "Belkharoun" not in clean("judgment of 13 November 2014, Belkharoun and Belkharoun International v Council, T‑9043/12", lexicon)


def test_lingua_que_declina_os_nomes(lexicon):
    lexicon.add_person("62021TO9133", "Hans Koravistrov")
    text = {"texto": "zaudējumus, kas Koravistrovam esot nodarīti"}
    assert "Koravistrov" not in limpeza.anonymize_document(text, lexicon, celex="62021TO9133", inflected=True)[0]["texto"]


def test_nome_tirado_do_original_sai_da_traducao(lexicon):
    text = {"texto": "Segundo Wendelmoot, a decisão do Conseil d'État é nula."}
    result = limpeza.anonymize_document(text, lexicon, known=["WENDELMOOT"])[0]["texto"]
    assert "Wendelmoot" not in result and "Conseil d'État" in result


def test_comando_limpa_as_traducoes_para_outro_ficheiro(tmp_path):
    source, target = tmp_path / "tjue", tmp_path / "limpo"
    source.mkdir()
    record = {"celex": "61990CJ0010", "titulo": "Acórdão.#Hans Vossbergh contra Comissão.#Processo C-10/90.", "texto": "Mr Vossbergh, assisted by J. Tavernelli, lawyer.", "lingua": "ENG"}
    _write(source / "CJ.jsonl", [record])
    translated = tmp_path / "CJ-traduzidos.jsonl.gz"
    with gzip.open(translated, "wt", encoding="utf-8") as handle:
        handle.write(json.dumps({"celex": "61990CJ0010", "texto_pt": "Vossbergh, com Tavernelli.", "lingua_origem": "ENG"}) + "\n")
    before = translated.read_bytes()
    args = SimpleNamespace(entrada=source, saida=target, processos=1, sem_ner=True, traducoes=[translated], particulares=None)
    with pytest.raises(SystemExit, match="Falta a limpeza"):
        anonimizar_tjue.run(args)
    anonimizar_tjue.run(SimpleNamespace(**{**vars(args), "traducoes": []}))
    assert anonimizar_tjue.run(args) == 0
    with gzip.open(target / "traducoes" / translated.name, "rt", encoding="utf-8") as handle:
        clean_record = json.loads(handle.read())
    assert "Vossbergh" not in clean_record["texto_pt"] and "Tavernelli" not in clean_record["texto_pt"]
    assert clean_record["lingua_origem"] == "ENG"
    assert translated.read_bytes() == before


@pytest.mark.parametrize(
    "text, gone, kept",
    [
        ("residente em 8 chemin de la Fauvelle, Merlonne (província de Vaubrun), Bélgica, representada", ["Fauvelle", "Merlonne", "Vaubrun"], "Bélgica, representada"),
        ("residente em 12 Villa Marceline Saint-Aubert, Paris, representada", ["Marceline", "Paris"], "representada"),
        ("trabalhadores residentes na Alemanha, França e Itália", [], "residentes na Alemanha, França e Itália"),
        ("trabalhadores residentes na Comunidade", [], "residentes na Comunidade"),
        ("No processo entre Hans Vossbergh, Florenzella, e o Estado,\n\n## Objeto do processo", ["Florenzella"], "e o Estado"),
        ("que tem por objeto um pedido, no litígio entre Hans Vossbergh, 17 avenue de l'Aubépine, B-9999 Velmerbeek-Oost, e o Estado,\n\n## Objeto do processo", ["Aubépine", "Velmerbeek"], "e o Estado"),
        ("que tem por objeto um pedido, no litígio entre Hans Vossbergh, médico em Velmerdriel, e o Estado,\n\n## Objeto do processo", ["Velmerdriel"], "médico em"),
        ("no edifício Jean Monnet, Kirchberg, recorrida,\n\n## Objeto do processo", [], "edifício Jean Monnet, Kirchberg"),
    ],
)
def test_a_terra_da_pessoa_sai_e_o_pais_fica(lexicon, text, gone, kept):
    result = clean(text, lexicon, "61990CJ0010")
    assert not [place for place in gone if place in result]
    assert kept in result


def test_titulo_em_ingles():
    assert limpeza.title_parties("Judgment.#Hans Karitsch v Council of the European Union.#Appeal")[0] == "Hans Karitsch"
