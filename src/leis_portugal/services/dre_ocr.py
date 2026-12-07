"""OCR dos diplomas do DRE que só têm o PDF oficial (digitalizações do Diário do Governo, 1910 a 1959).

Para cada registo com o aviso «o registo liga apenas ao PDF oficial»: descarrega o PDF, faz OCR com as
caixas das linhas (`scripts/pdftext.swift --caixas`, no macOS, fora de um sandbox) e corta o diploma
(`leis_portugal.sources.dre.ocr`). O texto fica no registo com uma nota e um aviso de que vem de OCR e
pode ter erros; o conteúdo-fonte passa a ser o PDF (URL e SHA-256). Quando o título do diploma não se
encontra, ou a ordem das linhas não é de confiança (quadros, textos em três línguas), o registo fica
como estava e o motivo vai para `reports/dre_ocr_rejeitados.jsonl`, para não se tentar de novo.

Uma recolha posterior do DRE, que volta a trazer só a ligação ao PDF, não apaga o texto
(`leis_portugal.infrastructure.repository`, `keep_ocr_text`).
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import tempfile
import threading
from collections.abc import Callable
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor, as_completed
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from leis_portugal.domain.record import LegalRecord, utc_now
from leis_portugal.domain.structure import article_structure
from leis_portugal.errors import LeisPortugalError
from leis_portugal.infrastructure.http import HttpClient
from leis_portugal.infrastructure.repository import OCR_NOTE_PREFIX, OCR_WARNING, PORTUGUESE_SCOPES, Acervo
from leis_portugal.sources.dre import ocr


PDF_ONLY_WARNING = "o registo liga apenas ao PDF oficial"
REJECTED_FILE = "reports/dre_ocr_rejeitados.jsonl"


@dataclass
class OcrSummary:
    candidates: int = 0
    written: int = 0
    rejected: list[dict[str, str]] = field(default_factory=list)
    failures: list[dict[str, str]] = field(default_factory=list)


def _pdf_only(path: str) -> tuple[str, str | None] | None:
    """(caminho, estado de vigência) de um registo só com o PDF; None para os outros."""
    try:
        with open(path, encoding="utf-8") as handle:
            head = handle.read(8000)
    except OSError:
        return None
    if PDF_ONLY_WARNING not in head or "pdf_url: http" not in head:
        return None
    status = next((line.split(":", 1)[1].strip() for line in head.splitlines() if line.startswith("legal_status:")), None)
    return path, status


def candidates(repository: Acervo, *, statuses: set[str] | None = None, workers: int | None = None) -> list[Path]:
    """Os registos portugueses e regionais só com o PDF oficial, com um destes estados de vigência (todos, sem `statuses`)."""
    paths = [str(path) for path in repository.paths(PORTUGUESE_SCOPES)]
    found: list[Path] = []
    with ProcessPoolExecutor(max_workers=workers or max(1, (os.cpu_count() or 2) - 1)) as pool:
        for result in pool.map(_pdf_only, paths, chunksize=512):
            if result and (statuses is None or result[1] in statuses):
                found.append(Path(result[0]))
    return sorted(found)


def _timeout(pdf: bytes) -> int:
    """Dois minutos, mais meio por página: uma página leva segundos, mas as dos mapas levam minutos a abrir."""
    pages = len(re.findall(rb"/Type\s*/Page\b", pdf))
    return 120 + 30 * max(1, pages)


def boxes(pdf: bytes, tool: str) -> str:
    """As linhas do OCR com as caixas (`pdftext --caixas`). O Vision encrava às vezes num documento que
    noutra vez lê em segundos: passado o tempo, tenta-se mais uma vez."""
    timeout = _timeout(pdf)
    with tempfile.NamedTemporaryFile(suffix=".pdf") as handle:
        handle.write(pdf)
        handle.flush()
        try:
            result = subprocess.run([tool, handle.name, "--caixas"], capture_output=True, timeout=timeout, check=False)
        except subprocess.TimeoutExpired:
            result = subprocess.run([tool, handle.name, "--caixas"], capture_output=True, timeout=timeout, check=False)
    if result.returncode != 0:
        raise LeisPortugalError(f"pdftext --caixas falhou: {result.stderr.decode('utf-8', 'replace')[:200]}")
    return result.stdout.decode("utf-8", "replace")


def apply_text(
    record: LegalRecord, text: str, *, pdf_url: str, pdf_sha256: str, pages: int, today: str,
    method: str | None = None, warning: str | None = None, extraction: str = "OCR do PDF oficial",
) -> str:
    """Põe o texto do OCR no registo (nota, aviso, conteúdo-fonte) e devolve o corpo a gravar.

    `method` diz como o texto foi obtido (por omissão, OCR com o Vision); `warning` é a frase do aviso no
    topo do texto (por omissão, «Texto obtido por OCR do PDF oficial: pode ter erros de reconhecimento.»)."""
    how = method or "OCR (Vision, macOS) das páginas do PDF oficial"
    banner = warning or "Texto obtido por OCR do PDF oficial: pode ter erros de reconhecimento."
    body = (
        f"# {record.title}\n\n"
        f"> {banner} [Ver documento original]({pdf_url})\n\n"
        f"{text}\n"
    )
    record.notes = [note for note in record.notes if not note.startswith(OCR_NOTE_PREFIX)] + [
        f"{OCR_NOTE_PREFIX} ({pages} página(s) do Diário, {today}): {how}; cortado do título do diploma ao título seguinte; "
        "pode ter erros. Faz fé o PDF."
    ]
    record.validation.warnings = [warning for warning in record.validation.warnings if PDF_ONLY_WARNING not in warning]
    if OCR_WARNING not in record.validation.warnings:
        record.validation.warnings.append(OCR_WARNING)
    record.validation.checked_at = utc_now()
    record.integrity.source_sha256 = pdf_sha256
    record.source.content_url = pdf_url
    record.derived_material.notes = (
        f"Texto obtido por {how}, cortado do título do diploma ao título seguinte; "
        "o conteúdo-fonte é o PDF, identificado pelo URL e SHA-256."
    )
    record.article_structure = article_structure(body, method=extraction)
    return body


def load_rejected(root: Path) -> dict[str, dict[str, str]]:
    path = Path(root) / REJECTED_FILE
    if not path.exists():
        return {}
    return {entry["id"]: entry for entry in map(json.loads, path.read_text(encoding="utf-8").splitlines()) if entry.get("id")}


def write_rejected(root: Path, rejected: dict[str, dict[str, str]]) -> None:
    path = Path(root) / REJECTED_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps(rejected[key], ensure_ascii=False, sort_keys=True) for key in sorted(rejected)]
    path.write_text("".join(line + "\n" for line in lines), encoding="utf-8")


def run(
    repository: Acervo,
    paths: list[Path],
    *,
    tool: str,
    workers: int = 4,
    retry_rejected: bool = False,
    progress: Callable[[str], None] = lambda _message: None,
) -> OcrSummary:
    summary = OcrSummary(candidates=len(paths))
    rejected = load_rejected(repository.root)
    skip = set() if retry_rejected else set(rejected)
    local = threading.local()
    lock = threading.Lock()
    today = date.today().isoformat()

    def one(path: Path) -> tuple[str, str, str | None]:
        record, body = repository.read(path)
        if record.id in skip:
            return "skipped", record.id, None
        pdf_url = record.publication.pdf_url if record.publication else None
        if not pdf_url or not any(PDF_ONLY_WARNING in warning for warning in record.validation.warnings):
            return "skipped", record.id, None
        if not hasattr(local, "http"):
            local.http = HttpClient(min_interval=0.5, timeout=120)
        pdf = local.http.get(pdf_url, headers={"Accept": "application/pdf, */*;q=0.1"}).content
        if not pdf.startswith(b"%PDF"):
            return "rejected", record.id, "a ligação não devolve um PDF"
        tsv = boxes(pdf, tool)
        text = ocr.diploma_text(tsv, record.official_number or "")
        if text is None:
            return "rejected", record.id, "título não encontrado ou ordem das linhas sem confiança"
        pages = len({line.split("\t", 1)[0] for line in tsv.splitlines() if line.strip()})
        new_body = apply_text(record, text, pdf_url=pdf_url, pdf_sha256=hashlib.sha256(pdf).hexdigest(), pages=pages, today=today)
        repository.write(record, new_body, path)
        return "written", record.id, None

    done = 0
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(one, path): path for path in paths}
        for future in as_completed(futures):
            path = futures[future]
            done += 1
            try:
                outcome, record_id, reason = future.result()
            except (LeisPortugalError, OSError, subprocess.SubprocessError) as exc:
                summary.failures.append({"caminho": repository.relative(path), "erro": str(exc)[:300]})
                progress(f"[{done}/{len(paths)}] falha: {repository.relative(path)}: {exc}")
                continue
            with lock:
                if outcome == "written":
                    summary.written += 1
                    rejected.pop(record_id, None)
                elif outcome == "rejected":
                    entry = {"id": record_id, "caminho": repository.relative(path), "motivo": reason or "", "data": today}
                    summary.rejected.append(entry)
                    rejected[record_id] = entry
            if done % 50 == 0 or outcome != "skipped":
                progress(f"[{done}/{len(paths)}] {outcome}: {repository.relative(path)}")
            if done % 200 == 0:
                with lock:
                    write_rejected(repository.root, rejected)
    write_rejected(repository.root, rejected)
    return summary
