"""Grava no acervo os pareceres do Conselho Consultivo da PGR de que o site não tem o texto integral.

A recolha (`leis-portugal collect pgr`) e a limpeza (`leis-portugal anonimizar-pgr`) ficam em `recolhas/`, fora do git.
Aqui só entra um registo que passou pela limpeza com o reconhecimento de nomes (`anonimizacao.ner`), e um que não passou é
recusado. Os pareceres com texto integral ficam de fora: na medição de 24/12/2026 ainda se encontraram dados de
particulares nesses textos.

Grava em `data/entidades/pgr/pareceres/<ano>/`, à parte da legislação, como as decisões da CNPD.
"""

from __future__ import annotations

import re
from collections.abc import Iterable
from dataclasses import dataclass, field
from typing import Any

from leis_portugal.domain.record import Identifiers, Integrity, LegalRecord, Provenance, Reuse, Source, Version
from leis_portugal.infrastructure.repository import PGR_SOURCE, Acervo, WriteResult
from leis_portugal.services.common import Progress, silent
from leis_portugal.services.decisions import DECISION_POLICY
from leis_portugal.sources.pgr import LIST_URL


SOURCE_NAME = "Conselho Consultivo da Procuradoria-Geral da República"
LABEL = "Parecer do Conselho Consultivo da Procuradoria-Geral da República"
RETRIEVAL_METHOD = "Lista e páginas HTML dos pareceres no site do Ministério Público; não é uma API"
REUSE = Reuse(
    status="permitted_with_conditions",
    attribution="Ministério Público — Procuradoria-Geral da República (www.ministeriopublico.pt)",
    reference="https://www.ministeriopublico.pt/",
    notes=(
        "O site anuncia acesso livre e pede respeito pela propriedade intelectual; não tem licença de reutilização (verificado a "
        "24/12/2026). O texto dos pareceres não é protegido pelo direito de autor (artigo 8.º, n.º 1, do CDADC) e reutiliza-se ao "
        "abrigo da Lei n.º 26/2016. A versão oficial é a do site, ligada em cada registo."
    ),
)
NO_TEXT_NOTE = "O site da PGR não tem o texto integral deste parecer, só o que está neste registo."
CUT_NOTE = "Dados de particulares cortados: no lugar deles está «(...)»."


class NotCleaned(ValueError):
    """Um parecer que não passou pela limpeza dos dados de particulares."""


@dataclass
class PgrRunSummary:
    read: int = 0
    with_full_text: int = 0
    results: list[WriteResult] = field(default_factory=list)

    @property
    def written(self) -> int:
        return sum(result.action == "written" for result in self.results)


def official_number(item: dict[str, Any]) -> str:
    """«386/1940, de 13.03.1941» -> «386/1940»."""
    return re.sub(r"\s+", " ", item["processo"].split(",")[0]).strip()


def _lines(value: str | list[str] | None) -> list[str]:
    lines = value if isinstance(value, list) else (value or "").split("\n")
    return [line.strip() for line in lines if line.strip()]


def to_record(item: dict[str, Any]) -> tuple[LegalRecord, str]:
    """O registo do acervo e o corpo em Markdown de um parecer limpo e sem texto integral."""
    cleaning = item.get("anonimizacao")
    if not isinstance(cleaning, dict) or not cleaning.get("ner"):
        raise NotCleaned(f"{item.get('id')}: não passou por anonimizar-pgr com o reconhecimento de nomes")
    if (item.get("texto") or "").strip():
        raise NotCleaned(f"{item['id']}: tem texto integral, e esses ainda não se publicam")
    number = official_number(item)
    title = f"{LABEL} n.º {number}"
    notes = [
        f"{name}: {value}"
        for name, value in (
            ("Tipo", item.get("tipo")),
            ("Iniciativa", item.get("iniciativa")),
            ("Entidade", item.get("entidade")),
            ("Relator", item.get("relator")),
            ("Votação", item.get("votacao")),
        )
        if value
    ]
    notes.append(NO_TEXT_NOTE)
    if cleaning.get("substituicoes"):
        notes.append(CUT_NOTE)
    sections = [f"# {title}"]
    if conclusions := (item.get("sumario") or "").strip():
        sections.append(f"## Conclusões\n\n{conclusions}")
    for heading, value in (
        ("Descritores", item.get("descritores")),
        ("Legislação", item.get("legislacao")),
        ("Jurisprudência", item.get("jurisprudencia")),
        ("Referências complementares", item.get("referencias_complementares")),
    ):
        if lines := _lines(value):
            sections.append(f"## {heading}\n\n" + "\n".join(f"- {line}" for line in lines))
    record = LegalRecord(
        id=item["id"],
        title=title,
        jurisdiction="portugal",
        document_type="parecer-pgr",
        document_type_label=LABEL,
        issuing_authority=[SOURCE_NAME],
        official_number=number,
        official_date=item.get("data"),
        notes=notes,
        version=Version(
            kind="original",
            label="Conclusões e descritores publicados no site do Ministério Público, sem o texto integral",
            language="por",
        ),
        identifiers=Identifiers(internal=item["id"]),
        source=Source(
            id=PGR_SOURCE,
            name=SOURCE_NAME,
            official_url=item["url"],
            metadata_url=LIST_URL,
            content_url=item["url"],
            retrieved_at=item.get("recolhido_em") or "",
            retrieval_method=RETRIEVAL_METHOD,
        ),
        integrity=Integrity(source_sha256=item["sha256"]),
        provenance=Provenance(collector="leis-portugal PGR", generated_by="leis-portugal collect pgr"),
        reuse=REUSE,
        subjects=list(dict.fromkeys(_lines(item.get("descritores")))),
    )
    return record, "\n\n".join(sections) + "\n"


def save_all(acervo: Acervo, items: Iterable[dict[str, Any]], *, progress: Progress = silent) -> PgrRunSummary:
    """Grava os pareceres sem texto integral; os que o têm só se contam."""
    summary = PgrRunSummary()
    for item in items:
        summary.read += 1
        if (item.get("texto") or "").strip():
            summary.with_full_text += 1
            continue
        record, body = to_record(item)
        summary.results.append(acervo.save(record, body, target=acervo.resolve_target(record), policy=DECISION_POLICY))
        if summary.read % 500 == 0:
            progress(f"pgr: {summary.read} lidos")
    return summary
