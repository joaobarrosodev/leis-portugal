"""Os números completos do Jornal Oficial da Região Autónoma dos Açores (jo.azores.gov.pt), em PDF.

O DRE guarda o catálogo do Jornal Oficial dos Açores, mas a maior parte das fichas não tem texto nem PDF.
O site oficial publica cada número (e cada suplemento) num PDF de endereço previsível:
`/pdf/jornais/<série>-<ano>-<número>-S<suplemento>.pdf` (`I-2005-003-S0.pdf`; `S1` é o 1.º suplemento).
De 2002 em diante os PDF têm texto; de 1977 a 2001 são imagem e precisam de OCR.

**O que se pede.** Só os números com atos que o acervo não tem em texto: a lista tira-se dos registos de
`data/regional/acores/` (campo `publication.reference`). O site não tem uma listagem que se possa ler.

**Condições.** O `robots.txt` não proíbe nada (`User-agent: *` sem regras, lido a 22/12/2026). A página
inicial e a API estão atrás de uma verificação anti-robô, que não se contorna: só se usa a pasta dos PDF,
que abre sem ela. Se a verificação aparecer também aí (HTTP 403 ou uma página em vez do PDF), a recolha
**para**. Os textos oficiais não são protegidos pelo direito de autor (artigo 8.º, n.º 1, do CDADC). O João
decidiu a 22/12/2026 recolher tudo, desde 1977, a 2 segundos por pedido.

**Dados pessoais.** Os números trazem nomes de pessoas. Os PDF ficam só em local (`recolhas/acores/`, fora
do git), e nenhum texto se publica sem passar pela limpeza comum e pela medição do que escapa.
"""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import yaml

from leis_portugal.errors import FetchError
from leis_portugal.infrastructure.http import HttpClient
from leis_portugal.sources.decisions import sha256
from leis_portugal.sources.recolha_local import JsonlStore


SITE_URL = "https://jo.azores.gov.pt"
GAZETTE = "Jornal Oficial dos Açores"
FIRST_YEAR = 1976
MIN_INTERVAL = 2.0
COLLECTION = "numeros"
NO_TEXT = "Sem texto e sem PDF"


class Blocked(FetchError):
    """O site respondeu com a verificação anti-robô: a recolha para e não insiste."""


@dataclass(frozen=True, order=True)
class Issue:
    year: int
    series: str
    number: int
    supplement: int = 0

    @property
    def key(self) -> str:
        return f"{self.series}-{self.year}-{self.number:03d}-S{self.supplement}"

    @property
    def url(self) -> str:
        return f"{SITE_URL}/pdf/jornais/{self.key}.pdf"


_REFERENCE = re.compile(r"(?P<serie>[12])\s*\.?\s*ª\s*S[ÉE]RIE\W+N\.?\s*[º°o]\s*(?P<numero>.+?),\s*de\s+(?P<ano>\d{4})-\d{2}-\d{2}", re.I)
_SUPPLEMENT = re.compile(r"(?:(?P<antes>\d+)\s*\.?\s*[ºª°o]?\s*)?supl?", re.I)


def parse_reference(reference: str | None) -> Issue | None:
    """«JORNAL OFICIAL DOS AÇORES - 1.ª SÉRIE, Nº 36-2º Supl, de 2006-09-07, Pág. 2272(6)» -> I, 2006, 36, suplemento 2."""
    match = _REFERENCE.search(re.sub(r"\s+", " ", reference or ""))
    if not match:
        return None
    number = re.match(r"\d+", match.group("numero"))
    if not number:
        return None
    rest = match.group("numero")[number.end() :]
    found = _SUPPLEMENT.search(rest)
    supplement = int(found.group("antes") or 1) if found else 0
    digits, year = number.group(), match.group("ano")
    if len(digits) > 4 and digits.endswith(year):
        digits = digits[: -len(year)]  # «Nº 1202019, de 2019-…»: o número colado ao ano
    if int(year) < FIRST_YEAR:
        year = int(year) + 100  # dois registos dizem 1914 por 2014
    return Issue(int(year), {"1": "I", "2": "II"}[match.group("serie")], int(digits), supplement)


def missing_issues(folder: Path) -> tuple[dict[Issue, list[str]], list[str]]:
    """Os números com atos sem texto no acervo -> os registos desses atos; e os registos sem número que se leia."""
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    issues: dict[Issue, list[str]] = defaultdict(list)
    unread: list[str] = []
    for path in sorted(folder.rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        if NO_TEXT not in text or not text.startswith("---\n"):
            continue
        record = yaml.load(text[4:].split("\n---\n", 1)[0], Loader=loader)
        publication = record.get("publication") or {}
        if publication.get("gazette") != GAZETTE or not any(NO_TEXT in str(item) for item in record["validation"]["warnings"]):
            continue
        issue = parse_reference(publication.get("reference"))
        if issue is None:
            unread.append(record["id"])
        else:
            issues[issue].append(record["id"])
    return dict(issues), unread


class JoAcoresClient:
    def __init__(self, http: HttpClient | None = None) -> None:
        self.http = http or HttpClient(min_interval=MIN_INTERVAL)

    def document(self, issue: Issue) -> bytes:
        try:
            content = self.http.get(issue.url).content
        except FetchError as exc:
            if re.search(r"HTTP (?:401|403|429)\b", str(exc)):
                raise Blocked(f"{issue.key}: {exc}") from exc
            raise
        if not content.startswith(b"%PDF"):
            if b"Just a moment" in content or b"challenge" in content:
                raise Blocked(f"{issue.key}: verificação anti-robô em vez do PDF")
            raise FetchError(f"{issue.key}: o ficheiro não é um PDF")
        return content


@dataclass
class RunSummary:
    wanted: int = 0
    skipped: int = 0
    saved: int = 0
    failed: list[str] = field(default_factory=list)
    blocked: str | None = None


def collect(
    client: JoAcoresClient,
    store: JsonlStore,
    issues: Iterable[Issue],
    *,
    limit: int | None = None,
    progress: Callable[[str], None] = lambda message: None,
) -> RunSummary:
    """Descarrega os PDF que faltam para `<pasta>/pdf/`, do mais recente para o mais antigo. Para se o site bloquear."""
    summary = RunSummary()
    done = store.collected(COLLECTION)
    pdfs = store.folder / "pdf"
    pdfs.mkdir(parents=True, exist_ok=True)
    for issue in sorted(issues, reverse=True):
        summary.wanted += 1
        path = pdfs / f"{issue.key}.pdf"
        if issue.key in done and path.exists():
            summary.skipped += 1
            continue
        if limit is not None and summary.saved + len(summary.failed) >= limit:
            break
        try:
            content = client.document(issue)
        except Blocked as exc:
            summary.blocked = str(exc)
            progress(f"PAROU: {exc}")
            break
        except FetchError as exc:
            store.fail(COLLECTION, {"chave": issue.key, "url": issue.url, "erro": str(exc)})
            summary.failed.append(issue.key)
            continue
        path.write_bytes(content)
        store.append(COLLECTION, to_record(issue, content))
        summary.saved += 1
        if summary.saved % 50 == 0:
            progress(f"{summary.saved} gravados nesta corrida ({issue.key})")
    return summary


def to_record(issue: Issue, content: bytes) -> dict[str, Any]:
    return {
        "chave": issue.key,
        "url": issue.url,
        "serie": issue.series,
        "ano": issue.year,
        "numero": issue.number,
        "suplemento": issue.supplement,
        "bytes": len(content),
        "sha256": sha256(content),
        "recolhido_em": datetime.now(UTC).replace(microsecond=0).isoformat(),
    }
