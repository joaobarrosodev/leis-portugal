"""Recolha fora da legislação: CNPD, acórdãos do Tribunal Constitucional e iniciativas da Assembleia da República.

Retoma onde parou: um documento já gravado (pelo id) não é descarregado de novo, salvo
com `refresh`. As falhas não interrompem a recolha e ficam em `reports/`.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterable
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from leis_portugal.domain.record import Relationship
from leis_portugal.errors import LeisPortugalError
from leis_portugal.infrastructure.markdown import read_record_id
from leis_portugal.infrastructure.repository import (
    CASE_LAW_SCOPE,
    ENTITIES_SCOPE,
    PARLIAMENT_SCOPE,
    Acervo,
    SavePolicy,
    WriteResult,
)
from leis_portugal.services.common import ACCESS_FAILURE, Progress, failure, silent
from leis_portugal.sources import cnpd, parlamento, tc


# A fonte é a única a escrever estes registos: não há precedência a respeitar.
DECISION_POLICY = SavePolicy(respect_precedence=False)


@dataclass
class DecisionRunSummary:
    listed: int = 0
    skipped: int = 0
    results: list[WriteResult] = field(default_factory=list)
    failures: list[dict[str, str]] = field(default_factory=list)

    @property
    def changed(self) -> int:
        return sum(1 for result in self.results if result.changed)

    @property
    def without_text(self) -> int:
        return sum(1 for result in self.results if result.warnings)


def existing_ids(directory: Path) -> set[str]:
    return {record_id for path in directory.rglob("*.md") if (record_id := read_record_id(path))}


_MISSING_TEXT = ("\n- 'Fonte sem texto:", "\n- 'Texto incompleto:", "\n- Fonte sem texto:", "\n- Texto incompleto:")


def ids_without_text(directory: Path) -> set[str]:
    """Registos cujo PDF não deu texto (ou deu texto incompleto): os candidatos a OCR."""
    found: set[str] = set()
    for path in directory.rglob("*.md"):
        head = path.read_text(encoding="utf-8")[:6000]
        if any(marker in head for marker in _MISSING_TEXT) and (record_id := read_record_id(path)):
            found.add(record_id)
    return found


def _failure_key(item: dict[str, str]) -> tuple[str, str]:
    for key in ("id", "listagem"):
        if key in item:
            return key, item[key]
    return "", ""


def _read_failures(path: Path | None) -> list[dict[str, str]]:
    import json

    if path is None or not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


class _Ingestion:
    def __init__(
        self,
        acervo: Acervo,
        *,
        refresh: bool = False,
        only: set[str] | None = None,
        failures_path: Path | None = None,
        today: date | None = None,
    ) -> None:
        self.acervo = acervo
        self.refresh = refresh
        # Com `only`, só estes ids são (re)descarregados; os outros são ignorados.
        self.only = only
        self.failures_path = failures_path
        # A lista de falhas acumula entre recolhas: uma recolha só de um ano (a diária)
        # não apaga as falhas dos outros anos nem as notas acrescentadas à mão.
        self._previous = _read_failures(failures_path)
        self._earlier = {_failure_key(item): item for item in self._previous}
        self._today = (today or date.today()).isoformat()
        self._attempted: set[tuple[str, str]] = set()
        self._known: set[str] = set()

    def _attempt(self, key: str, value: str) -> None:
        self._attempted.add((key, value))

    def _fail(self, summary: DecisionRunSummary, key: str, value: str, exc: LeisPortugalError) -> None:
        item = failure(key, value, exc)
        earlier = self._earlier.get((key, value), {})
        # Falhou de novo: mantém os campos acrescentados (p. ex. "nota") e atualiza o motivo.
        item.update({k: v for k, v in earlier.items() if k not in item and k != "desde"})
        if item["motivo"] == ACCESS_FAILURE:
            # Desde quando a fonte não responde, sem interrupção: a atualização diária só dá a
            # falha de acesso como coisa a tratar quando dura (`--access-grace`).
            item["desde"] = (earlier.get("desde") if earlier.get("motivo") == ACCESS_FAILURE else None) or self._today
        summary.failures.append(item)

    def _save(self, document) -> WriteResult:
        record = document.record
        return self.acervo.save(record, document.body, target=self.acervo.resolve_target(record), policy=DECISION_POLICY)

    def _flush(self, summary: DecisionRunSummary) -> None:
        if self.failures_path is None:
            return
        import json

        retried = self._attempted | {("id", record_id) for record_id in self._known}
        kept = [item for key, item in self._earlier.items() if key not in retried]
        self.failures_path.parent.mkdir(parents=True, exist_ok=True)
        self.failures_path.write_text(
            "".join(json.dumps(item, ensure_ascii=False) + "\n" for item in kept + summary.failures), encoding="utf-8"
        )

    def _run(
        self,
        items: Iterable,
        *,
        key: Callable[[object], str],
        collect: Callable[[object], WriteResult],
        known: set[str],
        summary: DecisionRunSummary,
        progress: Progress,
        label: str,
        limit: int | None,
    ) -> None:
        items = list(items)
        summary.listed += len(items)
        done = 0
        for item in items:
            record_id = key(item)
            if self.only is not None:
                if record_id not in self.only:
                    continue
            elif record_id in known and not self.refresh:
                summary.skipped += 1
                continue
            if limit is not None and done >= limit:
                break
            done += 1
            self._attempt("id", record_id)
            try:
                result = collect(item)
            except LeisPortugalError as exc:
                self._fail(summary, "id", record_id, exc)
                progress(f"{label} {record_id}: falha: {exc}")
                continue
            summary.results.append(result)
            known.add(record_id)
            if done % 50 == 0:
                progress(f"{label}: {done} recolhidos neste lote ({record_id})")
                self._flush(summary)
        self._flush(summary)


class CnpdIngestion(_Ingestion):
    def __init__(self, acervo: Acervo, *, client_factory: Callable[[], cnpd.CnpdClient] = cnpd.CnpdClient, **kwargs) -> None:
        super().__init__(acervo, **kwargs)
        self.client = client_factory()

    def ingest(
        self,
        *,
        types: list[str],
        years: list[int],
        limit: int | None = None,
        progress: Progress = silent,
    ) -> DecisionRunSummary:
        summary = DecisionRunSummary()
        known = self._known = existing_ids(self.acervo.data / ENTITIES_SCOPE / "cnpd")
        for slug in types:
            decision_type = cnpd.TYPES[slug]
            for year in years:
                self._attempt("listagem", f"{slug}:{year}")
                try:
                    listed = self.client.listing(decision_type, year)
                except LeisPortugalError as exc:
                    self._fail(summary, "listagem", f"{slug}:{year}", exc)
                    progress(f"CNPD {decision_type.label} {year}: falha na listagem: {exc}")
                    continue
                if not listed:
                    continue
                progress(f"CNPD {decision_type.label} {year}: {len(listed)} na listagem")

                def collect(item: cnpd.Listed) -> WriteResult:
                    return self._save(cnpd.to_document(item, self.client.download(item)))

                remaining = None if limit is None else max(0, limit - len(summary.results) - len(summary.failures))
                if remaining == 0:
                    self._flush(summary)
                    return summary
                self._run(
                    listed,
                    key=cnpd.record_id,
                    collect=collect,
                    known=known,
                    summary=summary,
                    progress=progress,
                    label=f"CNPD {decision_type.label} {year}",
                    limit=remaining,
                )
        self._flush(summary)
        return summary


_DRE_FILE = re.compile(r"acordao-tribunal-constitucional-(\d+)-(\d{4})(?:-\d+)?$")


def dre_judgments(acervo: Acervo) -> dict[str, tuple[str, str | None]]:
    """N.º/ano -> (id do registo, id DRE) dos acórdãos do TC publicados no Diário da República."""
    found: dict[str, tuple[str, str | None]] = {}
    for path in sorted((acervo.data / "portugal" / tc.DOCUMENT_TYPE.replace("acordao", "acordaos")).rglob("*.md")):
        match = _DRE_FILE.match(path.stem)
        record_id = read_record_id(path) if match else None
        if match and record_id:
            dre = record_id.split(":")[2] if record_id.startswith("pt:dre:") else None
            found.setdefault(f"{int(match.group(1))}/{match.group(2)}", (record_id, dre))
    return found


class TcIngestion(_Ingestion):
    def __init__(self, acervo: Acervo, *, client_factory: Callable[[], tc.TcClient] = tc.TcClient, **kwargs) -> None:
        super().__init__(acervo, **kwargs)
        self.client = client_factory()

    def ingest(
        self,
        *,
        years: list[int],
        limit: int | None = None,
        progress: Progress = silent,
        collection: tc.Collection = tc.ACORDAOS,
    ) -> DecisionRunSummary:
        summary = DecisionRunSummary()
        known = self._known = existing_ids(self.acervo.data / CASE_LAW_SCOPE / "tribunal-constitucional")
        # Só os acórdãos são publicados no Diário da República.
        published = dre_judgments(self.acervo) if collection == tc.ACORDAOS else {}
        label = "TC" if collection == tc.ACORDAOS else "TC decisões sumárias"
        for year in years:
            self._attempt("listagem", str(year))
            try:
                listed = self.client.listing(year, collection)
            except LeisPortugalError as exc:
                self._fail(summary, "listagem", str(year), exc)
                progress(f"{label} {year}: falha na listagem: {exc}")
                continue
            progress(f"{label} {year}: {len(listed)} na listagem")

            def collect(item: tc.Listed) -> WriteResult:
                record_id, dre = published.get(item.official_number, (None, None))
                document = tc.to_document(item, self.client.page(item), dre_id=dre)
                if record_id:
                    document.record.add_relationships(
                        [Relationship(type="published_in", target=record_id, label="Publicado no Diário da República")]
                    )
                return self._save(document)

            remaining = None if limit is None else max(0, limit - len(summary.results) - len(summary.failures))
            if remaining == 0:
                self._flush(summary)
                return summary
            self._run(
                listed,
                key=tc.record_id,
                collect=collect,
                known=known,
                summary=summary,
                progress=progress,
                label=f"{label} {year}",
                limit=remaining,
            )
        self._flush(summary)
        return summary


# As ligações às leis (`originated`) recalculam-se em cada recolha: as antigas não se juntam às novas.
PARLIAMENT_POLICY = SavePolicy(respect_precedence=False, keep_relationship=lambda relation: relation.type != "originated")


class ParlamentoIngestion(_Ingestion):
    """Iniciativas dos dados abertos da AR, legislatura a legislatura, com o texto de cada uma.

    Cada iniciativa que deu origem a uma lei liga-se ao registo dessa lei no acervo (`originated`),
    pelo número dos Diplomas Aprovados; sem registo, fica o alvo `pt:numero:lei:N/AAAA`."""

    def __init__(
        self,
        acervo: Acervo,
        *,
        client_factory: Callable[[], parlamento.ParlamentoClient] = parlamento.ParlamentoClient,
        with_text: bool = True,
        **kwargs,
    ) -> None:
        super().__init__(acervo, **kwargs)
        self.client = client_factory()
        self.with_text = with_text

    def _save(self, document) -> WriteResult:
        record = document.record
        return self.acervo.save(record, document.body, target=self.acervo.resolve_target(record), policy=PARLIAMENT_POLICY)

    def relink(self, *, progress: Progress = silent) -> tuple[int, int]:
        """Sem rede: troca os alvos `pt:numero:…` das iniciativas já gravadas pelo id da lei no acervo,
        quando a lei existe. Devolve (relações por número vistas, relações trocadas)."""
        seen = changed = 0
        for path in sorted((self.acervo.data / PARLIAMENT_SCOPE).rglob("*.md")):
            record, body = self.acervo.read(path)
            relations = []
            touched = False
            for relation in record.relationships:
                if relation.type == "originated" and relation.target.startswith("pt:numero:"):
                    seen += 1
                    law = parlamento.numbered_target_path(self.acervo.data, relation.target)
                    if law and (law_id := read_record_id(law)):
                        relation = Relationship(type=relation.type, target=law_id, label=relation.label, source=relation.source)
                        changed += 1
                        touched = True
                relations.append(relation)
            if touched:
                record.relationships = relations
                self.acervo.save(record, body, target=path, policy=PARLIAMENT_POLICY)
        progress(f"AR: {seen} ligações por número; {changed} trocadas pelo registo da lei no acervo")
        return seen, changed

    def _acervo_ids(self, diplomas: dict[str, parlamento.Diploma]) -> dict[str, str]:
        found: dict[str, str] = {}
        for diploma in diplomas.values():
            target = diploma.numbered_target
            if not target or target in found:
                continue
            path = parlamento.acervo_diploma_path(self.acervo.data, diploma)
            if path and (record_id := read_record_id(path)):
                found[target] = record_id
        return found

    def ingest(
        self,
        *,
        legislatures: list[str],
        types: Iterable[str] | None = None,
        limit: int | None = None,
        progress: Progress = silent,
    ) -> DecisionRunSummary:
        import json

        summary = DecisionRunSummary()
        known = self._known = existing_ids(self.acervo.data / PARLIAMENT_SCOPE)
        types = list(types) if types is not None else None
        wanted = set(types) if types is not None else None
        for legislature in legislatures:
            self._attempt("listagem", f"diplomas:{legislature}")
            try:
                diplomas = parlamento.parse_diplomas(json.loads(self.client.diplomas(legislature).content.decode("utf-8-sig")))
            except (LeisPortugalError, ValueError) as exc:
                error = exc if isinstance(exc, LeisPortugalError) else LeisPortugalError(f"JSON inválido: {exc}")
                self._fail(summary, "listagem", f"diplomas:{legislature}", error)
                progress(f"AR {legislature}: falha nos diplomas aprovados: {exc}")
                diplomas = {}
            acervo_ids = self._acervo_ids(diplomas)
            self._attempt("listagem", f"iniciativas:{legislature}")
            try:
                dataset = self.client.initiatives(legislature)
                raws = parlamento.parse_initiatives(dataset.content)
            except (LeisPortugalError, ValueError) as exc:
                error = exc if isinstance(exc, LeisPortugalError) else LeisPortugalError(f"JSON inválido: {exc}")
                self._fail(summary, "listagem", f"iniciativas:{legislature}", error)
                progress(f"AR {legislature}: falha nas iniciativas: {exc}")
                continue
            items = [
                parlamento.Initiative(raw, dataset.url, dataset.sha256, diplomas)
                for raw in raws
                if wanted is None or (raw.get("IniDescTipo") or "").strip() in wanted
            ]
            if wanted is not None:
                # Pela ordem dos tipos pedidos e, dentro de cada tipo, pelo número.
                order = {kind: index for index, kind in enumerate(types)}
                items.sort(key=lambda item: (order.get(item.kind, len(order)), _number_key(item.number)))
            progress(
                f"AR {legislature}: {len(items)} iniciativas a considerar ({len(raws)} no ficheiro), "
                f"{len(diplomas)} diplomas, {len(acervo_ids)} leis ligadas ao acervo"
            )

            def collect(item: parlamento.Initiative, acervo_ids=acervo_ids) -> WriteResult:
                text = self.client.text(item) if self.with_text else None
                return self._save(parlamento.to_document(item, text, acervo_ids=acervo_ids))

            remaining = None if limit is None else max(0, limit - len(summary.results) - len(summary.failures))
            if remaining == 0:
                self._flush(summary)
                return summary
            self._run(
                items,
                key=parlamento.record_id,
                collect=collect,
                known=known,
                summary=summary,
                progress=progress,
                label=f"AR {legislature}",
                limit=remaining,
            )
        self._flush(summary)
        return summary


def _number_key(number: str) -> tuple[int, str]:
    match = re.match(r"\d+", number or "")
    return (int(match.group(0)) if match else 10**9, number or "")
