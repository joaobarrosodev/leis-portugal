"""Registos dos pareceres da CADA e da CITE (`data/entidades/cada/<ano>/` e `data/entidades/cite/<ano>/`).

A entrada é um JSONL já limpo de dados de particulares, com um parecer por linha. A recolha e a limpeza fazem-se fora do
repositório. Da CITE só se grava a parte jurídica: a exposição do caso tem muitas vezes o que chega para reconhecer a
pessoa sem o nome. Um parecer em que não se vê onde essa parte começa não se grava.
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
from leis_portugal.infrastructure.repository import CADA_SOURCE, CITE_SOURCE, Acervo
from leis_portugal.services.camaras_registos import _plain


CUT_NOTE = (
    "Os dados de particulares foram cortados por regra automática ([nome], [número], [morada], [data] ou uma inicial): a mais "
    "nalguns sítios, e pode ter escapado algum."
)
FACTS_NOTE = (
    "Só está aqui a parte jurídica do parecer. A exposição do caso ficou de fora, para não se reconhecer a pessoa: está no PDF oficial."
)
OTHER_NUMBER_NOTE = "A lista do site dá este PDF como «{title}», mas o texto é do parecer n.º {number}."
FILE_WARNING = "Texto tirado do PDF oficial; os quadros podem estar desformatados."
OCR_WARNING = "Parte do texto foi obtida por OCR do PDF oficial; pode ter erros de reconhecimento, também nos números."
EMPTY_PAGES_WARNING = "Há páginas do PDF oficial de que não se conseguiu tirar texto."
MIN_TEXT = 400  # caracteres: abaixo disto o PDF estava em branco ou estragado

_REQUIRED = ("id", "fonte", "ano", "url", "texto", "sha256", "recolhido_em")
_ID = re.compile(r"pt:(cada|cite):([\d-]+):(\w+)")
_LEGAL_PART = re.compile(
    r"(?mi)^[ \t]*(?:II|III)[ \t]*[-–—−.:)]*[ \t]*[-–—−]*[ \t]*ENQUADRAMENTO(?:[ \t]*(?:JUR|LEGAL|NORM|DE DIREITO|E )[^\n]{0,60})?[ \t.:]*$"
)
_CITE_NUMBER = re.compile(
    r"PARECER\s+N\s?\.?\s?[º°ª.]*\s*(\d+)\s*(?:-?\s?[A-Z])?\s*/\s*CITE\s*(?:[/-]\s*[A-Z]+)?\s*/\s*((?:19|20)\d\d)", re.I
)
_LISTED_NUMBER = re.compile(r"(\d+)(?:-?[A-Z])?\s*/?\s*CITE|^\s*(\d+)[A-Z]?\s*$")
_NOT_OPINION = re.compile(r"(?i)^(?:resposta|arquivamento|delibera)")
_SOURCES = {
    "cada": {
        "id": CADA_SOURCE,
        "name": "Comissão de Acesso aos Documentos Administrativos",
        "site": "https://www.cada.pt/",
        "method": "PDF de cada parecer, pelo endereço com o ano e o número; não é uma API",
        "status": "permitted_with_conditions",
        "notes": "O site não tem condições de utilização (verificado a 24/12/2026). O texto dos pareceres não é protegido pelo direito "
        "de autor (artigo 8.º, n.º 1, do CDADC). Faz fé o PDF oficial.",
    },
    "cite": {
        "id": CITE_SOURCE,
        "name": "Comissão para a Igualdade no Trabalho e no Emprego",
        "site": "https://cite.gov.pt/",
        "method": "Listas anuais de pareceres do site da CITE e descarga de cada PDF; não é uma API",
        "status": "permitted_with_conditions",
        "notes": "A CITE deixa copiar e usar a informação com indicação da fonte e sem «finalidades lucrativas ou ofensivas». "
        "Faz fé o PDF oficial.",
    },
}


def legal_part(text: str) -> str | None:
    """A parte de um parecer da CITE a partir do último «II – ENQUADRAMENTO JURÍDICO», ou None se não o tiver.

    Conta o último porque a exposição do caso cita às vezes cartas com o mesmo título."""
    headings = list(_LEGAL_PART.finditer(text))
    return text[headings[-1].start() :] if headings else None


def _cite_title(entry: dict[str, Any]) -> tuple[str, str | None, str | None]:
    """O título, o número oficial e, se a lista do site trocou o PDF, o aviso disso."""
    listed = " ".join((entry.get("titulo") or "").split())
    if _NOT_OPINION.match(listed):
        return f"{listed} (CITE)" if "CITE" not in listed else listed, None, None
    in_list = _LISTED_NUMBER.search(listed)
    expected = next((group for group in in_list.groups() if group), None) if in_list else None
    in_text = _CITE_NUMBER.search(entry["texto"][:700])
    if in_text and len(in_text[1]) <= 4:
        number = f"{int(in_text[1])}/{in_text[2]}"
        changed = expected is not None and int(expected) != int(in_text[1])
        note = OTHER_NUMBER_NOTE.format(title=listed, number=number) if changed else None
        return f"Parecer da CITE n.º {number}", number, note
    if expected and re.fullmatch(r"\d{4}", str(entry["ano"])):
        number = f"{int(expected)}/{entry['ano']}"
        return f"Parecer da CITE n.º {number}", number, None
    return f"Parecer da CITE ({listed or entry['id'].rsplit(':', 1)[-1]}, {entry['ano']})", None, None


def record_from(entry: dict[str, Any]) -> tuple[LegalRecord, str] | None:
    """O registo e o texto, ou None se o parecer não tiver texto útil ou, na CITE, parte jurídica à vista."""
    missing = [name for name in _REQUIRED if name != "texto" and not entry.get(name)]
    identifier = _ID.fullmatch(str(entry.get("id")))
    if missing or "texto" not in entry or not identifier or identifier[1] != entry["fonte"]:
        raise ValueError(f"{entry.get('id')}: entrada mal formada ({', '.join(missing) or 'id'})")
    kind = entry["fonte"]
    source = _SOURCES[kind]
    text = entry["texto"] if kind == "cada" else legal_part(entry["texto"])
    if text is None or len(text) < MIN_TEXT:
        return None
    notes = [CUT_NOTE]
    summary = None
    if kind == "cada":
        number = f"{int(entry['numero'])}/{entry['ano']}"
        title = f"Parecer da CADA n.º {number}"
    else:
        title, number, note = _cite_title(entry)
        notes.insert(0, FACTS_NOTE)
        if note:  # o resumo da lista é do outro parecer
            notes.append(note)
        else:
            summary = re.sub(r"\s*\|\s*", " – ", " ".join((entry.get("descricao") or "").split())) or None
    warnings = [OCR_WARNING if entry.get("paginas_ocr") else FILE_WARNING]
    if entry.get("paginas_vazias"):
        warnings.append(EMPTY_PAGES_WARNING)
    retrieved = entry["recolhido_em"]
    record = LegalRecord(
        id=entry["id"],
        title=title,
        summary=summary,
        jurisdiction="regulator",
        document_type=f"parecer-{kind}",
        document_type_label=f"Parecer da {source['name']}",
        issuing_authority=[source["name"]],
        official_number=number,
        notes=notes,
        version=Version(
            label=f"Texto do parecer publicado no site da {kind.upper()}" + (", sem a exposição do caso" if kind == "cite" else "")
        ),
        identifiers=Identifiers(internal=entry["id"]),
        source=Source(
            id=source["id"],
            name=source["name"],
            official_url=entry["url"],
            metadata_url=source["site"],
            content_url=entry["url"],
            retrieved_at=retrieved,
            retrieval_method=source["method"],
        ),
        integrity=Integrity(source_sha256=entry["sha256"]),
        provenance=Provenance(
            collector=f"leis-portugal {kind.upper()}", generated_by="scripts/publicar_pareceres.py", generated_at=retrieved
        ),
        reuse=Reuse(status=source["status"], attribution=source["name"], reference=source["site"], notes=source["notes"]),
        derived_material=DerivedMaterial(notes="Texto extraído automaticamente; o conteúdo-fonte é o PDF oficial (URL e SHA-256)."),
        validation=Validation(checked_at=retrieved, warnings=warnings),
    )
    part = "Só a parte jurídica do parecer, sem a exposição do caso e" if kind == "cite" else "Texto do parecer,"
    banner = f"> {part} com os dados de particulares cortados por regra. Faz fé o documento original. [Ver o PDF oficial]({entry['url']})"
    return record, f"# {title}\n\n{banner}\n\n{_plain(text)}\n"


def publish(repository: Acervo, entries: Iterable[dict[str, Any]]) -> Counter[str]:
    """Grava os registos. Correr outra vez não muda nada."""
    outcome: Counter[str] = Counter()
    for entry in entries:
        built = record_from(entry)
        if built is None:
            outcome["de fora"] += 1
            continue
        record, body = built
        outcome["gravados" if repository.write(record, body, repository.resolve_target(record)) else "iguais"] += 1
    return outcome
