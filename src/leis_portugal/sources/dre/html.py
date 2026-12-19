"""Conversão do HTML `TextoFormatado` do Diário da República para Markdown.

O DRE marca a estrutura apenas com classes de parágrafo (`paragraph-center`,
`paragraph-bold-center-14px`, ...). As divisões e os artigos são reconhecidos pelo
texto e a epígrafe que os segue é unida ao cabeçalho, no formato
`###### Artigo 1.º — Objeto`, o formato de todos os registos do acervo.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from urllib.parse import urljoin

from bs4 import BeautifulSoup, NavigableString, Tag

from leis_portugal.sources.dre.constants import DRE_BASE_URL


_ARTICLE = re.compile(r"^Artigo\s+\S+", re.IGNORECASE)
_DIVISIONS = (
    (re.compile(r"^(PARTE|LIVRO|T[ÍI]TULO|ANEXO)\b", re.IGNORECASE), "##"),
    (re.compile(r"^CAP[ÍI]TULO\b", re.IGNORECASE), "###"),
    (re.compile(r"^SEC[ÇC][ÃA]O\b", re.IGNORECASE), "####"),
    (re.compile(r"^(SUBSEC[ÇC][ÃA]O|DIVIS[ÃA]O)\b", re.IGNORECASE), "#####"),
)
# O que vem a seguir à palavra de uma divisão verdadeira: um número romano ou árabe, uma letra («SECÇÃO A»), um
# ordinal por extenso ou «único», «preliminar» («TÍTULO II», «CAPÍTULO ÚNICO», «Secção 2 - Atividades»).
_DIVISION_WORD = re.compile(
    r"^(PARTE|LIVRO|SUBT[ÍI]TULO|T[ÍI]TULO|ANEXO|SUBCAP[ÍI]TULO|CAP[ÍI]TULO|SUBSEC[ÇC][ÃA]O|SEC[ÇC][ÃA]O|SUBDIVIS[ÃA]O|DIVIS[ÃA]O)\b\s*",
    re.IGNORECASE,
)
_DIVISION_NUMBER = re.compile(
    r"^(?:[IVXLCDM]+|\d+|[A-Z])(?:\.?[ºª°])?(?:[-‑–][A-Z0-9]+)?(?![\wÀ-ÿ])"
    r"|^(?i:[úu]nic[oa]|preliminar|primeir[oa]|segund[oa]|terceir[oa]|quart[oa]|quint[oa]|sext[oa]|s[ée]tim[oa]|oitav[oa]"
    r"|non[oa]|d[ée]cim[oa])(?![\wÀ-ÿ])"
)
_HEADING_CLASSES = {"paragraph-center", "paragraph-bold-center", "paragraph-bold-center-14px"}
_EPIGRAPH_CLASSES = {"paragraph-bold-center-14px", "paragraph-bold-center"}
_TITLE_CLASS = "paragraph-title-bold-center-18px"
_DRE_DOCUMENT_LINK = re.compile(r"/dr/detalhe/[^/]+/[^/?#]*?-([0-9]+)(?:[/?#]|$)")
_BLOCK_TAGS = {"p", "table", "ul", "ol", "img", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "pre"}


@dataclass
class Conversion:
    markdown: str
    cited_dre_ids: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def _classes(tag: Tag) -> set[str]:
    return set(tag.get("class") or [])


def _escape_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", "<br>").strip()


class DreHtmlConverter:
    def __init__(self, base_url: str = DRE_BASE_URL) -> None:
        self.base_url = base_url

    def convert(self, html: str) -> Conversion:
        soup = BeautifulSoup(html or "", "html.parser")
        # O DRE põe às vezes o estilo das tabelas (`.Tbl2 { min-height:26px; } …`) dentro do
        # texto; sem isto, o CSS passava para o Markdown como um parágrafo.
        for tag in soup.find_all(["style", "script"]):
            tag.decompose()
        self._cited: list[str] = []
        blocks = [block for block in self._blocks(soup) if block[1].strip()]
        lines: list[str] = []
        index = 0
        # Profundidade de citação «…»: artigos transcritos num ato de alteração
        # não são artigos do próprio diploma.
        quote_depth = 0
        while index < len(blocks):
            kind, text, classes = blocks[index]
            if kind == "p" and _TITLE_CLASS in classes and not lines:
                lines.append(f"# {text.strip()}")
                index += 1
                continue
            quoted = quote_depth > 0 or text.lstrip().startswith("«")
            heading = self._heading_prefix(text) if kind == "p" and classes & _HEADING_CLASSES and not quoted else None
            quote_depth = max(0, quote_depth + text.count("«") - text.count("»"))
            if heading:
                title = re.sub(r"\s+", " ", text).strip()
                following = blocks[index + 1] if index + 1 < len(blocks) else None
                if (
                    following
                    and following[0] == "p"
                    and (
                        (following[2] & _EPIGRAPH_CLASSES and not self._heading_prefix(following[1]))
                        or (heading == "######" and following[2] & _HEADING_CLASSES and self._division_like_epigraph(following[1]))
                    )
                ):
                    epigraph = re.sub(r"\s+", " ", following[1]).strip()
                    title = f"{title} — {epigraph}"
                    index += 1
                lines.append(f"{heading} {title}")
            else:
                lines.append(text.strip())
            index += 1
        markdown = "\n\n".join(lines)
        markdown = re.sub(r"\n{3,}", "\n\n", markdown).strip()
        return Conversion(markdown=markdown, cited_dre_ids=list(dict.fromkeys(self._cited)))

    @staticmethod
    def _heading_prefix(text: str) -> str | None:
        stripped = text.strip()
        if _ARTICLE.match(stripped) and len(stripped) < 40:
            return "######"
        for pattern, prefix in _DIVISIONS:
            if pattern.match(stripped) and len(stripped) < 80:
                return prefix
        return None

    @classmethod
    def _division_like_epigraph(cls, text: str) -> bool:
        """A epígrafe de um artigo que começa pela palavra de uma divisão («Livro de reclamações», «Título executivo»,
        «Divisão de Informática»). Só se chama à linha logo a seguir a um «Artigo N.º» sem epígrafe.

        É divisão, e fica título, a linha com o número da divisão («TÍTULO II», «Capítulo II - Vertente de ensino»),
        «PARTE GERAL» ou «PARTE ESPECIAL» em maiúsculas e a palavra sozinha em maiúsculas («ANEXO»). O número seguido
        de uma palavra em minúscula é a epígrafe de um artigo que fala da divisão («Título VI da lei de enquadramento
        orçamental»)."""
        stripped = re.sub(r"\s+", " ", text).strip()
        if cls._heading_prefix(stripped) in (None, "######"):
            return False
        match = _DIVISION_WORD.match(stripped)
        if not match:
            return False
        rest = stripped[match.end() :]
        if not rest:
            return not stripped.isupper()
        number = _DIVISION_NUMBER.match(rest)
        if number:
            return bool(re.match(r"\s+[a-zà-ÿ]", rest[number.end() :]))
        if stripped.isupper() and re.match(r"(?:GERAL|ESPECIAL)\b", rest):
            return False
        return True

    def _blocks(self, node: Tag):
        """Percorre o documento e devolve (tipo, texto Markdown, classes) por bloco.

        Texto e etiquetas de linha (`<a>`, `<b>`, `<span>`…) seguidos, fora de um parágrafo, são um só bloco: o
        DRE põe às vezes uma ligação solta no meio de uma frase, e a frase não se parte em três."""
        run: list = []
        for child in list(node.children):
            if isinstance(child, NavigableString) or (isinstance(child, Tag) and self._is_inline(child)):
                run.append(child)
                continue
            yield from self._run(run)
            run = []
            if not isinstance(child, Tag):
                continue
            yield from self._block(child)
        yield from self._run(run)

    @staticmethod
    def _is_inline(tag: Tag) -> bool:
        name = tag.name.lower()
        if any(cls.startswith("paragraph") for cls in _classes(tag)):
            return False  # as classes de parágrafo do DRE marcam títulos e epígrafes
        return (
            name not in _BLOCK_TAGS
            and name not in {"br", "div", "style", "script"}
            and not any(isinstance(item, Tag) and item.name in _BLOCK_TAGS | {"br", "div"} for item in tag.descendants)
        )

    def _run(self, run: list):
        """Um troço de texto e etiquetas de linha seguidos.

        Só se junta num bloco quando há texto e etiquetas misturados; de outro modo, um bloco por texto e por
        etiqueta, como antes (uma etiqueta sozinha pode ser um título ou uma epígrafe, pelas classes)."""
        has_text = any(isinstance(item, NavigableString) and str(item).strip() for item in run)
        if not (has_text and any(isinstance(item, Tag) for item in run)):
            for item in run:
                if isinstance(item, Tag):
                    yield from self._block(item)
                elif str(item).strip():
                    yield ("text", str(item).strip(), set())
            return
        text = self._inline_children(run).strip()
        if text:
            yield ("text", text, set())

    def _block(self, child: Tag):
        name = child.name.lower()
        if name == "table":
            yield ("table", self._table(child), set())
        elif name in {"ul", "ol"}:
            items = [self._inline(item).strip() for item in child.find_all("li", recursive=False)]
            marker = "1." if name == "ol" else "-"
            yield ("list", "\n".join(f"{marker} {item}" for item in items if item), set())
        elif name == "img":
            yield ("img", self._image(child), set())
        elif name in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            yield ("p", self._inline(child), {"paragraph-center"})
        elif name == "p" or not any(isinstance(item, Tag) and item.name in _BLOCK_TAGS for item in child.descendants):
            yield ("p", self._inline(child), _classes(child))
        else:
            yield from self._blocks(child)

    def _image(self, tag: Tag) -> str:
        src = (tag.get("src") or "").strip()
        if not src:
            return ""
        return f"![{(tag.get('alt') or '').strip()}]({urljoin(self.base_url + '/', src)})"

    def _inline(self, node: Tag) -> str:
        return self._inline_children(node.children).strip()

    def _inline_children(self, children) -> str:
        """O Markdown de uma sequência de nós de linha, sem cortar as pontas.

        As pontas ficam para quem chama: um `<br>` ou um espaço no início de um `<span>` separa-o do que vem
        antes («decisão.<span><br>Elaboração» não pode dar «decisão.Elaboração»)."""
        parts: list[str] = []
        for child in children:
            if isinstance(child, NavigableString):
                parts.append(re.sub(r"[ \t\r\n]+", " ", str(child)))
                continue
            if not isinstance(child, Tag):
                continue
            name = child.name.lower()
            if name == "br":
                parts.append("\n")
            elif name == "a":
                raw = self._inline_children(child.children)
                text = raw.strip()
                href = (child.get("href") or "").strip()
                match = _DRE_DOCUMENT_LINK.search(href)
                if match:
                    self._cited.append(match.group(1))
                # Um espaço dentro da ligação fica fora dela, para as palavras não colarem.
                parts.append(" " if raw[:1].isspace() else "")
                if href and text and not href.startswith(("javascript:", "#")):
                    parts.append(f"[{text}]({urljoin(self.base_url + '/', href)})")
                else:
                    parts.append(text)
                parts.append(" " if raw[-1:].isspace() else "")
            elif name in {"b", "strong"}:
                text = self._inline(child).strip()
                parts.append(f"**{text}**" if text else "")
            elif name in {"i", "em"}:
                text = self._inline(child).strip()
                parts.append(f"*{text}*" if text else "")
            elif name == "img":
                parts.append(self._image(child))
            elif name == "table":
                parts.append("\n\n" + self._table(child) + "\n\n")
            else:
                parts.append(self._inline_children(child.children))
        text = re.sub(r" {2,}", " ", "".join(parts))
        return re.sub(r" *\n *", "\n", text)

    def _table(self, table: Tag) -> str:
        rows: list[list[str]] = []
        for row in table.find_all("tr"):
            cells = [_escape_cell(self._inline(cell)) for cell in row.find_all(["td", "th"], recursive=False)]
            if cells:
                rows.append(cells)
        if not rows:
            return ""
        width = max(len(row) for row in rows)
        rows = [row + [""] * (width - len(row)) for row in rows]
        header = "| " + " | ".join(rows[0]) + " |"
        separator = "| " + " | ".join(["---"] * width) + " |"
        body = ["| " + " | ".join(row) + " |" for row in rows[1:]]
        return "\n".join([header, separator, *body])
