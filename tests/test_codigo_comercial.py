"""Testes da consolidação do Código Comercial (consolidacao/codigo_comercial.py)."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest
import yaml


PASTA = Path(__file__).resolve().parents[1] / "consolidacao"
if not (PASTA / "codigo_comercial.py").exists():
    pytest.skip("consolidacao/ não está nesta cópia", allow_module_level=True)
sys.path.insert(0, str(PASTA))

import codigo_comercial as cc  # noqa: E402


ORIGINAL = """CODIGO COMMERCIAL
LIVRO PRIMEIRO
Do commercio em geral
TITULO I
Disposições geraes
Artigo 1.º A lei commercial rege os actos de commercio.
Art. 2.º Serão considerados actos de commercio:
1.º Os da lei;
§ unico. Fundos publicos são:
1.º Os do governo;
2.º Os garantidos.
Art. 4.º Texto com o número errado na edição.
Paço, em 23 de agosto de 1888. = Francisco Antonio da Veiga Beirão.
"""


def test_le_divisoes_artigos_e_fecho_com_a_numeracao_corrigida():
    cabecalho, blocos, fecho = cc.ler_original(ORIGINAL, [{"impresso": "Art. 4.º", "depois_de": 2, "certo": 3}])
    assert cabecalho == ["CODIGO COMMERCIAL"]
    assert [type(b).__name__ for b in blocos] == ["Divisao", "Divisao", "Artigo", "Artigo", "Artigo"]
    artigos = [b for b in blocos if isinstance(b, cc.Artigo)]
    assert [a.numero for a in artigos] == [1, 2, 3]
    assert artigos[2].impresso == "Art. 4.º"
    assert artigos[1].paragrafos[0] == "Serão considerados actos de commercio:"
    assert fecho == ["Paço, em 23 de agosto de 1888. = Francisco Antonio da Veiga Beirão."]


def test_numeracao_fora_de_ordem_e_erro():
    with pytest.raises(ValueError, match="fora de ordem"):
        cc.ler_original(ORIGINAL, [])


def test_intervalo_e_normalizar():
    assert cc.intervalo("21-23, 104-106, 9") == [21, 22, 23, 104, 105, 106, 9]
    assert cc.normalizar("«§1.º  A taxa»\n[DL](https://x.pt/a(b))") == "§ 1.º A taxa DL"


def test_revogar_um_paragrafo_leva_os_numeros_que_lhe_pertencem():
    _, blocos, _ = cc.ler_original(ORIGINAL, [{"impresso": "Art. 4.º", "depois_de": 2, "certo": 3}])
    artigos = {b.numero: b for b in blocos if isinstance(b, cc.Artigo)}
    meta = {
        "title": "Decreto-Lei n.º 1/91",
        "publication": {"reference": "DR n.º 1/1991"},
        "source": {"official_url": "https://diariodarepublica.pt/x"},
        "publication_date": "1991-01-01",
    }

    class Falso:
        def ler(self, id_):
            return meta, "Artigo 5.º São revogados o § único do artigo 2.º do Código Comercial."

    dados = {
        "eventos": [
            {
                "alterador": "pt:dre:1:por",
                "tipo": "revogado-paragrafo",
                "artigos": "2",
                "paragrafo": "§ unico.",
                "prova": "São revogados o § único do artigo 2.º",
            }
        ],
        "redacoes": {},
    }
    cc.verificar_e_anotar(dados, artigos, [], Falso(), ORIGINAL)
    assert artigos[2].paragrafos == ["Serão considerados actos de commercio:", "1.º Os da lei;", "§ unico. (Revogado.)"]
    assert artigos[2].notas[0].startswith("> Revogado o § único pelo/a Artigo 5.º do/a [Decreto-Lei n.º 1/91")


def test_frase_que_nao_esta_no_alterador_e_erro():
    _, blocos, _ = cc.ler_original(ORIGINAL, [{"impresso": "Art. 4.º", "depois_de": 2, "certo": 3}])
    artigos = {b.numero: b for b in blocos if isinstance(b, cc.Artigo)}

    class Falso:
        def ler(self, id_):
            return {
                "title": "x",
                "publication": {"reference": "x"},
                "source": {"official_url": "x"},
                "publication_date": "x",
            }, "Outro texto."

    dados = {"eventos": [{"alterador": "pt:dre:1:por", "tipo": "revogado", "artigos": "1", "prova": "São revogados"}], "redacoes": {}}
    with pytest.raises(ValueError, match="não está no texto do acervo"):
        cc.verificar_e_anotar(dados, artigos, [], Falso(), ORIGINAL)


# --- o que está gravado em consolidacao/codigo-comercial/ ---------------------------------------------------

GERADO = PASTA / "codigo-comercial" / "carta-lei-1888-09-06-321492.md"


def _artigo(texto: str, numero: int) -> str:
    m = re.search(rf"^###### Artigo {numero}\.º[^\n]*\n(.*?)(?=^#{{2,6}} |\Z)", texto, re.M | re.S)
    assert m, numero
    return m.group(1)


def test_o_consolidado_gravado_tem_os_749_artigos_e_o_rotulo_sem_valor_oficial():
    texto = GERADO.read_text(encoding="utf-8")
    meta = yaml.safe_load(texto.split("\n---\n", 1)[0][4:])
    assert "sem valor oficial" in meta["version"]["label"]
    assert meta["legal_status"] == "partially_in_force"
    numeros = [int(n) for n in re.findall(r"^###### Artigo (\d+)\.º", texto.split("## Anexo — Código Comercial", 1)[1], re.M)]
    assert numeros == list(range(1, 750))


def test_o_consolidado_gravado_tem_as_redacoes_e_as_revogacoes():
    texto = GERADO.read_text(encoding="utf-8")
    assert "acrescida de oito pontos percentuais" in _artigo(texto, 102)
    assert "§ 1.º A taxa de juros commerciaes só póde ser fixada por escripto." in _artigo(texto, 102)
    assert _artigo(texto, 104).strip().startswith("(Revogado.)")
    assert "(Revogado.)" not in _artigo(texto, 230)
    assert "3.º Os créditos garantidos por hipotecas e penhores sobre o navio." in _artigo(texto, 578)
    assert "15.º A indemnisação devida aos carregadores" in _artigo(texto, 578)
    assert "transporte rodoviário de mercadorias" in _artigo(texto, 380)
    for n in (50, 300, 700):
        assert _artigo(texto, n).strip().startswith("(Revogado.)")
        assert "Revogação tácita marcada pelo leis-portugal" in _artigo(texto, n)
