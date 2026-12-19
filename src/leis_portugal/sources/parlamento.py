"""Iniciativas legislativas da Assembleia da República (dados abertos do parlamento.pt).

A página dos dados abertos (`/Cidadania/Paginas/DadosAbertos.aspx`) diz que os dados «podem ser
livremente reutilizados por qualquer instituição ou pessoa para a criação de novos conteúdos, devendo
apenas ser mencionada a fonte (Assembleia da República)». Cada conjunto tem a sua página, com uma
pasta por legislatura; os ficheiros saem de `app.parlamento.pt/webutils/docs/doc.<ext>?path=<token>&fich=<nome>`.
O `path` é um token que muda: parte-se sempre das páginas das pastas e escolhe-se o ficheiro pelo nome.

- **Iniciativas** (`IniciativasXVI_json.txt`): uma lista JSON com uma iniciativa por objeto (tipo,
  número, título, autores, fases com as votações, as comissões e as publicações no DAR) e a ligação
  ao texto da iniciativa (.docx, .doc ou .pdf), que não vem no JSON.
- **Diplomas aprovados** (`DiplomasXVI_json.txt`): o número da lei, a publicação no DR e as
  iniciativas de origem. A fase «Lei (Publicação DR)» de uma iniciativa aponta para o diploma pelo
  `TextosAprovados` (= `Id` do diploma).

Dados pessoais: guardam-se os deputados, os grupos parlamentares e os membros do Governo, no exercício
de funções públicas. Não se guardam os convidados das audições nem os peticionários.
"""

from __future__ import annotations

import html
import io
import json
import re
import shutil
import zipfile
from dataclasses import dataclass, field
from urllib.parse import parse_qs, urljoin, urlparse
from xml.etree import ElementTree

from leis_portugal.domain.identifiers import slugify
from leis_portugal.domain.record import (
    Identifiers,
    Integrity,
    LegalRecord,
    Provenance,
    Relationship,
    Reuse,
    Source,
    Version,
)
from leis_portugal.errors import FetchError, MetadataError
from leis_portugal.infrastructure.http import HttpClient
from leis_portugal.sources.cnpd import WORD_MAGIC, word_text
from leis_portugal.sources.content import SourceContent, SourceDocument
from leis_portugal.sources.decisions import reflow, sha256
from leis_portugal.sources.pdftext import extract


SITE_URL = "https://www.parlamento.pt"
OPEN_DATA_URL = f"{SITE_URL}/Cidadania/Paginas/DadosAbertos.aspx"
INITIATIVES_URL = f"{SITE_URL}/Cidadania/Paginas/DAIniciativas.aspx"
DIPLOMAS_URL = f"{SITE_URL}/Cidadania/Paginas/DADiplomasAprovados.aspx"
SOURCE_ID = "parlamento"
SOURCE_NAME = "Assembleia da República"
RETRIEVAL_METHOD = (
    "Dados abertos da Assembleia da República (ficheiros JSON de Iniciativas e de Diplomas Aprovados por legislatura) "
    "e o texto de cada iniciativa pela ligação que os dados indicam; não é uma API"
)
REUSE = Reuse(
    status="permitted_with_conditions",
    attribution="Assembleia da República (www.parlamento.pt), dados abertos",
    reference=OPEN_DATA_URL,
    notes=(
        "Os dados abertos «podem ser livremente reutilizados por qualquer instituição ou pessoa para a criação de novos "
        "conteúdos, devendo apenas ser mencionada a fonte (Assembleia da República)». O texto da iniciativa é o que a AR "
        "publica; a versão oficial é a do Diário da Assembleia da República."
    ),
)

# Os tipos que mudam a lei: a ordem por omissão da recolha.
LEGISLATIVE_TYPES = ("Proposta de Lei", "Projeto de Lei", "Projeto de Revisão Constitucional", "Apreciação Parlamentar")

# Diplomas (Tipo) que o acervo tem do Diário da República: pasta em `data/portugal/` e tipo nos ids `pt:numero:`.
DIPLOMA_TYPES = {
    "Lei": ("leis", "lei"),
    "Lei Orgânica": ("leis-organicas", "lei-organica"),
    "Lei Constitucional": ("leis-constitucionais", "lei-constitucional"),
    "Resolução da Assembleia da República": ("resolucoes-assembleia-republica", "resolucao-assembleia-republica"),
    "Resolução": ("resolucoes-assembleia-republica", "resolucao-assembleia-republica"),
}

DIPLOMA_DIRECTORIES = {slug: directory for directory, slug in DIPLOMA_TYPES.values()}

ROMAN = re.compile(r"^(?:X{0,3})(?:IX|IV|V?I{0,3})$")


# --- listagem dos ficheiros ------------------------------------------------------------------

_FOLDER = re.compile(r'title="Pasta ([^"]+)"[^>]*href="([^"]+)"')
_FILE = re.compile(r"https?://app\.parlamento\.pt/webutils/docs/doc\.\w+\?[^\"'<> ]+")


def parse_folders(page: str) -> dict[str, str]:
    """Pastas de uma página de dados abertos: nome («XVI Legislatura») -> URL absoluto."""
    return {html.unescape(name): urljoin(SITE_URL, html.unescape(href)) for name, href in _FOLDER.findall(page)}


def parse_files(page: str) -> dict[str, str]:
    """Ficheiros de uma pasta: nome (`fich=`) -> URL de descarga."""
    found: dict[str, str] = {}
    for match in _FILE.finditer(page):
        url = html.unescape(match.group(0))
        name = parse_qs(urlparse(url).query).get("fich", [""])[0]
        if name and name not in found:
            found[name] = url
    return found


def legislature_of(folder: str) -> str | None:
    """«XVI Legislatura» -> «XVI»; a Constituinte e as pastas sem número romano ficam de fora."""
    match = re.fullmatch(r"\s*([IVXL]+)\s+Legislatura\s*", folder)
    return match.group(1) if match and ROMAN.match(match.group(1)) else None


# --- leitura dos registos --------------------------------------------------------------------


@dataclass
class Diploma:
    id: str
    kind: str
    number: str | None
    year: str | None
    title: str | None
    publication: dict | None = None

    @property
    def label(self) -> str:
        return f"{self.kind} n.º {self.number}/{self.year}" if self.number and self.year else self.kind

    @property
    def numbered_target(self) -> str | None:
        known = DIPLOMA_TYPES.get(self.kind)
        if not known or not self.number or not self.year:
            return None
        return f"pt:numero:{known[1]}:{self.number}/{self.year}"


def parse_diplomas(data: list[dict]) -> dict[str, Diploma]:
    found: dict[str, Diploma] = {}
    for item in data or []:
        if not isinstance(item, dict) or not item.get("Id"):
            continue
        publications = item.get("Publicacao") or []
        number = (item.get("Numero") or "").strip()
        # A letra do número está à parte: Lei n.º 45-A/2024 é Numero "45" e Numero2 "A"
        # (nas deliberações, "PL" ou "CP": Deliberação n.º 3-PL/2024).
        suffix = (item.get("Numero2") or "").strip()
        if number and suffix:
            number = f"{number}-{suffix}"
        found[str(item["Id"])] = Diploma(
            id=str(item["Id"]),
            kind=(item.get("Tipo") or "Diploma").strip(),
            number=number or None,
            year=(item.get("AnoCivil") or "").strip() or None,
            title=(item.get("Titulo") or "").strip() or None,
            publication=publications[0] if publications else None,
        )
    return found


@dataclass
class Initiative:
    raw: dict
    dataset_url: str
    dataset_sha256: str
    diplomas: dict[str, Diploma] = field(default_factory=dict)

    @property
    def id(self) -> str:
        return str(self.raw["IniId"])

    @property
    def kind(self) -> str:
        return (self.raw.get("IniDescTipo") or "Iniciativa").strip()

    @property
    def number(self) -> str:
        return str(self.raw.get("IniNr") or "").strip()

    @property
    def legislature(self) -> str:
        return str(self.raw.get("IniLeg") or "").strip()

    @property
    def official_number(self) -> str:
        return f"{self.number}/{self.legislature}"

    @property
    def title(self) -> str:
        return f"{self.kind} n.º {self.official_number}"

    @property
    def text_url(self) -> str | None:
        url = (self.raw.get("IniLinkTexto") or "").strip()
        return url or None

    @property
    def events(self) -> list[dict]:
        return [event for event in self.raw.get("IniEventos") or [] if isinstance(event, dict)]

    def resulting_diplomas(self) -> list[Diploma]:
        """Os diplomas publicados no DR a que a iniciativa deu origem (fase «Lei (Publicação DR)» e afins)."""
        found: list[Diploma] = []
        for event in self.events:
            phase = (event.get("Fase") or "").lower()
            text_id = str(event.get("TextosAprovados") or "").strip()
            if text_id and "publicação dr" in phase.replace("publicacao", "publicação") and text_id in self.diplomas:
                diploma = self.diplomas[text_id]
                if diploma not in found:
                    found.append(diploma)
        return found


def parse_initiatives(content: bytes) -> list[dict]:
    data = json.loads(content.decode("utf-8-sig"))
    if isinstance(data, dict):
        # Algumas legislaturas podem vir embrulhadas num objeto: usa-se a primeira lista que houver.
        data = next((value for value in data.values() if isinstance(value, list)), [])
    if not isinstance(data, list):
        raise MetadataError("Dados abertos da AR: o ficheiro de iniciativas não é uma lista JSON.")
    return [item for item in data if isinstance(item, dict) and item.get("IniId")]


# --- texto ---------------------------------------------------------------------------------------

_W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
_FALLBACK = "{http://schemas.openxmlformats.org/markup-compatibility/2006}Fallback"
_ROMAN_VALUES = (
    (1000, "m"),
    (900, "cm"),
    (500, "d"),
    (400, "cd"),
    (100, "c"),
    (90, "xc"),
    (50, "l"),
    (40, "xl"),
    (10, "x"),
    (9, "ix"),
    (5, "v"),
    (4, "iv"),
    (1, "i"),
)


def _roman(value: int) -> str:
    out = ""
    for amount, letters in _ROMAN_VALUES:
        while value >= amount:
            out += letters
            value -= amount
    return out


def _letters(value: int) -> str:
    # Como o Word: a, b, …, z, aa, bb, …
    return chr(ord("a") + (value - 1) % 26) * ((value - 1) // 26 + 1)


def _format_number(value: int, fmt: str) -> str:
    if fmt == "lowerLetter":
        return _letters(value)
    if fmt == "upperLetter":
        return _letters(value).upper()
    if fmt == "lowerRoman":
        return _roman(value)
    if fmt == "upperRoman":
        return _roman(value).upper()
    if fmt == "none":
        return ""
    return str(value)


def _val(node, tag: str) -> str | None:
    child = node.find(f"{_W}{tag}") if node is not None else None
    return child.get(f"{_W}val") if child is not None else None


class _Numbering:
    """A numeração automática do Word (`numbering.xml`): o «1 - », o «a)» que não estão no texto."""

    def __init__(self, numbering: bytes | None, styles: bytes | None) -> None:
        self.levels: dict[str, dict[int, tuple[int, str, str]]] = {}  # abstractNumId -> nível -> (início, formato, texto)
        self.nums: dict[str, tuple[str, dict[int, int]]] = {}  # numId -> (abstractNumId, inícios reescritos)
        self.styles: dict[str, tuple[str | None, str | None, str | None]] = {}  # styleId -> (numId, ilvl, basedOn)
        self.counters: dict[str, dict[int, int]] = {}
        if numbering:
            root = ElementTree.fromstring(numbering)
            for abstract in root.findall(f"{_W}abstractNum"):
                levels: dict[int, tuple[int, str, str]] = {}
                for level in abstract.findall(f"{_W}lvl"):
                    index = int(level.get(f"{_W}ilvl", "0"))
                    start = int(_val(level, "start") or "1")
                    levels[index] = (start, _val(level, "numFmt") or "decimal", _val(level, "lvlText") or "")
                self.levels[abstract.get(f"{_W}abstractNumId", "")] = levels
            for num in root.findall(f"{_W}num"):
                overrides = {
                    int(item.get(f"{_W}ilvl", "0")): int(_val(item, "startOverride"))
                    for item in num.findall(f"{_W}lvlOverride")
                    if _val(item, "startOverride")
                }
                self.nums[num.get(f"{_W}numId", "")] = (_val(num, "abstractNumId") or "", overrides)
        if styles:
            for style in ElementTree.fromstring(styles).findall(f"{_W}style"):
                properties = style.find(f"{_W}pPr")
                numbering_properties = properties.find(f"{_W}numPr") if properties is not None else None
                self.styles[style.get(f"{_W}styleId", "")] = (
                    _val(numbering_properties, "numId"),
                    _val(numbering_properties, "ilvl"),
                    _val(style, "basedOn"),
                )

    def _from_style(self, style: str | None) -> tuple[str | None, str | None]:
        seen: set[str] = set()
        while style and style not in seen:
            seen.add(style)
            num_id, level, based_on = self.styles.get(style, (None, None, None))
            if num_id:
                return num_id, level
            style = based_on
        return None, None

    def label(self, paragraph) -> str:
        properties = paragraph.find(f"{_W}pPr")
        numbering = properties.find(f"{_W}numPr") if properties is not None else None
        num_id, level = (_val(numbering, "numId"), _val(numbering, "ilvl")) if numbering is not None else (None, None)
        if not num_id:
            style_num, style_level = self._from_style(_val(properties, "pStyle"))
            num_id, level = num_id or style_num, level or style_level
        if not num_id or num_id == "0" or num_id not in self.nums:
            return ""
        abstract, overrides = self.nums[num_id]
        levels = self.levels.get(abstract, {})
        index = int(level or "0")
        if index not in levels:
            return ""
        counters = self.counters.setdefault(num_id, {})
        start = overrides.get(index, levels[index][0])
        counters[index] = counters[index] + 1 if index in counters else start
        for deeper in [key for key in counters if key > index]:
            del counters[deeper]
        _, fmt, text = levels[index]
        if fmt == "bullet":
            return "- "
        for ref in range(index + 1):
            value = counters.get(ref, levels.get(ref, (1, "decimal", ""))[0])
            ref_fmt = levels.get(ref, (1, "decimal", ""))[1]
            text = text.replace(f"%{ref + 1}", _format_number(value, ref_fmt))
        text = text.strip()
        return f"{text} " if text else ""


def _paragraphs(node, numbering: _Numbering, out: list[str]) -> None:
    for child in node:
        if child.tag == _FALLBACK:
            # O conteúdo alternativo (mc:Fallback) repete o de mc:Choice.
            continue
        if child.tag == f"{_W}p":
            parts: list[str] = []
            for item in child.iter():
                if item.tag == f"{_W}t" and item.text:
                    parts.append(item.text)
                elif item.tag == f"{_W}tab":
                    parts.append("\t")
                elif item.tag in (f"{_W}br", f"{_W}cr"):
                    parts.append("\n")
            text = "".join(parts).strip()
            if text:
                out.append(numbering.label(child) + text)
        else:
            _paragraphs(child, numbering, out)


def docx_text(content: bytes) -> str | None:
    """O texto de um .docx: os parágrafos de `word/document.xml`, pela ordem (incluindo os das
    tabelas), com a numeração automática do Word («1 - », «a)») que não está no texto."""
    try:
        with zipfile.ZipFile(io.BytesIO(content)) as archive:
            xml = archive.read("word/document.xml")
            names = set(archive.namelist())
            numbering = archive.read("word/numbering.xml") if "word/numbering.xml" in names else None
            styles = archive.read("word/styles.xml") if "word/styles.xml" in names else None
        root = ElementTree.fromstring(xml)
        numbers = _Numbering(numbering, styles)
    except (zipfile.BadZipFile, KeyError, ElementTree.ParseError, ValueError):
        return None
    paragraphs: list[str] = []
    body = root.find(f"{_W}body")
    _paragraphs(body if body is not None else root, numbers, paragraphs)
    return "\n\n".join(paragraphs) or None


_NOT_PAGE_NUMBER = {"n.º", "n.ºs", "n.os", "n.o", "nº", "artigo", "artigos", "alínea", "ponto", "anexo", "de", "o", "a", "e"}


def strip_page_furniture(pages: list[str]) -> list[str]:
    """Tira o que a conversão da AR para PDF repete em cada página: as linhas do cabeçalho
    («PRESIDÊNCIA DO CONSELHO DE MINISTROS», «Proposta de Lei n.º 30/XVI/1.ª») e o número da
    página, que fica colado ao fim da última linha («… apresenta à 1»).

    Uma linha é cabeçalho quando está entre as 3 primeiras de pelo menos metade das páginas
    (e de 3 páginas no mínimo). O número só se tira quando é o da própria página."""
    split = [[line.strip() for line in page.split("\n")] for page in pages]
    tops = [{line for line in [item for item in lines if item][:3]} for lines in split]
    counts: dict[str, int] = {}
    for top in tops:
        for line in top:
            counts[line] = counts.get(line, 0) + 1
    heads = {line for line, count in counts.items() if count >= 3 and count * 2 >= len(pages)}
    cleaned: list[str] = []
    for index, lines in enumerate(split, start=1):
        kept = list(lines)
        # Só no topo da página: o mesmo texto no meio (uma citação) fica.
        start = 0
        while start < len(kept) and (not kept[start] or kept[start] in heads) and start < 6:
            start += 1
        kept = kept[start:]
        while kept and not kept[-1]:
            kept.pop()
        if kept:
            if kept[-1] == str(index):
                kept.pop()
            else:
                match = re.search(rf"(\S+)\s+{index}$", kept[-1])
                # «… n.º 1» ou «… artigo 2» no fim da linha são do texto, não o número da página.
                if match and match.group(1).lower() not in _NOT_PAGE_NUMBER:
                    kept[-1] = kept[-1][: match.start(1) + len(match.group(1))]
        cleaned.append("\n".join(kept))
    return cleaned


@dataclass
class ExtractedText:
    text: str | None
    kind: str  # docx, doc, pdf, outro
    notes: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


# Códigos de campo do Word que o textutil deixa no texto de um .doc: a instrução de uma ligação
# (`HYPERLINK "url" \h`, seguida do texto que se vê) e o `\* MERGEFORMAT`.
_LINK_FIELD = re.compile(r'[ \t]*HYPERLINK[ \t]+(?:\\l[ \t]+)?(?:"[^"\n]*"|[^\s"]+)(?:[ \t]+\\[a-z](?:[ \t]+"[^"\n]*")?)*[ \t]?')
_MERGEFORMAT = re.compile(r"[ \t]*\\\*[ \t]*MERGEFORMAT[ \t]*")
# Campos de numeração automática (o número do artigo, do quadro): o textutil não os calcula.
NUMBER_FIELD = re.compile(r"\b(?:AUTONUM(?:LGL|OUT)?|LISTNUM|SEQ[ \t]+\S+)\b")


_CONTROL = re.compile(r"[\x00-\x08\x0b\x0e-\x1f\u02c7]")


def garbled(text: str | None) -> bool:
    """O textutil às vezes devolve parte do binário do .doc (carateres de controlo, «ˇˇˇˇ»)."""
    return bool(text) and len(_CONTROL.findall(text)) > max(20, len(text) // 200)


def doc_text(content: bytes) -> str | None:
    """O texto de um .doc pelo textutil, sem as instruções das ligações nem as quebras especiais."""
    text = word_text(content)
    if not text:
        return None
    # O textutil escreve as quebras de linha manuais como U+2028 e as de página como \f.
    text = text.replace("\u2028", "\n").replace("\f", "\n")
    text = _MERGEFORMAT.sub(" ", _LINK_FIELD.sub(" ", text))
    text = "\n".join(line.strip() for line in text.split("\n"))
    return re.sub(r"\n{3,}", "\n\n", text).strip() or None


def document_text(content: SourceContent) -> ExtractedText:
    data = content.content
    if data[:4] == b"%PDF":
        extracted = extract(data, pages_filter=strip_page_furniture)
        notes: list[str] = []
        warnings: list[str] = []
        if extracted and extracted.ocr_pages:
            notes.append(f"Texto obtido por OCR em {extracted.ocr_pages} de {extracted.pages} página(s): pode ter erros de reconhecimento.")
        if extracted and extracted.empty_pages:
            notes.append(
                f"Texto incompleto: {extracted.empty_pages} de {extracted.pages} página(s) do PDF sem texto (digitalização sem OCR)."
            )
            warnings.append("Texto incompleto: páginas digitalizadas sem OCR.")
        text = reflow(extracted.text) if extracted and extracted.text else None
        return ExtractedText(text, "pdf", notes, warnings)
    if data[:2] == b"PK":
        return ExtractedText(docx_text(data), "docx")
    if data.startswith(WORD_MAGIC):
        return ExtractedText(doc_text(data), "doc")
    return ExtractedText(None, "outro")


# --- cliente ------------------------------------------------------------------------------------


class ParlamentoClient:
    def __init__(self, http: HttpClient | None = None) -> None:
        # As respostas grandes (100 MB) cortam-se a meio com frequência: mais tentativas que o habitual.
        self.http = http or HttpClient(min_interval=1.0, max_retries=5, timeout=300)
        self._folders: dict[str, dict[str, str]] = {}

    def folders(self, page_url: str) -> dict[str, str]:
        if page_url not in self._folders:
            self._folders[page_url] = parse_folders(self.http.get(page_url).content.decode("utf-8", "replace"))
        return self._folders[page_url]

    def legislatures(self) -> list[str]:
        """As legislaturas com pasta de iniciativas, da mais recente para a mais antiga."""
        found = [leg for name in self.folders(INITIATIVES_URL) if (leg := legislature_of(name))]
        if not found:
            raise MetadataError("Dados abertos da AR: a página das iniciativas não tem pastas de legislatura.")
        return found

    def _dataset(self, page_url: str, legislature: str, prefix: str) -> SourceContent:
        folder = self.folders(page_url).get(f"{legislature} Legislatura")
        if not folder:
            raise MetadataError(f"Dados abertos da AR: sem pasta da {legislature} Legislatura em {page_url}")
        files = parse_files(self.http.get(folder).content.decode("utf-8", "replace"))
        name = f"{prefix}{legislature}_json.txt"
        url = files.get(name)
        if not url:
            raise MetadataError(f"Dados abertos da AR: a pasta da {legislature} Legislatura não tem {name}")
        content = self.http.get(url).content
        return SourceContent(url=url, content=content, media_type="application/json", sha256=sha256(content))

    def initiatives(self, legislature: str) -> SourceContent:
        return self._dataset(INITIATIVES_URL, legislature, "Iniciativas")

    def diplomas(self, legislature: str) -> SourceContent:
        return self._dataset(DIPLOMAS_URL, legislature, "Diplomas")

    def text(self, initiative: Initiative) -> SourceContent | None:
        """O documento da iniciativa. A ligação dos dados abertos (`doc.pdf?…&fich=….docx`) dá uma
        conversão para PDF que tira a numeração dos parágrafos do sítio; quando o ficheiro é um .docx,
        pede-se o original (`doc.docx?…`) e, se falhar, fica o PDF."""
        url = initiative.text_url
        if not url:
            return None
        original = original_url(url)
        if original:
            try:
                response = self.http.get(original)
            except FetchError:
                response = None
            content = response.content if response is not None else b""
            if content.startswith(WORD_MAGIC):
                text = doc_text(content) or ""
                if NUMBER_FIELD.search(text) or garbled(text):
                    # Os números dos artigos são campos que o textutil não calcula, ou o textutil
                    # devolveu lixo: a conversão da AR para PDF traz o texto e os números certos.
                    content = b""
            if content[:2] == b"PK" or content.startswith(WORD_MAGIC):
                media_type = DOCX_MEDIA_TYPE if content[:2] == b"PK" else "application/msword"
                return SourceContent(url=original, content=content, media_type=media_type, sha256=sha256(content))
        response = self.http.get(url)
        return SourceContent(
            url=url,
            content=response.content,
            media_type=response.headers.get("Content-Type", "application/octet-stream"),
            sha256=sha256(response.content),
        )


DOCX_MEDIA_TYPE = "application/vnd.openxmlformats-officedocument.wordprocessingml.document"


def original_url(url: str, *, word_reader: bool | None = None) -> str | None:
    """O documento original em vez da conversão para PDF: `…/doc.pdf?path=…&fich=x.docx` ->
    `…/doc.docx?…`. Para um .doc só quando há `textutil` (macOS) para o ler; sem ele, fica o PDF.
    None quando o ficheiro já é um PDF ou não se sabe ler o original."""
    name = parse_qs(urlparse(url).query).get("fich", [""])[0].lower()
    if word_reader is None:
        word_reader = shutil.which("textutil") is not None
    if name.endswith(".docx"):
        extension = "docx"
    elif name.endswith(".doc") and word_reader:
        extension = "doc"
    else:
        return None
    return re.sub(r"/doc\.\w+\?", f"/doc.{extension}?", url, count=1)


# --- registo -----------------------------------------------------------------------------------


def record_id(initiative: Initiative) -> str:
    return f"pt:ar:iniciativa:{initiative.id}"


def _plain(value: str | None) -> str:
    """O HTML curto dos campos de votação («A Favor: <I>PS</I><BR>Contra: ...») em texto."""
    text = re.sub(r"(?i)<br\s*/?>", "; ", value or "")
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    text = re.sub(r"\s*,\s*", ", ", text)
    text = re.sub(r"\s*;\s*", "; ", text)
    return re.sub(r"\s+", " ", text).strip(" ;")


def _publication(item: dict | None) -> str | None:
    if not item:
        return None
    kind = (item.get("pubTipo") or "").strip()
    number = (item.get("pubNr") or "").strip()
    date_ = (item.get("pubdt") or "").strip()
    pages = ", ".join(page for page in item.get("pag") or [] if page)
    label = " ".join(part for part in (kind, f"n.º {number}" if number else "") if part)
    if date_:
        label += f", {date_}"
    if pages:
        label += f", p. {pages}"
    url = (item.get("URLDiario") or "").strip()
    return f"[{label}]({url})" if url and label else (label or None)


def _authors(raw: dict) -> tuple[str | None, list[str]]:
    """O proponente (Governo, grupos parlamentares, deputados) e as linhas da autoria."""
    lines: list[str] = []
    other = raw.get("IniAutorOutros") or {}
    groups = [group.get("GP") for group in raw.get("IniAutorGruposParlamentares") or [] if isinstance(group, dict) and group.get("GP")]
    deputies = [
        f"{deputy.get('nome')} ({deputy.get('GP')})" if deputy.get("GP") else str(deputy.get("nome"))
        for deputy in raw.get("IniAutorDeputados") or []
        if isinstance(deputy, dict) and deputy.get("nome")
    ]
    proposer = None
    if isinstance(other, dict) and other.get("nome") and other.get("nome") != "Deputados":
        proposer = str(other["nome"])
        lines.append(f"- Autor: {proposer}")
    if groups:
        lines.append(f"- Grupos parlamentares: {', '.join(groups)}")
        proposer = proposer or ", ".join(groups)
    if deputies:
        lines.append(f"- Deputados: {', '.join(deputies)}")
        proposer = proposer or "Deputados"
    return proposer, lines


def _votes(votes: list | None, prefix: str = "") -> list[str]:
    lines: list[str] = []
    for vote in votes or []:
        if not isinstance(vote, dict):
            continue
        result = (vote.get("resultado") or "").strip()
        detail = _plain(vote.get("detalhe"))
        unanimous = (vote.get("unanime") or "").strip().lower() == "unanime"
        description = _plain(vote.get("descricao"))
        parts = [
            part
            for part in (description, result, "por unanimidade" if unanimous and "unanim" not in detail.lower() else "", detail)
            if part
        ]
        if parts:
            lines.append(f"{prefix}  - Votação: {'. '.join(parts)}")
    return lines


def _committees(committees: list | None) -> list[str]:
    lines: list[str] = []
    for committee in committees or []:
        if not isinstance(committee, dict) or not committee.get("Nome"):
            continue
        lines.append(f"  - {committee['Nome']}{' (competente)' if committee.get('Competente') == 'S' else ''}")
        rapporteurs = [
            f"{item.get('nome')} ({item.get('gp')})" if item.get("gp") else str(item.get("nome"))
            for item in committee.get("Relatores") or []
            if isinstance(item, dict) and item.get("nome")
        ]
        if rapporteurs:
            lines.append(f"    - Relator: {', '.join(rapporteurs)}")
        for publication in committee.get("PublicacaoRelatorio") or committee.get("Publicacao") or []:
            if label := _publication(publication):
                lines.append(f"    - Parecer: {label}")
        lines.extend(_votes(committee.get("Votacao"), prefix="  "))
    return lines


def _debate(debates: list | None) -> list[str]:
    """Quem falou no debate (deputados e membros do Governo) e onde está no DAR. Os convidados ficam de fora."""
    lines: list[str] = []
    for debate in debates or []:
        if not isinstance(debate, dict):
            continue
        for speaker in debate.get("oradores") or []:
            if not isinstance(speaker, dict):
                continue
            names = [
                f"{item.get('nome')} ({item.get('GP')})" if item.get("GP") else str(item.get("nome"))
                for item in speaker.get("deputadosOradores") or []
                if isinstance(item, dict) and item.get("nome")
            ]
            government = speaker.get("membrosGoverno") or {}
            if isinstance(government, dict) and government.get("nome"):
                role = (government.get("cargo") or "").strip()
                names.append(f"{government['nome']} ({role.capitalize()})" if role else str(government["nome"]))
            if not names:
                continue
            where = ", ".join(label for item in speaker.get("publicacao") or [] if (label := _publication(item)))
            lines.append(f"  - Intervenção: {', '.join(names)}{f' — {where}' if where else ''}")
    return lines


def procedure_markdown(initiative: Initiative) -> list[str]:
    lines: list[str] = []
    for event in initiative.events:
        phase = (event.get("Fase") or "").strip()
        when = (event.get("DataFase") or "").strip()
        if not phase:
            continue
        lines.append(f"- {when + ' — ' if when else ''}{phase}")
        for publication in event.get("PublicacaoFase") or []:
            if label := _publication(publication):
                lines.append(f"  - Publicação: {label}")
        if observation := _plain(event.get("ObsFase")):
            lines.append(f"  - Observação: {observation}")
        lines.extend(_votes(event.get("Votacao")))
        lines.extend(_committees(event.get("Comissao")))
        lines.extend(_debate(event.get("Intervencoesdebates")))
    return lines


def to_document(
    initiative: Initiative,
    text_content: SourceContent | None,
    *,
    acervo_ids: dict[str, str] | None = None,
) -> SourceDocument:
    raw = initiative.raw
    title = initiative.title
    proposer, author_lines = _authors(raw)
    notes: list[str] = [f"Legislatura: {initiative.legislature}"]
    if raw.get("IniSel"):
        notes.append(f"Sessão legislativa: {raw['IniSel']}")
    warnings: list[str] = []
    extracted = document_text(text_content) if text_content else None

    sections = [f"# {title}", "", (raw.get("IniTitulo") or "").strip()]
    if author_lines:
        sections += ["", "## Autoria", "", *author_lines]
    resulting = initiative.resulting_diplomas()
    relationships: list[Relationship] = []
    if resulting:
        sections += ["", "## Diploma publicado", ""]
        for diploma in resulting:
            target = (acervo_ids or {}).get(diploma.numbered_target or "") or diploma.numbered_target
            publication = _publication(diploma.publication)
            sections.append(f"- {diploma.label}{f' — {publication}' if publication else ''}")
            if target:
                relationships.append(Relationship(type="originated", target=target, label=f"Deu origem a: {diploma.label}"))
            notes.append(f"Deu origem a: {diploma.label}")
    procedure = procedure_markdown(initiative)
    if procedure:
        sections += ["", "## Tramitação", "", *procedure]

    sections += ["", "## Texto da iniciativa", ""]
    if extracted and extracted.text:
        sections.append(extracted.text.strip())
        notes.extend(extracted.notes)
        warnings.extend(extracted.warnings)
        if extracted.kind == "doc":
            notes.append("Texto extraído do documento Word (.doc) que a AR publica.")
    elif text_content:
        sections.append(
            f"O texto não foi extraído do documento da AR ({extracted.kind if extracted else 'desconhecido'}): [{text_content.url}]({text_content.url})."
        )
        notes.append(f"Fonte sem texto: o documento da iniciativa ({extracted.kind if extracted else 'desconhecido'}) não deu texto.")
        warnings.append("Sem texto extraído do documento da iniciativa.")
    else:
        sections.append("Os dados abertos da AR não têm ligação ao texto desta iniciativa.")
        notes.append("Sem texto: os dados abertos da AR não têm ligação ao texto desta iniciativa.")

    events = initiative.events
    first_date = next((event.get("DataFase") for event in events if event.get("DataFase")), None)
    dataset = parse_qs(urlparse(initiative.dataset_url).query).get("fich", [""])[0]
    if dataset:
        notes.append(f"Dados abertos: ficheiro {dataset} (página «Iniciativas» dos dados abertos da AR)")
    # As ligações dos ficheiros dos dados abertos levam um token que muda: fica a página do conjunto.
    official_url = text_content.url if text_content else INITIATIVES_URL
    record = LegalRecord(
        id=record_id(initiative),
        title=title,
        summary=(raw.get("IniTitulo") or "").strip() or None,
        jurisdiction="portugal",
        document_type=f"{slugify(initiative.kind)}-ar",
        document_type_label=f"{initiative.kind} (Assembleia da República)",
        issuing_authority=[SOURCE_NAME],
        proposing_entity=proposer,
        official_number=initiative.official_number,
        official_date=first_date,
        notes=notes,
        version=Version(
            kind="original", label="Texto da iniciativa publicado nos dados abertos da Assembleia da República", language="por"
        ),
        identifiers=Identifiers(internal=record_id(initiative)),
        source=Source(
            id=SOURCE_ID,
            name=SOURCE_NAME,
            official_url=official_url,
            metadata_url=INITIATIVES_URL,
            content_url=text_content.url if text_content else None,
            retrieval_method=RETRIEVAL_METHOD,
        ),
        integrity=Integrity(source_sha256=text_content.sha256 if text_content else initiative.dataset_sha256),
        provenance=Provenance(collector="leis-portugal Assembleia da República", generated_by="leis-portugal collect parlamento"),
        reuse=REUSE,
    )
    if relationships:
        record.add_relationships(relationships)
    record.validation.warnings = warnings
    body = "\n".join(sections).strip() + "\n"
    return SourceDocument(record=record, body=body, content=text_content, warnings=warnings)


def acervo_law_path(data_root, slug: str, number: str, year: str):
    """O caminho no acervo do diploma `slug` n.º `number`/`year` (`data/portugal/leis/2009/lei-68-2009.md`).

    Até 1999 o DR escrevia o ano com dois algarismos, e o acervo também (`leis/1999/lei-165-99.md`)."""
    directory_name = DIPLOMA_DIRECTORIES.get(slug)
    if not directory_name or not number or not year:
        return None
    directory = data_root / "portugal" / directory_name / year
    if not directory.exists():
        return None
    years = [year] + ([year[2:]] if len(year) == 4 and year < "2000" else [])
    for written in years:
        stem = slugify(f"{slug} {number}/{written}")
        exact = directory / f"{stem}.md"
        if exact.exists():
            return exact
        candidates = sorted(directory.glob(f"{stem}-*.md"))
        if len(candidates) == 1:
            return candidates[0]
    return None


def acervo_diploma_path(data_root, diploma: Diploma):
    """O caminho no acervo da lei publicada no DR a que um diploma aprovado corresponde, se existir."""
    known = DIPLOMA_TYPES.get(diploma.kind)
    if not known or not diploma.number or not diploma.year:
        return None
    return acervo_law_path(data_root, known[1], diploma.number, diploma.year)


_NUMBERED_TARGET = re.compile(r"^pt:numero:(?P<slug>[a-z0-9-]+):(?P<number>[^/]+)/(?P<year>[0-9]{4})$")


def numbered_target_path(data_root, target: str):
    """O caminho no acervo de um alvo `pt:numero:lei:165/1999`, se existir."""
    match = _NUMBERED_TARGET.match(target)
    return acervo_law_path(data_root, match["slug"], match["number"], match["year"]) if match else None
