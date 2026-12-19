"""Legislação consolidada do DRE: sitemap e conversão de fragmentos para Markdown.

O texto consolidado vem dividido em fragmentos (artigos, capítulos, anexos...).
Cada fragmento tem uma identidade estável (`FragmentoId`) e cada versão dele um id
próprio (`FragmentoVersao.Id`), o que permite guardar cada versão uma só vez.
"""

from __future__ import annotations

import html
import json
import re
import xml.etree.ElementTree as ElementTree
from dataclasses import dataclass
from typing import Any

from leis_portugal.domain.identifiers import clean_date
from leis_portugal.sources.dre.client import DreApiError
from leis_portugal.sources.dre.constants import DRE_BASE_URL
from leis_portugal.sources.dre.html import DreHtmlConverter


_CONSOLIDATED_REF = re.compile(r"/dr/legislacao-consolidada/([^/]+)/(\d{4})-(\d+)")
_TAG = re.compile(r"<[^>]+>")
_LINK = re.compile(r"<a\b[^>]*href=\"?([^\"\s>]+)\"?[^>]*>(.*?)</a>", re.IGNORECASE | re.DOTALL)

# TipoFragmentoId do DRE -> nível de cabeçalho Markdown (None: corpo de texto).
FRAGMENT_LEVELS: dict[int, int | None] = {
    4: 2,
    12: 2,
    13: 2,
    5: 2,
    14: 2,  # Parte, Livro, Título, Subtítulo, Anexo
    1: 3,
    10: 3,  # Capítulo, Subcapítulo
    8: 4,  # Secção
    3: 5,
    9: 5,
    6: 5,  # Subsecção, Divisão, Subdivisão
    11: 6,
    2: 6,  # Artigo, Base
    15: None,
    7: None,
    16: None,
    17: None,
    18: None,
    0: None,  # preâmbulo, assinatura, números, alíneas
}
ARTICLE_TYPES = {11, 2}
DIVISION_LEVELS = {2, 3, 4, 5}


@dataclass(frozen=True)
class ConsolidatedEntry:
    url: str
    tipo: str
    ano: int
    frag_id: str
    lastmod: str | None = None


def parse_consolidated_ref(url: str) -> tuple[str, int, str]:
    """`…/dr/legislacao-consolidada/decreto-lei/2009-207631928` -> (`decreto-lei`, 2009, `207631928`)."""
    match = _CONSOLIDATED_REF.search(url or "")
    if not match:
        raise DreApiError(f"Ligação de legislação consolidada inválida: {url!r}")
    return match.group(1), int(match.group(2)), match.group(3)


def consolidated_entry(url: str, lastmod: str | None = None) -> ConsolidatedEntry:
    tipo, ano, frag_id = parse_consolidated_ref(url)
    return ConsolidatedEntry(url=url, tipo=tipo, ano=ano, frag_id=frag_id, lastmod=lastmod)


def parse_sitemap(xml_bytes: bytes) -> list[ConsolidatedEntry]:
    namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    entries = []
    for node in ElementTree.fromstring(xml_bytes).findall("s:url", namespace):
        url = (node.findtext("s:loc", default="", namespaces=namespace) or "").strip()
        lastmod = (node.findtext("s:lastmod", default="", namespaces=namespace) or "").strip()[:10] or None
        if _CONSOLIDATED_REF.search(url):
            entries.append(consolidated_entry(url, lastmod))
    return entries


def _plain(value: str | None) -> str:
    return re.sub(r"\s+", " ", html.unescape(_TAG.sub("", value or ""))).strip()


def _markdown_links(value: str) -> str:
    """HTML inline do DRE (com marcadores [L]…[/L]) -> Markdown com ligações absolutas."""
    text = (value or "").replace("[L]", "").replace("[/L]", "")
    text = _LINK.sub(lambda m: f"[{_plain(m.group(2))}]({DRE_BASE_URL + m.group(1) if m.group(1).startswith('/') else m.group(1)})", text)
    return re.sub(r"\s+", " ", html.unescape(_TAG.sub("", text))).strip()


def _link(match: re.Match[str]) -> str:
    href, raw = match.group(1), match.group(2)
    text = _plain(raw)
    # Um espaço dentro da ligação («n.º<a> 90/435/CEE</a>») fica fora dela, para as palavras não colarem.
    before = " " if raw[:1].isspace() else ""
    after = " " if raw[-1:].isspace() else ""
    if href.startswith("/"):
        return f"{before}[{text}]({DRE_BASE_URL}{href}){after}"
    if href.startswith(("http://", "https://")):
        return f"{before}[{text}]({href}){after}"
    # Ligações relativas do site antigo (`eurlex.asp?…`) não abrem em lado nenhum: fica o texto.
    return f"{before}{text}{after}"


def _plain_line(line: str) -> str:
    """Uma linha de texto simples do DRE, com as ligações `<a>` em Markdown.

    O DRE manda muitos fragmentos sem parágrafos, mas com ligações. Se sobrar HTML depois das ligações (uma
    etiqueta mal fechada no próprio DRE), a linha fica como veio: tirar as etiquetas à força apagava texto."""
    line = line.strip()
    if "<" not in line:
        return html.unescape(line)
    converted = _LINK.sub(_link, line)
    if _TAG.search(converted):
        return html.unescape(line)
    return html.unescape(converted)


# O DRE manda às vezes o fecho da ligação estragado: `</` + acento grave + caracteres de substituição
# (`</`\ufffd, da Comissão`), em vez de `</a>`. Medido a 18/12/2026: 57 diplomas consolidados.
_BROKEN_LINK_CLOSE = re.compile("</`\ufffd+")
# O mesmo estrago no fecho do `title` da ligação: `title="Link…!\ufffd2011/96/CE</a>` em vez de `">`.
_BROKEN_TITLE_CLOSE = re.compile('(<a\\b[^>]*?title="[^"<>]*?)!\ufffd+')


def _body_text(value: str) -> str:
    text = _BROKEN_LINK_CLOSE.sub("</a>", (value or "").replace("\x00", ""))
    text = _BROKEN_TITLE_CLOSE.sub(r'\1">', text)
    if not text.strip():
        return ""
    if re.search(r"<(p|table|br|div|ul|ol)\b", text, re.IGNORECASE):
        return DreHtmlConverter().convert(text).markdown
    # Uma ligação pode vir partida por uma mudança de linha («pelo <a href=…>Decreto-Lei\nn.º 50/2019</a>»):
    # converte-se no texto todo antes de o partir em linhas, senão cada metade ficava em HTML cru.
    text = re.sub(
        r"<a\b[^>]*>[^<]*</a>", lambda m: _LINK.sub(_link, m.group(0)) if "\n" in m.group(0) or "\r" in m.group(0) else m.group(0), text
    )
    lines = [_plain_line(line) for line in re.split(r"\r\n|\r|\n", text)]
    return "\n\n".join(line for line in lines if line)


def render_fragment(entry: dict[str, Any]) -> dict[str, Any]:
    """Uma entrada de `LegConsBase` -> versão de fragmento com Markdown pronto."""
    version = entry.get("FragmentoVersao") or {}
    fragment = entry.get("ConsolidacaoFragmento") or {}
    type_id = int(version.get("TipoFragmentoId") or 0)
    level = FRAGMENT_LEVELS.get(type_id)
    title = _plain(version.get("Tituo") or fragment.get("Name"))
    epigraph = _plain(version.get("Epigrafe"))
    heading = f"{title} — {epigraph}" if title and epigraph else title
    parts: list[str] = []
    if level and heading:
        parts.append(f"{'#' * level} {heading}")
    body = _body_text(version.get("Texto") or "")
    if body:
        parts.append(body)
    for note in (entry.get("Nota") or {}).get("List") or []:
        text = _markdown_links(note if isinstance(note, str) else json.dumps(note, ensure_ascii=False))
        if text:
            parts.append(f"> Nota: {text}")
    changes = []
    for change in (entry.get("AlteracoesList") or {}).get("List") or []:
        text = _markdown_links(change if isinstance(change, str) else json.dumps(change, ensure_ascii=False))
        if text:
            changes.append(text)
            parts.append(f"> {text}")
    return {
        "fragment_id": str(version.get("FragmentoId") or fragment.get("Id") or ""),
        "type": type_id,
        "heading": heading or None,
        "in_force_from": clean_date(version.get("DataEntradaVigor")),
        "changed_by": changes,
        "markdown": "\n\n".join(parts),
    }
