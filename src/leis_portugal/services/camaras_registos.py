"""Registos dos documentos publicados nos sites das câmaras municipais (`data/municipios/<câmara>/`).

A entrada é um JSONL já limpo de dados de particulares, com um documento por linha. A recolha e a limpeza fazem-se
fora do repositório: aqui só se monta o registo, com as ressalvas de cada texto (OCR, cortes, projetos), e grava-se.
"""

from __future__ import annotations

import re
from collections import Counter
from collections.abc import Iterable
from typing import Any

from leis_portugal.domain.record import (
    DerivedMaterial,
    Identifiers,
    Integrity,
    LegalRecord,
    Provenance,
    Reuse,
    Source,
    Validation,
    Version,
)
from leis_portugal.infrastructure.repository import MUNICIPAL_SOURCE, Acervo


OCR_WARNING = "Texto obtido por OCR do documento digitalizado; pode ter erros de reconhecimento, também nos números."
FILE_WARNING = "Texto tirado do ficheiro publicado pela câmara; os quadros podem estar desformatados."
CUT_NOTE = (
    "Cortaram-se por regra automática os dados de particulares ([nome], [número], [morada]): a mais nalguns sítios, "
    "e pode ter escapado algum."
)
VALIDITY_NOTE = "O site da câmara nem sempre diz se o documento está em vigor: confirma na câmara."
DRAFT_NOTE = "Projeto ou proposta publicado para consulta ou aprovação: não é a versão final."
TRIM_NOTE = "O ficheiro é uma página do Diário da República: tiraram-se por regra os atos de outras entidades que vinham ao lado."
_REQUIRED = ("id", "municipio", "titulo", "url", "lista", "sha256", "recolhido_em", "metodo", "texto")
_ID = re.compile(r"pt:camara:([a-z0-9-]+):(document|writer_file)/(\d+)")
_TYPES = (
    (r"regulament|c[óo]digo|postura|normas?\b|regimento", "regulamento-municipal", "Regulamento municipal"),
    (r"tabela|taxas?\b|tarif", "tabela-taxas-municipal", "Tabela de taxas ou tarifas municipal"),
    (r"\bplano\b|\bpdm\b", "plano-municipal", "Plano municipal"),
)


def municipal_type(title: str, *, draft: bool) -> tuple[str, str]:
    """O tipo pelo título: o site da câmara não o indica."""
    if draft:
        return "projeto-regulamento-municipal", "Projeto de regulamento municipal"
    for pattern, slug, label in _TYPES:
        if re.search(pattern, title, re.I):
            return slug, label
    return "documento-municipal", "Documento municipal"


def record_from(entry: dict[str, Any]) -> tuple[LegalRecord, str]:
    missing = [name for name in _REQUIRED if not entry.get(name)]
    if missing or not _ID.fullmatch(str(entry.get("id"))):
        raise ValueError(f"{entry.get('id')}: entrada mal formada ({', '.join(missing) or 'id'})")
    ocr = entry["metodo"] == "ocr"
    draft = bool(entry.get("projeto"))
    title = " ".join(entry["titulo"].split())
    kind, label = municipal_type(title, draft=draft)
    retrieved = entry["recolhido_em"].replace("+00:00", "Z")
    notes = [VALIDITY_NOTE]
    if draft:
        notes.insert(0, DRAFT_NOTE)
    if "[" in entry["texto"] and re.search(r"\[(?:nome|número|morada|data)\]", entry["texto"]):
        notes.append(CUT_NOTE)
    if entry.get("aparado"):
        notes.append(TRIM_NOTE)
    if entry.get("pasta"):
        notes.append(f"Pasta no site: {' '.join(entry['pasta'].split())}")
    record = LegalRecord(
        id=entry["id"],
        title=title,
        jurisdiction="municipal",
        document_type=kind,
        document_type_label=label,
        issuing_authority=[entry["municipio"]],
        notes=notes,
        version=Version(label="Texto do documento publicado no site da câmara municipal"),
        identifiers=Identifiers(internal=entry["id"]),
        source=Source(
            id=MUNICIPAL_SOURCE,
            name=f"{entry['municipio']} (site da câmara municipal)",
            official_url=entry["url"],
            metadata_url=entry["lista"],
            content_url=entry["url"],
            retrieved_at=retrieved,
            retrieval_method="Página de regulamentos do site da câmara e descarga de cada ficheiro; não é uma API",
        ),
        integrity=Integrity(source_sha256=entry["sha256"]),
        provenance=Provenance(
            collector="leis-portugal câmaras", generated_by="scripts/publicar_camaras.py", generated_at=retrieved
        ),
        reuse=Reuse(
            status="unresolved",
            attribution=entry["municipio"],
            reference=entry["lista"],
            notes="Nas páginas lidas a 23/12/2026 não se encontrou nada contra a recolha; a câmara não deu autorização expressa. "
            "Faz fé o documento publicado pela câmara.",
        ),
        derived_material=DerivedMaterial(notes="Texto extraído automaticamente; o conteúdo-fonte é o ficheiro da câmara (URL e SHA-256)."),
        validation=Validation(checked_at=retrieved, warnings=[OCR_WARNING if ocr else FILE_WARNING]),
    )
    how = "obtido por OCR do documento digitalizado: pode ter erros" if ocr else "tirado do ficheiro publicado pela câmara"
    banner = f"> Texto {how}, com os dados de particulares cortados por regra. Faz fé o documento original. [Ver o documento]({entry['url']})"
    return record, f"# {title}\n\n{banner}\n\n{_plain(entry['texto'])}\n"


def _plain(text: str) -> str:
    """O texto linha a linha, sem que o Markdown leia sinais soltos como títulos, citações, realces ou HTML."""
    lines = []
    for line in re.sub(r"[\x00-\x08\x0b-\x1f\x7f\ue000-\uf8ff]", " ", text).splitlines():
        clean = re.sub(r"([*_`<\\])", r"\\\1", re.sub(r"[ \t\u00a0]+", " ", line).strip())
        lines.append(re.sub(r"^([#>+=]|~{3}|-{3})", r"\\\1", clean))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()


def publish(repository: Acervo, entries: Iterable[dict[str, Any]]) -> Counter[str]:
    """Grava os registos. Correr outra vez não muda nada."""
    outcome: Counter[str] = Counter()
    for entry in entries:
        record, body = record_from(entry)
        path = repository.path_for(record)
        outcome["gravados" if repository.write(record, body, path) else "iguais"] += 1
    return outcome
