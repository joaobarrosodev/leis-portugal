"""A pesquisa de diplomas no browser (`rag/navegador/catalogo/`): o catálogo e os testes em JavaScript (com o Node)."""

from __future__ import annotations

import gzip
import json
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

import pytest


RAIZ = Path(__file__).resolve().parents[1]
PASTA = RAIZ / "rag" / "navegador" / "catalogo"
sys.path.insert(0, str(PASTA))

import construir  # noqa: E402


def test_construir(tmp_path):
    catalogo = tmp_path / "catalogo.jsonl.gz"
    registos = [
        {"id": "pt:dre:602073:por", "title": "Lei n.º 7/2009, de 12 de fevereiro", "official_number": "7/2009",
         "publication_date": "2009-02-12", "document_type": "lei", "legal_status": "in_force", "official_url": "https://exemplo/1"},
        {"id": "eu:celex:1", "title": "Regulamento\tcom tabulação", "official_number": None, "publication_date": None,
         "document_type": "regulation", "legal_status": None, "official_url": None},
    ]
    with gzip.open(catalogo, "wt", encoding="utf-8") as f:
        f.write("\n".join(json.dumps(r, ensure_ascii=False) for r in registos))
    n, _ = construir.construir(catalogo, tmp_path / "saida.tsv.gz")
    linhas = gzip.decompress((tmp_path / "saida.tsv.gz").read_bytes()).decode().split("\n")
    assert n == 2 and linhas[0].split("\t") == ["pt:dre:602073:por", "Lei n.º 7/2009, de 12 de fevereiro", "7/2009", "2009-02-12", "lei", "i",
                                                "https://exemplo/1", "", " lei 7/2009 de 12 de fevereiro 7/2009 #  "]
    assert linhas[1].split("\t") == ["eu:celex:1", "Regulamento com tabulação", "", "", "regulation", "u", "", "", " regulamento com tabulacao #  "]


def test_construir_com_o_sumario_do_export(tmp_path):
    export = tmp_path / "export.sqlite"
    con = sqlite3.connect(export)
    con.execute(f"CREATE TABLE documentos ({', '.join(construir.COLUNAS_EXPORT)}, outra TEXT)")
    con.execute("INSERT INTO documentos VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)", (
        "pt:dre:1:por", "Lei n.º 6/2006", "6/2006", "2006-02-27", "lei", "in_force", "https://exemplo/2",
        "Aprova o Novo Regime do\nArrendamento Urbano", "x"))
    con.commit()
    con.close()
    construir.construir(None, tmp_path / "saida.tsv.gz", export)
    campos = gzip.decompress((tmp_path / "saida.tsv.gz").read_bytes()).decode().split("\t")
    assert campos[7] == "Aprova o Novo Regime do Arrendamento Urbano"
    assert campos[8] == " lei 6/2006 6/2006 # aprova o novo regime do arrendamento urbano "


AMOSTRAS = [
    "Decreto-Lei n.º 98-A/2026, de 3 de Março", "Lei nº 7/2009", "Portaria n.° 12/2001/A", "Decisão nº 4-53, de 12 de Fevereiro de 1953",
    "Regulamento (UE) 2016/679 do Parlamento Europeu — RGPD", "Aviso n.o 5/2020", "Resolução da Assembleia da República n.º 1-B/99",
    "  ", "Lei n.º 7/2009\nlinha", "Ação «Coração» ÇÃO; São-Tomé/Príncipe", "anno 2009", "Código do Trabalho (CT)",
]


@pytest.mark.skipif(shutil.which("node") is None, reason="sem o Node")
def test_normalizar_igual_em_python_e_javascript():
    programa = ("import { normalizar } from " + json.dumps((PASTA / "procurar.mjs").as_uri()) + ";"
                "process.stdout.write(JSON.stringify(" + json.dumps(AMOSTRAS) + ".map(normalizar)));")
    r = subprocess.run(["node", "--input-type=module", "-e", programa], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    assert json.loads(r.stdout) == [construir.normalizar(a) for a in AMOSTRAS]


@pytest.mark.skipif(shutil.which("node") is None, reason="sem o Node")
def test_procurar_em_javascript():
    r = subprocess.run(["node", "--test", str(PASTA / "procurar.test.mjs")], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stdout + r.stderr
