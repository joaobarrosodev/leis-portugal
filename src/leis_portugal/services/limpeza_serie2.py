"""A limpeza dos dados de particulares nas recolhas de atos da 2.ª Série, sejam quais forem o tipo e o comando.

Usa as regras de `atos_com_pessoas` em tudo o que o registo publica: título, sumário, texto, rótulos das relações e, nos
diplomas consolidados, cada fragmento do histórico de versões. Na 1.ª Série os nomes são de quem assina, de quem é nomeado
para cargos públicos ou de quem julga, e por isso ficam; os números, as moradas e as datas de nascimento tira-os o acervo ao
gravar (`infrastructure.identificadores`)."""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Iterable
from dataclasses import replace
from pathlib import Path
from typing import Any

from leis_portugal.domain.record import LegalRecord
from leis_portugal.errors import PrivateDataLeft
from leis_portugal.services import atos_com_pessoas
from leis_portugal.sources.content import SourceDocument
from leis_portugal.sources.dre.client import dre_id_from_ref


HELD_REPORT = Path("reports") / "dre-2serie-com-nomes.jsonl"
CUT_NOTE = (
    "Dados de particulares cortados pelo leis-portugal: no lugar deles ficam as marcas [nome], [número], [morada] ou [data], e as "
    "notas curriculares são trocadas por reticências. O resto do texto é o do Diário da República."
)


def held_ids(root: Path) -> set[str]:
    """Os identificadores do DRE dos atos retidos: nenhuma recolha os volta a trazer sem alguém os pedir um a um."""
    path = root / HELD_REPORT
    if not path.exists():
        return set()
    return {dre_id_from_ref(json.loads(line)["dre_path"]) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()}


def without_held(root: Path, refs: Iterable[str]) -> list[str]:
    held = held_ids(root)
    return [ref for ref in refs if dre_id_from_ref(ref) not in held]


def append_held(root: Path, entry: dict[str, str]) -> None:
    path = root / HELD_REPORT
    path.parent.mkdir(parents=True, exist_ok=True)
    before = path.read_text(encoding="utf-8") if path.exists() else ""
    separator = "" if not before or before.endswith("\n") else "\n"
    path.write_text(before + separator + json.dumps(entry, ensure_ascii=False) + "\n", encoding="utf-8")


def is_series2(record: LegalRecord) -> bool:
    return record.jurisdiction != "european_union" and record.publication is not None and record.publication.series == "II"


def clean_record(record: LegalRecord, body: str) -> tuple[str, Counter[str], list[str]]:
    """O texto sem dados de particulares (o registo muda no próprio objeto), quantas coisas se cortaram de cada tipo, e o que a
    limpeza ainda encontra no resultado."""
    cut: Counter[str] = Counter()
    left: list[str] = []

    # O sumário de um loteamento diz o lote e o processo, mas não quem pediu: quem o diz é o texto.
    private_works = atos_com_pessoas.is_private_works(body)

    def clean(text: str | None, *, private_works: bool = False) -> str | None:
        if not text:
            return text
        options = {"private_works": True} if private_works else {}
        result, kinds = atos_com_pessoas.clean(text, **options)
        cut.update(kinds)
        left.extend(atos_com_pessoas.leftovers(result, **options))
        return result

    record.title = clean(record.title, private_works=private_works)
    record.short_title = clean(record.short_title, private_works=private_works)
    record.summary = clean(record.summary, private_works=private_works)
    record.relationships = [replace(relation, label=clean(relation.label)) for relation in record.relationships or []]
    body = clean(body) or ""
    if cut and CUT_NOTE not in record.notes:
        record.notes = [*record.notes, CUT_NOTE]
    return body, cut, sorted(set(left))


def clean_document(document: SourceDocument) -> tuple[SourceDocument, Counter[str], list[str]]:
    body, cut, left = clean_record(document.record, document.body)
    return replace(document, body=body), cut, left


def clean_collected(root: Path, document: SourceDocument) -> SourceDocument:
    """O documento pronto a gravar: um ato da 2.ª Série sai limpo, os outros saem como vieram.

    Se ainda sobrar alguma coisa, o ato fica na lista dos retidos e a recolha dele falha (`PrivateDataLeft`)."""
    if not is_series2(document.record):
        return document
    atos_com_pessoas.load_lists(root)
    document, _, left = clean_document(document)
    if left:
        record = document.record
        reason = f"por limpar: {', '.join(left)}"
        ref = record.identifiers.dre_path
        if ref and dre_id_from_ref(ref) not in held_ids(root):
            append_held(root, {"dre_path": ref, "publicado": str(record.publication_date or ""), "motivo": reason})
        raise PrivateDataLeft(f"{record.id}: {reason}")
    return document


def clean_history(root: Path, history: dict[str, Any]) -> Counter[str]:
    """Limpa os fragmentos do histórico de um diploma consolidado, e diz quantas coisas se cortaram de cada tipo."""
    atos_com_pessoas.load_lists(root)
    cut: Counter[str] = Counter()
    for fragment in history["fragments"].values():
        for key in ("heading", "markdown"):
            if fragment.get(key):
                fragment[key], kinds = atos_com_pessoas.clean(fragment[key])
                cut.update(kinds)
    return cut
