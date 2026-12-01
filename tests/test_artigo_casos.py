"""`avaliacao/casos/artigo.py`: um artigo conta como revogado pela mesma regra da pesquisa (`rag.fontes.revogado`)."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace


RAIZ = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("artigo_casos", RAIZ / "avaliacao" / "casos" / "artigo.py")
artigo = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(artigo)


def _artigo(texto: str, notas: list[str], chave: str = "1.º"):
    return SimpleNamespace(texto=texto, notas=notas, chave=chave)


def test_marca_no_texto():
    assert artigo.revogado(_artigo("(Revogado.)", []))


def test_texto_antigo_com_nota_de_revogacao():
    # O DRE deixa o texto antigo e só põe a nota (o 9.º-B da Lei n.º 24/96, revogado pelo DL 84/2021).
    a = _artigo("1 - O fornecedor de bens deve entregar os bens…", ["Revogado pelo/a Decreto-Lei n.º 84/2021 - Diário da República n.º 201/2021, Série I de 2021-10-18, em vigor a partir de 2022-01-01"])
    assert artigo.revogado(a)


def test_em_vigor_sem_nota():
    assert not artigo.revogado(_artigo("1 - O trabalhador tem direito a férias.", ["Alterado pelo/a Lei n.º 13/2023 - Série I de 2023-04-03"]))


def test_revogacao_com_efeitos_depois_da_data():
    a = _artigo("Texto.", ["Revogado pelo/a Lei n.º 1/2026 - Série I de 2026-08-01, com efeitos a partir de 2026-12-31"])
    assert artigo.revogado(a, data=None) == artigo._revogado_no_indice(a.texto, "\n".join(a.notas))
    assert artigo.revogado(a, data="2026-11-26") == artigo._revogado_no_indice(a.texto, "\n".join(a.notas), "2026-11-26")


def test_verificar_aceita_o_artigo_revogado_marcado_no_caso(tmp_path, capsys):
    caminho = "data/portugal/leis/1996/lei-24-96.md"
    if not (RAIZ / caminho).exists():
        return
    documento = artigo._cabecalho(caminho)["id"]
    a = next(x for x in artigo._artigos(caminho) if x.chave == "9.º-B")
    assert artigo.revogado(a, documento, "2026-11-26")
    ref = {"documento": documento, "caminho": caminho, "titulo": "Lei n.º 24/96", "artigo": "9.º-B", "epigrafe": a.epigrafe}
    caso = {"id": "t", "data_referencia": "2026-11-26", "leis_pensadas": [], "resposta": {"artigos_essenciais": [], "artigos_uteis": [ref]}}
    f = tmp_path / "casos.jsonl"
    f.write_text(json.dumps(caso, ensure_ascii=False) + "\n", encoding="utf-8")
    assert artigo.verificar(str(f)) == 1
    caso["resposta"]["artigos_uteis"][0]["revogado"] = True
    f.write_text(json.dumps(caso, ensure_ascii=False) + "\n", encoding="utf-8")
    assert artigo.verificar(str(f)) == 0
