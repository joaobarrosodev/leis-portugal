"""Acórdãos, sentenças e decisões do Tribunal de Contas (www.tcontas.pt).

O site é SharePoint. Cada coleção (os acórdãos da 1.ª Secção em plenário, as sentenças da 3.ª Secção…)
é um subsítio com uma biblioteca «Documents» de PDF, e a API REST do SharePoint está aberta:

- `<subsítio>/_api/web/GetList('<subsítio>/Documents')/items`: as linhas da biblioteca em JSON, 500
  por pedido, com o título («Acórdão nº 02/2026 - 1ª S/PL<br>de 2026-02-03»), a entidade
  («Município de…»), a categoria («Fiscalização Prévia») e o caminho do PDF (`FileRef`);
- o PDF, de que se tira o texto (`pypdf`, ou o utilitário do macOS: ver `pdftext.py`).

**Condições.** O www.tcontas.pt não tem `robots.txt` (404) nem termos de uso ou licença (verificado a
19/12/2026). O texto das decisões não é protegido pelo direito de autor (artigo 8.º, n.º 1, do
CDADC). A recolha faz-se, por decisão do João a 19/12/2026, ao abrigo desse artigo e da Lei
n.º 26/2016, como a do dgsi.pt.

**Dados pessoais.** A pseudonimização do Tribunal (AA, BB; F1, F2) não é constante: numa amostra ao
acaso de 80 documentos (19/12/2026, 76 com texto), pelo menos 13 traziam nomes completos de
demandados ou de outras pessoas (de 2006 a 2024), e 13 tinham telefones, e-mails ou NIF. O texto guarda-se como vem, só em
local; cada registo leva em `alertas_dados_pessoais` a contagem do que parece ter escapado, e nada se
publica sem passar pela limpeza comum (nomes, contactos, identificadores) e sem a medição do que escapa.

**Onde se grava.** Fora do `data/` e fora do git: por omissão em `recolhas/tcontas/<coleção>.jsonl`.
"""

from __future__ import annotations

import html
import re
from collections.abc import Callable, Iterator
from dataclasses import asdict, dataclass, field
from datetime import UTC, date, datetime
from typing import Any
from urllib.parse import quote
from zoneinfo import ZoneInfo

from leis_portugal.errors import FetchError, MetadataError
from leis_portugal.infrastructure.http import HttpClient
from leis_portugal.sources import pdftext
from leis_portugal.sources.decisions import sha256
from leis_portugal.sources.dgsi import personal_data_alerts
from leis_portugal.sources.recolha_local import JsonlStore


SITE_URL = "https://www.tcontas.pt"
SOURCE_ID = "tcontas"
SOURCE_NAME = "Tribunal de Contas (www.tcontas.pt)"
# Um pedido a cada 2 segundos (decisão do João para as fontes novas, 19/12/2026).
MIN_INTERVAL = 2.0
PAGE_SIZE = 500
LISBON = ZoneInfo("Europe/Lisbon")


@dataclass(frozen=True)
class Collection:
    slug: str  # «acordaos-1spl»
    path: str  # «/pt-pt/ProdutosTC/acordaos/1spl»
    name: str  # «Acórdãos da 1.ª Secção em plenário»

    @property
    def items_url(self) -> str:
        library = quote(f"{self.path}/Documents")
        return f"{SITE_URL}{self.path}/_api/web/GetList('{library}')/items"


# As coleções vêm do menu «Produtos» do site (lidas a 19/12/2026); os números são as linhas de cada
# biblioteca nesse dia, com as pastas dos anos.
COLLECTIONS: dict[str, Collection] = {
    item.slug: item
    for item in (
        Collection("acordaos-1spl", "/pt-pt/ProdutosTC/acordaos/1spl", "Acórdãos da 1.ª Secção em plenário"),  # 595
        Collection("acordaos-1sss", "/pt-pt/ProdutosTC/acordaos/1sss", "Acórdãos da 1.ª Secção em subsecção"),  # 864
        Collection("acordaos-2s", "/pt-pt/ProdutosTC/acordaos/2s", "Acórdãos da 2.ª Secção"),  # 2
        Collection("acordaos-3s", "/pt-pt/ProdutosTC/acordaos/3s", "Acórdãos da 3.ª Secção"),  # 339
        Collection("acordaos-pg", "/pt-pt/ProdutosTC/acordaos/pg", "Acórdãos do Plenário Geral"),  # 2
        Collection("acordaos-pg-rcj", "/pt-pt/ProdutosTC/acordaos/pg-rcj", "Acórdãos do Plenário Geral (recurso para uniformização)"),  # 2
        Collection("sentencas-1s", "/pt-pt/ProdutosTC/Sentencas/1s", "Sentenças da 1.ª Secção"),  # 47
        Collection("sentencas-2s", "/pt-pt/ProdutosTC/Sentencas/2s", "Sentenças da 2.ª Secção"),  # 125
        Collection("sentencas-3s", "/pt-pt/ProdutosTC/Sentencas/3s", "Sentenças da 3.ª Secção"),  # 429
        Collection("sentencas-sratc", "/pt-pt/ProdutosTC/Sentencas/sratc", "Sentenças da Secção Regional dos Açores"),  # 69
        Collection("sentencas-srmtc", "/pt-pt/ProdutosTC/Sentencas/srmtc", "Sentenças da Secção Regional da Madeira"),  # 109
        Collection("decisoes-1s", "/pt-pt/ProdutosTC/Decisoes/1seccao", "Decisões da 1.ª Secção"),  # 67
        Collection("decisoes-sratc", "/pt-pt/ProdutosTC/Decisoes/sratc", "Decisões da Secção Regional dos Açores"),  # 139
        Collection("decisoes-srmtc", "/pt-pt/ProdutosTC/Decisoes/srmtc", "Decisões da Secção Regional da Madeira"),  # 133
    )
}

SELECT = "Id,Title,Titulo,Resumo,DocumentSetDescription,DocumentoCategoria,DataHora,FileRef,Modified"


@dataclass(frozen=True)
class Listed:
    collection: str
    item_id: int
    title: str
    entity: str | None
    category: str | None
    published: str | None  # `DataHora`, em ISO
    file_ref: str
    modified: str | None

    @property
    def url(self) -> str:
        return SITE_URL + quote(self.file_ref)


@dataclass
class Decision:
    """Um acórdão, sentença ou decisão do Tribunal de Contas, como se grava em `recolhas/tcontas/`."""

    id: str
    colecao: str
    tribunal: str
    item_id: int
    url: str
    tipo: str | None = None
    numero: str | None = None
    processo: str | None = None
    relator: str | None = None
    data: str | None = None
    seccao: str | None = None
    entidade: str | None = None
    categoria: str | None = None
    titulo_original: str = ""
    texto: str | None = None
    paginas: int | None = None
    alertas_dados_pessoais: dict[str, int] = field(default_factory=dict)
    sha256: str = ""
    modificado_na_fonte: str | None = None
    recolhido_em: str = ""

    def to_record(self) -> dict[str, Any]:
        return asdict(self)


# --- listagem ----------------------------------------------------------------------------------


def parse_items(payload: dict[str, Any], collection: str) -> tuple[list[Listed], str | None]:
    """As linhas de ficheiro de uma página da API e o endereço da página seguinte (`odata.nextLink`)."""
    items: list[Listed] = []
    for row in payload.get("value", []):
        file_ref = row.get("FileRef")
        if not file_ref or row.get("FSObjType") == 1:
            continue
        items.append(
            Listed(
                collection=collection,
                item_id=int(row.get("Id") or row.get("ID")),
                title=row.get("Titulo") or row.get("Title") or "",
                entity=_clean(row.get("Resumo") or row.get("DocumentSetDescription")),
                category=_clean(row.get("DocumentoCategoria")),
                published=row.get("DataHora"),
                file_ref=file_ref,
                modified=row.get("Modified"),
            )
        )
    return items, payload.get("odata.nextLink")


def _clean(value: str | None) -> str | None:
    if not value:
        return None
    text = re.sub(r"<[^>]+>", " ", html.unescape(value)).replace("\u200b", "")
    text = re.sub(r"\s+", " ", text).strip()
    return text or None


_TITLE = re.compile(
    r"^(?P<tipo>Acórdão|Sentença|Decisão)\s*(?:n\.?[ºo°]\s*)?(?P<numero>\d+\s*/\s*\d{4})"
    r"(?:\s*[-–−]\s*(?P<seccao>[^<]+?))?\s*$",
    re.I,
)


def parse_title(title: str) -> dict[str, str | None]:
    """«Acórdão nº 02/2026 - 1ª S/PL<br>de 2026-02-03» -> tipo, número, secção, data e entidade.

    Nos títulos antigos a segunda linha é a entidade («Sentença 10/2002<br>Município de Loulé»)."""
    head, _, tail = html.unescape(title).partition("<br>")
    parsed: dict[str, str | None] = {"tipo": None, "numero": None, "seccao": None, "data": None, "entidade": None}
    match = _TITLE.match(re.sub(r"\s+", " ", head).strip())
    if match:
        parsed["tipo"] = match.group("tipo").capitalize()
        parsed["numero"] = re.sub(r"\s+", "", match.group("numero"))
        parsed["seccao"] = (match.group("seccao") or "").strip() or None
    tail = _clean(tail) or ""
    when = re.fullmatch(r"de (\d{4})-(\d{2})-(\d{2})", tail)
    if when:
        try:
            parsed["data"] = date(*(int(part) for part in when.groups())).isoformat()
        except ValueError:
            pass
    elif tail:
        parsed["entidade"] = tail
    return parsed


def local_date(value: str | None) -> str | None:
    """`DataHora` vem em UTC; «2018-04-19T23:00:00Z» é o dia 20 em Lisboa."""
    if not value:
        return None
    try:
        stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    return stamp.astimezone(LISBON).date().isoformat()


_PROCESS = re.compile(r"^\s*(?:PROCESSOS?|Recurso Ordin[aá]rio)\s*(?:N\.?\s*[ºo°]\.?)?\s*:?\s*(?P<value>[^\s\d][^\n]{0,20}?\d[^\n]{0,60}?|\d[^\n]{0,80}?)\s*$", re.I | re.M)
_RAPPORTEUR = re.compile(r"(?:\bRELATORA?|^Ju[ií]za?\s+Conselheir[oa](?:\s+Relatora?)?)\s*:\s*(?:(?:Ju[ií]za?\s+)?Conselheir[oa]\s+)?(?P<value>[^\n]{3,80}?)\s*$", re.I | re.M)
HEAD_CHARS = 2500


def head_fields(text: str | None) -> tuple[str | None, str | None]:
    """O processo e o relator do cabeçalho do PDF («Processo n.º 42/2024 - JRF», «RELATOR: …»).

    O relator é juiz no exercício de funções: fica no texto e serve à limpeza como nome público."""
    if not text:
        return None, None
    head = text[:HEAD_CHARS]
    process = _PROCESS.search(head)
    rapporteur = _RAPPORTEUR.search(head)
    return (
        re.sub(r"\s+", " ", process.group("value")).strip() if process else None,
        re.sub(r"\s+", " ", rapporteur.group("value")).strip() if rapporteur else None,
    )


def safe_extract(content: bytes) -> pdftext.PdfText | None:
    """O texto do PDF, ou None se o extrator falhar (PDF danificado): o registo fica com os metadados."""
    try:
        return pdftext.extract(content)
    except pdftext.OcrTimeout:
        raise  # não é um PDF danificado: o OCR pendurou, e o documento fica nas falhas para repetir
    except Exception:  # noqa: BLE001 - o pypdf levanta vários tipos de erro em PDF danificados
        return None


def record_id(collection: str, item_id: int) -> str:
    return f"pt:tcontas:{collection}:{item_id}"


def to_decision(listed: Listed, content: bytes, *, retrieved_at: str | None = None) -> Decision:
    if not content.startswith(b"%PDF"):
        raise MetadataError(f"tcontas {listed.collection} {listed.item_id}: o ficheiro não é um PDF")
    parsed = parse_title(listed.title)
    extracted = safe_extract(content)
    process, rapporteur = head_fields(extracted.text if extracted else None)
    decision = Decision(
        id=record_id(listed.collection, listed.item_id),
        colecao=listed.collection,
        tribunal="Tribunal de Contas",
        item_id=listed.item_id,
        url=listed.url,
        tipo=parsed["tipo"],
        numero=parsed["numero"],
        processo=process,
        relator=rapporteur,
        # A data do título é a da decisão; `DataHora` é, nas recentes, a da publicação no site.
        data=parsed["data"] or local_date(listed.published),
        seccao=parsed["seccao"],
        entidade=listed.entity or parsed["entidade"],
        categoria=listed.category,
        titulo_original=listed.title,
        texto=extracted.text if extracted else None,
        paginas=extracted.pages if extracted else None,
        sha256=sha256(content),
        modificado_na_fonte=listed.modified,
        recolhido_em=retrieved_at or datetime.now(UTC).replace(microsecond=0).isoformat(),
    )
    decision.alertas_dados_pessoais = personal_data_alerts(decision.entidade, decision.texto)
    return decision


# --- cliente e recolha -------------------------------------------------------------------------


class TcontasClient:
    def __init__(self, http: HttpClient | None = None) -> None:
        self.http = http or HttpClient(min_interval=MIN_INTERVAL)

    def _json(self, url: str) -> dict[str, Any]:
        response = self.http.get(url, headers={"Accept": "application/json;odata=nometadata"})
        try:
            return response.json()
        except ValueError as exc:
            raise MetadataError(f"tcontas: a API não devolveu JSON ({url})") from exc

    def listing(self, collection: str) -> Iterator[Listed]:
        """A biblioteca inteira, do documento mais recente (maior Id) para o mais antigo."""
        url: str | None = (
            f"{COLLECTIONS[collection].items_url}?$select={SELECT}&$filter=FSObjType%20eq%200"
            f"&$orderby=Id%20desc&$top={PAGE_SIZE}"
        )
        while url:
            items, url = parse_items(self._json(url), collection)
            yield from items

    def total(self, collection: str) -> int:
        return sum(1 for _ in self.listing(collection))

    def document(self, listed: Listed) -> bytes:
        return self.http.get(listed.url).content


@dataclass
class RunSummary:
    listed: int = 0
    skipped: int = 0
    saved: int = 0
    failed: int = 0
    with_text: int = 0
    with_alerts: int = 0


def collect(
    client: TcontasClient,
    store: JsonlStore,
    collections: list[str],
    *,
    limit: int | None = None,
    progress: Callable[[str], None] = lambda message: None,
) -> RunSummary:
    """Recolhe o que ainda não está gravado, coleção a coleção; retoma onde parou."""
    summary = RunSummary()
    for collection in collections:
        done = store.collected(collection)
        progress(f"{collection}: {len(done)} já gravados")
        for listed in client.listing(collection):
            summary.listed += 1
            if str(listed.item_id) in done:
                summary.skipped += 1
                continue
            if limit is not None and summary.saved + summary.failed >= limit:
                return summary
            try:
                decision = to_decision(listed, client.document(listed))
            except (FetchError, MetadataError) as exc:
                store.fail(collection, {"colecao": collection, "item_id": listed.item_id, "url": listed.url, "erro": str(exc)})
                summary.failed += 1
                progress(f"{collection} {listed.item_id}: falhou ({exc})")
                continue
            store.append(collection, decision.to_record())
            done.add(str(listed.item_id))
            summary.saved += 1
            summary.with_text += bool(decision.texto)
            summary.with_alerts += bool(decision.alertas_dados_pessoais)
            if summary.saved % 50 == 0:
                progress(f"{collection}: {summary.saved} gravados nesta corrida ({decision.data or 'sem data'})")
    return summary
