"""Recolha diária de portarias, resoluções, despachos normativos e retificações da 2.ª Série para o acervo.

Lê o sumário de cada número do Diário, porque os sitemaps do DRE não listam tudo, e grava todos os atos, já sem os dados
de particulares (`atos_com_pessoas`): o ato aparece sempre, e corta-se só a parte que não pode sair. Um registo com cortes
leva uma nota a dizê-lo. As mensagens da recolha dizem quantas coisas se cortaram e de que tipo, nunca o que eram, porque
são públicas.

Só fica retido um ato em que a limpeza, depois de repetida, ainda encontra alguma coisa para cortar. Vai para
`reports/dre-2serie-com-nomes.jsonl`, com o caminho no DRE, a data e o tipo do que falta cortar."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path

from leis_portugal.domain.identifiers import pt_record_id
from leis_portugal.errors import LeisPortugalError, NoSourceText
from leis_portugal.infrastructure.repository import Acervo, WriteResult
from leis_portugal.services import atos_com_pessoas
from leis_portugal.services.common import PORTUGUESE_POLICY, Progress, failure, silent
from leis_portugal.services.limpeza_serie2 import append_held, clean_document, held_ids
from leis_portugal.sources.dre.client import dre_id_from_ref, split_sitemap_ref
from leis_portugal.sources.dre.source import DreSource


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
    cut: int = 0
    held: list[dict[str, str]] = field(default_factory=list)
    failures: list[dict[str, str]] = field(default_factory=list)
    attempted: set[str] = field(default_factory=set)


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
            except NoSourceText as exc:
                # Só com o PDF: o registo fica com os metadados e a ligação para o Diário.
                if exc.document is None:
                    raise
                document = exc.document
            document, cut, left = clean_document(document)
            if left:
                entry = {"dre_path": ref, "publicado": str(document.record.publication_date or ""), "motivo": f"por limpar: {', '.join(left)}"}
                append_held(self.acervo.root, entry)
                summary.held.append(entry)
                progress(f"retido: {ref} ({', '.join(left)})")
                return
            result = self.acervo.save(document.record, document.body, policy=PORTUGUESE_POLICY)
        except (LeisPortugalError, KeyError, TypeError, ValueError) as exc:
            # KeyError/TypeError/ValueError: resposta com formato inesperado para este ato.
            summary.failures.append(failure("ref", ref, exc))
            progress(f"falha: {ref} ({type(exc).__name__})")
            return
        summary.saved.append(result)
        summary.cut += bool(cut)
        detail = ", ".join(f"{kind}: {total}" for kind, total in sorted(cut.items()))
        progress(f"{result.action}: {self.acervo.relative(result.path)}" + (f" (cortado: {detail})" if detail else ""))
