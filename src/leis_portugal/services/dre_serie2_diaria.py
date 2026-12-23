"""Recolha diária de portarias, resoluções, despachos normativos e retificações da 2.ª Série para o acervo.

Lê o sumário de cada número do Diário, porque os sitemaps do DRE não listam tudo, e só grava os atos em que o filtro
(`atos_com_pessoas`) não encontra ninguém. Os outros ficam em `reports/dre-2serie-com-nomes.jsonl`, só com o caminho no
DRE, a data e o tipo do que se encontrou: nem o relatório nem as mensagens da recolha dizem nomes, porque são públicos."""

from __future__ import annotations

import json
from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path

from leis_portugal.domain.identifiers import pt_record_id
from leis_portugal.errors import LeisPortugalError, NoSourceText
from leis_portugal.infrastructure.repository import Acervo, WriteResult
from leis_portugal.services import atos_com_pessoas
from leis_portugal.services.common import PORTUGUESE_POLICY, Progress, failure, silent
from leis_portugal.sources.content import SourceDocument
from leis_portugal.sources.dre.client import dre_id_from_ref, split_sitemap_ref
from leis_portugal.sources.dre.source import DreSource


HELD_REPORT = Path("reports") / "dre-2serie-com-nomes.jsonl"
FAILURES_REPORT = Path("reports") / "dre_serie2_diaria_failures.jsonl"
TYPES = frozenset(
    {
        "portaria",
        "portaria-extrato",
        "resolucao",
        "resolucao-extrato",
        "resolucao-conselho-ministros",
        "resolucao-assembleia-republica",
        "resolucao-assembleia-legislativa-regional",
        "despacho-normativo",
        "despacho-normativo-extrato",
        "declaracao-retificacao",
        "declaracao-retificacao-extrato",
    }
)
_DAY = "dia "


@dataclass
class DailySummary:
    listed: int = 0
    present: int = 0
    saved: list[WriteResult] = field(default_factory=list)
    held: list[dict[str, str]] = field(default_factory=list)
    failures: list[dict[str, str]] = field(default_factory=list)
    attempted: set[str] = field(default_factory=set)


def held_ids(root: Path) -> set[str]:
    """Os identificadores do DRE dos atos retidos: nenhuma recolha os volta a trazer sem alguém os pedir um a um."""
    path = root / HELD_REPORT
    if not path.exists():
        return set()
    return {dre_id_from_ref(json.loads(line)["dre_path"]) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()}


def without_held(root: Path, refs: Iterable[str]) -> list[str]:
    held = held_ids(root)
    return [ref for ref in refs if dre_id_from_ref(ref) not in held]


def _append_held(root: Path, entry: dict[str, str]) -> None:
    path = root / HELD_REPORT
    path.parent.mkdir(parents=True, exist_ok=True)
    before = path.read_text(encoding="utf-8") if path.exists() else ""
    separator = "" if not before or before.endswith("\n") else "\n"
    path.write_text(before + separator + json.dumps(entry, ensure_ascii=False) + "\n", encoding="utf-8")


def reasons_to_hold(document: SourceDocument) -> list[str]:
    """O filtro sobre tudo o que o registo publicaria: título, sumário, texto e os rótulos das relações."""
    record = document.record
    labels = [str(relation.get("label") or "") for relation in record.to_dict().get("relationships") or []]
    return atos_com_pessoas.reasons(record.summary, "\n\n".join([record.title or "", document.body, *labels]))


class DailySeries2:
    def __init__(self, acervo: Acervo, source: DreSource | None = None) -> None:
        self.acervo = acervo
        self.source = source or DreSource(acervo.types)
        atos_com_pessoas.load_lists(acervo.root)

    def _wanted(self, ref: str) -> bool:
        return self.acervo.types.resolve(split_sitemap_ref(ref)[0]).slug in TYPES

    def _list(self, day: date) -> list[str]:
        client = self.source.client
        items = [item for issue in client.series2_issues(day.isoformat()) for item in client.issue_acts(issue["id"])]
        refs = [(item.get("LinkSitemap") or "").strip() for item in items]
        return [ref for ref in refs if ref and self._wanted(ref)]

    def run(
        self, start: date, end: date, *, reread_days: int = 0, pending: Iterable[str] = (), progress: Progress = silent
    ) -> DailySummary:
        """Os atos publicados entre duas datas e nos `reread_days` anteriores que ainda não estão no acervo nem retidos.

        `pending`: o que falhou nas recolhas anteriores, atos ou dias por listar («dia AAAA-MM-DD»)."""
        summary = DailySummary()
        first = start - timedelta(days=reread_days)
        days = {first + timedelta(days=offset) for offset in range((end - first).days + 1)}
        refs: dict[str, None] = {}
        for item in pending:
            if item.startswith(_DAY):
                days.add(date.fromisoformat(item.removeprefix(_DAY)))
            else:
                refs[item] = None
        for day in sorted(days):
            label = f"{_DAY}{day.isoformat()}"
            summary.attempted.add(label)
            try:
                listed = self._list(day)
            except LeisPortugalError as exc:
                # Um dia por listar é uma falha, nunca um dia sem atos.
                summary.failures.append(failure("ref", label, exc))
                progress(f"{label}: por listar ({type(exc).__name__})")
                continue
            summary.listed += len(listed)
            refs.update(dict.fromkeys(listed))
        held = held_ids(self.acervo.root)
        for ref in refs:
            summary.attempted.add(ref)
            if dre_id_from_ref(ref) in held or pt_record_id(dre_id_from_ref(ref)) in self.acervo.index():
                summary.present += 1
                continue
            self._ingest(ref, summary, progress)
        return summary

    def _ingest(self, ref: str, summary: DailySummary, progress: Progress) -> None:
        try:
            try:
                document = self.source.collect(ref)
                found = reasons_to_hold(document)
            except NoSourceText as exc:
                # Só com o PDF, não há texto onde procurar nomes.
                if exc.document is None:
                    raise
                document, found = exc.document, ["sem texto para verificar"]
            if found:
                entry = {"dre_path": ref, "publicado": str(document.record.publication_date or ""), "motivo": f"filtro: {', '.join(found)}"}
                _append_held(self.acervo.root, entry)
                summary.held.append(entry)
                progress(f"retido: {ref} ({', '.join(found)})")
                return
            result = self.acervo.save(document.record, document.body, policy=PORTUGUESE_POLICY)
        except (LeisPortugalError, KeyError, TypeError, ValueError) as exc:
            # KeyError/TypeError/ValueError: resposta com formato inesperado para este ato.
            summary.failures.append(failure("ref", ref, exc))
            progress(f"falha: {ref} ({type(exc).__name__})")
            return
        summary.saved.append(result)
        progress(f"{result.action}: {self.acervo.relative(result.path)}")
