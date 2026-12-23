"""Recolha em lote dos atos da UE que faltam no acervo (quase todos já fora de vigor).

Quatro passos:

1. `list_missing`: os CELEX que o CELLAR tem e o acervo não, com a vigência e os formatos em cada língua.
2. `download`: metadados e ficheiros, em bruto, um `.json.gz` por grupo de atos. Retoma onde parou.
3. `replay`: devolve cada ato guardado como uma `EurLexSource`, para a conversão normal, sem rede.
4. `store`: grava no acervo os atos escolhidos, os que passaram pela triagem de nomes.

A língua é a portuguesa quando existe com texto ou PDF. Senão, é a primeira das outras
(`eu_translation.LANGUAGES`: inglês, francês, …), para traduzir depois. Os textos podem trazer nomes de
pessoas: ficam fora do repositório até à limpeza.
"""

from __future__ import annotations

import gzip
import html
import json
import re
import shutil
import subprocess
import tempfile
import threading
import time
from collections.abc import Callable, Iterable, Iterator
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any

from leis_portugal.domain.identifiers import eu_record_id
from leis_portugal.errors import LeisPortugalError, MetadataError, NoSourceText
from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.common import Progress, failure, run_parallel, silent
from leis_portugal.services.eu_translation import LANGUAGES
from leis_portugal.services.eurlex import EurLexIngestion
from leis_portugal.sources.content import SourceContent
from leis_portugal.sources.eurlex import mapper
from leis_portugal.sources.eurlex.batch import BatchCellarClient, ReplayCellarClient, pack
from leis_portugal.sources.eurlex.client import Expression, expression_from_rows
from leis_portugal.sources.eurlex.source import EurLexSource


GROUP = 50
ORDER = ("por", *LANGUAGES)
_CELEX = re.compile(r"^3\d{4}[RLD]\d{4}$")
# O HTML antigo do EUR-Lex perdeu quadros e figuras e deixou só a marca. O PDF tem-nos.
LOST_CONTENT = re.compile(rb"(?:>|&gt;)\s*(?:POSI[^<>&]{1,12}NUMA TABELA|TABLE POSITION|POSITION IN TABLE|PIC FILE|REFERENCIA A UN FILME|REFERENCE TO A FILM)|ANNEX(?:ES)?\s*:\s*SEE O\.?J", re.I)


# ----------------------------------------------------------------------------------- lista


def quarters(first: int, last: int) -> list[tuple[date, date]]:
    """Trimestres dos anos pedidos: uma consulta única aos regulamentos antigos excede o tempo da fonte."""
    ends = ((1, 3, 31), (4, 6, 30), (7, 9, 30), (10, 12, 31))
    return [(date(year, start, 1), date(year, month, day)) for year in range(first, last + 1) for start, month, day in ends]


def kind_of(formats: Iterable[str | None] | None) -> str | None:
    """`texto` (HTML), `pdf`, `sem_ficheiro`, ou None quando não há expressão nessa língua."""
    if formats is None:
        return None
    names = {(name or "").lower() for name in formats}
    if names & {"xhtml", "html"}:
        return "texto"
    return "pdf" if any(name.startswith("pdf") for name in names) else "sem_ficheiro"


def status_of(values: set[str | None]) -> str:
    if values & {"1", "true"}:
        return "em_vigor"
    return "fora_de_vigor" if values - {None} else "sem_indicacao"


def list_missing(
    present: set[str],
    first: int,
    last: int,
    *,
    languages: tuple[str, ...] = ORDER,
    passes: int = 2,
    cache: Path | None = None,
    client_factory: Callable[[], BatchCellarClient] = BatchCellarClient,
    workers: int = 1,
    progress: Progress = silent,
) -> list[dict[str, Any]]:
    """Os atos (regulamentos, diretivas, decisões) do CELLAR que não estão em `present`.

    O CELLAR às vezes responde incompleto sem dar erro: cada consulta faz-se `passes` vezes e juntam-se
    as respostas. Uma consulta que falha interrompe a lista, para não a dar como completa. As línguas
    depois das duas primeiras só se perguntam nos trimestres onde ficou algum ato sem ficheiro nessas duas.
    Com `cache`, cada resposta fica numa pasta e uma corrida interrompida retoma-se sem repetir consultas."""
    acts: dict[str, dict[str, Any]] = {}
    formats: dict[str, dict[str, set[str | None]]] = {}

    def answer(job: tuple[int, date, date, str | None], client: BatchCellarClient) -> list[dict[str, str]]:
        number, start, end, language = job
        path = cache / f"{start.isoformat()}-{language or 'atos'}-{number}.json" if cache else None
        if path and path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
        rows = client.list_acts(start, end) if language is None else client.list_formats(start, end, language)
        if path:
            path.parent.mkdir(parents=True, exist_ok=True)
            partial = path.with_suffix(".parte")
            partial.write_text(json.dumps(rows), encoding="utf-8")
            partial.replace(path)
        return rows

    def work(job: tuple[int, date, date, str | None], client: BatchCellarClient) -> str:
        _number, start, _end, language = job
        rows = answer(job, client)
        for row in rows:
            celex = row["celex"]
            if not _CELEX.match(celex) or celex in present:
                continue
            if language is None:
                act = acts.setdefault(celex, {"date": row.get("date"), "in_force": set(), "end": None})
                act["in_force"].add(row.get("in_force"))
                act["end"] = act["end"] or row.get("end_date")
            else:
                formats.setdefault(celex, {}).setdefault(language, set()).add(row.get("mtype"))
        return f"{start.isoformat()} {language or 'atos'}: {len(rows)} linhas"

    def ask(periods: list[tuple[date, date]], asked: tuple[str | None, ...]) -> None:
        jobs = [(number, start, end, language) for number in range(1, passes + 1) for start, end in periods for language in asked]
        run_parallel(jobs, work, context=client_factory, workers=workers, progress=progress)

    def usable(celex: str) -> bool:
        return any(kind_of(kinds) in {"texto", "pdf"} for kinds in formats.get(celex, {}).values())

    ask(quarters(first, last), (None, *languages[:2]))
    without = [date.fromisoformat(act["date"][:10]) for celex, act in acts.items() if not usable(celex)]
    ask([(start, end) for start, end in quarters(first, last) if any(start <= day <= end for day in without)], languages[2:])
    found = []
    for celex, act in sorted(acts.items()):
        kinds = {language: kind for language in languages if (kind := kind_of(formats.get(celex, {}).get(language)))}
        found.append(
            {
                "celex": celex,
                "tipo": celex[5],
                "ano": int(celex[1:5]),
                "data": act["date"],
                "vigencia": status_of(act["in_force"]),
                "fim": act["end"],
                "lingua": next((language for language in languages if kinds.get(language) in {"texto", "pdf"}), None),
                "formatos": kinds,
            }
        )
    return found


# -------------------------------------------------------------------------------- descarga


@dataclass
class DownloadSummary:
    done: int = 0
    skipped: int = 0
    languages: dict[str, int] = field(default_factory=dict)
    failures: list[dict[str, str]] = field(default_factory=list)


_PAGE = re.compile(r'<page width="([\d.]+)" height="([\d.]+)">(.*?)</page>', re.S)
_LINE = re.compile(r'<line xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</line>', re.S)
_WORD = re.compile(r"<word [^>]*>(.*?)</word>", re.S)


def pdf_lines(boxes: str) -> list[dict[str, Any]]:
    """As linhas de cada página com a posição (x0, y0, x1, y1, texto), da saída `pdftotext -bbox-layout`.

    As páginas do JO têm duas colunas, e o texto corrido do `pdftotext` mistura-as. Com a posição de cada
    linha, a ordem de leitura refaz-se depois, sem voltar a descarregar o PDF."""
    pages = []
    for width, height, content in _PAGE.findall(boxes):
        lines = [
            [*(round(float(value)) for value in position), " ".join(html.unescape(word) for word in _WORD.findall(words))]
            for *position, words in _LINE.findall(content)
        ]
        pages.append({"width": round(float(width)), "height": round(float(height)), "lines": lines})
    return pages


def _pdf_entry(content: SourceContent) -> dict[str, Any]:
    """O texto que o PDF já traz (as digitalizações do JO têm OCR da fonte), linha a linha, com a posição."""
    entry: dict[str, Any] = {"url": content.url, "sha256": content.sha256, "bytes": len(content.content)}
    tool = shutil.which("pdftotext")
    if not tool:
        raise MetadataError("Falta o pdftotext (poppler-utils), para guardar o texto dos PDF com a posição das linhas.")
    with tempfile.NamedTemporaryFile(suffix=".pdf") as handle:
        handle.write(content.content)
        handle.flush()
        result = subprocess.run([tool, "-bbox-layout", handle.name, "-"], capture_output=True, timeout=120, check=False)
    if result.returncode != 0:
        raise MetadataError(f"O pdftotext não leu {content.url}: {result.stderr.decode('utf-8', 'replace')[:200]}")
    return {**entry, "pages": pdf_lines(result.stdout.decode("utf-8", "replace"))}


def _expression(rows: list[dict[str, str]], celex: str, language: str) -> Expression | None:
    try:
        return expression_from_rows(rows, celex, language)
    except (NoSourceText, MetadataError):
        return None


def fetch_group(client: BatchCellarClient, items: list[dict[str, Any]], *, today: date | None = None) -> list[dict[str, Any]]:
    """Os atos de um grupo, em bruto. Um ato que falhe fica com `error` e volta a tentar-se na corrida seguinte."""
    celex_list = [item["celex"] for item in items]
    works = client.works(celex_list)
    relations = client.relations_of(celex_list)
    eurovoc = client.eurovoc_of(celex_list)
    entries = {
        celex: {"celex": celex, "language": None, "expressions": {}, "work": works[celex], "relations": relations[celex],
                "eurovoc": eurovoc[celex], "consolidations": [], "texts": {}, "pdf": None}
        for celex in celex_list
    }  # fmt: skip
    chosen: dict[str, Expression] = {}
    for language in ORDER:
        pending = [celex for celex in celex_list if celex not in chosen]
        if not pending:
            break
        for celex, rows in client.expressions(pending, language).items():
            if not rows:
                continue
            entries[celex]["expressions"][f"{celex}:{language}"] = rows
            expression = _expression(rows, celex, language)
            if expression and (expression.text_items or expression.pdf_url):
                chosen[celex] = expression
                entries[celex]["language"] = language

    # Texto consolidado mais recente, como na recolha normal; só para os que há em português.
    portuguese = [celex for celex in chosen if entries[celex]["language"] == "por"]
    latest: dict[str, str] = {}
    if portuguese:
        for celex, rows in client.consolidations_of(portuguese).items():
            entries[celex]["consolidations"] = rows
            found = mapper.latest_consolidation([row["celex"] for row in rows], celex, today=today)
            if found:
                latest[celex] = found
    consolidated = client.expressions(sorted(latest.values()), "por") if latest else {}

    for item in items:
        celex, entry = item["celex"], entries[item["celex"]]
        try:
            _fetch_files(client, entry, chosen.get(celex), latest.get(celex), consolidated, expected=item.get("lingua"))
        except LeisPortugalError as exc:
            entry["error"] = failure("celex", celex, exc)
    return list(entries.values())


def _fetch_files(
    client: BatchCellarClient,
    entry: dict[str, Any],
    expression: Expression | None,
    latest: str | None,
    consolidated: dict[str, list[dict[str, str]]],
    *,
    expected: str | None,
) -> None:
    if not entry["work"]:
        raise MetadataError("O SPARQL do CELLAR não devolveu metadados.")
    if expression is None:
        raise NoSourceText(f"Sem texto nem PDF em {', '.join(ORDER)}.")
    if expected and entry["language"] != expected:
        # A lista viu esta língua e o grupo não: resposta incompleta da fonte.
        raise MetadataError(f"A lista dá {expected} e o CELLAR devolveu agora {entry['language']}.")
    if latest:
        rows = consolidated.get(latest) or []
        entry["expressions"][f"{latest}:por"] = rows
        found = _expression(rows, latest, "por")
        if found and found.text_items:
            entry["texts"][found.uri] = pack(client.fetch_text(found))
            return
    lost = False
    if expression.text_items:
        content = client.fetch_text(expression)
        entry["texts"][expression.uri] = pack(content)
        lost = bool(LOST_CONTENT.search(content.content))
        entry["lost_content"] = lost
    if expression.pdf_url and (lost or not expression.text_items):
        entry["pdf"] = _pdf_entry(client.fetch_pdf(expression.pdf_url))


def group_path(root: Path, items: list[dict[str, Any]]) -> Path:
    return root / items[0]["celex"][1:5] / f"{items[0]['celex']}-{items[-1]['celex']}.json.gz"


def read_group(path: Path) -> list[dict[str, Any]]:
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        return json.load(handle)


def _write_group(path: Path, entries: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    partial = path.with_suffix(".parte")
    with gzip.open(partial, "wt", encoding="utf-8") as handle:
        json.dump(entries, handle, ensure_ascii=False)
    partial.replace(path)


def groups_of(items: list[dict[str, Any]], size: int = GROUP) -> list[list[dict[str, Any]]]:
    """Grupos do mesmo ano. A divisão só depende da lista, para uma corrida nova encontrar os ficheiros da anterior."""
    years: dict[int, list[dict[str, Any]]] = {}
    for item in sorted(items, key=lambda item: item["celex"]):
        years.setdefault(item["ano"], []).append(item)
    return [acts[start : start + size] for _year, acts in sorted(years.items()) for start in range(0, len(acts), size)]


def download(
    items: list[dict[str, Any]],
    root: Path,
    *,
    limit_groups: int | None = None,
    pause: float = 180,
    sleep: Callable[[float], None] = time.sleep,
    client_factory: Callable[[], BatchCellarClient] = BatchCellarClient,
    workers: int = 1,
    progress: Progress = silent,
) -> DownloadSummary:
    """Descarrega os grupos que faltam. Se metade de um grupo falhar, a fonte está em baixo: ninguém pede nada
    durante `pause` segundos, em vez de se correr a lista toda a colecionar erros."""
    summary = DownloadSummary()
    groups = groups_of(items)[:limit_groups]
    source_down = threading.Lock()

    def work(group: list[dict[str, Any]], client: BatchCellarClient) -> str:
        path = group_path(root, group)
        stored = {entry["celex"]: entry for entry in read_group(path)} if path.exists() else {}
        todo = [item for item in group if item["celex"] not in stored or "error" in stored[item["celex"]]]
        summary.skipped += len(group) - len(todo)
        if not todo:
            return f"{path.name}: já descarregado"
        with source_down:
            pass
        try:
            fetched = fetch_group(client, todo)
        except LeisPortugalError as exc:
            summary.failures.extend(failure("celex", item["celex"], exc) for item in todo)
            return f"{path.name}: falha: {exc}"
        stored.update({entry["celex"]: entry for entry in fetched})
        _write_group(path, [stored[item["celex"]] for item in group if item["celex"] in stored])
        failed = [entry["error"] for entry in fetched if "error" in entry]
        summary.failures.extend(failed)
        summary.done += len(fetched) - len(failed)
        for entry in fetched:
            if "error" not in entry:
                summary.languages[entry["language"]] = summary.languages.get(entry["language"], 0) + 1
        if len(failed) * 2 > len(fetched) and len(fetched) > 1:
            with source_down:
                sleep(pause)
        return f"{path.name}: {len(fetched) - len(failed)} atos, {len(failed)} falhas"

    run_parallel(groups, work, context=client_factory, workers=workers, progress=progress)
    return summary


# ------------------------------------------------------------------------------- releitura


def replay(root: Path) -> Iterator[tuple[dict[str, Any], EurLexSource]]:
    """Cada ato descarregado sem falha, com uma fonte que responde a partir do que ficou guardado."""
    for path in sorted(root.glob("*/*.json.gz")):
        for entry in read_group(path):
            if "error" not in entry:
                yield entry, EurLexSource(ReplayCellarClient(entry))


@dataclass
class StoreSummary:
    written: int = 0
    present: int = 0
    not_downloaded: list[str] = field(default_factory=list)
    failures: list[dict[str, str]] = field(default_factory=list)


def _store_year(job: tuple[Path, Path, set[str]]) -> tuple[list[str], list[dict[str, str]]]:
    root, folder, wanted = job
    acervo = Acervo(root, index={})  # nenhum destes atos está no acervo: não vale a pena ler o índice
    written: list[str] = []
    failures: list[dict[str, str]] = []
    for path in sorted(folder.glob("*.json.gz")):
        for entry in read_group(path):
            celex = entry["celex"]
            if celex not in wanted:
                continue
            try:
                if "error" in entry:
                    raise MetadataError("O ato ficou por descarregar.")
                if entry["language"] != "por":
                    raise MetadataError(f"O texto descarregado está em {entry['language']}, não em português.")
                EurLexIngestion(acervo).ingest(celex, EurLexSource(ReplayCellarClient(entry)))
            except LeisPortugalError as exc:
                failures.append(failure("celex", celex, exc))
            else:
                written.append(celex)
    return written, failures


def store(acervo: Acervo, root: Path, celex_list: Iterable[str], *, workers: int = 1, progress: Progress = silent) -> StoreSummary:
    """Grava no acervo os atos de `celex_list` que ainda lá não estão, a partir do que `download` guardou.

    Os que já existem não se tocam: a recolha normal pode ter trazido uma versão mais recente. Cada processo
    trata um ano inteiro, porque dois atos só disputam o mesmo caminho dentro do mesmo ano."""
    wanted = set(celex_list)
    index = acervo.index()
    missing = {celex for celex in wanted if eu_record_id(celex, "por") not in index}
    summary = StoreSummary(present=len(wanted) - len(missing))
    years: dict[str, set[str]] = {}
    for celex in missing:
        years.setdefault(celex[1:5], set()).add(celex)
    seen: set[str] = set()
    jobs = [(acervo.root, root / year, celexes) for year, celexes in sorted(years.items())]
    with ProcessPoolExecutor(max_workers=max(1, workers)) as pool:
        results = list(pool.map(_store_year, jobs))
    for (_, folder, _), (written, failures) in zip(jobs, results, strict=True):
        summary.written += len(written)
        summary.failures += failures
        seen.update(written, (item["celex"] for item in failures))
        progress(f"{folder.name}: {len(written)} gravados, {len(failures)} falhas")
    summary.not_downloaded = sorted(missing - seen)
    return summary
