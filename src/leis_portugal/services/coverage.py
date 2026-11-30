"""Cobertura do acervo face aos sitemaps do DRE: o que o DRE lista e o acervo não tem.

A recolha por datas só garante o que foi publicado desde que começou a correr; os
sitemaps listam tudo o que o DRE tem, desde 1820. Só entram os tipos do vocabulário
(`config/document_types.yml`); os documentos repetidos entre ficheiros contam uma vez.
"""

from __future__ import annotations

import json
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Protocol

from leis_portugal.domain.identifiers import pt_record_id
from leis_portugal.errors import FetchError
from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.common import Progress, silent
from leis_portugal.sources.dre.sitemap import SitemapDocument, SitemapFile, parse_documents, parse_index


class SitemapClient(Protocol):
    def sitemap_index(self) -> bytes: ...

    def sitemap(self, url: str) -> bytes: ...


def read_sitemaps(client: SitemapClient, files: list[SitemapFile], *, progress: Progress = silent) -> Iterator[list[SitemapDocument]]:
    """Os documentos de cada ficheiro de sitemap. Um ficheiro que o DRE não serve (p. ex.
    HTTP 403) é ignorado com um aviso, em vez de interromper a leitura dos restantes."""
    for number, item in enumerate(files, start=1):
        try:
            documents = parse_documents(client.sitemap(item.url))
        except FetchError as exc:
            progress(f"sitemap {number}/{len(files)}: {item.family} ignorado ({exc})")
            continue
        progress(f"sitemap {number}/{len(files)}: {item.family} ({len(documents)} documento(s))")
        yield documents


@dataclass
class TypeCoverage:
    slug: str
    label: str
    optional: bool = False
    listed: int = 0
    present: int = 0
    missing: list[str] = field(default_factory=list)
    # Caminho em falta -> outros caminhos do mesmo identificador do DRE, pela ordem dos
    # sitemaps. Tentam-se se o primeiro devolver o registo vazio (`collect dre --missing`).
    alternatives: dict[str, list[str]] = field(default_factory=dict)

    def as_dict(self) -> dict[str, Any]:
        return {
            "type": self.slug,
            "label": self.label,
            "optional": self.optional,
            "listed": self.listed,
            "present": self.present,
            "missing": len(self.missing),
        }


def sitemap_coverage(
    acervo: Acervo,
    client: SitemapClient,
    *,
    types: set[str] | None = None,
    progress: Progress = silent,
) -> list[TypeCoverage]:
    """Por tipo: quantos documentos o DRE lista, quantos o acervo tem e os caminhos em falta.

    `types` limita a contagem a esses tipos canónicos. A lista sai pela ordem do
    vocabulário (leis antes de portarias, portarias antes de avisos)."""
    registry = acervo.types
    files = [item for item in parse_index(client.sitemap_index()) if registry.resolve(item.family).known]
    if types is not None:
        files = [item for item in files if registry.resolve(item.family).slug in types]
    present = acervo.index()
    # Identificador do DRE -> o primeiro caminho e a entrada onde contou. O mesmo identificador
    # pode vir com outra chave (p. ex. `regimento/0-2010-31944875` e `regimento/1-2010-31944875`):
    # conta uma vez, e as outras chaves ficam como alternativas, se o documento estiver em falta.
    seen: dict[str, tuple[str, TypeCoverage]] = {}
    coverage: dict[str, TypeCoverage] = {}
    for documents in read_sitemaps(client, files, progress=progress):
        for document in documents:
            document_type = registry.resolve(document.tipo)
            if not document_type.known or (types is not None and document_type.slug not in types):
                continue
            if document.dre_id in seen:
                first, counted = seen[document.dre_id]
                others = counted.alternatives.get(first)
                if others is not None and document.ref != first and document.ref not in others:
                    others.append(document.ref)
                continue
            entry = coverage.setdefault(
                document_type.slug,
                TypeCoverage(document_type.slug, document_type.label, optional=document_type.slug in registry.sitemap_optional),
            )
            seen[document.dre_id] = (document.ref, entry)
            entry.listed += 1
            if pt_record_id(document.dre_id) in present:
                entry.present += 1
            else:
                entry.missing.append(document.ref)
                entry.alternatives[document.ref] = []
    for entry in coverage.values():
        entry.alternatives = {ref: others for ref, others in entry.alternatives.items() if others}
    return sorted(coverage.values(), key=lambda entry: (registry.order(entry.slug), entry.slug))


def write_coverage(path: Path, coverage: list[TypeCoverage], *, checked: str, partial: bool = False) -> None:
    """Contagens por tipo em `reports/` (sem a lista de caminhos, que pode ter centenas de milhares).

    Com `partial` (contagem só de alguns tipos, `--types`), atualiza esses tipos no relatório
    que já existe, com a data da contagem em cada um, e mantém os outros como estavam."""
    path.parent.mkdir(parents=True, exist_ok=True)
    types = [entry.as_dict() for entry in coverage]
    if partial and path.exists():
        previous = json.loads(path.read_text(encoding="utf-8"))
        updated = {item["type"]: {**item, "checked": checked} for item in types}
        types = [updated.pop(item["type"], item) for item in previous.get("types", [])] + list(updated.values())
        checked = previous.get("checked", checked)
    data = {
        "checked": checked,
        "listed": sum(item["listed"] for item in types),
        "present": sum(item["present"] for item in types),
        "missing": sum(item["missing"] for item in types),
        "types": types,
    }
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
