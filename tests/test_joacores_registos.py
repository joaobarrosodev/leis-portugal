"""O texto dos números completos do Jornal Oficial dos Açores posto nos registos sem texto."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from conftest import record_dict
from leis_portugal.domain.record import LegalRecord
from leis_portugal.infrastructure.repository import ISSUE_NOTE_PREFIX, ISSUE_WARNING, OCR_NOTE_PREFIX, OCR_WARNING, Acervo
from leis_portugal.services.joacores_registos import apply_entries, body_text, load_entries, paragraphs


GAP = "Sem texto e sem PDF no DRE; registo só com os metadados."
TEXT = """Portaria n.º 7/2004
de 12 de Fevereiro
Manda o Governo Regional, pelo Secretário Regional da Agricultura, o se-
guinte, que vale para todas as ilhas e para todos os concelhos da Região:
Artigo 1.º
Objecto
A presente portaria fixa os preços do leite na Região Autónoma dos Aço-
res e revoga a anterior, sem prejuízo dos contratos que já estejam feitos.
Artigo 2.º
Entra em vigor no dia seguinte ao da sua publicação no Jornal Oficial."""


def _record() -> LegalRecord:
    record = LegalRecord.from_dict(record_dict("pt:dre:900001:por", publication={"pdf_url": None}))
    record.notes = ["Fonte sem texto: o DRE não tem o texto nem o PDF."]
    record.validation.warnings = [GAP]
    return record


def _entry(record: LegalRecord, path: str, **changes: str) -> dict:
    base = {"id": record.id, "registo": path, "jornal": "I-2004-007-S0", "origem": "pdf", "texto": TEXT, "pdf_sha256": "b" * 64}
    return base | changes


def _saved(root: Path) -> tuple[Acervo, LegalRecord, Path]:
    repository, record = Acervo(root), _record()
    path = root / "data" / "ato.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    repository.write(record, f"# {record.title}\n\n> O DRE não tem o texto deste diploma nem o PDF.\n", path)
    return repository, record, path


def test_corpo_com_paragrafos_e_artigos():
    assert body_text(TEXT).split("\n\n") == [
        "Manda o Governo Regional, pelo Secretário Regional da Agricultura, o seguinte, que vale para todas as ilhas "
        "e para todos os concelhos da Região:",
        "###### Artigo 1.º — Objecto",
        "A presente portaria fixa os preços do leite na Região Autónoma dos Açores e revoga a anterior, sem prejuízo dos "
        "contratos que já estejam feitos.",
        "###### Artigo 2.º",
        "Entra em vigor no dia seguinte ao da sua publicação no Jornal Oficial.",
    ]


def test_artigos_citados_numa_alteracao_nao_sao_artigos_deste_ato():
    text = "Portaria n.º 1/2004\nArtigo 1.º\nPassa a ter a redacção:\n“Artigo 3.º\nTexto novo.\nArtigo 6.º\nOutro texto”.\nArtigo 2.º\nEntra em vigor hoje."
    assert [line for line in body_text(text).splitlines() if line.startswith("#")] == ["###### Artigo 1.º", "###### Artigo 2.º"]


def test_ordinal_lido_como_algarismo_so_no_ocr():
    text = "Portaria n.º 1/84\nArtigo 10\nPrimeiro ponto.\nArtigo 22\nSegundo ponto.\nArtigo 3º\nTerceiro ponto."
    assert [line[-3:] for line in body_text(text, ocr=True).splitlines() if line.startswith("#")] == ["1.º", "2.º", "3.º"]
    assert "Artigo 22.º" in body_text(text)


def test_linhas_de_um_quadro_ficam_separadas():
    assert paragraphs("Uma linha comprida que enche a coluna do jornal:\nIlha Total\nFaial 12\nPico 14") == [
        "Uma linha comprida que enche a coluna do jornal:",
        "Ilha Total",
        "Faial 12",
        "Pico 14",
    ]


def test_sinais_do_ocr_nao_viram_markdown():
    assert body_text("Portaria n.º 1/84\n# 12 <b>\n\n> 3 * 4") == "\\# 12 \\<b>\n\n\\> 3 \\* 4"


@pytest.mark.parametrize(
    ("origin", "prefix", "warning"),
    [("pdf", ISSUE_NOTE_PREFIX, ISSUE_WARNING), ("ocr", OCR_NOTE_PREFIX, OCR_WARNING), ("ocr2", OCR_NOTE_PREFIX, OCR_WARNING)],
)
def test_o_registo_diz_de_onde_vem_o_texto(repo_root: Path, origin: str, prefix: str, warning: str):
    repository, record, path = _saved(repo_root)
    entry = _entry(record, "data/ato.md", origem=origin)
    assert apply_entries(repository, [entry], today="2026-12-23") == {"gravados": 1}
    saved, body = repository.read(path)
    assert saved.publication.pdf_url == saved.source.content_url == "https://jo.azores.gov.pt/pdf/jornais/I-2004-007-S0.pdf"
    assert saved.integrity.source_sha256 == "b" * 64
    assert [note.startswith(prefix) for note in saved.notes] == [True]
    assert saved.validation.warnings == [warning]
    assert ("OCR" in body) == origin.startswith("ocr")
    assert apply_entries(repository, [entry], today="2026-12-24") == {"já tem texto": 1}


def test_so_mexe_no_registo_certo(repo_root: Path):
    repository, record, path = _saved(repo_root)
    before = path.read_text(encoding="utf-8")
    entries = [_entry(record, "data/ato.md", id="outro"), _entry(record, "data/nada.md")]
    assert apply_entries(repository, entries, today="2026-12-23") == {"id diferente": 1, "sem registo": 1}
    assert path.read_text(encoding="utf-8") == before


@pytest.mark.parametrize("origin", ["pdf", "ocr"])
def test_nova_recolha_do_dre_sem_texto_nao_o_apaga_e_com_texto_substitui(repo_root: Path, origin: str):
    repository, record, _ = _saved(repo_root)
    path = repository.save(record, "# T\n\n> O DRE não tem o texto.\n").path
    apply_entries(repository, [_entry(record, str(path.relative_to(repository.root)), origem=origin)], today="2026-12-23")
    repository.save(_record(), "# T\n\n> O DRE não tem o texto.\n")
    kept, body = repository.read(path)
    assert "fixa os preços do leite" in body
    assert not any(GAP in warning for warning in kept.validation.warnings)
    assert not any(note.startswith("Fonte sem texto") for note in kept.notes)
    full = _record()
    full.notes, full.validation.warnings = [], []
    repository.save(full, "# T\n\nTexto do próprio DRE.\n")
    replaced, body = repository.read(path)
    assert "Texto do próprio DRE." in body
    assert not any(note.startswith((ISSUE_NOTE_PREFIX, OCR_NOTE_PREFIX)) for note in replaced.notes)


def test_lista_mal_formada(tmp_path: Path):
    path = tmp_path / "lista.jsonl"
    path.write_text(json.dumps(_entry(_record(), "data/ato.md", jornal="../x")) + "\n", encoding="utf-8")
    with pytest.raises(ValueError, match="mal formada"):
        load_entries(path)
