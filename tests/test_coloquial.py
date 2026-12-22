"""rag.coloquial: abreviaturas e palavras do dia a dia."""

from rag import coloquial
from rag.pesquisa import Pesquisa

from test_dados import ENCHIMENTO, _construir


def test_normalizar_desfaz_as_abreviaturas_de_mensagem():
    assert coloquial.normalizar("qd tenho d pagar a 1a prestacao q pedi") == "quando tenho de pagar a primeira prestacao que pedi"
    assert coloquial.normalizar("pq n me pagam") == "porque não me pagam"


def test_normalizar_nao_mexe_em_referencias_nem_maiusculas():
    for texto in ("Na alínea d) do n.º 2 do art. 5.º", "o D.L. n 3 de 2020", "a Lei n.º 7/2009", "O artigo 5.º-A"):
        assert coloquial.normalizar(texto) == texto


def test_termos_juridicos_das_palavras_do_dia_a_dia():
    extra = coloquial.termos_juridicos("O patrão pôs-me na rua por faltas")
    assert "empregador" in extra and "despedimento" in extra
    # Casa pelos radicais: o plural e outras formas também.
    assert "empregador" in coloquial.termos_juridicos("Os patrões podem")
    assert "teletrabalho" in coloquial.termos_juridicos("Trabalho em casa, o patrão pode obrigar a ter a câmara ligada?")
    assert "instituição particular de solidariedade social" in coloquial.termos_juridicos("creche de uma ipss cobra iva")


def test_termos_juridicos_nao_repete_o_que_a_pergunta_ja_diz():
    assert coloquial.termos_juridicos("Qual é o prazo do recurso?") == ""
    # «patrão» e «patroa» dão os mesmos termos: só vão uma vez.
    assert coloquial.termos_juridicos("o patrão e a patroa") == "empregador entidade empregadora"


class _Reranker:
    """Dá a nota pelas palavras da pergunta que o texto tem; regista as perguntas que leu."""

    maximo = 30

    def __init__(self):
        self.perguntas: list[str] = []

    def pontuar(self, pergunta, textos):
        self.perguntas.append(pergunta)
        palavras = {p.strip(",?").lower() for p in pergunta.split() if len(p) > 3}
        return [float(sum(p in t.lower() for p in palavras)) for t in textos]


def _indice(tmp_path):
    return _construir(tmp_path / "i.sqlite", {
        **ENCHIMENTO,
        "pt:t": ("Código laboral", "trabalho", [
            ("", "1.º", "Despedimento", "O empregador pode fazer cessar o contrato por despedimento com justa causa.", "2020-01-01", None),
            ("", "2.º", "Parecer", "O parecer da comissão é transmitido no prazo de dez dias.", "2020-01-01", None),
            ("", "3.º", "Decisão", "A decisão do empregador é tomada no prazo de trinta dias.", "2020-01-01", None),
            ("", "4.º", "Parecer e decisão", "O parecer e a decisão do empregador seguem a forma escrita da comissão no prazo.", "2020-01-01", None),
        ], []),
    })


def test_pesquisa_junta_os_termos_da_lei_ao_bm25_mas_o_reranker_le_a_pergunta(tmp_path):
    indice = _indice(tmp_path)
    r = _Reranker()
    pergunta = "o patrão pôs-me na rua pq sim"
    c = Pesquisa(indice, reranker=r, codigos_candidatos=0).pesquisar(pergunta, "2026-01-01")
    assert c.pergunta == pergunta
    assert c.resultados and c.resultados[0].chave == "1.º"
    assert r.perguntas[0] == "o patrão pôs-me na rua porque sim"
    # Sem `coloquial`, «patrão» e «rua» não trazem o artigo do despedimento.
    sem = Pesquisa(indice, reranker=_Reranker(), codigos_candidatos=0, coloquial=False).pesquisar(pergunta, "2026-01-01")
    assert not sem.resultados


def test_o_lexico_le_se_sem_repeticoes_e_cada_linha_junta_termos_novos():
    from rag.texto import termos

    lexico = coloquial.ler_lexico()
    assert len(lexico) > 400
    expressoes = [e.lower() for e, _ in lexico]
    assert len(expressoes) == len(set(expressoes))
    # Uma linha cujos termos da lei têm os mesmos radicais que a expressão não junta nada. Corre com o
    # radicalizador instalado (o Snowball do extra `rag`, o do índice) e com o leve do CI: tem de valer nos dois.
    for expressao, juridico in lexico:
        assert expressao and juridico
        assert set(termos(juridico)) - set(termos(expressao)), expressao


def test_termos_juridicos_de_outros_temas():
    assert "contrato celebrado à distância" in coloquial.termos_juridicos("comprei online e quero devolver")
    assert "repúdio da herança" in coloquial.termos_juridicos("posso recusar a herança do meu pai?")
    assert "assembleia de condóminos" in coloquial.termos_juridicos("quem convoca a reunião de condomínio")
    assert "incapacidade temporária" in coloquial.termos_juridicos("estou de baixa")
    assert coloquial.termos_juridicos("a taxa mais baixa") == ""
