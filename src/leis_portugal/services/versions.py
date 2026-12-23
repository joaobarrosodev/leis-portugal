"""Histórico de versões consolidadas, recolhido diretamente do DRE.

Para cada diploma consolidado pede-se o texto em cada data de entrada em vigor de
uma alteração e guarda-se, ao lado do registo, `<diploma>.versoes.json` com:

- `versions`: cada versão, com os atos que a produziram, as modificações
  (Altera/Adita/Revoga …) e a lista ordenada dos fragmentos em vigor nessa data;
- `fragments`: cada versão de cada fragmento uma única vez, já em Markdown.

O texto de qualquer versão é a concatenação dos fragmentos da lista
(`render_version`). O registo `.md` fica com o texto em vigor hoje e um resumo do
histórico em `version_history`.
"""

from __future__ import annotations

import hashlib
import json
import re
import time
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

from leis_portugal.domain.history import HISTORY_SCHEMA, render_version, summarize, version_at
from leis_portugal.domain.identifiers import clean_date, pt_record_id
from leis_portugal.domain.numbering import fix_article_numbers
from leis_portugal.domain.record import (
    ArticleStructure,
    DerivedMaterial,
    Integrity,
    Provenance,
    Relationship,
    Source,
    Validation,
    Version,
    utc_now,
)
from leis_portugal.domain.relations import eu_relationships
from leis_portugal.errors import LeisPortugalError, NoSourceText, PrivateDataLeft
from leis_portugal.infrastructure.repository import HISTORY_SUFFIX, Acervo
from leis_portugal.services.common import Progress, failure, note_source_gap, run_parallel, silent
from leis_portugal.services.limpeza_serie2 import clean_history, clean_record, is_series2
from leis_portugal.sources.dre.client import DreClient
from leis_portugal.sources.dre.consolidated import (
    ARTICLE_TYPES,
    DIVISION_LEVELS,
    FRAGMENT_LEVELS,
    ConsolidatedEntry,
    parse_sitemap,
    render_fragment,
)
from leis_portugal.sources.dre.constants import DRE_BASE_URL
from leis_portugal.sources.dre.source import DreSource


# ------------------------------------------------------------------------- recolha


# Versão que o DRE dá como em vigor hoje sem data de entrada em vigor na cronologia
# (ids de fragmento novos, como no CCP): fica com a data da recolha e esta nota.
COLLECTION_DATE_NOTE = "Data da recolha: o DRE dá este texto como em vigor sem data de entrada em vigor na cronologia."


@dataclass
class HistoryResult:
    history: dict[str, Any]
    latest_raw: bytes


def _act(act: dict[str, Any]) -> dict[str, Any]:
    legis_id = str(act.get("DiplomaLegisId") or "")
    return {
        "id": pt_record_id(legis_id) if legis_id.isdigit() and legis_id != "0" else None,
        "title": re.sub(r"\s*-\s*1\.ª Série$", "", (act.get("Title") or "").strip()) or None,
        "published": clean_date(act.get("DataPublicacao")),
        "dre_path": (act.get("LinkSitemap") or "").strip() or None,
    }


def collect_history(entry: ConsolidatedEntry, client: DreClient, *, today: str | None = None) -> HistoryResult:
    """Pede ao DRE o texto em cada data de entrada em vigor e monta o histórico."""
    today = today or date.today().isoformat()
    header = client.consolidated_header(entry.tipo, entry.ano, entry.frag_id)
    diploma = header["ConsolidadaConteudoDetalhe"]["DiplomaLegis"]
    legis_id = str(diploma.get("Id") or "0")

    acts_by_date: dict[str, list[dict[str, Any]]] = defaultdict(list)
    changes_by_date: dict[str, list[str]] = defaultdict(list)
    # Datas de entrada em vigor anteriores à publicação do próprio ato: erro do DRE
    # (no CIRE, o DL 222/2026, publicado a 2026-12-09, aparece em vigor a 2026-06-09).
    suspect: list[dict[str, Any]] = []
    for act in client.consolidated_timeline(legis_id, entry.frag_id):
        if act.get("IsDiplomaOriginal"):
            continue
        info = _act(act)
        for modification in (act.get("ModificacaoList") or {}).get("List") or []:
            when = clean_date(modification.get("DataEntradaVigor"))
            if not when:
                continue
            if (
                info["published"]
                and when < info["published"]
                and not any(item["act"] == info["title"] and item["date"] == when for item in suspect)
            ):
                suspect.append({"act": info["title"], "date": when, "published": info["published"]})
            if info not in acts_by_date[when]:
                acts_by_date[when].append(info)
            label = " ".join(
                part
                for part in (
                    (modification.get("TipoModificacao") or "").strip(),
                    (modification.get("FragmentoDestinoModificacao") or "").strip(),
                )
                if part
            )
            if label and label not in changes_by_date[when]:
                changes_by_date[when].append(label)

    original = clean_date(diploma.get("DataPublicacao"))
    dates = sorted(set(acts_by_date) | ({original} if original else set())) or [today]
    # O DRE pode dar para hoje um texto que não dá para a data da última alteração: o mesmo
    # id de fragmento com outro texto, ou ids novos sem data na cronologia. Pede-se também
    # o texto de hoje; se trouxer fragmentos novos, fica uma versão com a data da recolha.
    extra_today = today not in dates and dates[0] < today
    if extra_today:
        dates = sorted([*dates, today])

    def ids(snapshot: list[dict[str, Any]]) -> list[str]:
        return [key for item in snapshot if (key := str((item.get("FragmentoVersao") or {}).get("Id") or ""))]

    snapshots: dict[str, list[dict[str, Any]]] = {}
    unavailable: list[str] = []
    for when in dates:
        snapshot = client.consolidated_snapshot(entry.tipo, entry.ano, entry.frag_id, legis_id, when, header)
        if snapshot:
            snapshots[when] = snapshot
        elif not (extra_today and when == today):
            # O DRE às vezes não tem texto para uma das datas (p. ex. a original, ou uma
            # alteração ainda por consolidar): salta-se essa data e fica registada.
            unavailable.append(when)
    if (
        extra_today
        and today in snapshots
        and (suspect or any(ids(snapshots[when]) == ids(snapshots[today]) for when in snapshots if when > today))
    ):
        # O DRE dá para hoje o texto de uma alteração que só entra em vigor depois (fica a
        # versão com a data dessa alteração), ou a cronologia tem datas impossíveis e o texto
        # de hoje pode ser o de uma alteração futura: o pedido de hoje não conta.
        del snapshots[today]

    fragments: dict[str, dict[str, Any]] = {}
    versions: list[dict[str, Any]] = []
    latest_raw = b""
    for when, snapshot in sorted(snapshots.items()):
        keys: list[str] = []
        for item in snapshot:
            version_id = str((item.get("FragmentoVersao") or {}).get("Id") or "")
            if not version_id:
                continue
            # O mesmo id pode vir com outro texto noutra data: fica o da última data pedida.
            fragments[version_id] = render_fragment(item)
            keys.append(version_id)
        if versions and versions[-1]["fragments"] == keys:
            # Nada mudou no texto nesta data (p. ex. alteração só de efeitos): o ato fica
            # registado, mas não é apresentado como autor da versão anterior.
            versions[-1].setdefault("acts_without_text_change", []).extend({**act, "date": when} for act in acts_by_date.get(when, []))
            continue
        version = {
            "date": when,
            "future": when > today,
            "acts": list(acts_by_date.get(when, [])),
            "changes": changes_by_date.get(when, []),
            "fragments": keys,
        }
        if extra_today and when == today:
            version["date_note"] = COLLECTION_DATE_NOTE
        versions.append(version)
        if when <= today or not latest_raw:
            latest_raw = json.dumps(
                [[(item.get("FragmentoVersao") or {}).get("Id"), (item.get("FragmentoVersao") or {}).get("Texto")] for item in snapshot],
                ensure_ascii=False,
            ).encode("utf-8")
    if not versions:
        raise NoSourceText(
            f"{entry.url}: texto consolidado vazio em todas as datas ({', '.join(unavailable)})", record_id=pt_record_id(diploma["Id"])
        )

    used = dict.fromkeys(key for version in versions for key in version["fragments"])
    history = {
        "schema": HISTORY_SCHEMA,
        "id": pt_record_id(diploma["Id"]),
        "consolidated_url": entry.url,
        "dre_path": (diploma.get("LinkSitemap") or "").strip() or None,
        "source_lastmod": entry.lastmod,
        "versions": versions,
        "fragments": {key: fragments[key] for key in used},
    }
    if unavailable:
        history["unavailable_dates"] = unavailable
    if suspect:
        history["suspect_dates"] = suspect
    return HistoryResult(history=history, latest_raw=latest_raw)


# --------------------------------------------------------------------------- gravação


def apply_history(result: HistoryResult, *, acervo: Acervo, dre_source: DreSource | None, today: str | None = None) -> tuple[Path, str]:
    """Grava o ficheiro de versões e atualiza (ou cria) o registo do diploma."""
    history = result.history
    today = today or date.today().isoformat()
    path = acervo.index().get(history["id"])
    created = path is None
    if created:
        if dre_source is None:
            raise LeisPortugalError(f"{history['id']} não está no acervo e não há fonte DRE para o criar.")
        document = dre_source.collect(history["dre_path"])
        record = document.record
        path = acervo.resolve_target(record)
    else:
        record, _ = acervo.read(path)
    private = is_series2(record)
    if private:
        clean_history(acervo.root, history)

    history_file = acervo.history_path(path)
    previous = None if created else acervo.read_history(path)
    keep_collection_dates(history, previous)
    current = version_at(history, today) or history["versions"][0]
    body, number_notes = fix_article_numbers(render_version(history, current, title=record.title))
    summary = summarize(history, history_file.name)
    if not created and record.version_history == summary and previous == json.loads(acervo.render_history(history)):
        return path, "unchanged"

    now = utc_now()
    fragments = history["fragments"]
    current_types = [fragments[key]["type"] for key in current["fragments"]]
    amended_by = [
        Relationship(
            type="amended_by",
            target=act["id"],
            label="; ".join(version["changes"][:20]) or None,
            source=f"{DRE_BASE_URL}{act['dre_path']}" if act.get("dre_path") else None,
            date=act.get("published"),
        )
        for version in history["versions"]
        for act in version["acts"] + version.get("acts_without_text_change", [])
        if act.get("id")
    ]
    dre_path = history.get("dre_path") or record.identifiers.dre_path
    record.version = Version(kind="consolidated", label="Versão consolidada pelo DRE", language="por", consolidation_date=current["date"])
    record.version_history = summary
    record.source = Source(
        id="dre",
        name="Diário da República Eletrónico",
        official_url=f"{DRE_BASE_URL}{dre_path}" if dre_path else history["consolidated_url"],
        metadata_url=record.identifiers.eli,
        content_url=history["consolidated_url"],
        consolidated_url=history["consolidated_url"],
        retrieved_at=now,
        retrieval_method="Legislação consolidada do DRE (LegCons_Detalhe): texto em cada data de entrada em vigor; endpoints internos da aplicação web",
        source_modified_at=f"{history['source_lastmod']}T00:00:00Z" if history.get("source_lastmod") else None,
    )
    record.integrity = Integrity(source_sha256=hashlib.sha256(result.latest_raw).hexdigest())
    record.provenance = Provenance(
        collector="leis-portugal DRE consolidado",
        generated_by="leis-portugal collect dre-consolidated",
        generated_at=now,
        notes=f"{len(history['versions'])} versão(ões); histórico completo em {history_file.name}.",
    )
    record.article_structure = ArticleStructure(
        article_count=sum(1 for kind in current_types if kind in ARTICLE_TYPES),
        section_count=sum(1 for kind in current_types if FRAGMENT_LEVELS.get(kind) in DIVISION_LEVELS),
        extraction_method="Fragmentos da legislação consolidada do DRE (TipoFragmentoId)",
    )
    record.add_relationships(amended_by, eu_relationships(body))
    record.notes.extend(note for note in number_notes if note not in record.notes)
    record.derived_material = DerivedMaterial(
        notes="Markdown gerado a partir dos fragmentos consolidados do DRE; as versões anteriores estão no ficheiro de versões."
    )
    record.validation = Validation(checked_at=now)
    if private:
        body, _, left = clean_record(record, body)
        if left:
            raise PrivateDataLeft(f"{record.id}: por limpar: {', '.join(left)}")
    acervo.validate(record)
    acervo.write_history(path, history)
    acervo.write(record, body, path)
    return path, "created" if created else "written"


def keep_collection_dates(history: dict[str, Any], previous: dict[str, Any] | None) -> None:
    """Uma versão com a data da recolha que já estava no histórico anterior (os mesmos
    fragmentos) mantém a data de então: recolher outra vez não a muda de dia."""
    if not previous:
        return
    earlier = {tuple(version["fragments"]): version["date"] for version in previous.get("versions", []) if version.get("date_note")}
    versions = history["versions"]
    for index, version in enumerate(versions):
        old = earlier.get(tuple(version["fragments"])) if version.get("date_note") else None
        if old and old < version["date"] and (index == 0 or versions[index - 1]["date"] < old):
            version["date"] = old


def advance_due_versions(acervo: Acervo, *, today: str | None = None, progress: Progress = silent) -> list[Path]:
    """Os registos do DRE cujo histórico tem uma versão futura que já chegou: o `.md` passa a
    mostrar a versão em vigor hoje, sem nova recolha (o texto já está no histórico).

    Devolve os caminhos dos registos reescritos."""
    today = today or date.today().isoformat()
    written: list[Path] = []
    for history_file, index in acervo.histories():
        if not str(index.get("id") or "").startswith("pt:") or not any(
            v.get("future") and v["date"] <= today for v in index.get("versions", [])
        ):
            continue
        path = history_file.with_name(history_file.name.removesuffix(HISTORY_SUFFIX) + ".md")
        history = acervo.read_history(path)
        if history is None or not path.exists():
            continue
        for version in history["versions"]:
            if version.get("future") and version["date"] <= today:
                version["future"] = False
        record, old_body = acervo.read(path)
        private = is_series2(record)
        if private:
            clean_history(acervo.root, history)
        current = version_at(history, today) or history["versions"][0]
        body, number_notes = fix_article_numbers(render_version(history, current, title=record.title))
        if record.version and record.version.consolidation_date == current["date"] and old_body.strip() == body.strip():
            # O .md já mostrava esta versão (p. ex. a única do histórico): só a marca muda.
            acervo.write_history(path, history)
            continue
        fragments = history["fragments"]
        current_types = [fragments[key]["type"] for key in current["fragments"]]
        now = utc_now()
        record.version = Version(
            kind="consolidated", label="Versão consolidada pelo DRE", language="por", consolidation_date=current["date"]
        )
        record.version_history = summarize(history, history_file.name)
        record.article_structure = ArticleStructure(
            article_count=sum(1 for kind in current_types if kind in ARTICLE_TYPES),
            section_count=sum(1 for kind in current_types if FRAGMENT_LEVELS.get(kind) in DIVISION_LEVELS),
            extraction_method="Fragmentos da legislação consolidada do DRE (TipoFragmentoId)",
        )
        record.notes.extend(note for note in number_notes if note not in record.notes)
        record.validation = Validation(checked_at=now)
        if private:
            body, _, _ = clean_record(record, body)
        acervo.validate(record)
        acervo.write_history(path, history)
        acervo.write(record, body, path)
        written.append(path)
        progress(f"versão de {current['date']} em vigor: {acervo.relative(path)}")
    return written


# ----------------------------------------------------------------------- orquestração


@dataclass
class VersionsSummary:
    total: int = 0
    written: int = 0
    created: int = 0
    unchanged: int = 0
    failures: list[dict[str, str]] = field(default_factory=list)
    # As ligações pedidas nesta corrida (depois do --stale e do --limit), sem as adiadas.
    urls: list[str] = field(default_factory=list)
    # Adiadas por ter passado o tempo máximo da corrida (ficam para a seguinte).
    postponed: int = 0


@dataclass
class _Context:
    client: DreClient
    source: DreSource


def entries_for_urls(urls: list[str], sitemap: list[ConsolidatedEntry]) -> list[ConsolidatedEntry]:
    """As entradas para ligações dadas à mão, com a data de atualização (`lastmod`) do sitemap quando lá estão.

    Sem isto, a recolha por `--url` gravava `source_lastmod: null` e o `--stale` seguinte voltava a recolhê-las."""
    from leis_portugal.sources.dre.consolidated import consolidated_entry

    by_frag = {entry.frag_id: entry for entry in sitemap}
    entries = []
    for url in urls:
        entry = consolidated_entry(url)
        known = by_frag.get(entry.frag_id)
        entries.append(
            ConsolidatedEntry(
                url=entry.url, tipo=entry.tipo, ano=entry.ano, frag_id=entry.frag_id, lastmod=known.lastmod if known else None
            )
        )
    return entries


def stale_entries(acervo: Acervo, entries: list[ConsolidatedEntry]) -> list[ConsolidatedEntry]:
    """Só os diplomas cuja data no sitemap mudou desde a última recolha (ou novos)."""
    stored: dict[str, str | None] = {}
    for _path, content in acervo.histories():
        url = content.get("consolidated_url")
        if url:
            stored[url.rsplit("-", 1)[-1]] = content.get("source_lastmod")
    return [entry for entry in entries if entry.frag_id not in stored or not entry.lastmod or stored[entry.frag_id] != entry.lastmod]


_RETRIEVED_AT = re.compile(r"^\s*retrieved_at:\s*'?([0-9T:\-+.Z]+)'?\s*$")


def retrieved_at(path: Path) -> str:
    """A data da última recolha (`retrieved_at` do cabeçalho do `.md`); vazia se não houver."""
    try:
        with path.open(encoding="utf-8") as handle:
            if handle.readline().strip() != "---":
                return ""
            for line in handle:
                if line.strip() == "---":
                    break
                match = _RETRIEVED_AT.match(line)
                if match:
                    return match.group(1)
    except OSError:
        pass
    return ""


def oldest_entries(
    acervo: Acervo,
    entries: list[ConsolidatedEntry],
    count: int,
    *,
    priority: frozenset[str] = frozenset(),
    priority_days: int = 7,
    now: datetime | None = None,
) -> list[ConsolidatedEntry]:
    """Os `count` diplomas recolhidos há mais tempo, para uma recolha em rotação: o DRE muda
    textos consolidados sem mudar a data do sitemap, e o `--stale` não os vê.

    Os de `priority` (caminhos dos `.md` relativos à raiz) vêm primeiro quando a última
    recolha tem mais de `priority_days` dias; os que não estão no acervo, depois desses."""
    now = now or datetime.now(UTC)
    limit = (now - timedelta(days=priority_days)).strftime("%Y-%m-%dT%H:%M:%SZ")
    paths: dict[str, Path] = {}
    for history_file, content in acervo.histories():
        url = content.get("consolidated_url")
        if url:
            paths[url.rsplit("-", 1)[-1]] = history_file.with_name(history_file.name.removesuffix(HISTORY_SUFFIX) + ".md")

    def key(entry: ConsolidatedEntry) -> tuple[int, str]:
        path = paths.get(entry.frag_id)
        if path is None:
            return (1, "")
        when = retrieved_at(path)
        urgent = acervo.relative(path) in priority and when < limit
        return (0 if urgent else 2, when)

    return sorted(entries, key=key)[:count]


def merge_failures(previous: list[dict[str, Any]], failures: list[dict[str, Any]], processed: list[str] | None) -> list[dict[str, Any]]:
    """As falhas a gravar depois de uma corrida. Numa corrida parcial (`processed`: as ligações
    pedidas), as falhas anteriores dos outros diplomas ficam; as dos pedidos agora saem ou são
    substituídas. Numa corrida completa (`processed=None`), ficam só as desta."""
    if processed is None:
        return failures
    asked = set(processed)
    return [item for item in previous if item.get("url") not in asked] + failures


def collect_versions(
    acervo: Acervo,
    *,
    entries: list[ConsolidatedEntry] | None = None,
    stale_only: bool = False,
    limit: int | None = None,
    oldest: int | None = None,
    priority: frozenset[str] = frozenset(),
    max_minutes: float | None = None,
    workers: int = 2,
    client_factory: Callable[[], DreClient] = DreClient,
    progress: Progress = silent,
) -> VersionsSummary:
    """Recolhe o histórico de versões dos diplomas consolidados do DRE."""
    if entries is None:
        entries = parse_sitemap(client_factory().consolidated_sitemap())
    progress(f"{len(entries)} diploma(s) consolidado(s) no DRE")
    if stale_only:
        before = len(entries)
        entries = stale_entries(acervo, entries)
        progress(f"{before - len(entries)} sem alterações desde a última recolha; {len(entries)} a atualizar")
    if oldest:
        entries = oldest_entries(acervo, entries, oldest, priority=priority)
        progress(f"{len(entries)} recolhido(s) há mais tempo, em rotação")
    if limit:
        entries = entries[:limit]
    acervo.index()  # uma leitura do índice antes de abrir as threads
    summary = VersionsSummary(total=len(entries), urls=[entry.url for entry in entries])
    deadline = time.monotonic() + max_minutes * 60 if max_minutes else None
    postponed: list[str] = []

    def context() -> _Context:
        client = client_factory()
        return _Context(client=client, source=DreSource(acervo.types, client))

    def work(entry: ConsolidatedEntry, ctx: _Context) -> str:
        if deadline is not None and time.monotonic() > deadline:
            postponed.append(entry.url)
            return f"adiado (passou o tempo máximo): {entry.url}"
        try:
            result = collect_history(entry, ctx.client)
            path, action = apply_history(result, acervo=acervo, dre_source=ctx.source)
        except NoSourceText as exc:
            note_source_gap(acervo, exc, "o DRE lista este diploma como consolidado mas não tem texto consolidado em nenhuma data")
            summary.failures.append(failure("url", entry.url, exc))
            return f"sem texto na fonte: {entry.url}"
        except (LeisPortugalError, KeyError, TypeError, ValueError) as exc:
            # KeyError/TypeError/ValueError: resposta do DRE com um formato inesperado
            # para este diploma; fica registada e a recolha continua.
            summary.failures.append(failure("url", entry.url, exc))
            return f"falha: {entry.url}: {exc}"
        setattr(summary, action, getattr(summary, action) + 1)
        return f"{action}: {acervo.relative(path)} ({len(result.history['versions'])} versões)"

    run_parallel(entries, work, context=context, workers=workers, progress=progress)
    if postponed:
        summary.postponed = len(postponed)
        skipped = set(postponed)
        summary.urls = [url for url in summary.urls if url not in skipped]
    return summary
