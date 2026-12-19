"""As quatro séries e as separatas do Jornal Oficial da Região Autónoma da Madeira (joram.madeira.gov.pt).

O JORAM publica cada número em PDF, numa listagem de pastas do Apache:
`/joram/<série>/Ano de AAAA/ISerie-NNN-AAAA-MM-DD[sup|supN|suplN].pdf` (`IISerie-…`, `IIISerie-…`,
`IVSerie-…`, `Separata-…`). Um PDF tem um ou mais atos
(decretos legislativos regionais, decretos regulamentares regionais, resoluções, portarias,
despachos…), cada um com o seu «Sumário:» e «Texto:» nos números recentes. Os números antigos (de
1977 até cerca de 2000) são digitalizações com OCR («PDF elaborado pela DATAJURIS»), com muitos
erros de leitura.

**As séries.** A I Série tem a legislação regional (decretos legislativos e regulamentares regionais,
resoluções, portarias). A II Série mistura despachos e avisos com efeito geral (por exemplo, os
preços máximos dos combustíveis) com atos sobre pessoas (nomeações, licenças, louvores): tem muito
mais nomes, e a limpeza tem de ser mais apertada. A III Série são as relações de trabalho
(convenções coletivas, portarias de extensão e de condições de trabalho). A IV Série são atos de
sociedades (constituições, sedes, gerentes), com muitos nomes de sócios e gerentes. As separatas são
números avulsos. O João decidiu a 19/12/2026 recolher tudo, série a série, e passar tudo pela limpeza
antes de publicar. A pasta «Fichas de atos de Entidades» da II Série (uma ficha por sociedade) fica
de fora: é um índice de nomes de empresas e não um número do jornal.

**Condições.** O `robots.txt` do JORAM não proíbe nada (`User-agent: *` sem regras, lido a
19/12/2026). Os textos legais não são protegidos pelo direito de autor (artigo 8.º, n.º 1, do CDADC).
O site avisa que a consulta das bases «não dispensa a consulta do JORAM original»: cada registo liga
ao PDF oficial.

**Dados pessoais.** Todas as séries trazem nomes (nomeações de titulares de cargos, que podem ficar,
mas também, por exemplo, listas de proprietários em expropriações). O texto guarda-se como vem, só
em local, com `alertas_dados_pessoais`, e nada se publica sem passar pela limpeza comum e sem a
medição do que escapa.

**Onde se grava.** Fora do `data/` e fora do git: por omissão em `recolhas/joram/<série>.jsonl`.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterator
from dataclasses import asdict, dataclass, field
from datetime import UTC, date, datetime
from typing import Any
from urllib.parse import quote, unquote

from leis_portugal.errors import FetchError, MetadataError
from leis_portugal.infrastructure.http import HttpClient
from leis_portugal.sources.decisions import sha256
from leis_portugal.sources.dgsi import personal_data_alerts
from leis_portugal.sources.recolha_local import JsonlStore
from leis_portugal.sources.tcontas import safe_extract


SITE_URL = "https://joram.madeira.gov.pt"
SOURCE_ID = "joram"
SOURCE_NAME = "Jornal Oficial da Região Autónoma da Madeira (joram.madeira.gov.pt)"
# Um pedido a cada 2 segundos (decisão do João para as fontes novas, 19/12/2026).
MIN_INTERVAL = 2.0
SERIES = {"1serie": "I Série", "2serie": "II Série", "3serie": "III Série", "4serie": "IV Série", "separatas": "Separatas"}
FIRST_YEAR = 1977


@dataclass(frozen=True)
class Listed:
    series: str
    year: int
    filename: str

    @property
    def key(self) -> str:
        return self.filename.removesuffix(".pdf")

    @property
    def url(self) -> str:
        return f"{year_url(self.series, self.year)}{quote(self.filename)}"


@dataclass
class Issue:
    """Um número (ou suplemento) do JORAM, como se grava em `recolhas/joram/<série>.jsonl`."""

    id: str
    serie: str
    chave: str
    url: str
    numero: int | None = None
    data: str | None = None
    suplemento: int | None = None  # 0 no número principal; 1 no «sup»; N no «supN»
    digitalizado: bool = False  # PDF de digitalização com OCR (DATAJURIS): texto com erros de leitura
    atos: list[str] = field(default_factory=list)
    texto: str | None = None
    paginas: int | None = None
    alertas_dados_pessoais: dict[str, int] = field(default_factory=dict)
    sha256: str = ""
    recolhido_em: str = ""

    def to_record(self) -> dict[str, Any]:
        return asdict(self)


# --- listagem ----------------------------------------------------------------------------------


def series_url(series: str) -> str:
    return f"{SITE_URL}/joram/{series}/"


def year_url(series: str, year: int) -> str:
    return f"{series_url(series)}{quote(f'Ano de {year}')}/"


_HREF = re.compile(r'href="([^"?#/][^"]*)"', re.I)


def parse_index(page: str) -> list[str]:
    """Os nomes das entradas de uma listagem do Apache (sem a ordenação nem a pasta de cima)."""
    names: list[str] = []
    for href in _HREF.findall(page):
        name = unquote(href)
        if name not in names:
            names.append(name)
    return names


def parse_years(page: str) -> list[int]:
    years = []
    for name in parse_index(page):
        match = re.fullmatch(r"Ano de (\d{4})/", name)
        if match:
            years.append(int(match.group(1)))
    return sorted(years, reverse=True)


_FILENAME = re.compile(r"^(?:I{0,3}V?\s?Serie|Separata)-(?P<numero>\d+)-(?P<ano>\d{4})-(?P<mes>\d{2})-(?P<dia>\d{2})"
    r"(?P<sup>-?\d*supl?\d*)?\.pdf$", re.I)


def parse_filename(filename: str) -> dict[str, int | str | None]:
    """«ISerie-228-2026-12-18sup5.pdf» -> número 228, data 2026-12-18, suplemento 5 (também «IISerie-…Supl2»)."""
    match = _FILENAME.match(filename)
    if not match:
        return {"numero": None, "data": None, "suplemento": None}
    year, month, day = int(match.group("ano")), int(match.group("mes")), int(match.group("dia"))
    if month > 12 >= day:
        month, day = day, month  # «IISerie-200-1989-27-11»: dia e mês trocados no nome
    try:
        when = date(year, month, day).isoformat()
    except ValueError:
        when = None
    sup = match.group("sup")
    supplement = 0 if not sup else int(re.sub(r"\D", "", sup) or 1)
    return {"numero": int(match.group("numero")), "data": when, "suplemento": supplement}


_ACT = re.compile(
    r"^\s*(?P<tipo>Decreto Legislativo Regional|Decreto Regulamentar Regional|Decreto Regional|"
    r"Resolução|Portaria de [Ee]xtensão|Portaria de [Cc]ondições de [Tt]rabalho|Portaria|Despacho(?: Normativo| Conjunto)?|Declaração de Retificação|Declaração de Rectificação|"
    r"Deliberação|Aviso|Acórdão|Lei Orgânica|Lei|Decreto-Lei|Decreto)\s+n\.?\s*[º°o]\.?\s*(?P<numero>\d+(?:[-/][\w-]+)*)",
    re.M,
)


def acts(text: str | None, year: int | None = None) -> list[str]:
    """Os atos publicados no número, pela ordem do PDF e sem repetições (o sumário repete-os).

    É uma aproximação: um ato citado no início de uma linha também casa com o padrão, por isso,
    quando se sabe o ano do número, só contam os atos numerados desse ano («1287/2026», «303/90»)."""
    if not text:
        return []
    found: list[str] = []
    for match in _ACT.finditer(text):
        if year is not None and not _of_year(match.group("numero"), year):
            continue
        label = f"{match.group('tipo')} n.º {match.group('numero')}"
        if label not in found:
            found.append(label)
    return found


def _of_year(number: str, year: int) -> bool:
    parts = re.split(r"[-/]", number)[1:]
    return any(part in (str(year), f"{year % 100:02d}") for part in parts)


_BOILERPLATE = re.compile(r"PDF elaborado pela DATAJURIS|Imagem de acordo com (?:o )?original", re.I)


# Títulos e nomes com letras espaçadas no PDF («A b r e u», «M A C H I C O»): juntam-se as letras, para a
# pesquisa e para a limpeza de nomes as reconhecer como palavras.
_SPACED_WORD = re.compile(r"(?<![\w])(?:[A-ZÁÉÍÓÚÂÊÔÃÕÇ] (?:[a-záéíóúâêôãõç] ){2,}[a-záéíóúâêôãõç]|[A-ZÁÉÍÓÚÂÊÔÃÕÇ](?: [A-ZÁÉÍÓÚÂÊÔÃÕÇ]){3,})(?![\w])")


def join_spaced_letters(text: str) -> str:
    return _SPACED_WORD.sub(lambda match: match.group(0).replace(" ", ""), text)


def unwrap_macbinary(content: bytes) -> bytes:
    """Alguns PDF antigos vêm embrulhados em MacBinary (128 bytes de cabeçalho do Mac, tipo «PDF » ou «TEXT»):
    o PDF é o «data fork», a partir do byte 128, com o comprimento dado nos bytes 83 a 86."""
    if len(content) > 132 and content[0] == 0 and content[128:132] == b"%PDF":
        length = int.from_bytes(content[83:87], "big")
        return content[128 : 128 + length] if 0 < length <= len(content) - 128 else content[128:]
    return content


def record_id(series: str, key: str) -> str:
    return f"pt:joram:{series}:{key}"


def to_issue(listed: Listed, content: bytes, *, retrieved_at: str | None = None) -> Issue:
    pdf = unwrap_macbinary(content)
    if not pdf.startswith(b"%PDF"):
        raise MetadataError(f"joram {listed.filename}: o ficheiro não é um PDF")
    parsed = parse_filename(listed.filename)
    extracted = safe_extract(pdf)
    text = join_spaced_letters(extracted.text) if extracted else None
    scanned = bool(text and "DATAJURIS" in text[:500].upper())
    if text and scanned and len(re.sub(r"\W", "", _BOILERPLATE.sub("", text))) < 40:
        text = None  # só a nota da DATAJURIS: a digitalização não tem OCR
    issue = Issue(
        id=record_id(listed.series, listed.key),
        serie=SERIES[listed.series],
        chave=listed.key,
        url=listed.url,
        numero=parsed["numero"],  # type: ignore[arg-type]
        data=parsed["data"],  # type: ignore[arg-type]
        suplemento=parsed["suplemento"],  # type: ignore[arg-type]
        digitalizado=scanned,
        atos=acts(text, listed.year),
        texto=text,
        paginas=extracted.pages if extracted else None,
        sha256=sha256(content),
        recolhido_em=retrieved_at or datetime.now(UTC).replace(microsecond=0).isoformat(),
    )
    issue.alertas_dados_pessoais = personal_data_alerts(text)
    return issue


# --- cliente e recolha -------------------------------------------------------------------------


class JoramClient:
    def __init__(self, http: HttpClient | None = None) -> None:
        self.http = http or HttpClient(min_interval=MIN_INTERVAL)

    def years(self, series: str) -> list[int]:
        return parse_years(self.http.get(series_url(series)).text)

    def files(self, series: str, year: int) -> list[Listed]:
        names = parse_index(self.http.get(year_url(series, year)).text)
        return [Listed(series, year, name) for name in names if name.lower().endswith(".pdf")]

    def listing(self, series: str, years: list[int]) -> Iterator[Listed]:
        for year in years:
            yield from self.files(series, year)

    def document(self, listed: Listed) -> bytes:
        return self.http.get(listed.url).content


@dataclass
class RunSummary:
    listed: int = 0
    skipped: int = 0
    saved: int = 0
    failed: int = 0
    with_text: int = 0
    scanned: int = 0
    with_alerts: int = 0


def collect(
    client: JoramClient,
    store: JsonlStore,
    series: str,
    years: list[int],
    *,
    limit: int | None = None,
    progress: Callable[[str], None] = lambda message: None,
) -> RunSummary:
    """Recolhe os PDF que ainda não estão gravados, do ano mais recente para o mais antigo."""
    summary = RunSummary()
    done = store.collected(series)
    progress(f"{series}: {len(done)} já gravados")
    for listed in client.listing(series, years):
        summary.listed += 1
        if listed.key in done:
            summary.skipped += 1
            continue
        if limit is not None and summary.saved + summary.failed >= limit:
            return summary
        try:
            issue = to_issue(listed, client.document(listed))
        except (FetchError, MetadataError) as exc:
            store.fail(series, {"serie": series, "chave": listed.key, "url": listed.url, "erro": str(exc)})
            summary.failed += 1
            progress(f"{series} {listed.filename}: falhou ({exc})")
            continue
        store.append(series, issue.to_record())
        done.add(listed.key)
        summary.saved += 1
        summary.with_text += bool(issue.texto)
        summary.scanned += issue.digitalizado
        summary.with_alerts += bool(issue.alertas_dados_pessoais)
        if summary.saved % 100 == 0:
            progress(f"{series}: {summary.saved} gravados nesta corrida ({issue.data or listed.year})")
    return summary
