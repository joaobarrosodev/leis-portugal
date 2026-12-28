"""Limpeza dos pareceres da PGR: corta particulares e deixa magistrados, autores e deputados. Todos os nomes são inventados."""

from __future__ import annotations

import json

import pytest

from leis_portugal.cli import main
from leis_portugal.cli.anonimizar_pgr import CONFIG
from leis_portugal.services import anonimizacao as comum
from leis_portugal.services.anonimizacao_pgr import Vocabulary, apply_corrections, cited_names, clean, mentions, officials_of


@pytest.fixture(scope="module")
def vocabulary():
    comum.load_first_names(CONFIG / "nomes-proprios.txt")
    comum.load_surnames(CONFIG / "apelidos.txt")
    return Vocabulary.load(CONFIG / "palavras-comuns.txt", CONFIG / "palavras-institucionais.txt", CONFIG / "lugares-compostos.txt")


@pytest.fixture
def limpa(vocabulary):
    def run(text, officials=()):
        return clean(text, vocabulary=vocabulary, public=set(officials), officials=set(officials))[0]

    run.vocabulary = vocabulary
    return run


@pytest.mark.parametrize(
    ("text", "left"),
    [
        ("O exequente Joaquim Tavares Mendonça pediu a penhora. O Mendonça recorreu.", ["Joaquim", "Tavares", "Mendonça"]),
        ("Foi ouvido o 2.º Sarg. Mendonça, em serviço.", ["Mendonça"]),
        ("O soldado RT, que estava de licença.", ["RT"]),
        ("Veio pedir a reforma Joaquim Tavares Mendonça, em 1990.", ["Joaquim", "Tavares", "Mendonça"]),
        ("Ficaram feridos os guardas Joaquim Mendonça e Zulmar Xiquelim.", ["Mendonça", "Zulmar", "Xiquelim"]),
        ("Agrediu o guarda n.º 1234/567 na esquadra.", ["1234"]),
        ("São requerentes: Joaquim Mendonça; Rita Tavares; Ant\ufffdnio Lemos.", ["Mendonça", "Tavares", "Lemos"]),
        ("Morreu a vítima (...) Mendonça no local.", ["Mendonça"]),
        ("O referido Joaquim Mendonça foi punido.", ["Mendonça"]),
        ("A Joaquim Mendonça, Lda. faliu. Pediu-o Joaquim Mendonça ontem.", ["Pediu-o Joaquim"]),
        ("Mora na Rua das Camélias, n.º 12, Lisboa. A casa das Camélias, 12, foi penhorada.", ["Camélias, 12"]),
        ("A credora Rita Flores Mendonça reclamou.", ["Rita", "Flores", "Mendonça"]),
        ("O barco que o Prof. Joaquim Mendonça comprou ficou no cais.", ["Joaquim", "Mendonça"]),
        ("Perdeu-se a bagagem do professor Joaquim Tavares Mendonça.", ["Joaquim", "Mendonça"]),
        ("Ontem a Drª Rita respondeu por carta.", ["Rita"]),
        ("Os sorteados (1) Joaquim Mendonça, (2) Rita Tavares e (3) Vasco Lemos levantaram o prémio.", ["Mendonça", "Tavares", "Lemos"]),
        ("Chegou uma carta da autoria de Joaquim Mendonça.", ["Mendonça"]),
        ("Consta que Joaquim Mendonça «perdeu o comboio da manhã».", ["Mendonça"]),
        ("No aniversário da Rita Tavares e da irmã, a loja fechou, como nota a Revista de Direito.", ["Tavares"]),
        ('A multa às "Papelarias Joaquim Mendonça" foi paga.', ["Mendonça"]),
        ("Chegou uma carta da autoria de Joaquim Mendonça, jardineiro.", ["Mendonça"]),
        ("A bicicleta das vizinhas Rita Tavares e Joana Tavares era azul, como diz o Boletim.", ["Tavares"]),
        ('Junta-se a "receita do Dr. Xiquelim Tavares" recebida.', ["Xiquelim", "Tavares"]),
        ("Ouviu-se o Senhor M. Xiquelim. No caso Xiquelim nada mais se apurou.", ["Xiquelim"]),
        ("O contrato com a sociedade Antonio Mendonça Tavares, Limitada, foi pago.", ["Mendonça"]),
        ("Foi ouvido o Sr. Xiquelim, que confirmou.", ["Xiquelim"]),
        ("Trata-se do processo de aposentação de Rita Tavares Lemos, Deputada à Assembleia da República.", ["Rita", "Lemos"]),
        ("Rita Tavares Lemos, juíza, requereu a aposentação. O Ministro ouviu Rita Tavares Lemos, Deputada.", ["Rita", "Lemos"]),
        ("O soldado Ant\u0192nio Lemos ficou ferido.", ["Lemos"]),
        ("O guarda Mendonça fechou o portão. Depois o Mendonça saiu.", ["Mendonça"]),
        ("Perguntou-se ao agente principal Lemos que horas eram.", ["Lemos"]),
        ("Diz o arguido Mendonça que chovia.", ["Mendonça"]),
        ("Foi com a filha Rita ao mercado.", ["Rita"]),
        ("Certo é que o dito Mendonça, na loja, falou alto.", ["Mendonça"]),
        ("Manteve-se no nome da adoptada o apelido Mendonça, como antes.", ["Mendonça"]),
        ("Integrado no nome da adoptada o apelido Alcochete, mantém-se esse efeito.", ["Alcochete"]),
        ("O Joaquim Mendonça Lemos Alcochete pediu. A data conta-se, para Joaquim Alcochete, desde 5 de Maio.", ["Joaquim", "Mendonça", "Lemos", "Alcochete"]),
        ("A requerida foi multada: Joaquim Tavares Mendonça, S.A., pagou.", ["Joaquim", "Tavares", "Mendonça"]),
        ("Concorreu também a Joaquim Mendonça & Associados.", ["Joaquim", "Mendonça"]),
        ("Um homem de alcunha “Pardaleco” saiu. O tal “Pardaleco” voltou, e o Pardaleco riu.", ["Pardaleco"]),
        ("Escreveu a requerente Dr Alcochete Xiquelim uma carta.", ["Alcochete", "Xiquelim"]),
        ("O soldado milícia Mendonça pediu a revisão.", ["Mendonça"]),
        ("O lic.Joaquim Mendonça foi nomeado.", ["Joaquim", "Mendonça"]),
        ("O tempo de serviço do requerente Eng.º. Joaquim Mendonça não conta.", ["Joaquim", "Mendonça"]),
        ("O recurso do Subchefe M/987654, da PSP, foi negado.", ["987654"]),
        ("O Ex-Soldado/Pára-quedista N/M9876543 pediu a revisão.", ["9876543"]),
        ("Foi nomeado Joaquim d'Assunção Tavares Mendonça por engano.", ["Joaquim", "Assunção", "Tavares", "Mendonça"]),
        ("Escreveu a requerente Dr Xiquelim Zulmar uma carta.", ["Xiquelim", "Zulmar"]),
        ("O empregado Joaquim T Mendonça fechou a loja.", ["Joaquim", "Mendonça"]),
        ("A loja de Joaquim Mendonça & Filhos, Lda fechou.", ["Joaquim", "Mendonça"]),
        ("Passeavam a Rita T (...) e o cão.", ["Rita"]),
        ("Chegou o Sargento de Artilharia NIM 12345678 com o correio.", ["12345678"]),
        ("Chegou o Sargento Pára-quedista NIM 012345-Z com o correio.", ["012345", "-Z"]),
        ("Chegou o Sargento-Ajudante ABC-DEF- 123456 com o correio.", ["123456"]),
        ("Chegou o coronel de artilharia, na situação de reforma, 12345678, com o correio.", ["12345678"]),
        ("Falou o guarda de 1ª classe da PSP com o nº 1234/12345.", ["1234"]),
        ("Pagou-se a Joaquim Mendonça o que devia a Organização Mendonça.", ["Mendonça"]),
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
        "Como ensina o Prof. Joaquim Mendonça, a norma é imperativa.",
        "Juntou-se um estudo da autoria de Joaquim Mendonça.",
        "Escreve Joaquim Mendonça (12): «a norma é imperativa».",
        "Neste ponto, Joaquim Mendonça[57] sustenta que a norma é imperativa.",
        "Segundo Joaquim Mendonça (28), a norma é imperativa.",
        "O Hospital do Professor Doutor Joaquim Mendonça celebrou o contrato.",
        "O Senhor Director-Geral concordou. A Senhora Deputada respondeu.",
        "A verba do Ministerio da Saude e do Ministerio do Ultramar.",
        "A pensão, segundo JOAQUIM MENDONÇA, Direito Administrativo, Almedina, 1999, pág. 30, é devida.",
        "Os membros da Ordem Militar da Torre e Espada têm direito a uma pensão.",
        "O Estatuto dos Militares da Guarda Nacional Republicana, aprovado pelo Decreto-Lei nº 123/45, e os agentes referidos no Parecer nº 123/45.",
        "A reforma levada a cabo pelo Decreto-Lei nº 123/45.",
        "Escreve JOAQUIM MENDONÇA (9): «...». O já mencionado JOAQUIM MENDONÇA (18) afirma o mesmo.",
        "Em nome d’El Rei, sanciona o decreto.",
        "Ouviu-se o Sr. Director da DCITE.",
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


def test_nome_solto_do_magistrado_ou_do_autor_citado_fica(limpa):
    signed = "O Dr. Mendonça votou vencido."
    assert clean(signed, vocabulary=limpa.vocabulary, public=set(), officials=set(), signers={"Joaquim Mendonça"})[0] == signed
    cited = "Cfr. JOAQUIM MENDONÇA, Direito Administrativo, Almedina, 1999, pág. 30. O Prof. Mendonça mudou de opinião."
    assert limpa(cited) == cited


def test_magistrado_de_outro_parecer_no_seu_processo_de_aposentacao(limpa):
    text = "Discute-se a pensão de aposentação da Dra. Rita Tavares Lemos."
    assert limpa(text, {"Rita Tavares Lemos"}) == "Discute-se a pensão de aposentação da Dra. (...)."


def test_nome_proprio_ao_lado_de_um_corte_mesmo_com_um_magistrado_homonimo(limpa):
    text = "O lic. Joaquim (...) foi nomeado."
    assert clean(text, vocabulary=limpa.vocabulary, public=set(), officials=set(), signers={"Joaquim Mendonça"})[0] == "O lic. (...) (...) foi nomeado."


def test_correcoes_a_mao_no_fim_da_limpeza(tmp_path):
    source, fixes = tmp_path / "pgr" / "pareceres.jsonl", tmp_path / "correcoes.jsonl"
    source.parent.mkdir()
    record = {"id": "1", "relator": "Rita Lemos", "votantes": None, "sumario": None, "texto": "Falou o moleiro da azenha. O dono é o moleiro da azenha. Na azenha choveu."}
    source.write_text(json.dumps(record, ensure_ascii=False) + "\n", encoding="utf-8")
    command = ["anonimizar-pgr", "--entrada", str(source), "--saida", str(tmp_path / "limpo"), "--sem-ner", "--correcoes", str(fixes)]

    def run(**fix):
        fixes.write_text(json.dumps({"id": "1", "campo": "texto", **fix}, ensure_ascii=False) + "\n", encoding="utf-8")
        assert main(command) == 0
        return json.loads((tmp_path / "limpo" / "pareceres.jsonl").read_text(encoding="utf-8"))

    assert run(trecho="moleiro da azenha")["texto"] == "Falou o (...). O dono é o (...). Na azenha choveu."
    saved = run(trecho="moleiro da azenha", antes="dono é o ")
    assert saved["texto"] == "Falou o moleiro da azenha. O dono é o (...). Na azenha choveu." and saved["anonimizacao"]["substituicoes"] == 1
    with pytest.raises(SystemExit, match="já não existe"):
        run(trecho="moleiro do rio")
    with pytest.raises(SystemExit, match="não estão na entrada"):
        run(id="2", trecho="moleiro da azenha")
    with pytest.raises(SystemExit, match="precisa de"):
        run(trecho="")


@pytest.mark.parametrize(
    "text",
    [
        "O anterior artigo 12.º mantém-se, e a matriz constitucional do artigo 20.º da Constituição também.",
        "O princípio da igualdade, inscrito no artigo 13.º da Constituição, não foi violado.",
        "O diploma conhecido por «Lei da Televisão» foi revogado.",
        "Foi provido no lugar de Director de Serviços, com sede no Governo Civil.",
        "A regra tem lugar no Decreto-Lei n.º 273/79, de 3 de Agosto.",
        "O edifício sito em Lisboa pertence ao Estado.",
        "A competência reside no n.º 4 do artigo II da Convenção.",
        "A Decisão-Quadro n.º 20019999 foi transposta.",
        "Os cidadãos residentes em Portugal têm esse direito.",
    ],
)
def test_a_limpeza_comum_nao_corta_o_que_num_parecer_nao_e_de_ninguem(limpa, text):
    """As regras comuns de identificadores são para decisões dos tribunais; aqui cortavam a lei e as instituições."""
    assert limpa(text) == text


@pytest.mark.parametrize(
    ("text", "gone"),
    [
        ("As lojas ficam nos prédios sitos na Avenida das Amendoeiras, lote 9173, ao Moinho.", "9173"),
        ("O requerente reside na Rua das Flores, n.º 12, em Lisboa.", "Flores"),
        ("O prédio inscrito na matriz predial rústica sob o artigo 2345.º, Secção J.", "2345"),
        ("Os factos dizem respeito a quem nasceu em 31 de Fevereiro de 1960.", "31 de Fevereiro"),
        ("Foi emitido o cheque n.º 100200300 pelo arguido.", "100200300"),
    ],
)
def test_a_limpeza_comum_corta_o_que_e_de_alguem(limpa, text, gone):
    assert gone not in limpa(text)


def test_correcoes_a_mao_nos_descritores_e_na_legislacao():
    record = {"descritores": ["PENSÃO", "MOAGEM DA AZENHA", "FEIRA DA AZENHA NOVA"], "legislacao": "DL 1/70.\nDESP DA AZENHA NOVA."}
    fixes = [
        {"id": "1", "campo": "descritores", "trecho": "MOAGEM DA AZENHA"},
        {"id": "1", "campo": "descritores", "trecho": "AZENHA NOVA"},
        {"id": "1", "campo": "legislacao", "trecho": "AZENHA NOVA"},
    ]
    assert len(apply_corrections(record, fixes)) == 3
    assert record == {"descritores": ["PENSÃO", "FEIRA DA (...)"], "legislacao": "DL 1/70.\nDESP DA (...)."}
