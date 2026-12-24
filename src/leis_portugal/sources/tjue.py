"""Acórdãos, despachos e conclusões dos tribunais da União Europeia (CELLAR, publications.europa.eu).

A fonte é a mesma dos atos da UE. O catálogo pede-se por tipo e ano ao SPARQL (sector 6 do CELEX) e
cada documento descarrega-se do CELLAR na língua escolhida.

**Em que língua.** Regra do João (23/12/2026) para o que é europeu: usa-se a versão portuguesa; quando
não existe, recolhe-se a inglesa, para traduzir depois. O catálogo não chega para decidir, porque:

- quase todos os documentos têm uma «expressão» portuguesa, mas em muitos só com o título, sem ficheiro;
- a maior parte dos acórdãos de 1953 a 1979 só tem em português o objeto e a decisão (a edição especial),
  sem a fundamentação, que existe em inglês;
- em processos do Tribunal Geral e da Função Pública o texto integral existe às vezes só em francês ou
  na língua do processo.

Por isso compara-se o tamanho: um texto português curto só serve se não houver noutra língua um texto
bem maior. O resumo oficial português guarda-se à parte (`resumo_pt`), porque o dispositivo é oficial.

**Dados pessoais.** Os acórdãos trazem nomes de pessoas singulares, sobretudo antes de 2018. O texto
guarda-se como vem, só em local; nada se publica sem a limpeza comum (`leis-portugal anonimizar`) e a
medição do que escapa.

**Onde se grava.** Fora do `data/` e fora do git: por omissão em `recolhas/tjue/<tipo>.jsonl`, com os
ficheiros recebidos em `recolhas/tjue/bruto/`, para se poder converter de novo sem voltar a pedir.
"""

from __future__ import annotations

import gzip
import json
import re
import threading
import time
from collections import Counter
from collections.abc import Callable, Iterable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field
from datetime import UTC, date, datetime
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

from leis_portugal.errors import FetchError, MetadataError
from leis_portugal.sources import pdftext
from leis_portugal.sources.decisions import sha256
from leis_portugal.sources.dgsi import personal_data_alerts
from leis_portugal.sources.eurlex.client import CellarClient
from leis_portugal.sources.recolha_local import JsonlStore


FIRST_YEAR = 1953
_LANGUAGE = "http://publications.europa.eu/resource/authority/language/"
# Por ordem de preferência quando não há português nem inglês completos (a língua do processo vem antes).
OTHER_LANGUAGES = ("FRA", "SPA", "ITA", "DEU", "NLD")
TEXT_FORMATS = ("xhtml", "html", "fmx4", "txt")
# Ficheiros do CELLAR que trazem o texto de outro processo (visto a 23/12/2026): o inglês do 65/69 é o do 65/79, e o
# português do 262/87 é o do 274/87. Usa-se outra língua.
SWAPPED_AT_SOURCE = {("61969CJ0065", "ENG"), ("61987CJ0262", "POR")}
# Abaixo disto um texto português pode ser só o objeto e a decisão: compara-se com o inglês.
SHORT_TEXT = 8000
# Abaixo disto também o inglês pode ser um resumo: compara-se com a língua do processo e o francês.
VERY_SHORT_TEXT = 3000
# Um documento por processo: «62014CJ0362», ou «61955CJ0008(01)» quando o processo teve mais do que um. O
# catálogo traz com o mesmo tipo os sumários e os resumos («_SUM», «_RES», «_INF»), que não são acórdãos.
_DOCUMENT_CELEX = re.compile(r"^6\d{4}[A-Z]{2}\d{4}(?:\(\d+\))?$")
# O catálogo guarda-se e serve durante estes dias: retomar a recolha não repete as listagens.
CATALOGUE_DAYS = 7
# Listagens falhadas seguidas a partir das quais se para: a fonte está a recusar pedidos.
MAX_LISTING_FAILURES = 3
# Um texto serve se tiver pelo menos esta parte do tamanho do maior.
COMPLETE_RATIO = 0.6


@dataclass(frozen=True)
class Kind:
    code: str
    name: str
    court: str


KINDS: dict[str, Kind] = {
    item.code: item
    for item in (
        Kind("CJ", "Acórdão", "Tribunal de Justiça"),
        Kind("TJ", "Acórdão", "Tribunal Geral"),
        Kind("FJ", "Acórdão", "Tribunal da Função Pública"),
        Kind("CO", "Despacho", "Tribunal de Justiça"),
        Kind("TO", "Despacho", "Tribunal Geral"),
        Kind("FO", "Despacho", "Tribunal da Função Pública"),
        Kind("CC", "Conclusões do advogado-geral", "Tribunal de Justiça"),
    )
}


@dataclass
class Entry:
    """Um documento do catálogo. `items`: língua -> formato -> endereços dos ficheiros."""

    celex: str
    date: str | None = None
    ecli: str | None = None
    procedure_language: str | None = None
    titles: dict[str, str] = field(default_factory=dict)
    items: dict[str, dict[str, list[str]]] = field(default_factory=dict)


@dataclass
class Text:
    language: str
    format: str
    urls: list[str]
    text: str
    annexes: dict[str, str]
    sha256: str


@dataclass
class Document:
    """Um documento como se grava em `recolhas/tjue/`."""

    id: str
    celex: str
    tipo: str
    tribunal: str
    ecli: str | None
    data: str | None
    titulo: str | None
    lingua: str | None  # a do `texto`: «POR», «ENG»…
    lingua_processo: str | None
    # integral | abreviado (nenhuma língua tem a fundamentação) | sem_texto (nenhum ficheiro no CELLAR)
    estado: str
    precisa_traducao: bool
    url: str
    formato: str | None = None
    ficheiros: list[str] = field(default_factory=list)
    texto: str | None = None
    anexos: dict[str, str] = field(default_factory=dict)
    resumo_pt: str | None = None
    alertas_dados_pessoais: dict[str, int] = field(default_factory=dict)
    sha256: str | None = None
    recolhido_em: str = ""

    def to_record(self) -> dict[str, Any]:
        return asdict(self)


# --- conversão ---------------------------------------------------------------------------------


_ORDINALS = {"o": "º", "a": "ª", "os": "os", "as": "as"}
_NUMBERING = re.compile(r"^(?:\(?(?:\d{1,4}|[a-z]|[ivxIVX]{1,5})[.)]?|[—–•‑-])$")
_BLOCKS = {"p", "div", "tr", "li", "dt", "dd", "table", "ul", "ol", "dl", "td", "th", "hr", "blockquote", "center", "body",
           "item", "np", "contents"}  # fmt: skip
_HEADING_CLASS = re.compile(r"title|titre|^rech$", re.I)


class _Reader(HTMLParser):
    """Blocos de texto de XHTML, HTML ou Formex: [(é título, texto)]."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.blocks: list[tuple[bool, str]] = []
        self._buffer: list[str] = []
        self._heading = False
        self._skip = 0
        self._super: list[str] | None = None
        self._super_span: list[bool] = []
        self._prefix = ""
        # Parágrafo feito só de ligações internas: é o índice da página, não é texto.
        self._internal_link = False
        self._outside_links = False
        self._has_internal = False

    def flush(self) -> None:
        text = re.sub(r"\s+", " ", "".join(self._buffer)).strip()
        self._buffer = []
        index = self._has_internal and not self._outside_links
        self._has_internal = self._outside_links = False
        if not text or index:
            return
        if _NUMBERING.match(text):
            # O número do ponto vem na sua própria célula: junta-se ao parágrafo seguinte.
            if self._prefix:
                self.blocks.append((False, self._prefix))
            self._prefix = text
            return
        if self._prefix:
            text, self._prefix = f"{self._prefix} {text}", ""
        self.blocks.append((self._heading, text))

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = {name: value or "" for name, value in attrs}
        if tag in ("script", "style", "head"):
            self._skip += 1
        elif tag in _BLOCKS or re.fullmatch(r"h[1-6]", tag):
            self.flush()
            self._heading = tag[0] == "h" and tag != "hr" or (
                tag == "p" and any(_HEADING_CLASS.search(name) for name in values.get("class", "").split())
            )
        elif tag == "br":
            self._buffer.append(" ")
        elif tag == "a":
            self._internal_link = values.get("href", "").startswith("#")
        if tag == "sup" or (tag == "span" and re.search(r"super", values.get("class", ""))):
            self._super = []
            if tag == "span":
                self._super_span.append(True)
        elif tag == "span":
            self._super_span.append(False)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "br":
            self._buffer.append(" ")
        elif tag == "quot.start":
            self._buffer.append("«")
        elif tag == "quot.end":
            self._buffer.append("»")

    def _end_super(self) -> None:
        if self._super is not None:
            text = "".join(self._super).strip()
            self._super = None
            if text in _ORDINALS or re.fullmatch(r"[a-zé]{1,3}", text):
                while self._buffer and not self._buffer[-1].strip():
                    self._buffer.pop()
                if self._buffer:
                    self._buffer[-1] = self._buffer[-1].rstrip()
            self._buffer.append(_ORDINALS.get(text, text))

    def handle_endtag(self, tag: str) -> None:
        if tag in ("script", "style", "head"):
            self._skip = max(0, self._skip - 1)
        elif tag in _BLOCKS or re.fullmatch(r"h[1-6]", tag):
            self._end_super()
            self.flush()
            self._heading = False
        elif tag == "a":
            self._internal_link = False
        elif tag == "sup" or (tag == "span" and self._super_span and self._super_span.pop()):
            self._end_super()

    def handle_data(self, data: str) -> None:
        if self._skip:
            return
        if self._super is not None:
            self._super.append(data)
        else:
            self._buffer.append(data)
        if data.strip():
            if self._internal_link:
                self._has_internal = True
            else:
                self._outside_links = True

    def finish(self) -> list[tuple[bool, str]]:
        self.close()
        self._end_super()
        self.flush()
        if self._prefix:
            self.blocks.append((False, self._prefix))
        return self.blocks


_REPORT = re.compile(r"^(?:#+ )?(?:RELAT[ÓO]RIO PARA (?:A )?AUDI[ÊE]NCIA|REPORT FOR THE HEARING|RAPPORT D['’]AUDIENCE)", re.I)
_OPINION = re.compile(r"^(?:Conclus(?:ões|ion) d[oe]l? advogado[- ]geral|Opinion of (?:the |Mr\.? )?Advocate[- ]General|Conclusions de l['’]avocat général)\b", re.I)


def read_blocks(content: bytes, media_format: str) -> list[tuple[bool, str]]:
    text = content.decode("utf-8", "replace").lstrip("\ufeff")
    if media_format == "txt":
        return [(False, re.sub(r"\s+", " ", part).strip()) for part in re.split(r"\n\s*\n", text) if part.strip()]
    if media_format == "fmx4":
        # Em HTML, <title> é do cabeçalho; no Formex é um título do texto.
        text = re.sub(r"<(/?)TITLE\b", r"<\1h2", text)
        text = re.sub(r"(?s)<BIB\.\w+\b.*?</BIB\.\w+>", "", text)
    reader = _Reader()
    reader.feed(text)
    return reader.finish()


def to_text(parts: Iterable[tuple[bytes, str]]) -> tuple[str, dict[str, str]]:
    """O texto em Markdown simples e os anexos que não são a decisão (relatório para audiência, conclusões).

    Nos processos antigos o mesmo ficheiro traz às vezes as conclusões do advogado-geral, que são outro
    documento (tipo CC): ficam à parte, para não se tomarem por texto do Tribunal."""
    main: list[str] = []
    annexes: dict[str, list[str]] = {}
    for content, media_format in parts:
        blocks = read_blocks(content, media_format)
        head = " ".join(text for _, text in blocks[:6])
        target = annexes.setdefault("relatorio_audiencia", []) if _REPORT.search(head) or any(
            _REPORT.match(text) for _, text in blocks[:6]
        ) else main
        for heading, text in blocks:
            if heading and target is not main and re.match(r"^AC[ÓO]RD[ÃA]O DO TRIBUNAL|^JUDGMENT OF THE COURT|^ARR[ÊE]T D[EU]", text, re.I):
                target = main
            elif heading and target is main and main and _OPINION.match(text):
                target = annexes.setdefault("conclusoes", [])
            target.append(f"## {text}" if heading and len(text) < 300 else text)
    return "\n\n".join(main).strip(), {name: "\n\n".join(lines) for name, lines in annexes.items() if lines}


# --- catálogo ----------------------------------------------------------------------------------


def _code(uri: str | None) -> str | None:
    return uri.rsplit("/", 1)[-1] if uri else None


def _document_number(url: str) -> tuple[int, str]:
    match = re.search(r"DOC_(\d+)$", url)
    return (int(match.group(1)) if match else 0, url)


def group_items(rows: Iterable[dict[str, str]]) -> dict[str, dict[str, dict[str, list[str]]]]:
    """celex -> língua -> formato -> endereços, com uma só manifestação por formato (há obras repetidas)."""
    found: dict[str, dict[str, dict[str, dict[str, set[str]]]]] = {}
    for row in rows:
        if not row.get("item") or not row.get("mtype"):
            continue
        manifestation = row["item"].rsplit("/", 1)[0]
        found.setdefault(row["celex"], {}).setdefault(_code(row["lang"]) or "", {}).setdefault(row["mtype"].lower(), {}).setdefault(
            manifestation, set()
        ).add(row["item"])
    return {
        celex: {
            language: {
                # A manifestação com mais ficheiros; em caso de empate, a primeira por ordem alfabética.
                name: sorted(min(options.items(), key=lambda option: (-len(option[1]), option[0]))[1], key=_document_number)
                for name, options in formats.items()
            }
            for language, formats in languages.items()
        }
        for celex, languages in found.items()
    }


class TjueClient:
    """Pedidos ao CELLAR, com os ficheiros recebidos guardados em `raw`. Uma instância por thread."""

    def __init__(self, cellar: CellarClient | None = None, *, raw: Path | None = None) -> None:
        self.cellar = cellar or CellarClient()
        self.raw = raw

    def _where(self, kind: str, year: int) -> str:
        return (
            f'?work cdm:resource_legal_year "{year}"^^xsd:gYear ; cdm:resource_legal_id_sector "6"^^xsd:string ; '
            f'cdm:resource_legal_type "{kind}"^^xsd:string ; cdm:resource_legal_id_celex ?celex .'
        )

    def _complete(self, select: str, body: str) -> list[dict[str, str]]:
        """A consulta e a sua contagem: o CELLAR às vezes responde com parte das linhas e sem erro."""
        total = int(self.cellar.sparql(f"SELECT (COUNT(*) AS ?n) WHERE {{ SELECT DISTINCT {select} WHERE {{ {body} }} }}")[0]["n"])
        rows = self.cellar.sparql(f"SELECT DISTINCT {select} WHERE {{ {body} }}")
        if len(rows) != total:
            raise FetchError(f"O SPARQL do CELLAR devolveu {len(rows)} linhas de {total}.")
        return rows

    def catalogue(self, kind: str, year: int) -> list[Entry]:
        """Os documentos de um tipo e ano, do ficheiro guardado se for recente."""
        path = self.raw.parent / "catalogo" / f"{kind}-{year}.json" if self.raw else None
        if path and path.exists() and time.time() - path.stat().st_mtime < CATALOGUE_DAYS * 86400:
            entries = [Entry(**item) for item in json.loads(path.read_text(encoding="utf-8"))]
            return [entry for entry in entries if _DOCUMENT_CELEX.match(entry.celex)]
        entries = [entry for entry in self._catalogue(kind, year) if _DOCUMENT_CELEX.match(entry.celex)]
        if path:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps([asdict(entry) for entry in entries], ensure_ascii=False), encoding="utf-8")
        return entries

    def _catalogue(self, kind: str, year: int) -> list[Entry]:
        where = self._where(kind, year)
        entries: dict[str, Entry] = {}
        for row in self._complete(
            "?celex ?date ?ecli ?proc",
            f"{where} OPTIONAL {{ ?work cdm:work_date_document ?date }} OPTIONAL {{ ?work cdm:case-law_ecli ?ecli }} "
            "OPTIONAL { ?work cdm:case-law_uses_procedure_language ?proc }",
        ):
            entry = entries.setdefault(row["celex"], Entry(celex=row["celex"]))
            entry.date = entry.date or (row.get("date") or "")[:10] or None
            entry.ecli = entry.ecli or row.get("ecli")
            entry.procedure_language = entry.procedure_language or _code(row.get("proc"))
        if not entries:
            return []
        expression = (
            f"{where} VALUES ?lang {{ <{_LANGUAGE}POR> <{_LANGUAGE}ENG> }} "
            "?expr cdm:expression_belongs_to_work ?work ; cdm:expression_uses_language ?lang ."
        )
        for row in self._complete("?celex ?lang ?title", f"{expression} ?expr cdm:expression_title ?title ."):
            entries[row["celex"]].titles.setdefault(_code(row["lang"]) or "", row["title"])
        items = self._complete(
            "?celex ?lang ?mtype ?item",
            f"{expression} ?m cdm:manifestation_manifests_expression ?expr ; cdm:manifestation_type ?mtype . "
            "?item cdm:item_belongs_to_manifestation ?m .",
        )
        for celex, languages in group_items(items).items():
            entries[celex].items = languages
        return [entries[celex] for celex in sorted(entries)]

    def other_languages(self, celex: str) -> dict[str, dict[str, list[str]]]:
        """Os ficheiros de um documento em todas as línguas (pede-se só quando o português e o inglês não chegam)."""
        rows = self._complete(
            "?celex ?lang ?mtype ?item",
            f'VALUES ?celex {{ "{celex}"^^xsd:string }} ?work cdm:resource_legal_id_celex ?celex . '
            "?expr cdm:expression_belongs_to_work ?work ; cdm:expression_uses_language ?lang . "
            "?m cdm:manifestation_manifests_expression ?expr ; cdm:manifestation_type ?mtype . "
            "?item cdm:item_belongs_to_manifestation ?m .",
        )
        return group_items(rows).get(celex, {})

    def file(self, url: str, name: str) -> bytes:
        path = self.raw / name if self.raw else None
        if path and path.exists():
            return gzip.decompress(path.read_bytes())
        content = self.cellar.http.get(url.replace("http://", "https://", 1), headers={"Accept": "*/*"}).content
        if not content:
            raise FetchError(f"Resposta vazia para {url}")
        if path:
            path.parent.mkdir(parents=True, exist_ok=True)
            partial = path.with_suffix(".parcial")
            partial.write_bytes(gzip.compress(content, 6, mtime=0))
            partial.replace(path)
        return content

    def text(self, celex: str, language: str, formats: dict[str, list[str]]) -> Text | None:
        """O texto numa língua, no primeiro formato que o tiver; o PDF só quando não há outro."""
        if (celex, language) in SWAPPED_AT_SOURCE:
            return None
        pdf = sorted(name for name in formats if name.startswith("pdf"))
        for name in [*(item for item in TEXT_FORMATS if formats.get(item)), *pdf[:1]]:
            urls = formats[name]
            contents = [
                self.file(url, f"{celex[1:5]}/{celex}.{language}.{name}.{number}.gz") for number, url in enumerate(urls, start=1)
            ]
            if name.startswith("pdf"):
                try:
                    pages = [pdftext.extract(content) for content in contents]
                except pdftext.OcrTimeout:
                    raise
                except Exception:  # noqa: BLE001 - o pypdf levanta vários tipos de erro em PDF danificados
                    continue
                text, annexes = "\n\n".join(page.text for page in pages if page), {}
            else:
                text, annexes = to_text((content, name) for content in contents)
            if text:
                return Text(language, name, urls, text, annexes, sha256(b"\n".join(contents)))
        return None


# --- escolha da língua -------------------------------------------------------------------------


_REASONS = re.compile(r"^## (?:Fundamenta|Fundamentos|Grounds|Motifs|Motiva)", re.M | re.I)
_SUMMARY_SECTIONS = re.compile(r"^## (?:Assunto do litígio|Subject of the case|Objet du litige|Objec?to:?|Decis[ãa]o:?|Parte decisória|Operative part|Dispositif)\s*$", re.M | re.I)


def abridged(text: str) -> bool:
    """Só o objeto e a decisão, sem a fundamentação."""
    return len(text) < SHORT_TEXT and bool(_SUMMARY_SECTIONS.search(text)) and not _REASONS.search(text)


def choose(entry: Entry, client: TjueClient) -> tuple[Text | None, Text | None]:
    """(texto a usar, texto português abreviado): o português se estiver completo, depois o inglês, depois outra língua."""
    portuguese = client.text(entry.celex, "POR", entry.items.get("POR", {}))
    if portuguese and len(portuguese.text) >= SHORT_TEXT:
        return portuguese, None
    candidates = [portuguese] if portuguese else []
    english = client.text(entry.celex, "ENG", entry.items.get("ENG", {}))
    if english:
        candidates.append(english)
    longest = max((len(item.text) for item in candidates), default=0)
    if longest < VERY_SHORT_TEXT or all(abridged(item.text) for item in candidates):
        available = client.other_languages(entry.celex)
        ordered = [item for item in (entry.procedure_language, *OTHER_LANGUAGES, *sorted(available)) if item in available]
        for language in dict.fromkeys(item for item in ordered if item not in ("POR", "ENG")):
            found = client.text(entry.celex, language, available[language])
            if found:
                candidates.append(found)
                # A língua do processo e o francês chegam para saber se existe um texto maior.
                if len(candidates) >= 4 or not abridged(found.text):
                    break
    if not candidates:
        return None, None
    longest = max(len(item.text) for item in candidates)
    chosen = next(item for item in candidates if len(item.text) >= COMPLETE_RATIO * longest)
    return chosen, portuguese if portuguese and chosen is not portuguese else None


def to_document(entry: Entry, kind: Kind, chosen: Text | None, summary: Text | None, *, retrieved_at: str | None = None) -> Document:
    document = Document(
        id=f"eu:tjue:{entry.celex.lower()}",
        celex=entry.celex,
        tipo=kind.name,
        tribunal=kind.court,
        ecli=entry.ecli,
        data=entry.date,
        titulo=entry.titles.get("POR") or entry.titles.get("ENG"),
        lingua=chosen.language if chosen else None,
        lingua_processo=entry.procedure_language,
        estado="sem_texto" if not chosen else "abreviado" if abridged(chosen.text) else "integral",
        precisa_traducao=bool(chosen and chosen.language != "POR"),
        url=f"https://eur-lex.europa.eu/legal-content/PT/TXT/?uri=CELEX%3A{entry.celex}",
        resumo_pt=summary.text if summary else None,
        recolhido_em=retrieved_at or datetime.now(UTC).replace(microsecond=0).isoformat(),
    )
    if chosen:
        document.formato, document.ficheiros, document.sha256 = chosen.format, chosen.urls, chosen.sha256
        document.texto, document.anexos = chosen.text, chosen.annexes
    document.alertas_dados_pessoais = personal_data_alerts(document.titulo, document.texto)
    return document


# --- recolha -----------------------------------------------------------------------------------


@dataclass
class RunSummary:
    listed: int = 0
    skipped: int = 0
    failed: int = 0
    states: Counter[str] = field(default_factory=Counter)  # «integral POR», «sem_texto»…

    @property
    def saved(self) -> int:
        return sum(self.states.values())


def collect(
    client_factory: Callable[[], TjueClient],
    store: JsonlStore,
    kinds: list[str],
    years: Iterable[int] | None = None,
    *,
    workers: int = 1,
    limit: int | None = None,
    progress: Callable[[str], None] = lambda message: None,
) -> RunSummary:
    """Recolhe o que ainda não está gravado, tipo a tipo e ano a ano; retoma onde parou."""
    summary = RunSummary()
    local = threading.local()
    lock = threading.Lock()
    wanted = list(years) if years is not None else list(range(FIRST_YEAR, date.today().year + 1))

    def one(kind: str, entry: Entry) -> None:
        if not hasattr(local, "client"):
            local.client = client_factory()
        try:
            document = to_document(entry, KINDS[kind], *choose(entry, local.client))
        except (FetchError, MetadataError) as exc:
            with lock:
                store.fail(kind, {"celex": entry.celex, "erro": str(exc)})
                summary.failed += 1
            return
        with lock:
            store.append(kind, document.to_record())
            summary.states[f"{document.estado} {document.lingua or ''}".strip()] += 1

    listing = client_factory()
    refused = 0
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        for kind in kinds:
            done = store.collected(kind)
            for year in wanted:
                try:
                    entries = listing.catalogue(kind, year)
                except FetchError as exc:
                    store.fail(kind, {"ano": year, "erro": str(exc)})
                    summary.failed += 1
                    progress(f"{kind} {year}: a listagem falhou ({exc})")
                    refused += 1
                    if refused >= MAX_LISTING_FAILURES:
                        progress("A fonte está a recusar as listagens: parou aqui. Volte a correr mais tarde, que retoma.")
                        return summary
                    continue
                refused = 0
                pending = [entry for entry in entries if entry.celex not in done]
                summary.listed += len(entries)
                summary.skipped += len(entries) - len(pending)
                if limit is not None:
                    pending = pending[: max(0, limit - summary.saved - summary.failed)]
                list(pool.map(lambda entry, kind=kind: one(kind, entry), pending))
                if pending:
                    progress(f"{kind} {year}: {len(pending)} pedidos; {summary.saved} gravados, {summary.failed} falhas")
                if limit is not None and summary.saved + summary.failed >= limit:
                    return summary
    return summary


# --- contagem do que foi recolhido -------------------------------------------------------------


def report(store: JsonlStore, kinds: Iterable[str]) -> dict[str, dict[str, Any]]:
    """Por tipo: documentos por estado e língua, e os caracteres que falta traduzir."""
    result: dict[str, dict[str, Any]] = {}
    for kind in kinds:
        path = store.path(kind)
        states: Counter[str] = Counter()
        characters: Counter[str] = Counter()
        if path.exists():
            with path.open(encoding="utf-8") as handle:
                for line in handle:
                    try:
                        row = json.loads(line)
                    except json.JSONDecodeError:
                        continue
                    states[f"{row['estado']} {row['lingua'] or ''}".strip()] += 1
                    if row["precisa_traducao"]:
                        characters[row["lingua"]] += len(row["texto"])
        result[kind] = {"documentos": dict(states.most_common()), "caracteres_a_traduzir": dict(characters.most_common())}
    return result
