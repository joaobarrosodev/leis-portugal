"""rag.avaliar: cada pergunta fica gravada e uma medição interrompida retoma onde parou."""

import json
import sys
from types import SimpleNamespace

import pytest
from rag import avaliar


PERGUNTAS = [{"id": f"p-{i}", "tipo": "literal", "pergunta": f"pergunta {i}", "data_referencia": "2026-01-01"} for i in range(5)]


@pytest.fixture
def medicao(tmp_path, monkeypatch):
    ficheiro = tmp_path / "perguntas.jsonl"
    ficheiro.write_text("".join(json.dumps(p) + "\n" for p in PERGUNTAS), encoding="utf-8")
    monkeypatch.setattr(avaliar, "RESULTADOS", tmp_path / "resultados")
    monkeypatch.setattr(avaliar, "Pesquisa", lambda *a, **k: None)
    monkeypatch.setattr(avaliar, "llm_disponivel", lambda: False)
    feitas: list[str] = []
    corte = {"em": None}

    def avaliar_pergunta(pesquisa, p, **kwargs):
        if p["id"] == corte["em"]:
            raise KeyboardInterrupt  # o corte de luz
        feitas.append(p["id"])
        return {"id": p["id"], "tipo": "literal", "posicao_artigo": 1, "posicao_texto": 1, "responde": True,
                "certa": True, "acerta_topo": True, "topo_reranker": None}

    monkeypatch.setattr(avaliar, "avaliar_pergunta", avaliar_pergunta)
    return ficheiro, tmp_path / "resultados", feitas, corte


def test_retoma_depois_de_um_corte(medicao):
    ficheiro, resultados, feitas, corte = medicao
    corte["em"] = "p-3"
    with pytest.raises(KeyboardInterrupt):
        avaliar.main(["--nome", "t", "--perguntas", str(ficheiro)])
    parcial = resultados / "privado" / "t-parcial.jsonl"
    assert len(parcial.read_text().splitlines()) == 1 + 3  # o cabeçalho e as 3 feitas
    with parcial.open("a") as f:
        f.write('{"id": "p-3", "tipo": "lit')  # a linha que ficou a meio

    corte["em"] = None
    feitas.clear()
    assert avaliar.main(["--nome", "t", "--perguntas", str(ficheiro)]) == 0
    assert feitas == ["p-3", "p-4"]
    detalhe = [json.loads(linha)["id"] for linha in (resultados / "privado" / "t-detalhe.jsonl").read_text().splitlines()]
    assert detalhe == [p["id"] for p in PERGUNTAS]
    assert json.loads((resultados / "t.json").read_text())["resumo"]["total"]["n"] == 5
    assert not parcial.exists()


def test_recomecar_ignora_o_parcial(medicao):
    ficheiro, _, feitas, corte = medicao
    corte["em"] = "p-2"
    with pytest.raises(KeyboardInterrupt):
        avaliar.main(["--nome", "t", "--perguntas", str(ficheiro)])
    corte["em"] = None
    feitas.clear()
    avaliar.main(["--nome", "t", "--perguntas", str(ficheiro), "--recomecar"])
    assert feitas == [p["id"] for p in PERGUNTAS]


def test_parcial_de_outra_medicao_nao_se_mistura(medicao):
    ficheiro, _, _, corte = medicao
    corte["em"] = "p-2"
    with pytest.raises(KeyboardInterrupt):
        avaliar.main(["--nome", "t", "--perguntas", str(ficheiro)])
    corte["em"] = None
    with pytest.raises(SystemExit, match="outra medição"):
        avaliar.main(["--nome", "t", "--perguntas", str(ficheiro), "--limiar", "3"])


def test_consultas_guardadas_nao_se_pesquisam_outra_vez(tmp_path):
    feitas: list[int] = []

    def fazer():
        feitas.append(1)
        return {"resultados": len(feitas)}

    primeira = avaliar.consulta_guardada(tmp_path, "p-1", 10, fazer)
    assert avaliar.consulta_guardada(tmp_path, "p-1", 8, fazer) == primeira  # pede menos do que há guardado
    assert len(feitas) == 1
    avaliar.consulta_guardada(tmp_path, "p-1", 16, fazer)  # pede mais: pesquisa outra vez e guarda
    avaliar.consulta_guardada(tmp_path, "p-2", 10, fazer)
    assert len(feitas) == 3
    assert sorted(f.name for f in tmp_path.iterdir()) == ["p-1.pickle", "p-2.pickle"]
    avaliar.consulta_guardada(None, "p-1", 10, fazer)  # sem pasta, pesquisa sempre
    assert len(feitas) == 4


def _codigo_comercial(chave="Anexo — Código Comercial::341.º", notas="Revogado pelo/a Artigo 32.º do/a [Decreto n.º 13004 - Diário do Govêrno]",
                      texto="(Revogado.)", avisos=("Artigo revogado.",)):
    """A consulta com um só resultado, num diploma que vigora em parte (`revogado_por` do diploma vem vazio)."""
    topo = SimpleNamespace(documento="pt:dre:321492:por", chave=chave, texto=texto, notas=notas, avisos=list(avisos), revogado_por=[],
                           rotulo="", origem="", reranker=None)
    return SimpleNamespace(resultados=[topo], referencias=SimpleNamespace(diplomas=[], codigos=[], artigos=[]), diplomas_em_falta=[])


ARTIGO_REVOGADO = {
    "id": "cc", "tipo": "revogada", "pergunta": "?", "data_referencia": "2026-12-22", "artigo_revogado": True, "excerto": "(Revogado.)",
    "fonte": {"documento": "pt:dre:321492:por", "titulo": "Código Comercial", "artigo": "Anexo — Código Comercial::341.º"},
    "revogado_por": {"documento": "pt:dre:252410:por", "titulo": "Decreto n.º 13004", "data": "1927-01-12"},
}


@pytest.mark.parametrize(("consulta", "certa"), [
    (_codigo_comercial(), True),
    (_codigo_comercial(notas="", texto="(Revogado.)\n\n> Nota do leis-portugal: hoje rege o Decreto n.º 13004"), True),
    (_codigo_comercial(chave="Anexo — Código Comercial::342.º"), False),  # outro artigo, revogado pelo mesmo decreto
    (_codigo_comercial(notas="Revogado pelo/a Artigo 3.º do/a [Decreto n.º 130045 - Diário do Govêrno]"), False),
    (_codigo_comercial(avisos=()), False),
])
def test_artigo_revogado_num_diploma_em_vigor(consulta, certa):
    resposta = SimpleNamespace(responde=True, com_llm=False, motivo="", texto="", citacoes=[])
    linha = avaliar.pontuar(ARTIGO_REVOGADO, consulta, resposta)
    assert (linha["certa"], linha["revogado_por_certo"]) == (certa, certa)


CODIGO_COMERCIAL = avaliar.RAIZ / "data" / "portugal" / "outros" / "carta-lei" / "1888" / "carta-lei-1888-09-06-321492.md"


@pytest.mark.skipif(not CODIGO_COMERCIAL.exists(), reason="precisa do acervo (data/), que os testes no GitHub não descarregam")
def test_perguntas_do_codigo_comercial_estao_no_texto():
    """Cada excerto está letra a letra no artigo, e os artigos dados como revogados estão mesmo revogados."""
    sys.path.insert(0, str(avaliar.RAIZ / "avaliacao"))
    import verifica  # noqa: PLC0415

    perguntas = verifica.ler(avaliar.RAIZ / "avaliacao" / "perguntas-codigo-comercial.jsonl")
    assert len({p["id"] for p in perguntas}) == len(perguntas)
    assert verifica.literal([p for p in perguntas if p["tipo"] != "temporal"]) == 0
    for p in perguntas:
        if p["tipo"] == "revogada":
            assert verifica.texto_da_fonte(p["fonte"], None).startswith("(Revogado.)"), p["id"]
