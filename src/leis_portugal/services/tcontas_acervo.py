"""Grava no acervo as decisões do Tribunal de Contas que já passaram pela limpeza dos dados de particulares.

A recolha (`leis-portugal collect tcontas`) fica em `recolhas/tcontas/`, fora do git, com o texto como vem
do site. Só um lote limpo chega aqui: cada registo traz `anonimizacao.corte_duro`, a marca do corte que tira
todo o nome que não se prova público (ficam os magistrados, os autores de doutrina citados, as entidades e
as empresas), as moradas, as terras de residência e as datas de nascimento. Um registo sem essa marca é
recusado, para que um lote por limpar não entre no `data/` por engano.

Grava em `data/jurisprudencia/tribunal-contas/<coleção>/<ano>/`, como as decisões do Tribunal
Constitucional, com o PDF do site ligado em cada registo.
"""

from __future__ import annotations

import json
import re
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from leis_portugal.domain.record import Identifiers, Integrity, LegalRecord, Provenance, Reuse, Source, Version
from leis_portugal.infrastructure.repository import TCONTAS_SOURCE, Acervo, WriteResult
from leis_portugal.services.common import Progress, silent
from leis_portugal.services.decisions import DECISION_POLICY
from leis_portugal.sources.tcontas import COLLECTIONS


SOURCE_NAME = "Tribunal de Contas"
BASE_URL = "https://www.tcontas.pt"
RETRIEVAL_METHOD = "API REST do SharePoint do site (lista «Documents» de cada coleção) e o PDF de cada decisão; não é uma API documentada"
REUSE = Reuse(
    status="permitted_with_conditions",
    attribution="Tribunal de Contas (www.tcontas.pt)",
    reference=f"{BASE_URL}/",
    notes=(
        "O site não tem termos de uso nem licença (verificado a 19/12/2026). O texto das decisões não é protegido pelo "
        "direito de autor (artigo 8.º, n.º 1, do CDADC) e reutiliza-se ao abrigo da Lei n.º 26/2016. A versão oficial é o "
        "PDF do Tribunal, ligado em cada registo; aqui os dados de particulares estão cortados."
    ),
)
TYPES = {"acordaos": "acordao", "sentencas": "sentenca", "decisoes": "decisao"}
LABELS = {
    "acordao": "Acórdão do Tribunal de Contas",
    "sentenca": "Sentença do Tribunal de Contas",
    "decisao": "Decisão do Tribunal de Contas",
}
CUT_NOTE = (
    "Dados de particulares cortados: os nomes de quem não é titular de cargo público passam a iniciais, "
    "as moradas e terras de residência a [morada] e as datas de nascimento a [data]. O texto completo é o do PDF do Tribunal."
)


class NotCleaned(ValueError):
    """Um registo que não passou pelo corte dos dados de particulares."""


@dataclass
class TcontasRunSummary:
    read: int = 0
    without_text: int = 0
    results: list[WriteResult] = field(default_factory=list)

    @property
    def written(self) -> int:
        return sum(result.action == "written" for result in self.results)


def document_type(item: dict[str, Any]) -> str:
    kind = TYPES[item["colecao"].split("-", 1)[0]]
    return f"{kind}-tribunal-contas"


def _clean(value: Any) -> str | None:
    if not isinstance(value, str):
        return None
    value = re.sub(r"\s+", " ", re.sub(r"<br\s*/?>", " ", value)).strip()
    return value or None


def to_record(item: dict[str, Any]) -> tuple[LegalRecord, str]:
    """O registo do acervo e o corpo em Markdown de uma linha limpa da recolha."""
    if not isinstance(item.get("anonimizacao"), dict) or "corte_duro" not in item["anonimizacao"]:
        raise NotCleaned(f"{item.get('id')}: sem a marca do corte dos dados de particulares (anonimizacao.corte_duro)")
    kind = document_type(item)
    label = LABELS[kind.removesuffix("-tribunal-contas")]
    collection = COLLECTIONS[item["colecao"]]
    number = _clean(item.get("numero"))
    title = f"{label} n.º {number}" if number else f"{label} ({collection.name})"
    notes = [
        f"{name}: {value}"
        for name, value in (
            ("Coleção", collection.name),
            ("Secção", _clean(item.get("seccao"))),
            ("Processo", _clean(item.get("processo"))),
            ("Relator", _clean(item.get("relator"))),
            ("Entidade", _clean(item.get("entidade"))),
            ("Categoria", _clean(item.get("categoria"))),
        )
        if value
    ]
    if (item.get("anonimizacao") or {}).get("texto_por_ocr"):
        notes.append("Texto lido por OCR do PDF digitalizado: pode ter erros de leitura.")
    notes.append(CUT_NOTE)
    record = LegalRecord(
        id=item["id"],
        title=title,
        jurisdiction="portugal",
        document_type=kind,
        document_type_label=label,
        issuing_authority=[SOURCE_NAME],
        official_number=number,
        official_date=item.get("data"),
        notes=notes,
        version=Version(kind="original", label="Texto do PDF publicado no site do Tribunal de Contas, com os dados de particulares cortados", language="por"),
        identifiers=Identifiers(internal=item["id"]),
        source=Source(
            id=TCONTAS_SOURCE,
            name=SOURCE_NAME,
            official_url=item["url"],
            metadata_url=f"{BASE_URL}{collection.path}/_api/web/GetList('{collection.path}/Documents')/items",
            content_url=item["url"],
            retrieved_at=item.get("recolhido_em") or "",
            retrieval_method=RETRIEVAL_METHOD,
            source_modified_at=item.get("modificado_na_fonte"),
        ),
        integrity=Integrity(source_sha256=item["sha256"]),
        provenance=Provenance(collector="leis-portugal Tribunal de Contas", generated_by="leis-portugal collect tcontas"),
        reuse=REUSE,
    )
    text = (item.get("texto") or "").strip()
    return record, f"# {title}\n\n{text}\n"


def read_items(paths: Iterable[Path]) -> Iterator[dict[str, Any]]:
    for path in paths:
        with path.open(encoding="utf-8") as handle:
            for line in handle:
                if line.strip():
                    yield json.loads(line)


def save_all(acervo: Acervo, items: Iterable[dict[str, Any]], *, progress: Progress = silent) -> TcontasRunSummary:
    """Grava as linhas com texto; as sem texto ficam de fora (não há nada para ler além dos metadados)."""
    summary = TcontasRunSummary()
    for item in items:
        summary.read += 1
        if not (item.get("texto") or "").strip():
            summary.without_text += 1
            continue
        record, body = to_record(item)
        summary.results.append(acervo.save(record, body, target=acervo.resolve_target(record), policy=DECISION_POLICY))
        if summary.read % 250 == 0:
            progress(f"tribunal de contas: {summary.read} lidos")
    return summary
