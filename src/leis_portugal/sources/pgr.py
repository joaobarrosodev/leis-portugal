"""Pareceres do Conselho Consultivo da Procuradoria-Geral da República (www.ministeriopublico.pt/pareceres-pgr).

O site é Drupal, sem API. A lista tem 25 pareceres por página (`?page=N`, a contar do zero) e cada parecer tem uma
página em HTML com os dados administrativos, os descritores, as conclusões, as anotações e, quando há, o texto integral.
O PDF só se descarrega depois de um captcha: não se usa.

**Condições** (lidas a 24/12/2026). O `robots.txt` não fecha os pareceres (fecha `/search/`, que não se usa). A
política de privacidade diz que o acesso é livre e o rodapé diz «Todos os direitos reservados»; não há condições
próprias para os pareceres. Se o site bloquear, a recolha para: não se contorna.

**O que há.** Numa amostra ao acaso de 102 pareceres, 21 tinham texto integral (nenhum anterior a 1989), 65 só as
conclusões e 16 só os descritores.

**Dados pessoais.** A PGR corta quase todos os nomes com «(...)», mas alguns escapam. O que aqui se grava é o texto como
a fonte o publica, só para uso local, em `recolhas/pgr/pareceres.jsonl` (fora do git e do `data/`). Antes de qualquer
publicação passa pela limpeza e por uma medição.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterator
from dataclasses import asdict, dataclass, field
from datetime import UTC, date, datetime
from typing import Any

from bs4 import BeautifulSoup

from leis_portugal.errors import FetchError, MetadataError
from leis_portugal.infrastructure.http import HttpClient
from leis_portugal.sources.decisions import sha256
from leis_portugal.sources.dgsi import cell_text, personal_data_alerts
from leis_portugal.sources.recolha_local import JsonlStore


SITE_URL = "https://www.ministeriopublico.pt"
LIST_URL = f"{SITE_URL}/pareceres-pgr"
COLLECTION = "pareceres"
MIN_INTERVAL = 2.0
# Tantas falhas seguidas não são pareceres com defeito: é o site em baixo ou a bloquear.
MAX_CONSECUTIVE_FAILURES = 5

# Rótulo da página -> campo do registo. O que não estiver aqui fica em `outros_campos`.
FIELDS = {
    "número do parecer": "processo",
    "data do parecer": "data",
    "data de assinatura": "data_assinatura",
    "tipo de parecer": "tipo",
    "votação": "votacao",
    "iniciativa": "iniciativa",
    "entidade": "entidade",
    "relator": "relator",
    "votantes / tipo de voto / declaração": "votantes",
    "conclusões": "sumario",
    "texto integral": "texto",
    "legislação": "legislacao",
    "jurisprudência": "jurisprudencia",
    "referências complementares": "referencias_complementares",
}


class BlockedError(RuntimeError):
    """O site deixou de responder com pareceres: para-se, em vez de insistir."""


@dataclass(frozen=True)
class Listed:
    node_id: str  # o número do endereço, «9498»
    title: str  # «20/2025, de 26.06.2025»

    @property
    def url(self) -> str:
        return f"{LIST_URL}/{self.node_id}"


@dataclass
class Opinion:
    """Um parecer, como se grava em `recolhas/pgr/pareceres.jsonl`."""

    id: str
    node_id: str
    url: str
    titulo_original: str
    processo: str | None = None
    data: str | None = None  # AAAA-MM-DD
    data_assinatura: str | None = None
    tipo: str | None = None
    votacao: str | None = None
    iniciativa: str | None = None
    entidade: str | None = None
    relator: str | None = None
    votantes: str | None = None
    descritores: list[str] = field(default_factory=list)
    sumario: str | None = None  # as conclusões
    texto: str | None = None
    legislacao: str | None = None
    jurisprudencia: str | None = None
    referencias_complementares: str | None = None
    outros_campos: dict[str, str] = field(default_factory=dict)
    alertas_dados_pessoais: dict[str, int] = field(default_factory=dict)
    sha256: str = ""
    recolhido_em: str = ""

    def to_record(self) -> dict[str, Any]:
        return asdict(self)


def parse_list(page: str) -> tuple[int, list[Listed]]:
    """O número da última página da lista e os pareceres desta página."""
    soup = BeautifulSoup(page, "html.parser")
    items = [
        Listed(node_id=match.group(1), title=link.get_text(" ", strip=True))
        for link in soup.find_all("a", href=True)
        if (match := re.fullmatch(r"/pareceres-pgr/(\d+)", link["href"]))
    ]
    pages = [int(match.group(1)) for link in soup.find_all("a", href=True) if (match := re.fullmatch(r"\?page=(\d+)", link["href"]))]
    return max(pages, default=0), items


def _iso(value: str) -> str | None:
    """«26-06-2025» -> «2025-06-26»; as datas em falta vêm vazias ou como «00-00-0000»."""
    match = re.fullmatch(r"(\d{2})[-.](\d{2})[-.](\d{4})", value.strip())
    if not match:
        return None
    try:
        return date(int(match.group(3)), int(match.group(2)), int(match.group(1))).isoformat()
    except ValueError:
        return None


def _without_marker(text: str) -> str:
    """Tira o «###» com que a base antiga marcava o fim do campo."""
    return re.sub(r"\s*#{3,}\s*$", "", text).strip()


def to_opinion(listed: Listed, content: bytes, *, retrieved_at: str | None = None) -> Opinion:
    detail = BeautifulSoup(content.decode("utf-8", "replace"), "html.parser").select_one(".parecer-detail")
    if detail is None:
        raise MetadataError(f"pgr {listed.node_id}: página sem o parecer")
    opinion = Opinion(
        id=f"pt:pgr:{listed.node_id}",
        node_id=listed.node_id,
        url=listed.url,
        titulo_original=listed.title,
        sha256=sha256(content),
        recolhido_em=retrieved_at or datetime.now(UTC).replace(microsecond=0).isoformat(),
    )
    for block in detail.select(".field"):
        label_node, value_node = block.select_one(".field__label"), block.select_one(".field__value")
        if label_node is None or value_node is None:
            continue
        label = label_node.get_text(" ", strip=True)
        value = _without_marker(cell_text(value_node))
        if not value:
            continue
        name = FIELDS.get(label.lower())
        if label.lower() == "descritores":
            opinion.descritores = [line.strip() for line in value.split("\n") if line.strip()]
        elif name is None:
            opinion.outros_campos[label] = value
        elif name in ("data", "data_assinatura"):
            setattr(opinion, name, _iso(value))
        else:
            setattr(opinion, name, value)
    if not opinion.processo:
        raise MetadataError(f"pgr {listed.node_id}: parecer sem número")
    opinion.alertas_dados_pessoais = personal_data_alerts(opinion.sumario, opinion.texto)
    return opinion


class PgrClient:
    def __init__(self, http: HttpClient | None = None) -> None:
        self.http = http or HttpClient(min_interval=MIN_INTERVAL)

    def list_page(self, number: int) -> tuple[int, list[Listed]]:
        last, items = parse_list(self.http.get(f"{LIST_URL}?page={number}").content.decode("utf-8", "replace"))
        if not items:
            raise BlockedError(f"pgr: a página {number} da lista não tem pareceres")
        return last, items

    def listing(self) -> Iterator[Listed]:
        """A lista inteira, do mais recente para o mais antigo; os sem data vêm no fim."""
        number, last, seen = 0, 0, set()
        while number <= last:
            found, items = self.list_page(number)
            last = max(last, found)
            for item in items:
                if item.node_id not in seen:
                    seen.add(item.node_id)
                    yield item
            number += 1

    def total(self) -> int:
        """Quantos pareceres tem a lista, com dois pedidos: as páginas cheias e a última."""
        last, items = self.list_page(0)
        return len(items) if last == 0 else last * len(items) + len(self.list_page(last)[1])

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
    client: PgrClient,
    store: JsonlStore,
    *,
    limit: int | None = None,
    progress: Callable[[str], None] = lambda message: None,
) -> RunSummary:
    """Recolhe os pareceres que ainda não estão gravados; retoma onde parou."""
    summary = RunSummary()
    done = store.collected(COLLECTION)
    progress(f"pgr: {len(done)} já gravados")
    consecutive = 0
    for listed in client.listing():
        summary.listed += 1
        if listed.node_id in done:
            summary.skipped += 1
            continue
        if limit is not None and summary.saved + summary.failed >= limit:
            return summary
        try:
            opinion = to_opinion(listed, client.document(listed))
        except (FetchError, MetadataError) as exc:
            store.fail(COLLECTION, {"node_id": listed.node_id, "url": listed.url, "erro": str(exc)})
            summary.failed += 1
            consecutive += 1
            progress(f"pgr {listed.node_id}: falhou ({exc})")
            if consecutive >= MAX_CONSECUTIVE_FAILURES:
                raise BlockedError(f"pgr: {consecutive} falhas seguidas, a última em {listed.url}") from exc
            continue
        consecutive = 0
        store.append(COLLECTION, opinion.to_record())
        done.add(listed.node_id)
        summary.saved += 1
        summary.with_text += bool(opinion.texto)
        summary.with_alerts += bool(opinion.alertas_dados_pessoais)
        if summary.saved % 50 == 0:
            progress(f"pgr: {summary.saved} gravados nesta corrida ({opinion.data or 'sem data'})")
    return summary
