"""O acervo em páginas estáticas (`rag/navegador/estatico/construir.py`)."""

import importlib.util
import sqlite3
from pathlib import Path

import pytest


PASTA = Path(__file__).resolve().parents[1] / "rag" / "navegador" / "estatico"
if not (PASTA / "construir.py").exists():
    pytest.skip("rag/navegador/estatico/ não está nesta cópia", allow_module_level=True)
# Pelo caminho do ficheiro: `rag/navegador/catalogo/construir.py` tem o mesmo nome de módulo.
_spec = importlib.util.spec_from_file_location("estatico_construir", PASTA / "construir.py")
construir = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(construir)


def _indice(caminho: Path, artigos_grandes: int = 3) -> Path:
    con = sqlite3.connect(caminho)
    con.executescript("""
        CREATE TABLE documentos (id TEXT PRIMARY KEY, titulo TEXT, tipo TEXT, numero TEXT, data TEXT, sumario TEXT,
          legal_status TEXT, versao TEXT, data_consolidacao TEXT, caminho TEXT, com_historico INTEGER);
        CREATE TABLE pedacos (id INTEGER PRIMARY KEY, documento TEXT, parte TEXT, numero TEXT, epigrafe TEXT, chave TEXT,
          rotulo TEXT, texto TEXT, notas TEXT, desde TEXT, ate TEXT, ordem INTEGER);
        CREATE INDEX pedacos_documento ON pedacos (documento, numero);
    """)
    con.executemany("INSERT INTO documentos VALUES (?,?,?,?,?,?,?,?,?,?,?)", [
        ("pt:dre:1:por", "Lei n.º 7/2009", "lei", "7/2009", "2009-02-12", "Aprova o Código do Trabalho", "in_force", "consolidated", "2026-11-01", "", 1),
        ("pt:dre:2:por", "Portaria n.º 12/2020", "portaria", "12/2020", "2020-01-10", "Fixa uma taxa", "repealed", "original", None, "", 0),
        ("pt:dre:3:por", "Decreto n.º 3/1900", "decreto", "3/1900", "1900-05-01", None, "unknown", "original", None, "", 0),
    ])
    pedacos = [
        ("pt:dre:1:por", "", "1.º", "Aprovação", "1.º", "", "É aprovado o Código do Trabalho.", "", "2009-02-17", None, 1),
        # artigo 238.º com uma redação anterior
        ("pt:dre:1:por", "Anexo — CÓDIGO DO TRABALHO", "238.º", "Duração do período de férias", "Anexo — CÓDIGO DO TRABALHO::238.º", "",
         "O período anual de férias tem a duração mínima de 22 dias úteis.", "", "2012-08-01", None, 10),
        ("pt:dre:1:por", "Anexo — CÓDIGO DO TRABALHO", "238.º", "Duração do período de férias", "Anexo — CÓDIGO DO TRABALHO::238.º", "",
         "Redação antiga: 25 dias.", "", "2009-02-17", "2012-08-01", 5),
        # artigo só com redação passada
        ("pt:dre:1:por", "Anexo — CÓDIGO DO TRABALHO", "239.º", "Revogado", "Anexo — CÓDIGO DO TRABALHO::239.º", "",
         "Texto que deixou de vigorar.", "", "2009-02-17", "2015-01-01", 11),
    ]
    pedacos += [("pt:dre:1:por", "Anexo — CÓDIGO DO TRABALHO", f"{n}.º", "Grande", f"Anexo — CÓDIGO DO TRABALHO::{n}.º", "",
                 "x" * 15_000, "", "2009-02-17", None, 100 + n) for n in range(300, 300 + artigos_grandes)]
    pedacos.append(("pt:dre:2:por", "", "1.º", "Taxa", "1.º", "", "A taxa é de 5 %.", "Revogado pela Portaria n.º 1/2021", "2020-01-11", None, 1))
    con.executemany("INSERT INTO pedacos (documento, parte, numero, epigrafe, chave, rotulo, texto, notas, desde, ate, ordem) "
                    "VALUES (?,?,?,?,?,?,?,?,?,?,?)", pedacos)
    con.commit()
    con.close()
    return caminho


def test_slug():
    assert construir.slug("pt:dre:632906:por") == "pt-dre-632906"
    assert construir.slug("eu:celex:32016R0679:por") == "eu-celex-32016r0679"


def test_diploma_grande_partido_com_indice_e_ancoras(tmp_path, monkeypatch):
    monkeypatch.setattr(construir, "_codigos", lambda con: [("Código do Trabalho", "pt:dre:1:por", "Lei n.º 7/2009")])
    site = tmp_path / "site"
    r = construir.construir(_indice(tmp_path / "i.sqlite"), None, site)
    assert r["diplomas"] == 3 and r["com_texto"] == 2 and r["partidos_em_paginas"] == 1
    indice = (site / "d" / "pt-dre-1.md").read_text(encoding="utf-8")
    assert "Índice dos artigos" in indice
    assert "[Artigo 238.º — Duração do período de férias](pt-dre-1/1.md#a10)" in indice
    assert "Artigo 239.º — Revogado (sem redação em vigor desde 2015-01-01)" in indice
    paginas = sorted((site / "d" / "pt-dre-1").glob("*.md"))
    assert len(paginas) >= 2
    assert all(len(p.read_text(encoding="utf-8")) < construir.LIMITE + 2_000 for p in paginas)
    p1 = paginas[0].read_text(encoding="utf-8")
    # a redação em vigor primeiro, a anterior junta, e a âncora da em vigor
    assert p1.index('<a id="a10"></a>') < p1.index("22 dias úteis") < p1.index("Redação anterior (de 2009-02-17 a 2012-08-01)")
    assert '<a id="a5"></a>' not in p1
    assert "## Anexo — CÓDIGO DO TRABALHO" in p1
    assert "Informação jurídica, não consulta jurídica" in p1
    manifesto = (site / "manifesto.tsv").read_text(encoding="utf-8").splitlines()
    assert "pt-dre-1\ta10\tpt:dre:1:por\tAnexo — CÓDIGO DO TRABALHO::238.º" in manifesto
    assert not any("\ta5\t" in linha for linha in manifesto)


def test_diploma_pequeno_numa_pagina_e_sem_texto(tmp_path, monkeypatch):
    monkeypatch.setattr(construir, "_codigos", lambda con: [])
    site = tmp_path / "site"
    construir.construir(_indice(tmp_path / "i.sqlite", artigos_grandes=0), None, site)
    assert not (site / "d" / "pt-dre-1").exists()
    portaria = (site / "d" / "pt-dre-2.md").read_text(encoding="utf-8")
    assert "Estado: revogado" in portaria and "Notas: Revogado pela Portaria n.º 1/2021" in portaria
    sem = (site / "d" / "pt-dre-3.md").read_text(encoding="utf-8")
    assert "não está no acervo" in sem


def test_listas_e_entrada(tmp_path, monkeypatch):
    monkeypatch.setattr(construir, "_codigos", lambda con: [("Código do Trabalho", "pt:dre:1:por", "Lei n.º 7/2009")])
    site = tmp_path / "site"
    construir.construir(_indice(tmp_path / "i.sqlite"), None, site)
    entrada = (site / "index.md").read_text(encoding="utf-8")
    assert "[lei](t/lei/index.md) (1)" in entrada and "[lista dos códigos](codigos.md)" in entrada
    assert "- [2009](2009.md) (1)" in (site / "t" / "lei" / "index.md").read_text(encoding="utf-8")
    ano = (site / "t" / "lei" / "2009.md").read_text(encoding="utf-8")
    assert "[Lei n.º 7/2009](../../d/pt-dre-1.md) — 2009-02-12 — em vigor — Aprova o Código do Trabalho" in ano
    assert "Código do Trabalho: [Lei n.º 7/2009](d/pt-dre-1.md)" in (site / "codigos.md").read_text(encoding="utf-8")


def test_numeros_por_ordem():
    numeros = ["12/2009", "7/2009", "100/2009", "s/n"]
    assert sorted(numeros, key=construir._numero_ordenavel) == ["7/2009", "12/2009", "100/2009", "s/n"]


def test_indice_e_listas_grandes_em_varias_paginas(tmp_path, monkeypatch):
    monkeypatch.setattr(construir, "_codigos", lambda con: [])
    monkeypatch.setattr(construir, "LIMITE", 200)
    site = tmp_path / "site"
    caminho = _indice(tmp_path / "i.sqlite", artigos_grandes=0)
    con = sqlite3.connect(caminho)
    con.executemany("INSERT INTO documentos VALUES (?,?,?,?,?,?,?,?,?,?,?)", [
        (f"pt:dre:{100 + n}:por", f"Portaria n.º {n}/2020", "portaria", f"{n}/2020", "2020-02-01", "Sumário " * 3, "in_force",
         "original", None, "", 0) for n in range(1, 15)])
    con.commit()
    con.close()
    construir.construir(caminho, None, site)
    # o código: páginas de artigos pequenas, o índice com os intervalos e os nomes dos artigos à parte
    indice = (site / "d" / "pt-dre-1.md").read_text(encoding="utf-8")
    assert "[Página 1](pt-dre-1/1.md): artigo 1.º (Articulado)" in indice
    assert "[Índice 1](pt-dre-1/indice-1.md)" in indice
    nomes = "".join(p.read_text(encoding="utf-8") for p in (site / "d" / "pt-dre-1").glob("indice-*.md"))
    assert "Artigo 238.º — Duração do período de férias](" in nomes
    # as portarias de 2020: várias páginas, com o intervalo de números na lista dos anos
    lista = (site / "t" / "portaria" / "index.md").read_text(encoding="utf-8")
    assert "- 2020 (15): [n.º 1/2020 a" in lista and "(2020-2.md)" in lista
    assert "página seguinte](2020-2.md)" in (site / "t" / "portaria" / "2020.md").read_text(encoding="utf-8")
