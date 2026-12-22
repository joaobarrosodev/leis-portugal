"""Texto de um PDF oficial, para fontes que só publicam PDF (p. ex. a CNPD).

Usa a biblioteca `pypdf` quando está instalada; senão, o utilitário PDFKit do macOS
compilado de `scripts/pdftext.swift` (caminho em `LEIS_PORTUGAL_PDFTEXT`), que faz OCR
das páginas digitalizadas com o Vision (desligado com `LEIS_PORTUGAL_OCR=0`). Sem nenhum
dos dois, `pdf_text` devolve None e o registo fica só com os metadados e a ligação ao PDF.
"""

from __future__ import annotations

import io
import os
import re
import subprocess
import tempfile
from collections.abc import Callable
from dataclasses import dataclass

from leis_portugal.errors import MetadataError


# O Vision lê uma página digitalizada em 2 a 4 s. Às vezes fica pendurado (com o Mac carregado): em
# vez de esperar 10 minutos e gravar o documento sem texto, dá-se a cada tentativa um tempo à medida
# das páginas a ler (OCR_BASE + OCR_PER_PAGE por página vazia), tenta-se mais uma vez e, se voltar
# a pendurar, dá-se uma falha, para o documento ser repetido depois.
OCR_BASE = 60
OCR_PER_PAGE = 15
OCR_ATTEMPTS = 2


class OcrTimeout(MetadataError):
    """O utilitário PDFKit/Vision não acabou a tempo (nas duas tentativas): o documento fica para repetir."""


def _with_pypdf(content: bytes) -> str | None:
    try:
        import pypdf  # type: ignore[import-not-found]
    except ImportError:
        return None
    reader = pypdf.PdfReader(io.BytesIO(content))
    return "\n\f\n".join(page.extract_text() or "" for page in reader.pages)


def _with_pdfkit(content: bytes) -> str | None:
    tool = os.environ.get("LEIS_PORTUGAL_PDFTEXT")
    if not tool or not os.access(tool, os.X_OK):
        return None
    with tempfile.NamedTemporaryFile(suffix=".pdf") as handle:
        handle.write(content)
        handle.flush()
        # 1.º sem OCR (centésimas de segundo): dá o texto eletrónico e quantas páginas não o têm.
        result = subprocess.run([tool, handle.name, "--sem-ocr"], capture_output=True, timeout=120, check=False)
        if result.returncode != 0:
            return None
        marker = re.match(rb"%%PAGINAS \d+ \d+ (\d+)\n", result.stdout)
        empty = int(marker.group(1)) if marker else 0
        if empty and os.environ.get("LEIS_PORTUGAL_OCR") != "0":
            timeout = OCR_BASE + OCR_PER_PAGE * empty
            for _attempt in range(OCR_ATTEMPTS):
                try:
                    result = subprocess.run([tool, handle.name], capture_output=True, timeout=timeout, check=False)
                    break
                except subprocess.TimeoutExpired:
                    continue
            else:
                raise OcrTimeout(f"o OCR de {empty} páginas não acabou em {timeout} s ({OCR_ATTEMPTS} tentativas)")
    if result.returncode != 0:
        return None
    return result.stdout.decode("utf-8", "replace")


def extractor_available() -> bool:
    try:
        import pypdf  # type: ignore[import-not-found]  # noqa: F401
    except ImportError:
        tool = os.environ.get("LEIS_PORTUGAL_PDFTEXT")
        return bool(tool and os.access(tool, os.X_OK))
    return True


@dataclass(frozen=True)
class PdfText:
    text: str
    # Contagens do utilitário PDFKit/Vision (1.ª linha); o pypdf não as dá.
    pages: int | None = None
    ocr_pages: int = 0
    empty_pages: int = 0


def extract(content: bytes, *, pages_filter: Callable[[list[str]], list[str]] | None = None) -> PdfText | None:
    """O texto do PDF, limpo, ou None se não houver extrator ou o PDF não tiver texto
    (digitalização sem OCR). `pages_filter` recebe o texto de cada página (separadas por \\f)
    antes da limpeza, para uma fonte tirar cabeçalhos e números de página."""
    raw = _with_pypdf(content)
    if raw is None:
        raw = _with_pdfkit(content)
    if raw is None:
        return None
    pages, ocr_pages, empty_pages = None, 0, 0
    marker = re.match(r"%%PAGINAS (\d+) (\d+) (\d+)\n", raw)
    if marker:
        pages, ocr_pages, empty_pages = (int(value) for value in marker.groups())
        raw = raw[marker.end() :]
    if pages_filter is not None:
        raw = "\f".join(pages_filter(raw.split("\f")))
    text = clean_pdf_text(raw)
    if len(re.sub(r"\W", "", text)) < 40:
        return None
    return PdfText(text=text, pages=pages, ocr_pages=ocr_pages, empty_pages=empty_pages)


def pdf_text(content: bytes) -> str | None:
    extracted = extract(content)
    return extracted.text if extracted else None


def clean_pdf_text(raw: str) -> str:
    """Normaliza o texto extraído: sem quebras de página, espaços nem linhas vazias repetidas."""
    lines = [re.sub(r"[ \t ]+", " ", line).strip() for line in raw.replace("\f", "\n").splitlines()]
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()
