"""O site (`pages/`): as contagens que mostra conferem com o `reports/COBERTURA.md`, e cada página tem o que
precisa para ser encontrada (título, descrição, canonical, entrada no sitemap) sem pedidos a terceiros.

As contagens repetem-se no site, na imagem de partilha e no `COMUNICACAO.md`. Sem este teste ficam para trás
quando o acervo cresce: a 29/11/2026 o site ainda dizia 275 mil registos nacionais, e já eram 374 mil.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest


RAIZ = Path(__file__).resolve().parents[1]
PAGINAS = RAIZ / "pages"
if not (PAGINAS / "index.html").exists() or not (RAIZ / "reports" / "COBERTURA.md").exists():
    pytest.skip("pages/ ou reports/COBERTURA.md não estão nesta cópia", allow_module_level=True)
ENDERECO = "https://joaobarrosodev.github.io/leis-portugal/"
# Um número pode ficar até 2 % abaixo do relatório antes de o teste falhar: o acervo cresce todos os dias e
# não se quer um teste a falhar a cada milhar. Acima do relatório, só o arredondamento.
FOLGA = 0.02


def _tabela(texto: str, titulo: str) -> dict[str, int]:
    """As linhas `| nome | número |` da secção `## titulo` do relatório."""
    seccao = texto.split(f"## {titulo}", 1)[1].split("\n## ", 1)[0]
    return {nome.strip(): int(valor) for nome, valor in re.findall(r"^\| ([^|]+?) \| (\d+) \|$", seccao, re.M)}


@pytest.fixture(scope="module")
def cobertura() -> dict[str, int]:
    texto = (RAIZ / "reports" / "COBERTURA.md").read_text(encoding="utf-8")
    jurisdicao = _tabela(texto, "Por jurisdição")
    qualidade = _tabela(texto, "Qualidade do texto")
    return {
        "total": int(re.search(r"Documentos recolhidos: (\d+)", texto).group(1)),
        "portugal": jurisdicao["portugal"],
        "uniao-europeia": jurisdicao["european_union"],
        "regional": jurisdicao["regional"],
        "com-texto": qualidade["texto"],
        "so-pdf": qualidade["pdf"],
        "so-metadados": qualidade["metadados"],
        "vigencia-desconhecida": _tabela(texto, "Por estado de vigência")["unknown"],
        "relacoes": sum(_tabela(texto, "Relações registadas").values()),
    }


def _valor(escrito: str) -> tuple[int, int]:
    """«374 mil» → (374000, 1000); «1,4 milhões» → (1400000, 100000). O segundo é a unidade do arredondamento."""
    numero, palavra = re.fullmatch(r"([\d.,]+) (mil|milhões|milhão)", escrito.strip()).groups()
    escala = 1_000 if palavra == "mil" else 1_000_000
    casas = len(numero.split(",")[1]) if "," in numero else 0
    return round(float(numero.replace(".", "").replace(",", ".")) * escala), escala // 10**casas


def _confere(escrito: str, real: int, onde: str, arredondado: bool = True) -> None:
    valor, unidade = _valor(escrito)
    # «Mais de 460 mil» não pode passar do número real. Um valor arredondado pode passar uma unidade, para o
    # teste não falhar quando a contagem desce uns poucos registos (um PDF que ganha texto, por exemplo).
    acima = unidade if arredondado else 0
    assert valor - acima <= real, f"{onde}: «{escrito}» está acima do relatório ({real})"
    assert real - valor <= max(unidade, FOLGA * real), f"{onde}: «{escrito}» ficou para trás; o relatório diz {real}"


def _paginas() -> list[Path]:
    return sorted(PAGINAS.rglob("*.html"))


def test_contagens_do_site(cobertura):
    vistas = 0
    for pagina in _paginas():
        for chave, escrito in re.findall(r'data-conta="([^"]+)">([^<]+)<', pagina.read_text(encoding="utf-8")):
            _confere(escrito, cobertura[chave], f"{pagina.relative_to(RAIZ)} ({chave})")
            vistas += 1
    assert vistas >= 14  # as da página inicial e as da página dos dados


def test_contagens_na_imagem_de_partilha_e_no_comunicacao(cobertura):
    imagem = (RAIZ / ".github" / "social-preview.py").read_text(encoding="utf-8")
    _confere(re.search(r'\("([^"]+)", "diplomas e atos"\)', imagem).group(1), cobertura["total"], "social-preview.py")
    _confere(re.search(r'\("([^"]+)", "atos da UE"\)', imagem).group(1), cobertura["uniao-europeia"], "social-preview.py")

    comunicacao = (RAIZ / "COMUNICACAO.md").read_text(encoding="utf-8")
    totais = re.findall(r"[Mm]ais de (\d+ mil) (?:diplomas e atos|registos)", comunicacao)
    assert len(totais) >= 3
    totais += [f"{milhares} mil" for milhares in re.findall(r"more than (\d+),000 records", comunicacao)]  # os textos em inglês
    for escrito in totais:
        _confere(escrito, cobertura["total"], "COMUNICACAO.md (total)", arredondado=False)
    for escrito in re.findall(r"[Cc]erca de (\d+ mil) diplomas que só existem em PDF", comunicacao):
        _confere(escrito, cobertura["so-pdf"], "COMUNICACAO.md (só PDF)")
    for escrito in re.findall(r"[Cc]erca de (\d+ mil) atos da (?:UE|União Europeia)", comunicacao):
        _confere(escrito, cobertura["uniao-europeia"], "COMUNICACAO.md (UE)")
    for escrito in re.findall(r"[Cc]erca de ([\d,]+ milhões) de relações", comunicacao):
        _confere(escrito, cobertura["relacoes"], "COMUNICACAO.md (relações)")


def test_confere_apanha_um_numero_que_ficou_para_tras():
    with pytest.raises(AssertionError, match="ficou para trás"):
        _confere("275 mil", 374_110, "exemplo")
    with pytest.raises(AssertionError, match="acima"):
        _confere("463 mil", 461_317, "exemplo")
    with pytest.raises(AssertionError, match="acima"):
        _confere("462 mil", 461_317, "exemplo", arredondado=False)
    _confere("461 mil", 461_317, "exemplo")
    _confere("1,4 milhões", 1_420_276, "exemplo")


def test_cada_pagina_tem_o_que_precisa_para_ser_encontrada():
    sitemap = set(re.findall(r"<loc>([^<]+)</loc>", (PAGINAS / "sitemap.xml").read_text(encoding="utf-8")))
    esperadas = set()
    for pagina in _paginas():
        html = pagina.read_text(encoding="utf-8")
        onde = str(pagina.relative_to(RAIZ))
        endereco = ENDERECO + pagina.parent.relative_to(PAGINAS).as_posix().strip(".")
        endereco = endereco if endereco.endswith("/") else endereco + "/"
        esperadas.add(endereco)
        assert '<html lang="pt-PT">' in html, onde
        assert len(re.findall(r"<h1[ >]", html)) == 1, onde
        assert 10 <= len(re.search(r"<title>(.*?)</title>", html).group(1)) <= 70, onde
        assert 70 <= len(re.search(r'<meta name="description" content="(.*?)">', html).group(1)) <= 160, onde
        assert f'<link rel="canonical" href="{endereco}">' in html, onde
        assert f'<meta property="og:url" content="{endereco}">' in html, onde
        for bloco in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            json.loads(bloco)
    assert sitemap == esperadas


def test_o_site_nao_faz_pedidos_a_terceiros():
    """Fontes, estilo e scripts vêm do próprio site: quem o visita não é comunicado a mais ninguém."""
    for ficheiro in [*_paginas(), PAGINAS / "estilo.css", PAGINAS / "site.js"]:
        texto = ficheiro.read_text(encoding="utf-8")
        carregados = re.findall(r'<(?:script|img|iframe)[^>]*\ssrc="(https?:[^"]+)"', texto)
        carregados += re.findall(r'<link[^>]*rel="(?:stylesheet|preload|preconnect|dns-prefetch)"[^>]*href="(https?:[^"]+)"', texto)
        carregados += re.findall(r"url\((https?:[^)]+)\)", texto)
        assert not carregados, f"{ficheiro.relative_to(RAIZ)} carrega de fora: {carregados}"
    for fonte in re.findall(r"url\((fontes/[^)]+)\)", (PAGINAS / "estilo.css").read_text(encoding="utf-8")):
        assert (PAGINAS / fonte).is_file(), fonte


def test_ficheiros_locais_existem():
    """O que as páginas carregam do próprio site existe em `pages/` (ou é copiado para lá pelo `site.yml`)."""
    copiados = {"icone.png", "social-preview.png"}
    for pagina in _paginas():
        html = pagina.read_text(encoding="utf-8")
        locais = re.findall(r'<(?:img|script)[^>]*\ssrc="([^":]+)"', html)
        locais += re.findall(r'<link[^>]*rel="(?:icon|stylesheet|preload)"[^>]*href="([^":]+)"', html)
        assert locais, pagina
        for caminho in locais:
            ficheiro = (pagina.parent / caminho).resolve()
            assert ficheiro.is_file() or ficheiro.name in copiados, f"{pagina.relative_to(RAIZ)}: falta {caminho}"


def test_acessibilidade_basica():
    """O que a auditoria de 30/11/2026 corrigiu e não deve voltar atrás."""
    for pagina in _paginas():
        html = pagina.read_text(encoding="utf-8")
        onde = str(pagina.relative_to(RAIZ))
        assert not re.findall(r"<img(?![^>]*\salt=)[^>]*>", html), f"{onde}: imagem sem alt"
        assert not re.findall(r"<nav(?![^>]*\saria-label=)[^>]*>", html), f"{onde}: navegação sem nome"
        assert "<th>" not in html, f"{onde}: cabeçalho de tabela sem scope"
        # Um bloco que rola na horizontal tem de receber o foco, senão quem usa o teclado não o percorre.
        assert not re.findall(r"<pre(?![^>]*\stabindex=)[^>]*>", html), f"{onde}: <pre> sem tabindex"
        assert not re.findall(r'<div class="rolar"(?![^>]*\stabindex=)[^>]*>', html), f"{onde}: .rolar sem tabindex"
        assert not re.findall(r"<table(?![^>]*\saria-label)[^>]*>", html), f"{onde}: tabela sem nome"
