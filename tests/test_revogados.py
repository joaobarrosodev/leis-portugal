"""Artigos revogados que a leitura do índice não marcava, e revogações parciais que marcava como totais (30/11/2026).

Ver `reports/revogacoes-por-ler-no-indice.md`."""

import sqlite3

from rag import perguntas_por_artigo as pa
from rag.fontes import revogado, texto_revogado


# A nota do DRE no art. 9.º-B da Lei n.º 24/96: o texto fica inteiro e só a nota diz que foi revogado.
DRE_REVOGADO = ("Revogado pelo/a Artigo 54.º do/a [Decreto-Lei n.º 84/2021 - Diário da República n.º 202/2021, Série I de "
                "2021-10-18](https://diariodarepublica.pt/dr/detalhe/decreto-lei/84-2021-172938301), em vigor a partir de 2022-01-01")
DRE_ADITADO = ("Aditado pelo/a Artigo 3.º do/a [Lei n.º 47/2014 - Diário da República n.º 143/2014, Série I de 2014-07-28]"
               "(https://diariodarepublica.pt/dr/detalhe/lei/47-2014-55021031), em vigor a partir de 2014-07-29")
# As notas da consolidação do projeto (`consolidacao/aplicar.py`, `consolidacao/revogacoes.py`).
NOSSA_REVOGADO = "Revogado pelo/a Artigo 3.º do/a [Decreto-Lei n.º 90/2011](https://x), publicado em 2011-07-25."
NOSSA_REVOGADO_COM_EFEITOS = "Revogado pelo/a [Lei n.º 60-A/2005](https://x), publicado em 2005-12-30, com efeitos a partir de 2006-01-01."
NOSSA_ALTERADO = "Alterado pelo/a [Decreto n.º 401/73](https://x), publicado em 1973-08-09."

ENTREGA = ("1 - O fornecedor de bens deve entregar os bens na data ou dentro do período especificado pelo consumidor, "
           "salvo convenção em contrário.\n\n2 - Na falta de fixação de data para a entrega do bem, …")


def test_artigo_9_b_da_lei_24_96_esta_revogado_pela_nota():
    assert revogado(ENTREGA, DRE_REVOGADO + "\n" + DRE_ADITADO)
    assert revogado(ENTREGA, DRE_REVOGADO + "\n" + DRE_ADITADO, "2026-11-30")
    assert not revogado(ENTREGA, DRE_REVOGADO + "\n" + DRE_ADITADO, "2021-12-31")  # antes de produzir efeitos
    assert not revogado(ENTREGA, DRE_ADITADO)


def test_marca_entre_parenteses_retos():
    # O DRE escreve a marca de três maneiras; só a primeira era lida.
    for texto in ("(Revogado.)", "(Revogada.)", "[Revogado].", "[Revogado.]", "[Revogado]", "*(Revogado)*", "— Revogado."):
        assert texto_revogado(texto), texto
        assert revogado(texto, "")
    # Um pedaço de texto corrido que começa pela nota de outra unidade não é um artigo revogado.
    assert not texto_revogado("> " + DRE_REVOGADO + "\n\n#### Secção III\n\n1 - O CTP é constituído pelo director.")


def test_todos_os_numeros_revogados_e_artigo_revogado():
    assert texto_revogado("1 - (Revogado.)\n\n2 - (Revogado.)")
    assert texto_revogado("1 - (Revogado).\n\n2 - (Revogado).\n\n3 - (Revogado).")
    assert texto_revogado("1 - Revogado;\n\n2 - Revogado;\n\n3 - Revogado.")
    assert texto_revogado("1 - (Revogado.)\n\n2. (Revogado.)")
    assert texto_revogado("a) (Revogada.)\n\nb) (Revogada.)")
    assert texto_revogado("§ 1.º (Revogado.)\n\n§ 2.º (Revogado.)")
    assert revogado("1 - (Revogado.)\n\n2 - (Revogado.)", NOSSA_ALTERADO)


def test_um_numero_em_vigor_chega_para_nao_estar_revogado():
    assert not texto_revogado("1 - (Revogado.)\n\n2 - O Gabinete tem as seguintes atribuições:")
    assert not texto_revogado("São órgãos do Parque Natural:\n\na) A comissão directiva;\n\nb) (Revogada.)")
    assert not texto_revogado("Fica revogado o artigo 3.º do Decreto-Lei n.º 10/90.")
    assert not texto_revogado("É revogado o Decreto-Lei n.º 10/90.")
    assert not texto_revogado("")


def test_texto_cortado_so_le_a_marca_do_inicio():
    # Um `substr` pode acabar no fim de um número revogado com outros em vigor a seguir.
    cortado = "1 - (Revogado.)\n\n2 - (Revogado.)"
    assert not texto_revogado(cortado, inteiro=False)
    assert not revogado(cortado, "", texto_inteiro=False)
    assert texto_revogado("[Revogado].", inteiro=False)
    # Um texto comprido não se lê número a número.
    assert not texto_revogado("\n\n".join(f"{n} - (Revogado.)" for n in range(1, 400)))


def test_nota_do_projeto_numa_revogacao_parcial_nao_revoga_o_artigo():
    # A consolidação do projeto deixa a mesma nota quando revoga só um número (DL 710/73, art. 1.º, n.º 5).
    parcial = "1 - Os soldos a abonar mensalmente são os seguintes:\n\n2 - (Revogado.)\n\n3 - Aos sargentos …"
    assert not revogado(parcial, NOSSA_REVOGADO)
    assert not revogado(parcial, NOSSA_REVOGADO_COM_EFEITOS, "2026-11-30")
    assert not revogado("Os estágios terminam com um concurso.", NOSSA_REVOGADO + "\n" + NOSSA_ALTERADO)
    # Quando revoga o artigo inteiro, o texto passa a «(Revogado.)».
    assert revogado("(Revogado.)", NOSSA_REVOGADO)
    # A nota do DRE continua a bastar.
    assert revogado(parcial, DRE_REVOGADO)


def test_perguntas_por_artigo_le_as_marcas_novas():
    assert pa.revogado_agora("[Revogado].", "", "2026-11-30")
    assert pa.revogado_agora("1 - (Revogado.)\n\n2 - (Revogado.)", "", "2026-11-30")
    assert not pa.revogado_agora("1 - (Revogado.)\n\n2 - Texto em vigor.", NOSSA_REVOGADO, "2026-11-30")


def test_pesquisa_avisa_do_artigo_revogado_numero_a_numero(tmp_path):
    from rag.pesquisa import Pesquisa

    from test_dados import ENCHIMENTO, _construir

    caminho = _construir(tmp_path / "i.sqlite", {
        **ENCHIMENTO,
        "pt:sub": ("Decreto-Lei n.º 4/90", "Subsídio de insularidade dos funcionários", [
            ("", "5.º", "Subsídio de insularidade", "1 - (Revogado.)\n\n2 - (Revogado.)", "2012-03-16", None),
            ("", "6.º", "Subsídio de insularidade: pagamento", "O subsídio de insularidade paga-se em julho.", "2012-03-16", None)], []),
    })
    con = sqlite3.connect(caminho)
    con.execute("UPDATE pedacos SET notas = ? WHERE documento = 'pt:sub'", (NOSSA_ALTERADO,))
    con.commit()
    con.close()
    pesquisa = Pesquisa(caminho)
    avisos = {r.numero: r.avisos for r in pesquisa.pesquisar("subsídio de insularidade", "2026-11-30", k=5).resultados if r.documento == "pt:sub"}
    assert any(a.startswith("Artigo revogado") for a in avisos["5.º"])
    assert not any(a.startswith("Artigo revogado") for a in avisos["6.º"])
    assert pesquisa._info(list(range(1, 2000)), "2026-11-30")  # o SQL do texto curto corre


PROVA = {("pt:cp", "241.º"): {"documento": "pt:cp", "chave": "241.º", "revogado_por": "Lei n.º 31/2004", "efeitos": "2004-07-27",
                              "prova": "O art. 3.º da Lei n.º 31/2004 revoga os arts. 236.º a 242.º."}}


def test_revogado_por_prova_conta_a_partir_dos_efeitos(monkeypatch):
    from rag import fontes

    monkeypatch.setattr(fontes, "revogados_por_prova", lambda: PROVA)
    assert fontes.revogado_por_prova("pt:cp", "241.º")
    assert fontes.revogado_por_prova("pt:cp", "241.º", "2026-11-30")
    assert fontes.revogado_por_prova("pt:cp", "241.º", "2004-01-01") is None
    assert fontes.revogado_por_prova("pt:cp", "240.º") is None


def test_pesquisa_avisa_do_artigo_revogado_por_prova(tmp_path, monkeypatch):
    from rag import fontes
    from rag.pesquisa import Pesquisa

    from test_dados import ENCHIMENTO, _construir

    monkeypatch.setattr(fontes, "revogados_por_prova", lambda: PROVA)
    alterado = ("Alterado pelo/a Artigo 3.º do/a [Lei n.º 59/2007 - Diário da República n.º 170/2007, Série I de 2007-09-04]"
                "(https://x), em vigor a partir de 2007-09-15")
    revogado_2004 = ("Revogado pelo/a Artigo 3.º do/a [Lei n.º 31/2004 - Diário da República n.º 171/2004, Série I-A de 2004-07-22]"
                     "(https://x), em vigor a partir de 2004-07-27")
    caminho = _construir(tmp_path / "i.sqlite", {
        **ENCHIMENTO,
        "pt:cp": ("Código Penal", "Crimes de guerra contra civis", [
            ("", "241.º", "Crimes de guerra contra civis", "Quem, violando normas do direito internacional, cometer crimes de guerra contra civis", "2007-09-15", None),
            ("", "240.º", "Discriminação", "Quem fundar organização que incite à discriminação e crimes de guerra contra civis", "2007-09-15", None)], []),
    })
    con = sqlite3.connect(caminho)
    con.execute("UPDATE pedacos SET notas = ? WHERE documento = 'pt:cp'", (alterado + "\n" + revogado_2004,))
    con.commit()
    con.close()
    pesquisa = Pesquisa(caminho)
    resultados = [r for r in pesquisa.pesquisar("crimes de guerra contra civis", "2026-11-30", k=5).resultados if r.documento == "pt:cp"]
    avisos = {r.numero: r.avisos for r in resultados}
    assert any(a.startswith("Artigo revogado (revogado pelo/a Lei n.º 31/2004") for a in avisos["241.º"])
    assert not any(a.startswith("Artigo revogado") for a in avisos["240.º"])
    assert [r.numero for r in resultados] == ["240.º", "241.º"]  # o revogado fica atrás


def test_notas_do_titulo_de_divisao_nao_vao_para_o_artigo_anterior():
    # Código Civil: as notas da Secção VII (revogada em 1975, reposta em 2006) iam para o 1063.º.
    from rag.fontes import corpo, ler_artigos

    texto = "\n\n".join([
        "###### Artigo 1063.º — (Direitos do locador em relação ao sublocatário)",
        "Se tanto o locatário como o sublocatário estiverem em mora, é lícito ao locador exigir do sublocatário o que este dever.",
        "#### Secção VII — Arrendamento de prédios urbanos",
        "> " + DRE_REVOGADO,
        "##### Subsecção I — Disposições gerais",
        "> " + DRE_REVOGADO,
        "###### Artigo 1064.º — Âmbito",
        "A presente secção aplica-se ao arrendamento de prédios urbanos.",
        "> " + DRE_ADITADO,
        "#### Secção VIII — Outra",
        "Texto solto da secção.",
        "> " + DRE_REVOGADO,
    ])
    artigos = {a.chave: a for a in ler_artigos(corpo(texto))}
    assert artigos["1063.º"].notas == []
    assert not revogado(artigos["1063.º"].texto, "")
    # Depois de texto, a nota volta a ser do artigo (o texto solto fica no artigo, como antes).
    assert artigos["1064.º"].notas == [DRE_ADITADO, DRE_REVOGADO]
    assert "Texto solto da secção." in artigos["1064.º"].texto


# As notas do art. 383.º do Código Comercial (`consolidacao/codigo_comercial.py`): dois diplomas, a mesma parte.
EM_PARTE = ("Revogado em parte pelo/a Artigo 26.º do/a [Decreto-Lei n.º 239/2003 - Diário da República n.º 230/2003, Série I-A de 2003-10-04]"
            "(https://x), em vigor a partir de 2003-12-03: na parte aplicável ao contrato de transporte rodoviário de mercadorias")
PARAGRAFO = ("Revogado o § único pelo/a Artigo 24.º do/a [Decreto-Lei n.º 142-A/91 - Diário da República n.º 83/1991, Série I-A de "
             "1991-04-10](https://x)")
TRANSPORTE = "O transportador responderá pela perda ou deterioração que venham a soffrer."


def test_revogado_em_parte_continua_em_vigor():
    from rag.fontes import revogacao_por_produzir_efeitos, revogacoes_em_parte

    for notas in (EM_PARTE, PARAGRAFO, EM_PARTE + "\n" + PARAGRAFO):
        assert not revogado(TRANSPORTE, notas)
        assert not revogado(TRANSPORTE, notas, "2026-12-22")
        assert not pa.revogado_agora(TRANSPORTE, notas, "2026-12-22")
    assert revogacoes_em_parte(EM_PARTE + "\n" + DRE_REVOGADO) == [EM_PARTE]
    assert revogacoes_em_parte(EM_PARTE, "2003-01-01") == []  # antes de produzir efeitos
    assert revogacao_por_produzir_efeitos(EM_PARTE, "2003-01-01") is None  # o artigo não tem data para acabar


def test_revogacao_parcial_nao_esconde_nem_repoe_a_total():
    # O art. 169.º do Código Comercial foi revogado em parte em 1972 e por inteiro em 1986.
    assert revogado("(Revogado.)", EM_PARTE)
    antiga = DRE_REVOGADO.replace("2021-10-18", "1986-09-02").replace("2022-01-01", "1986-11-01")
    for notas in (antiga + "\n" + EM_PARTE, EM_PARTE + "\n" + antiga):  # a parcial é posterior e não repõe o artigo
        assert revogado(TRANSPORTE, notas, "2026-12-22")
        assert pa.revogado_agora(TRANSPORTE, notas, "2026-12-22")


def test_nota_parcial_abre_redacao_no_indice():
    """O texto não muda entre as duas versões: sem isto, o índice ficava com a versão antiga, sem a nota."""
    from rag.indice import _com_historico

    texto = f"###### Artigo 383.º\n\n{TRANSPORTE}"
    historico = {
        "versions": [{"date": d, "fragments": [f], "amending": None, "amending_title": None, "changes": []}
                     for d, f in (("1889-01-01", "a"), ("2021-09-11", "b"))],
        "fragments": {"a": {"markdown": texto}, "b": {"markdown": f"{texto}\n\n> {EM_PARTE}"}},
    }
    assert [(p.desde, p.ate, p.notas) for p in _com_historico(historico)] == [("1889-01-01", "2021-09-11", ""), ("2021-09-11", None, EM_PARTE)]


def test_pesquisa_avisa_da_revogacao_parcial(tmp_path):
    from rag.pesquisa import Pesquisa

    from test_dados import ENCHIMENTO, _construir

    caminho = _construir(tmp_path / "i.sqlite", {
        **ENCHIMENTO,
        "pt:cc": ("Carta de Lei", "Código Comercial", [("", "383.º", "Responsabilidade do transportador", TRANSPORTE, "2021-09-11", None)], []),
    })
    con = sqlite3.connect(caminho)
    con.execute("UPDATE pedacos SET notas = ? WHERE documento = 'pt:cc'", (EM_PARTE,))
    con.commit()
    con.close()
    pesquisa = Pesquisa(caminho)
    r = next(r for r in pesquisa.pesquisar("responsabilidade do transportador", "2026-12-22", k=5).resultados if r.documento == "pt:cc")
    assert not pesquisa._artigo_revogado(r, "2026-12-22")
    assert not any(a.startswith("Artigo revogado") for a in r.avisos)
    assert any(a.startswith("Artigo em vigor, revogado só em parte") and "transporte rodoviário" in a for a in r.avisos)
