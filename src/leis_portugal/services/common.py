"""Peças partilhadas pelos serviços: políticas de gravação, progresso e execução paralela."""

from __future__ import annotations

import threading
from collections.abc import Callable, Iterable
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from typing import TypeVar

from leis_portugal.domain.record import LegalRecord
from leis_portugal.domain.relations import eu_relationships
from leis_portugal.errors import NoSourceText, failure_reason
from leis_portugal.infrastructure.repository import Acervo, SavePolicy


Progress = Callable[[str], None]
T = TypeVar("T")
C = TypeVar("C")


def silent(_message: str) -> None:
    return None


def _add_eu_relationships(record: LegalRecord, body: str) -> None:
    # Atos da UE citados ou transpostos, detetados no texto que fica no registo.
    record.add_relationships(eu_relationships(body))


# Diplomas portugueses: juntam-se todas as relações e respeita-se a precedência.
PORTUGUESE_POLICY = SavePolicy(enrich=_add_eu_relationships)
# Atos da UE: as relações do CELLAR são substituídas a cada recolha; mantêm-se só as
# ligações a diplomas portugueses (escritas por `link`).
EU_POLICY = SavePolicy(keep_relationship=lambda relation: relation.target.startswith("pt:"), respect_precedence=False)


def run_parallel(
    items: Iterable[T],
    work: Callable[[T, C], str],
    *,
    context: Callable[[], C],
    workers: int,
    progress: Progress = silent,
) -> None:
    """Executa `work(item, contexto)` para cada item, com um contexto por thread.

    O contexto (p. ex. uma sessão HTTP) não é partilhado entre threads. `work` devolve
    a mensagem de progresso e trata os seus próprios erros."""
    items = list(items)
    local = threading.local()
    lock = threading.Lock()
    done = 0

    def run(item: T) -> None:
        nonlocal done
        if not hasattr(local, "context"):
            local.context = context()
        message = work(item, local.context)
        with lock:
            done += 1
            progress(f"[{done}/{len(items)}] {message}")

    if workers <= 1:
        for item in items:
            run(item)
        return
    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(run, items))


def failure(key: str, value: str, exc: BaseException) -> dict[str, str]:
    """Entrada das listas de falhas em `reports/`, com o motivo."""
    return {key: value, "motivo": failure_reason(exc), "error": f"{type(exc).__name__}: {exc}"}


ACCESS_FAILURE = "erro_de_acesso"


def confirmed_gap(item: dict) -> bool:
    """Lacuna da fonte conferida à mão: a entrada da lista de falhas tem uma `nota`.

    A recolha volta a tentar o documento (a fonte pode vir a publicá-lo), mas a falha já
    não é coisa a tratar: não conta para o código de saída."""
    return bool(str(item.get("nota") or "").strip())


def within_access_grace(item: dict, *, days: int, today: date) -> bool:
    """Falha de acesso que dura há menos de `days` dias seguidos (o campo `desde`)."""
    if days <= 0 or item.get("motivo") != ACCESS_FAILURE:
        return False
    try:
        since = date.fromisoformat(str(item.get("desde") or ""))
    except ValueError:
        return False
    return (today - since).days < days


def within_source_grace(item: dict, *, days: int, today: date) -> bool:
    """Falha de qualquer motivo que dura há menos de `days` dias (o campo `desde`): a fonte já
    lista o documento, mas ainda pode não ter o texto ou os metadados."""
    try:
        since = date.fromisoformat(str(item.get("desde") or ""))
    except ValueError:
        return False
    return (today - since).days < days


def carry_failures(previous: list[dict], failures: list[dict], *, key: str, attempted: Iterable[str], today: date) -> list[dict]:
    """A lista de falhas de uma recolha, junta à anterior. Uma falha que se repete mantém os campos
    acrescentados (a `nota`) e o primeiro dia (`desde`); as que não se tentaram ficam como estavam."""
    earlier = {item.get(key): item for item in previous}
    tried = set(attempted)
    kept = [item for item in previous if item.get(key) not in tried]
    return kept + [{"desde": today.isoformat(), **earlier.get(item[key], {}), **item} for item in failures]


def failures_to_treat(failures: list[dict], *, access_grace: int = 0, today: date | None = None) -> list[dict]:
    """As falhas que pedem atenção: nem lacunas conferidas, nem falhas de acesso dentro da tolerância."""
    today = today or date.today()
    return [item for item in failures if not confirmed_gap(item) and not within_access_grace(item, days=access_grace, today=today)]


def note_source_gap(acervo: Acervo, exc: NoSourceText, text: str, *, path: Path | None = None) -> bool:
    """Escreve no registo (se existir) que a fonte não tem o texto."""
    path = path or (acervo.index().get(exc.record_id) if exc.record_id else None)
    if path is None or not path.exists():
        return False
    record, body = acervo.read(path)
    if not record.note_source_gap(text, checked=date.today().isoformat()):
        return False
    acervo.write(record, body, path)
    return True
