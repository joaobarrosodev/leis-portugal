"""Recolha de atos da União Europeia (EUR-Lex/CELLAR)."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from datetime import date, timedelta

from leis_portugal.domain.identifiers import eu_record_id
from leis_portugal.errors import LeisPortugalError
from leis_portugal.infrastructure.repository import Acervo, WriteResult
from leis_portugal.services.common import EU_POLICY, Progress, failure, run_parallel, silent
from leis_portugal.sources.eurlex.source import EurLexSource


@dataclass
class EurLexRunSummary:
    results: list[WriteResult] = field(default_factory=list)
    failures: list[dict[str, str]] = field(default_factory=list)
    attempted: list[str] = field(default_factory=list)

    @property
    def changed(self) -> int:
        return sum(1 for result in self.results if result.changed)


class EurLexIngestion:
    def __init__(
        self,
        acervo: Acervo,
        *,
        source_factory: Callable[[], EurLexSource] = EurLexSource,
        language: str = "por",
        consolidated: bool = True,
    ) -> None:
        self.acervo = acervo
        self.source_factory = source_factory
        self.language = language
        self.consolidated = consolidated

    def ingest(self, celex: str, source: EurLexSource | None = None) -> WriteResult:
        document = (source or self.source_factory()).collect(celex, language=self.language, consolidated=self.consolidated)
        record, body = document.record, document.body
        # O ficheiro deste ato (não o de outro com o mesmo número, que ocupa o caminho canónico).
        path = self.acervo.locate(record)
        if path.exists():
            existing, existing_body = self.acervo.read(path)
            if existing.version_history and self.acervo.read_history(path) is not None:
                # Com histórico de versões, o texto e a versão vêm do histórico
                # (`collect eurlex-consolidated`); aqui só se atualizam os metadados.
                record.version = existing.version
                record.version_history = existing.version_history
                record.article_structure = existing.article_structure
                record.integrity = existing.integrity
                record.source.consolidated_url = existing.source.consolidated_url
                body = existing_body
        return self.acervo.save(record, body, target=path, policy=EU_POLICY)

    def ingest_many(self, celex_list: list[str], *, workers: int = 1, progress: Progress = silent) -> EurLexRunSummary:
        """Vários CELEX em paralelo (uma sessão CELLAR por thread); uma falha não
        interrompe os restantes."""
        summary = EurLexRunSummary(attempted=list(celex_list))

        def work(celex: str, source: EurLexSource) -> str:
            try:
                result = self.ingest(celex, source)
            except LeisPortugalError as exc:
                summary.failures.append(failure("celex", celex, exc))
                return f"{celex}: falha: {exc}"
            summary.results.append(result)
            return f"{celex}: {'atualizado' if result.changed else 'inalterado'}"

        run_parallel(celex_list, work, context=self.source_factory, workers=workers, progress=progress)
        return summary

    def ingest_dates(
        self,
        start: date,
        end: date,
        *,
        types: str = "RLD",
        reread_days: int = 0,
        pending: Iterable[str] = (),
        workers: int = 1,
        progress: Progress = silent,
    ) -> EurLexRunSummary:
        """Atos publicados no Jornal Oficial entre duas datas (inclusive).

        O CELLAR lista atos ainda sem texto português ou sem metadados, e às vezes responde
        com a lista incompleta (ou vazia) sem dar erro. Com `reread_days`, relê também a lista
        dos dias anteriores a `start` e recolhe só o que falta no acervo, com os atos de
        `pending` (os que falharam antes, mesmo que já tenham saído desses dias)."""
        source = self.source_factory()
        discovered = source.discover(start, end, types=types)
        progress(f"{start.isoformat()} a {end.isoformat()}: {len(discovered)} ato(s) no Jornal Oficial")
        if reread_days > 0:
            first, last = start - timedelta(days=reread_days), start - timedelta(days=1)
            earlier = source.discover(first, last, types=types)
            present = self.acervo.index()
            missing = [celex for celex in dict.fromkeys([*earlier, *pending]) if eu_record_id(celex, self.language) not in present]
            progress(f"{first.isoformat()} a {last.isoformat()}: {len(earlier)} ato(s) na lista; {len(missing)} em falta no acervo")
            discovered = list(dict.fromkeys([*discovered, *missing]))
        return self.ingest_many(discovered, workers=workers, progress=progress)

    def ingest_existing(self, *, workers: int = 1, progress: Progress = silent) -> EurLexRunSummary:
        present = sorted(self.acervo.eu_records())
        progress(f"{len(present)} ato(s) da UE no acervo a atualizar")
        return self.ingest_many(present, workers=workers, progress=progress)
