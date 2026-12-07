"""A leitura das páginas na medição do acervo estático (`avaliacao/estatico/abrir.py` e `medir.converter`)."""

import sys
from pathlib import Path

import pytest


PASTA = Path(__file__).resolve().parents[1] / "avaliacao" / "estatico"
if not (PASTA / "abrir.py").exists():
    pytest.skip("avaliacao/estatico/ não está nesta cópia", allow_module_level=True)
sys.path.insert(0, str(PASTA))

import abrir  # noqa: E402


@pytest.fixture
def site(tmp_path, monkeypatch):
    s = tmp_path / "site"
    (s / "d" / "pt-dre-1").mkdir(parents=True)
    (s / "index.md").write_text("# Entrada\n\n- [códigos](codigos.md)\n", encoding="utf-8")
    (s / "codigos.md").write_text("- Código: [Lei](d/pt-dre-1.md)\n", encoding="utf-8")
    (s / "d" / "pt-dre-1.md").write_text("- [Artigo 1.º](pt-dre-1/1.md#a7)\n- [Entrada](../index.md)\n", encoding="utf-8")
    (s / "d" / "pt-dre-1" / "1.md").write_text('<a id="a7"></a>\n### Artigo 1.º\n\nTexto.\n', encoding="utf-8")
    (s / "segredo.md").write_text("não ligado\n", encoding="utf-8")
    monkeypatch.setattr(abrir, "SITE", s)
    monkeypatch.setattr(abrir, "SESSOES", tmp_path / "sessoes")
    return s


def test_so_abre_a_entrada_e_as_ligacoes_vistas(site):
    assert abrir.abrir("l2", "/d/pt-dre-1.md").startswith("Erro")
    entrada = abrir.abrir("l2", "https://leis.exemplo/index.md")
    assert "](https://leis.exemplo/codigos.md)" in entrada
    assert "Lei](https://leis.exemplo/d/pt-dre-1.md)" in abrir.abrir("l2", "https://leis.exemplo/codigos.md")
    diploma = abrir.abrir("l2", "https://leis.exemplo/d/pt-dre-1.md")
    assert "](https://leis.exemplo/d/pt-dre-1/1.md#a7)" in diploma and "](https://leis.exemplo/index.md)" in diploma
    assert "Texto." in abrir.abrir("l2", "https://leis.exemplo/d/pt-dre-1/1.md#a7")
    assert abrir.abrir("l2", "https://leis.exemplo/segredo.md").startswith("Erro")
    assert abrir.abrir("l3", "https://leis.exemplo/d/pt-dre-1/1.md").startswith("Erro")  # outra sessão não viu nada


def test_nao_sai_do_site(site):
    abrir.abrir("l4", "/index.md")
    assert abrir.abrir("l4", "/../../etc/passwd").startswith("Erro")


def test_converter_enderecos():
    sys.path.insert(0, str(PASTA))
    import medir

    mapa = {("pt-dre-1", "a7"): "pt:dre:1:por|1.º"}
    assert medir.converter(["https://leis.exemplo/d/pt-dre-1/1.md#a7", "/d/pt-dre-1.md#a7", "/d/pt-dre-1/1.md"], mapa) == [
        "pt:dre:1:por|1.º", "pt:dre:1:por|1.º", "/d/pt-dre-1/1.md"]
