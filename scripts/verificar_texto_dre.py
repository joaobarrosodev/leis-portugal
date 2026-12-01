"""O texto em vigor do acervo é igual, palavra a palavra, à legislação consolidada do DRE?

Para a Constituição e os códigos principais (os blocos dos códigos de `rag/perguntas_por_artigo.py`), compara o
texto publicado no `.md` de cada diploma com o texto consolidado que o Diário da República dá como em vigor numa
data. O relatório está em `reports/verificacao-dre.md`.

Dois passos, porque o primeiro precisa de rede (corre no Terminal, fora do sandbox) e o segundo não:

    python scripts/verificar_texto_dre.py recolher [--data AAAA-MM-DD] [--so pt:dre:…]
    python scripts/verificar_texto_dre.py comparar [--data AAAA-MM-DD]

O `recolher` guarda as respostas do DRE em bruto em `.cache/verificacao-dre/<data>/` (fora do git) e o `comparar`
escreve `reports/verificacao-dre/` (`resumo.json` e `diferencas.jsonl`).

**Como se compara.** O DRE dá o texto consolidado em fragmentos (artigos, divisões, preâmbulo), cada um com uma
identidade estável (`FragmentoId`) e um id por versão (`FragmentoVersao.Id`). O histórico do acervo
(`<diploma>.versoes.json`) guarda os mesmos ids. Uma unidade é um fragmento com título (artigo, base, divisão,
anexo) mais os fragmentos sem título que o seguem; o que vem antes do primeiro título é o preâmbulo. As unidades
dos dois lados emparelham-se pelo `FragmentoId` e comparam-se palavra a palavra, depois de `normalizar`.

- Lado do DRE: título (`Tituo`, ou o `Name` do fragmento) + epígrafe + o texto (`Texto`, HTML lido com o
  BeautifulSoup, sem o conversor do acervo). As notas e a lista de alterações do DRE não contam: não são lei.
- Lado do acervo: o corpo do `.md` publicado, sem as notas (`> `) e sem a marcação Markdown.

Cada unidade diferente recebe uma causa (`CAUSAS`), pelos ids de versão e por três comparações auxiliares: o
`.md` contra o Markdown guardado no histórico (o que mudou depois da recolha) e o Markdown guardado contra o
Markdown que o conversor do acervo faz hoje do texto do DRE (o que o DRE mudou sem nova versão).
"""

from __future__ import annotations

import argparse
import difflib
import html
import json
import re
import sys
import unicodedata
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "src"))

CACHE = RAIZ / ".cache" / "verificacao-dre"
SAIDA = RAIZ / "reports" / "verificacao-dre"

# A Constituição e os diplomas dos blocos dos códigos principais (`PILOTO` e `OUTROS_CODIGOS` em
# `rag/perguntas_por_artigo.py`), um por diploma: o IMI e o IMT estão no DL 287/2003, o ISV e o IUC na Lei
# 22-A/2007, o arrendamento e o resto do Código Civil no DL 47344.
DIPLOMAS: tuple[tuple[str, str], ...] = (
    ("data/portugal/constituicao/1976/decreto-aprovacao-constituicao-1976-04-10-502635.md", "Constituição da República Portuguesa"),
    ("data/portugal/decretos-leis/1966/decreto-lei-47344.md", "Código Civil"),
    ("data/portugal/leis/2009/lei-7-2009.md", "Código do Trabalho"),
    ("data/portugal/leis/2006/lei-6-2006.md", "NRAU"),
    ("data/portugal/decretos-leis/1995/decreto-lei-48-95.md", "Código Penal"),
    ("data/portugal/decretos-leis/1987/decreto-lei-78-87.md", "Código de Processo Penal"),
    ("data/portugal/leis/2013/lei-41-2013.md", "Código de Processo Civil"),
    ("data/portugal/decretos-leis/1999/decreto-lei-480-99.md", "Código de Processo do Trabalho"),
    ("data/portugal/leis/2009/lei-115-2009.md", "Código da Execução das Penas"),
    ("data/portugal/leis/2003/lei-100-2003.md", "Código de Justiça Militar"),
    ("data/portugal/leis/2014/lei-82-e-2014.md", "Código do IRS"),
    ("data/portugal/leis/2014/lei-2-2014.md", "Código do IRC"),
    ("data/portugal/decretos-leis/2008/decreto-lei-102-2008.md", "Código do IVA"),
    ("data/portugal/decretos-leis/2003/decreto-lei-287-2003.md", "Códigos do IMI e do IMT"),
    ("data/portugal/leis/1999/lei-150-99.md", "Código do Imposto do Selo"),
    ("data/portugal/leis/2007/lei-22-a-2007.md", "Códigos do ISV e do IUC"),
    ("data/portugal/decretos-leis/2010/decreto-lei-73-2010.md", "Código dos IEC"),
    ("data/portugal/decretos-leis/1998/decreto-lei-398-98.md", "Lei Geral Tributária"),
    ("data/portugal/decretos-leis/1999/decreto-lei-433-99.md", "Código de Procedimento e de Processo Tributário"),
    ("data/portugal/leis/2009/lei-110-2009.md", "Código dos Regimes Contributivos"),
    ("data/portugal/decretos-leis/2015/decreto-lei-4-2015.md", "Código do Procedimento Administrativo"),
    ("data/portugal/leis/2002/lei-15-2002.md", "Código de Processo nos Tribunais Administrativos"),
    ("data/portugal/leis/2014/lei-35-2014.md", "Lei Geral do Trabalho em Funções Públicas"),
    ("data/portugal/decretos-leis/2008/decreto-lei-18-2008.md", "Código dos Contratos Públicos"),
    ("data/portugal/leis/1999/lei-168-99.md", "Código das Expropriações"),
    ("data/portugal/leis/2013/lei-72-2013.md", "Código da Estrada"),
    ("data/portugal/decretos-leis/1986/decreto-lei-262-86.md", "Código das Sociedades Comerciais"),
    ("data/portugal/decretos-leis/2004/decreto-lei-53-2004.md", "Código da Insolvência"),
    ("data/portugal/decretos-leis/1999/decreto-lei-486-99.md", "Código dos Valores Mobiliários"),
    ("data/portugal/leis/2015/lei-119-2015.md", "Código Cooperativo"),
    ("data/portugal/decretos-leis/1986/decreto-lei-403-86.md", "Código do Registo Comercial"),
    ("data/portugal/decretos-leis/1984/decreto-lei-224-84.md", "Código do Registo Predial"),
    ("data/portugal/decretos-leis/1995/decreto-lei-131-95.md", "Código do Registo Civil"),
    ("data/portugal/decretos-leis/1995/decreto-lei-207-95.md", "Código do Notariado"),
    ("data/portugal/decretos-leis/2018/decreto-lei-110-2018.md", "Código da Propriedade Industrial"),
    ("data/portugal/decretos-leis/1985/decreto-lei-63-85.md", "Código do Direito de Autor"),
    ("data/portugal/decretos-leis/1990/decreto-lei-330-90.md", "Código da Publicidade"),
    ("data/portugal/leis/2015/lei-139-2015.md", "Estatuto da Ordem dos Contabilistas Certificados"),
)


# ------------------------------------------------------------------------------------------- recolha (rede)


def _historico(caminho: Path) -> dict[str, Any]:
    from leis_portugal.infrastructure.repository import Acervo

    historico = Acervo(RAIZ).read_history(caminho)
    if not historico:
        raise SystemExit(f"{caminho}: sem histórico de versões")
    return historico


def recolher(data: str, so: set[str] | None = None) -> None:
    """Pede ao DRE o texto consolidado em vigor em `data` e guarda-o em bruto, um ficheiro por diploma."""
    from leis_portugal.sources.dre.client import DreClient
    from leis_portugal.sources.dre.consolidated import parse_consolidated_ref

    pasta = CACHE / data
    pasta.mkdir(parents=True, exist_ok=True)
    cliente = DreClient()
    for caminho, nome in DIPLOMAS:
        historico = _historico(RAIZ / caminho)
        if so and historico["id"] not in so:
            continue
        destino = pasta / f"{historico['id'].split(':')[2]}.json"
        if destino.exists():
            print(f"já recolhido: {nome}")
            continue
        url = historico["consolidated_url"]
        tipo, ano, frag_id = parse_consolidated_ref(url)
        cabecalho = cliente.consolidated_header(tipo, ano, frag_id)
        legis_id = str(cabecalho["ConsolidadaConteudoDetalhe"]["DiplomaLegis"]["Id"])
        fragmentos = cliente.consolidated_snapshot(tipo, ano, frag_id, legis_id, data, cabecalho)
        if not fragmentos:
            print(f"SEM TEXTO: {nome} ({url})")
            continue
        conteudo = {"url": url, "data": data, "recolhido_em": date.today().isoformat(), "legis_id": legis_id, "fragmentos": fragmentos}
        temporario = destino.with_suffix(".tmp")
        temporario.write_text(json.dumps(conteudo, ensure_ascii=False), encoding="utf-8")
        temporario.replace(destino)
        print(f"{nome}: {len(fragmentos)} fragmentos")


# --------------------------------------------------------------------------------------------------- normalização

# Só a forma, dos dois lados, e por esta ordem:
# 1. Unicode NFC; fora os invisíveis (hífen condicional, espaços de largura zero, BOM);
# 2. aspas tipográficas para as retas: « » “ ” „ ‟ -> "  e  ‘ ’ ‚ ‛ -> ';
# 3. todos os espaços (incluindo o rígido e os finos) e quebras de linha contam como um só espaço;
# 4. um marcador de lista no início da linha («- » ou «1. », o que o conversor põe nas listas HTML) sai.
# A marcação de cada lado sai antes: `linhas_markdown` (acervo) e `linhas_html` (DRE).
_ASPAS = str.maketrans({"«": '"', "»": '"', "“": '"', "”": '"', "„": '"', "‟": '"', "‘": "'", "’": "'", "‚": "'", "‛": "'"})
_INVISIVEIS = dict.fromkeys(map(ord, "­​‌‍⁠﻿"), None)
_ESPACOS = re.compile(r"[\s  -   　]+")
_MARCADOR_LISTA = re.compile(r"^(?:-|1\.) +")


def normalizar(linhas: list[str]) -> list[str]:
    """As palavras de um texto já sem marcação, dado linha a linha."""
    palavras: list[str] = []
    for linha in linhas:
        linha = unicodedata.normalize("NFC", linha).translate(_INVISIVEIS).translate(_ASPAS)
        linha = _MARCADOR_LISTA.sub("", _ESPACOS.sub(" ", linha).strip())
        palavras.extend(linha.split(" ") if linha else [])
    return palavras


# Marcação Markdown do acervo. Os títulos são `###### Artigo 1.º — Epígrafe`: o « — » que junta o número e a
# epígrafe é do acervo, e sai o primeiro de cada título. As linhas `> ` são as notas e as alterações que o DRE
# mostra ao lado do texto: não são lei e não se comparam.
_TITULO_MD = re.compile(r"^#{1,6} +")
_IMAGEM_MD = re.compile(r"!\[[^\]]*\]\([^)]*\)")
_LIGACAO_MD = re.compile(r"\[([^\]]*)\]\((?:[^()\s]|\([^()\s]*\))*\)")
_NEGRITO_MD = re.compile(r"\*\*(.+?)\*\*")
_ITALICO_MD = re.compile(r"(?<![\w*])\*(?=\S)(.+?)(?<=\S)\*(?![\w*])")
_SEPARADOR_TABELA = re.compile(r"^\|(?: *:?-{3,}:? *\|)+$")
_CELULA = re.compile(r"(?<!\\)\|")


def linhas_markdown(texto: str) -> list[str]:
    """O Markdown do acervo sem marcação, linha a linha."""
    linhas = []
    for linha in texto.split("\n"):
        linha = linha.strip()
        if linha.startswith(">"):
            continue
        if _TITULO_MD.match(linha):
            linha = _TITULO_MD.sub("", linha).replace(" — ", " ", 1)
        if linha.startswith("|"):
            if _SEPARADOR_TABELA.match(linha):
                continue
            linha = _CELULA.sub(" ", linha).replace("\\|", "|")
        linha = linha.replace("<br>", " ")
        linha = _IMAGEM_MD.sub(" ", linha)
        linha = _LIGACAO_MD.sub(r"\1", linha)
        linha = _NEGRITO_MD.sub(r"\1", linha)
        linha = _ITALICO_MD.sub(r"\1", linha)
        linhas.append(linha)
    return linhas


_BLOCOS_HTML = ["p", "div", "li", "tr", "table", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "pre"]


def linhas_html(texto: str) -> list[str]:
    """O texto HTML do DRE, linha a linha: blocos e `<br>` em linhas, células separadas, sem imagens nem estilos.

    Lido com o BeautifulSoup e não com o conversor do acervo, para que um erro do conversor não se esconda."""
    from bs4 import BeautifulSoup

    sopa = BeautifulSoup((texto or "").replace("\x00", ""), "html.parser")
    for etiqueta in sopa.find_all(["style", "script", "img"]):
        etiqueta.decompose()
    for etiqueta in sopa.find_all("br"):
        etiqueta.replace_with("\n")
    for etiqueta in sopa.find_all(_BLOCOS_HTML):
        etiqueta.insert_before("\n")
        etiqueta.insert_after("\n")
    for etiqueta in sopa.find_all(["td", "th"]):
        etiqueta.insert_after(" ")
    return sopa.get_text().split("\n")


def _simples(valor: str | None) -> str:
    return _ESPACOS.sub(" ", html.unescape(re.sub(r"<[^>]+>", "", valor or ""))).strip()


def _so_letras(palavras: list[str]) -> list[str]:
    """As palavras só com letras e algarismos, em minúsculas: o que sobra quando a pontuação não conta."""
    return [limpa for palavra in palavras if (limpa := re.sub(r"\W", "", palavra.casefold()))]


# ------------------------------------------------------------------------------------------------------ unidades


@dataclass
class Unidade:
    """Um fragmento com título e os fragmentos sem título que o seguem."""

    chave: str  # FragmentoId do primeiro fragmento; «preâmbulo» para o que vem antes do primeiro título
    tipo: int
    titulo: str
    versoes: list[str] = field(default_factory=list)  # FragmentoVersao.Id de cada fragmento
    textos: list[str] = field(default_factory=list)  # um por fragmento


def agrupar(fragmentos: list[tuple[str, str, int, str, str]]) -> list[Unidade]:
    """(FragmentoId, FragmentoVersao.Id, TipoFragmentoId, título, texto) pela ordem -> unidades.

    Uma unidade começa em cada fragmento de um tipo com nível de título (`FRAGMENT_LEVELS`): é o mesmo critério dos
    dois lados, e não depende do texto."""
    from leis_portugal.sources.dre.consolidated import FRAGMENT_LEVELS

    unidades: list[Unidade] = []
    for fragmento_id, versao_id, tipo, titulo, texto in fragmentos:
        if FRAGMENT_LEVELS.get(tipo) is not None or not unidades:
            if FRAGMENT_LEVELS.get(tipo) is None:
                unidades.append(Unidade("preâmbulo", tipo, "(antes do primeiro título)"))
            else:
                unidades.append(Unidade(fragmento_id, tipo, titulo))
        unidades[-1].versoes.append(versao_id)
        unidades[-1].textos.append(texto)
    return unidades


def _cabecalho_dre(item: dict[str, Any]) -> str:
    """Título e epígrafe de um fragmento do DRE, só nos tipos com nível de título."""
    from leis_portugal.sources.dre.consolidated import FRAGMENT_LEVELS

    versao = item.get("FragmentoVersao") or {}
    if FRAGMENT_LEVELS.get(int(versao.get("TipoFragmentoId") or 0)) is None:
        return ""
    titulo = _simples(versao.get("Tituo") or (item.get("ConsolidacaoFragmento") or {}).get("Name"))
    return " ".join(parte for parte in (titulo, _simples(versao.get("Epigrafe"))) if parte)


def unidades_dre(itens: list[dict[str, Any]]) -> list[Unidade]:
    """As unidades do DRE; o texto de cada fragmento fica em linhas já sem marcação.

    Nos fragmentos com nível de título conta o título (`Tituo`, ou o `Name` do fragmento) e a epígrafe; nos outros
    (preâmbulo, assinatura, números) só o texto."""
    fragmentos = []
    for item in itens:
        versao = item.get("FragmentoVersao") or {}
        fragmento = item.get("ConsolidacaoFragmento") or {}
        tipo = int(versao.get("TipoFragmentoId") or 0)
        cabecalho = _cabecalho_dre(item)
        linhas = ([cabecalho] if cabecalho else []) + linhas_html(versao.get("Texto") or "")
        fragmentos.append((str(versao.get("FragmentoId") or fragmento.get("Id") or ""), str(versao.get("Id") or ""), tipo,
                           cabecalho, "\n".join(linhas)))
    return agrupar(fragmentos)


def _fins_de_linha(texto: str) -> str:
    return texto.replace("\r\n", "\n").replace("\r", "\n")


def blocos_por_fragmento(corpo: str, fragmentos: list[tuple[str, str]]) -> tuple[dict[str, list[str]], int]:
    """Reparte o corpo publicado pelos fragmentos do histórico de que saiu.

    O `.md` é o título do registo e, a seguir, o Markdown de cada fragmento, separados por linhas em branco
    (`render_version`). Os blocos alinham-se com os do histórico (`difflib`); um bloco mudado depois fica no
    fragmento do bloco com que alinha, e um bloco a mais no fragmento anterior. Devolve também o número de blocos
    do `.md` sem par igual no histórico."""
    blocos_md = _fins_de_linha(corpo).strip().split("\n\n")[1:]
    blocos_hist: list[str] = []
    dono: list[str] = []
    for versao_id, markdown in fragmentos:
        for bloco in _fins_de_linha(markdown).split("\n\n"):
            blocos_hist.append(bloco)
            dono.append(versao_id)
    repartidos: dict[str, list[str]] = {versao_id: [] for versao_id, _ in fragmentos}
    ultimo = dono[0] if dono else ""
    sem_par = 0
    for operacao, i1, i2, j1, j2 in difflib.SequenceMatcher(None, blocos_md, blocos_hist, autojunk=False).get_opcodes():
        if operacao == "insert":  # blocos do histórico que o .md não tem
            ultimo = dono[j2 - 1]
            continue
        for k in range(i1, i2):
            if operacao in ("equal", "replace") and j1 + (k - i1) < j2:
                ultimo = dono[j1 + (k - i1)]
            repartidos.setdefault(ultimo, []).append(blocos_md[k])
            sem_par += operacao != "equal"
    return repartidos, sem_par


def diferencas(acervo: list[str], dre: list[str], trechos: int = 3) -> tuple[int, list[dict[str, str]]]:
    """Palavras diferentes (o maior dos dois lados em cada troço diferente) e os primeiros troços, com contexto."""
    total = 0
    exemplos = []
    for operacao, i1, i2, j1, j2 in difflib.SequenceMatcher(None, acervo, dre, autojunk=False).get_opcodes():
        if operacao == "equal":
            continue
        total += max(i2 - i1, j2 - j1)
        if len(exemplos) < trechos:
            exemplos.append({
                "acervo": " ".join(acervo[max(0, i1 - 4):i2 + 4])[:400],
                "dre": " ".join(dre[max(0, j1 - 4):j2 + 4])[:400],
            })
    return total, exemplos


# --------------------------------------------------------------------------------------------------------- causas

CAUSAS = {
    "md_atrasado": "versão diferente: o histórico do acervo já tem a versão em vigor, mas o .md mostra uma anterior",
    "dre_mais_novo": "versão diferente: o DRE tem uma versão do fragmento que o acervo não tem",
    "acervo_outra_versao": "versão diferente: o acervo mostra outra versão que tem no histórico",
    "dre_mudou_sem_versao": "versão diferente: o DRE mudou o texto sem mudar o id da versão",
    "numeracao_corrigida": "correção do acervo: número de artigo corrigido (fix_article_numbers)",
    "editado_depois": "o .md mudou depois da recolha, fora dos títulos",
    "html_cru": "erro nosso de conversão: o .md tem etiquetas HTML do DRE por converter; sem elas, as palavras são as do DRE",
    "formatacao": "formatação que escapou à normalização (as mesmas letras e algarismos, pela mesma ordem)",
    "conversao": "o conversor do acervo mudou palavras (candidato a erro nosso)",
    "falta_no_acervo": "artigo que falta no acervo",
    "falta_no_dre": "artigo que falta no DRE",
}


def _titulos_so(antes: str, depois: str) -> bool:
    """Só mudaram linhas de título entre dois Markdowns."""
    mudadas = [linha for linha in difflib.ndiff(antes.split("\n"), depois.split("\n")) if linha[:1] in "+-"]
    return bool(mudadas) and all(linha[2:].startswith("#") for linha in mudadas)


_ETIQUETA = re.compile(r"<[^>]+>")


def sem_etiquetas(texto: str) -> list[str]:
    """As palavras de um texto com as etiquetas HTML tiradas à letra (`<…>`), sem as interpretar.

    Serve para ver se o que separa os dois lados é só HTML por converter: o mesmo corte dos dois lados, mesmo
    quando o HTML do DRE está mal formado e um leitor de HTML o leria de outra maneira."""
    texto = html.unescape(_ETIQUETA.sub(" ", texto.replace("<br>", " ")))
    return normalizar(linhas_markdown(texto))


def _render_dre(item: dict[str, Any]) -> str:
    """O Markdown que o conversor do acervo faz hoje deste fragmento do DRE, sem as notas."""
    from leis_portugal.sources.dre.consolidated import render_fragment

    return render_fragment({**item, "Nota": {}, "AlteracoesList": {}})["markdown"]


# ---------------------------------------------------------------------------------------------------- comparação


def comparar_diploma(caminho: Path, nome: str, recolha: dict[str, Any], data: str) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    from leis_portugal.domain.history import version_at
    from leis_portugal.infrastructure.repository import Acervo
    from leis_portugal.sources.dre.consolidated import ARTICLE_TYPES

    acervo = Acervo(RAIZ)
    registo, corpo = acervo.read(caminho)
    historico = acervo.read_history(caminho)
    fragmentos_hist = historico["fragments"]
    mostrada = version_at(historico, registo.version.consolidation_date) or historico["versions"][0]
    em_vigor = version_at(historico, data) or historico["versions"][0]

    # O lado do acervo: o .md publicado, repartido pelos fragmentos da versão que mostra.
    lista = [(chave, fragmentos_hist[chave]["markdown"]) for chave in mostrada["fragments"] if fragmentos_hist[chave]["markdown"]]
    repartidos, sem_par = blocos_por_fragmento(corpo, lista)
    nossas = agrupar([
        (fragmentos_hist[chave]["fragment_id"], chave, fragmentos_hist[chave]["type"], fragmentos_hist[chave]["heading"] or "",
         "\n\n".join(repartidos.get(chave, [])))
        for chave in mostrada["fragments"]
    ])
    historico_md = {chave: fragmentos_hist[chave]["markdown"] for chave in mostrada["fragments"]}
    em_vigor_por_fragmento = {fragmentos_hist[chave]["fragment_id"]: chave for chave in em_vigor["fragments"]}
    no_historico = {fragmento["fragment_id"] for fragmento in fragmentos_hist.values()}

    itens = recolha["fragmentos"]
    deles = unidades_dre(itens)
    item_por_versao = {str((item.get("FragmentoVersao") or {}).get("Id") or ""): item for item in itens}
    versoes_so_do_dre = set(item_por_versao) - set(fragmentos_hist)

    por_chave_nossa = {unidade.chave: unidade for unidade in nossas}
    por_chave_deles = {unidade.chave: unidade for unidade in deles}
    ordem = [unidade.chave for unidade in deles] + [chave for chave in por_chave_nossa if chave not in por_chave_deles]

    resumo: dict[str, Any] = {
        "diploma": nome, "id": registo.id, "caminho": str(caminho.relative_to(RAIZ)), "url_dre": recolha["url"],
        "versao_mostrada": mostrada["date"], "versao_em_vigor_no_historico": em_vigor["date"],
        "unidades_dre": len(deles), "unidades_acervo": len(nossas),
        "artigos_dre": sum(1 for unidade in deles if unidade.tipo in ARTICLE_TYPES),
        "artigos_acervo": sum(1 for unidade in nossas if unidade.tipo in ARTICLE_TYPES),
        "palavras_dre": 0, "palavras_acervo": 0, "unidades_iguais": 0, "blocos_md_sem_par_no_historico": sem_par,
        "unidades_por_causa": {}, "palavras_por_causa": {}, "artigos_por_causa": {},
    }
    linhas: list[dict[str, Any]] = []
    for chave in ordem:
        nossa, deles_u = por_chave_nossa.get(chave), por_chave_deles.get(chave)
        palavras_nossas = normalizar(linhas_markdown("\n\n".join(nossa.textos))) if nossa else []
        palavras_deles = normalizar("\n".join(deles_u.textos).split("\n")) if deles_u else []
        resumo["palavras_acervo"] += len(palavras_nossas)
        resumo["palavras_dre"] += len(palavras_deles)
        if nossa and deles_u and palavras_nossas == palavras_deles:
            resumo["unidades_iguais"] += 1
            continue
        if not nossa:
            outra = em_vigor_por_fragmento.get(chave)
            causa = "md_atrasado" if outra and em_vigor is not mostrada else ("acervo_outra_versao" if chave in no_historico else "falta_no_acervo")
        elif not deles_u:
            # Uma divisão que a versão nova tira (renumerada ou revogada) falta do lado que tem a versão nova.
            if em_vigor is not mostrada and chave not in {fragmentos_hist[v]["fragment_id"] for v in em_vigor["fragments"]}:
                causa = "md_atrasado"
            elif versoes_so_do_dre:
                causa = "dre_mais_novo"
            else:
                causa = "falta_no_dre"
        elif nossa.versoes != deles_u.versoes:
            em_vigor_ids = [em_vigor_por_fragmento.get(fragmentos_hist[v]["fragment_id"]) for v in nossa.versoes]
            if em_vigor is not mostrada and set(deles_u.versoes) <= set(fragmentos_hist) and set(deles_u.versoes) & set(em_vigor_ids):
                causa = "md_atrasado"
            elif set(deles_u.versoes) <= set(fragmentos_hist):
                causa = "acervo_outra_versao"
            else:
                causa = "dre_mais_novo"
        else:
            md_publicado = "\n\n".join(nossa.textos)
            md_historico = "\n\n".join(historico_md[v] for v in nossa.versoes if historico_md[v])
            palavras_historico = normalizar(linhas_markdown(md_historico))
            palavras_render = normalizar(linhas_markdown("\n\n".join(
                markdown for v in deles_u.versoes if (markdown := _render_dre(item_por_versao[v])))))
            bruto_dre = "\n".join(_cabecalho_dre(item_por_versao[v]) + "\n" + ((item_por_versao[v].get("FragmentoVersao") or {}).get("Texto") or "")
                                  for v in deles_u.versoes)
            if palavras_nossas != palavras_historico:
                causa = "numeracao_corrigida" if _titulos_so(md_historico, md_publicado) else "editado_depois"
            elif palavras_historico != palavras_render:
                causa = "dre_mudou_sem_versao"
            elif _so_letras(palavras_nossas) == _so_letras(palavras_deles):
                causa = "formatacao"
            elif _ETIQUETA.search(md_publicado.replace("<br>", "")) and sem_etiquetas(md_publicado) == sem_etiquetas(bruto_dre):
                causa = "html_cru"
            else:
                causa = "conversao"
        n, trechos = diferencas(palavras_nossas, palavras_deles)
        unidade = deles_u or nossa
        artigo = unidade.tipo in ARTICLE_TYPES
        resumo["unidades_por_causa"][causa] = resumo["unidades_por_causa"].get(causa, 0) + 1
        resumo["palavras_por_causa"][causa] = resumo["palavras_por_causa"].get(causa, 0) + n
        if artigo:
            resumo["artigos_por_causa"][causa] = resumo["artigos_por_causa"].get(causa, 0) + 1
        linhas.append({
            "diploma": nome, "caminho": resumo["caminho"], "unidade": unidade.titulo[:200], "fragmento": chave,
            "artigo": artigo, "causa": causa, "palavras_diferentes": n,
            "versoes_acervo": nossa.versoes if nossa else [], "versoes_dre": deles_u.versoes if deles_u else [],
            "trechos": trechos,
        })
    return resumo, linhas


def comparar(data: str, saida: Path = SAIDA) -> None:
    pasta = CACHE / data
    resumos, todas = [], []
    for caminho, nome in DIPLOMAS:
        caminho = RAIZ / caminho
        recolhido = pasta / f"{_historico(caminho)['id'].split(':')[2]}.json"
        if not recolhido.exists():
            print(f"por recolher: {nome}")
            continue
        resumo, linhas = comparar_diploma(caminho, nome, json.loads(recolhido.read_text(encoding="utf-8")), data)
        resumos.append(resumo)
        todas.extend(linhas)
        print(f"{nome}: {resumo['unidades_iguais']}/{resumo['unidades_dre']} unidades iguais; {resumo['unidades_por_causa']}")
    totais: dict[str, Any] = {"data": data, "diplomas": len(resumos)}
    for campo in ("unidades_dre", "unidades_acervo", "artigos_dre", "artigos_acervo", "palavras_dre", "palavras_acervo",
                  "unidades_iguais", "blocos_md_sem_par_no_historico"):
        totais[campo] = sum(resumo[campo] for resumo in resumos)
    for campo in ("unidades_por_causa", "palavras_por_causa", "artigos_por_causa"):
        totais[campo] = {causa: sum(resumo[campo].get(causa, 0) for resumo in resumos) for causa in CAUSAS}
    saida.mkdir(parents=True, exist_ok=True)
    (saida / "resumo.json").write_text(
        json.dumps({"totais": totais, "causas": CAUSAS, "diplomas": resumos}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    with (saida / "diferencas.jsonl").open("w", encoding="utf-8") as ficheiro:
        for linha in todas:
            ficheiro.write(json.dumps(linha, ensure_ascii=False) + "\n")
    print(json.dumps(totais, ensure_ascii=False, indent=1))


# ------------------------------------------------------------------------------------------------ linha de comandos


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("passo", choices=("recolher", "comparar"))
    parser.add_argument("--data", default=date.today().isoformat(), help="data do texto em vigor (por omissão, hoje)")
    parser.add_argument("--so", nargs="*", help="só estes ids (pt:dre:…:por)")
    parser.add_argument("--saida", type=Path, default=SAIDA, help="pasta dos resultados do comparar (por omissão, reports/verificacao-dre)")
    args = parser.parse_args(argv)
    if args.passo == "recolher":
        recolher(args.data, set(args.so) if args.so else None)
    else:
        comparar(args.data, args.saida)


if __name__ == "__main__":
    main()
