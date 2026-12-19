"""Acórdãos das Bases Jurídico-Documentais do IGFEJ (www.dgsi.pt).

O site é Lotus Domino, em ISO-8859-1 e sem API. Cada tribunal é uma base (`jstj.nsf`, `jtrp.nsf`…)
com uma vista ordenada do acórdão mais recente para o mais antigo. Usam-se dois pedidos do Domino:

- `<vista>?ReadViewEntries&Start=N&Count=1000`: a vista em XML, 1.000 linhas por pedido, com o
  `unid` de cada acórdão, a data, o processo, o relator e os descritores. A base inteira do STJ
  (74 mil acórdãos) lista-se em 75 pedidos;
- `<vista>/<unid>?OpenDocument`: a página do acórdão, uma tabela de «Campo:» e valor, com o sumário
  e, quando há, a «Decisão Texto Integral».

**Condições.** O dgsi.pt não tem `robots.txt` (404) nem termos de uso, aviso legal ou licença
(verificado a 20/11 e a 19/12/2026). Pediu-se autorização ao IGFEJ a 23/11/2026, sem resposta até
19/12. O texto das decisões não é protegido pelo direito de autor (artigo 8.º do CDADC); a base é
do IGFEJ (Decreto-Lei n.º 122/2000). A recolha faz-se, por decisão do João a 19/12/2026, ao abrigo do
artigo 8.º, n.º 1, do CDADC e da Lei n.º 26/2016. Ver `reports/jurisprudencia-dgsi-recolha.md`.

**Dados pessoais.** Os acórdãos vêm pseudonimizados pelos tribunais (AA, BB…), mas as páginas antigas
do STA trazem os nomes das partes nos campos «Recorrente» e «Recorrido». Esses campos não se guardam.
O texto guarda-se como vem, sem reidentificar nem cruzar ninguém, e cada acórdão leva em
`alertas_dados_pessoais` a contagem do que parece ter escapado à pseudonimização (NIF, correio
eletrónico, telefone, matrícula), para se rever antes de qualquer publicação.

**Onde se grava.** Fora do `data/` e fora do git: por omissão em `recolhas/dgsi/<base>.jsonl`, um
acórdão por linha. O que fica público decide-o quem mantém o projeto.
"""

from __future__ import annotations

import html
import json
import re
from collections.abc import Callable, Iterator
from dataclasses import asdict, dataclass, field
from datetime import UTC, date, datetime
from pathlib import Path
from xml.etree import ElementTree

from bs4 import BeautifulSoup

from leis_portugal.errors import FetchError, MetadataError
from leis_portugal.infrastructure.http import HttpClient
from leis_portugal.sources.decisions import sha256


SITE_URL = "https://www.dgsi.pt"
SOURCE_ID = "dgsi"
SOURCE_NAME = "IGFEJ — Bases Jurídico-Documentais (www.dgsi.pt)"
# Um pedido a cada 5 segundos: 720 acórdãos por hora. O site é um servidor antigo e partilhado.
MIN_INTERVAL = 5.0
PAGE_SIZE = 1000


@dataclass(frozen=True)
class Base:
    slug: str  # «jstj»
    court: str  # «Supremo Tribunal de Justiça»
    view: str  # a vista principal (por data, do mais recente para o mais antigo)

    @property
    def view_url(self) -> str:
        return f"{SITE_URL}/{self.slug}.nsf/{self.view}"


# As vistas vêm da página `?OpenDatabase` de cada base (lidas a 19/12/2026).
BASES: dict[str, Base] = {
    base.slug: base
    for base in (
        Base("jstj", "Supremo Tribunal de Justiça", "954f0ce6ad9dd8b980256b5f003fa814"),
        Base("jtrp", "Tribunal da Relação do Porto", "56a6e7121657f91e80257cda00381fdf"),
        Base("jtrl", "Tribunal da Relação de Lisboa", "33182fc732316039802565fa00497eec"),
        Base("jtrc", "Tribunal da Relação de Coimbra", "8fe0e606d8f56b22802576c0005637dc"),
        Base("jtrg", "Tribunal da Relação de Guimarães", "86c25a698e4e7cb7802579ec004d3832"),
        Base("jtre", "Tribunal da Relação de Évora", "134973db04f39bf2802579bf005f080b"),
        Base("jsta", "Supremo Tribunal Administrativo", "35fbbbf22e1bb1e680256f8e003ea931"),
        Base("jtca", "Tribunal Central Administrativo Sul", "170589492546a7fb802575c3004c6d7d"),
        Base("jtcn", "Tribunal Central Administrativo Norte", "89d1c0288c2dd49c802575c8003279c7"),
        Base("jcon", "Tribunal dos Conflitos", "35fbbbf22e1bb1e680256f8e003ea931"),
        Base("cajp", "Julgados de Paz", "954f0ce6ad9dd8b980256b5f003fa814"),
    )
}
# O STJ e as cinco Relações: os tribunais comuns que faltam ao fluxo de caso.
COMMON_COURTS = ("jstj", "jtrp", "jtrl", "jtrc", "jtrg", "jtre")

# Campos com os nomes das partes (nas páginas antigas do STA, sem pseudonimização): não se guardam.
PARTY_FIELDS = re.compile(r"^(?:recorrente|recorrido|requerente|requerido|autor|r[ée]u|arguido|exequente|executado)s?\b", re.I)

# Rótulo da página -> campo do registo.
FIELDS = {
    "processo": "processo",
    "nº convencional": "numero_convencional",
    "nº do documento": "numero_documento",
    "relator": "relator",
    "tribunal": "formacao",
    "data do acordão": "data",
    "data do acórdão": "data",
    "votação": "votacao",
    "texto integral": "tem_texto_integral",
    "privacidade": "privacidade",
    "meio processual": "meio_processual",
    "decisão": "decisao",
    "indicações eventuais": "indicacoes_eventuais",
    "tribunal recurso": "tribunal_recorrido",
    "legislação nacional": "legislacao_nacional",
    "jurisprudência nacional": "jurisprudencia_nacional",
    "sumário": "sumario",
    "decisão texto integral": "texto",
}


@dataclass(frozen=True)
class Listed:
    base: str
    unid: str
    position: int
    date: str | None  # AAAA-MM-DD
    process: str | None

    @property
    def url(self) -> str:
        return f"{BASES[self.base].view_url}/{self.unid.lower()}?OpenDocument"


@dataclass
class Judgment:
    """Um acórdão do dgsi.pt, como se grava em `recolhas/dgsi/<base>.jsonl`."""

    id: str
    base: str
    tribunal: str
    unid: str
    url: str
    processo: str | None = None
    numero_convencional: str | None = None
    numero_documento: str | None = None
    relator: str | None = None
    formacao: str | None = None
    data: str | None = None
    votacao: str | None = None
    tem_texto_integral: bool | None = None
    privacidade: str | None = None
    meio_processual: str | None = None
    decisao: str | None = None
    indicacoes_eventuais: str | None = None
    tribunal_recorrido: str | None = None
    descritores: list[str] = field(default_factory=list)
    areas_tematicas: list[str] = field(default_factory=list)
    legislacao_nacional: str | None = None
    jurisprudencia_nacional: str | None = None
    sumario: str | None = None
    texto: str | None = None
    outros_campos: dict[str, str] = field(default_factory=dict)
    campos_omitidos: list[str] = field(default_factory=list)
    alertas_dados_pessoais: dict[str, int] = field(default_factory=dict)
    sha256: str = ""
    recolhido_em: str = ""

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False, sort_keys=False)


# --- listagem ----------------------------------------------------------------------------------


def parse_view(xml: bytes | str, base: str) -> tuple[int, list[Listed]]:
    """O total da vista (`toplevelentries`) e as linhas de uma página do `ReadViewEntries`."""
    try:
        root = ElementTree.fromstring(xml)
    except ElementTree.ParseError as exc:
        raise MetadataError(f"dgsi.pt {base}: a vista não é XML ({exc})") from exc
    total = int(root.get("toplevelentries") or 0)
    items: list[Listed] = []
    for entry in root.iter("viewentry"):
        unid = entry.get("unid")
        if not unid:
            continue
        decided = process = None
        for data in entry.iter("entrydata"):
            stamp = data.find("datetime")
            if stamp is not None and stamp.text and decided is None:
                decided = _iso_compact(stamp.text)
            if data.get("name", "").upper() == "PROCESSO":
                text = data.find("text")
                if text is not None and text.text:
                    process = text.text.strip() or None
        position = entry.get("position", "0").split(".")[0]
        items.append(Listed(base=base, unid=unid.upper(), position=int(position or 0), date=decided, process=process))
    return total, items


def _iso_compact(value: str) -> str | None:
    match = re.match(r"(\d{4})(\d{2})(\d{2})", value.strip())
    if not match:
        return None
    try:
        return date(int(match.group(1)), int(match.group(2)), int(match.group(3))).isoformat()
    except ValueError:
        return None


def _iso_us(value: str | None) -> str | None:
    """«12/16/2026» (mês/dia/ano, como o Domino mostra) -> «2026-12-16»."""
    match = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", (value or "").strip())
    if not match:
        return None
    try:
        return date(int(match.group(3)), int(match.group(1)), int(match.group(2))).isoformat()
    except ValueError:
        return None


# --- leitura de um acórdão ---------------------------------------------------------------------


def decode(content: bytes) -> str:
    """As páginas declaram ISO-8859-1; algumas têm caracteres do Windows-1252 (aspas, travessões)."""
    return content.decode("cp1252", "replace")


def cell_text(node) -> str:
    """O texto de uma célula, com as quebras de linha (`<br>`) e os parágrafos do HTML.

    As quebras de linha do código-fonte são espaço, como no navegador."""
    for br in node.find_all("br"):
        br.replace_with("\x00")
    for block in node.find_all(["p", "div", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6"]):
        block.insert_before("\x01")
        block.insert_after("\x01")
    text = html.unescape(node.get_text("")).replace("\r", " ").replace("\n", " ")
    text = text.replace("\x00", "\n").replace("\x01", "\n\n")
    lines = [re.sub(r"[ \t\u00a0]+", " ", line).strip() for line in text.split("\n")]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def parse_fields(page: str) -> list[tuple[str, str]]:
    """Os pares (rótulo, valor) da tabela do acórdão, pela ordem da página."""
    soup = BeautifulSoup(page, "html.parser")
    pairs: list[tuple[str, str]] = []
    # As células dos rótulos têm a cor de fundo do site; assim uma tabela dentro do texto do acórdão
    # («Decisão:», «Autor:») não se confunde com os campos.
    for label_cell in soup.find_all("td", bgcolor=re.compile(r"^#71B2CF$", re.I)):
        label = re.sub(r"\s+", " ", label_cell.get_text(" ", strip=True))
        if not label.endswith(":") or len(label) > 60:
            continue
        # Nas páginas antigas do STA há um <font> entre as duas células, e o parser deixa o valor
        # dentro dele: a célula seguinte no documento é sempre a do valor.
        value_cell = label_cell.find_next_sibling("td") or label_cell.find_next("td")
        if value_cell is None:
            continue
        pairs.append((label[:-1].strip(), cell_text(value_cell)))
    return pairs


_PERSONAL = {
    "nif": re.compile(r"\b(?:NIF|NIPC|contribuinte)\D{0,20}\d{3}\s?\d{3}\s?\d{3}\b", re.I),
    "email": re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b"),
    "telefone": re.compile(r"\b(?:\+351\s?)?(?:2\d|9[1236])\d\s?\d{3}\s?\d{3}\b"),
    "matricula": re.compile(r"\b(?:[A-Z]{2}-\d{2}-\d{2}|\d{2}-[A-Z]{2}-\d{2}|\d{2}-\d{2}-[A-Z]{2}|[A-Z]{2}-\d{2}-[A-Z]{2})\b"),
    "cartao_cidadao": re.compile(r"\b\d{8}\s?\d\s?[A-Z]{2}\d\b"),
}


def personal_data_alerts(*texts: str | None) -> dict[str, int]:
    """Contagem do que parece ter escapado à pseudonimização. Só assinala: não altera o texto."""
    joined = "\n".join(text for text in texts if text)
    counts = {name: len(pattern.findall(joined)) for name, pattern in _PERSONAL.items()}
    return {name: count for name, count in counts.items() if count}


def record_id(base: str, unid: str) -> str:
    return f"pt:dgsi:{base}:{unid.upper()}"


def to_judgment(listed: Listed, content: bytes, *, retrieved_at: str | None = None) -> Judgment:
    pairs = parse_fields(decode(content))
    if not pairs:
        raise MetadataError(f"dgsi.pt {listed.base} {listed.unid}: página sem a tabela do acórdão")
    base = BASES[listed.base]
    judgment = Judgment(
        id=record_id(listed.base, listed.unid),
        base=listed.base,
        tribunal=base.court,
        unid=listed.unid.upper(),
        url=listed.url,
        sha256=sha256(content),
        recolhido_em=retrieved_at or datetime.now(UTC).replace(microsecond=0).isoformat(),
    )
    for label, value in pairs:
        key = label.lower()
        if PARTY_FIELDS.match(key):
            judgment.campos_omitidos.append(label)
            continue
        if key == "descritores":
            judgment.descritores = [line.strip() for line in value.split("\n") if line.strip()]
            continue
        if key.startswith("área temática"):
            judgment.areas_tematicas.extend(line.strip() for line in value.split("\n") if line.strip() and line.strip() != ".")
            continue
        name = FIELDS.get(key)
        if name is None:
            if value:
                judgment.outros_campos[label] = value
            continue
        if not value:
            continue
        if name == "data":
            judgment.data = _iso_us(value) or listed.date
        elif name == "tem_texto_integral":
            judgment.tem_texto_integral = value.strip().upper().startswith("S")
        else:
            setattr(judgment, name, value)
    if judgment.data is None:
        judgment.data = listed.date
    if judgment.processo is None:
        judgment.processo = listed.process
    judgment.alertas_dados_pessoais = personal_data_alerts(judgment.sumario, judgment.texto)
    return judgment


# --- cliente e gravação ------------------------------------------------------------------------


class DgsiClient:
    def __init__(self, http: HttpClient | None = None) -> None:
        self.http = http or HttpClient(min_interval=MIN_INTERVAL)

    def view_page(self, base: str, start: int, count: int = PAGE_SIZE) -> tuple[int, list[Listed]]:
        url = f"{BASES[base].view_url}?ReadViewEntries&Start={start}&Count={count}"
        return parse_view(self.http.get(url).content, base)

    def total(self, base: str) -> int:
        return self.view_page(base, 1, 1)[0]

    def listing(self, base: str, *, since: date | None = None) -> Iterator[Listed]:
        """A vista inteira, do mais recente para o mais antigo; pára antes de `since`."""
        start = 1
        while True:
            total, items = self.view_page(base, start)
            if not items:
                return
            for item in items:
                if since and item.date and item.date < since.isoformat():
                    return
                yield item
            start += len(items)
            if start > total:
                return

    def document(self, listed: Listed) -> bytes:
        return self.http.get(listed.url).content


class JsonlStore:
    """`<pasta>/<base>.jsonl`, um acórdão por linha; as falhas em `<base>.falhas.jsonl`."""

    def __init__(self, folder: Path) -> None:
        self.folder = folder

    def path(self, base: str) -> Path:
        return self.folder / f"{base}.jsonl"

    def failures_path(self, base: str) -> Path:
        return self.folder / f"{base}.falhas.jsonl"

    def collected(self, base: str) -> set[str]:
        path = self.path(base)
        if not path.exists():
            return set()
        found: set[str] = set()
        with path.open(encoding="utf-8") as handle:
            for line in handle:
                if line.strip():
                    try:
                        found.add(json.loads(line)["unid"])
                    except (json.JSONDecodeError, KeyError):
                        continue  # uma linha cortada a meio (interrupção): o acórdão volta a recolher-se
        return found

    def append(self, judgment: Judgment) -> None:
        self.folder.mkdir(parents=True, exist_ok=True)
        path = self.path(judgment.base)
        # Depois de uma interrupção a meio de uma linha, a seguinte começa numa linha nova.
        broken = False
        if path.exists() and path.stat().st_size:
            with path.open("rb") as handle:
                handle.seek(-1, 2)
                broken = handle.read(1) != b"\n"
        with path.open("a", encoding="utf-8") as handle:
            handle.write(("\n" if broken else "") + judgment.to_json() + "\n")

    def fail(self, listed: Listed, error: str) -> None:
        self.folder.mkdir(parents=True, exist_ok=True)
        entry = {"base": listed.base, "unid": listed.unid, "url": listed.url, "erro": error}
        with self.failures_path(listed.base).open("a", encoding="utf-8") as handle:
            handle.write(json.dumps(entry, ensure_ascii=False) + "\n")


@dataclass
class RunSummary:
    listed: int = 0
    skipped: int = 0
    saved: int = 0
    failed: int = 0
    with_text: int = 0
    with_alerts: int = 0


def collect(
    client: DgsiClient,
    store: JsonlStore,
    bases: list[str],
    *,
    since: date | None = None,
    limit: int | None = None,
    progress: Callable[[str], None] = lambda message: None,
) -> RunSummary:
    """Recolhe os acórdãos que ainda não estão gravados, base a base; retoma onde parou."""
    summary = RunSummary()
    for base in bases:
        done = store.collected(base)
        progress(f"{base}: {len(done)} já gravados")
        for listed in client.listing(base, since=since):
            summary.listed += 1
            if listed.unid in done:
                summary.skipped += 1
                continue
            if limit is not None and summary.saved + summary.failed >= limit:
                return summary
            try:
                judgment = to_judgment(listed, client.document(listed))
            except (FetchError, MetadataError) as exc:
                store.fail(listed, str(exc))
                summary.failed += 1
                progress(f"{base} {listed.unid}: falhou ({exc})")
                continue
            store.append(judgment)
            done.add(listed.unid)
            summary.saved += 1
            summary.with_text += bool(judgment.texto)
            summary.with_alerts += bool(judgment.alertas_dados_pessoais)
            if summary.saved % 100 == 0:
                progress(f"{base}: {summary.saved} gravados nesta corrida ({listed.date or 'sem data'})")
    return summary
