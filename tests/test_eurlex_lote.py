"""Recolha em lote dos atos da UE em falta: lista, descarga em bruto e releitura sem rede."""

from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path

import pytest

from leis_portugal.cli import main
from leis_portugal.errors import FetchError, MetadataError
from leis_portugal.services import eurlex_lote
from leis_portugal.sources.content import SourceContent
from leis_portugal.sources.eurlex.batch import BatchCellarClient, pack, unpack
from leis_portugal.sources.eurlex.client import CellarClient, Expression


HTML = b"<html><body><p>REGULAMENTO (CEE) N 1/73 DA COMISSAO</p><p>Artigo 1</p><p>Texto do ato.</p></body></html>"
LOST = b"<html><body><p>REGULAMENTO (CEE) N 2/73</p><p>&gt;POSI\xc3\x87\xc3\x83O NUMA TABELA&gt;</p></body></html>"

# CELEX -> (vigência, {língua: formatos}, HTML)
ACTS = {
    "31973R0001": ("0", {"POR": ["html", "pdfa1b"], "ENG": ["html"]}, HTML),
    "31973R0002": ("0", {"POR": ["html", "pdfa1b"]}, LOST),
    "31973R0003": (None, {"POR": ["print"], "ENG": ["pdfa1b"]}, HTML),
    "31973R0004": (None, {"FRA": ["pdfa1b"]}, HTML),
}


class FakeBatch(BatchCellarClient):
    """O CELLAR simulado: responde às consultas em lote a partir de ACTS."""

    def __init__(self, *, broken: set[str] = frozenset()) -> None:
        super().__init__()
        self.broken = set(broken)
        self.asked: list[str] = []
        self.files: list[str] = []

    def sparql(self, query: str) -> list[dict[str, str]]:
        language = query.split("authority/language/")[1][:3] if "authority/language/" in query else None
        if "work_date_document" in query:
            self.asked.append(language or "atos")
            if '"1973-01-01"' not in query:
                return []
            if language is None:
                rows = [{"celex": celex, "date": "1973-01-15", **({"in_force": state} if state else {})} for celex, (state, _, _) in ACTS.items()]
                return [*rows, {"celex": "31973R0001R(01)", "date": "1973-01-15"}]
            return [{"celex": celex, "mtype": kind} for celex, (_, formats, _) in ACTS.items() for kind in formats.get(language, [])]
        wanted = [celex for celex in ACTS if f'"{celex}"' in query]
        if "expression_belongs_to_work" in query:
            return [
                {"act": celex, "expr": f"http://c/{celex}/{language}", "title": f"Regulamento {celex} de 15 de Janeiro de 1973 que altera",
                 "mtype": kind, "item": f"http://c/{celex}/{language}/{kind}/DOC_1"}
                for celex in wanted for kind in ACTS[celex][1].get(language, [])
            ]  # fmt: skip
        if "?field" in query:
            cdm = "http://publications.europa.eu/ontology/cdm#"
            rows = []
            for celex in wanted:
                values = {"resource_legal_year": "1973", "resource_legal_number_natural": str(int(celex[-4:])), "work_id_document": "celex:x"}
                if celex == "31973R0004":
                    values["resource_legal_comment_internal"] = "EPH"
                if ACTS[celex][0]:
                    values["resource_legal_in-force"] = ACTS[celex][0]
                rows += [{"act": celex, "work": f"http://c/{celex}", "field": cdm + key, "value": value} for key, value in values.items()]
                rows.append({"act": celex, "work": f"http://c/{celex}", "oj_date": "1973-01-16", "oj_number": "12"})
            return rows
        return []

    def fetch_text(self, expression):
        [url] = expression.text_items
        if url.split("/")[3] in self.broken:
            raise FetchError("HTTP 503")
        self.files.append(url)
        content = ACTS[url.split("/")[3]][2]
        return SourceContent(url=url, content=content, media_type="text/html", sha256=hashlib.sha256(content).hexdigest())

    def fetch_pdf(self, url: str):
        self.files.append(url)
        return SourceContent(url=url, content=b"%PDF", media_type="application/pdf", sha256="ab" * 32)


@pytest.fixture(autouse=True)
def _pdf(monkeypatch):
    monkeypatch.setattr(eurlex_lote, "_pdf_entry", lambda content: {"url": content.url, "sha256": content.sha256, "pages": []})


def _list(client: FakeBatch, present: set[str] = frozenset()):
    return eurlex_lote.list_missing(set(present), 1973, 1973, passes=1, client_factory=lambda: client)


def test_list_gives_language_format_and_status():
    client = FakeBatch()
    found = {item["celex"]: item for item in _list(client, {"31973R0002"})}
    # Fora: o que já está no acervo e a retificação (CELEX com sufixo).
    assert sorted(found) == ["31973R0001", "31973R0003", "31973R0004"]
    assert [found[celex]["lingua"] for celex in sorted(found)] == ["por", "eng", "fra"]
    assert [found[celex]["vigencia"] for celex in sorted(found)] == ["fora_de_vigor", "sem_indicacao", "sem_indicacao"]
    assert found["31973R0003"]["formatos"] == {"por": "sem_ficheiro", "eng": "pdf"}
    # O francês só se pergunta no trimestre em que falta algum ato em português e inglês.
    assert client.asked.count("POR") == 4 and client.asked.count("FRA") == 1


def test_a_failed_query_stops_the_list():
    class Down(FakeBatch):
        def sparql(self, query):
            raise FetchError("HTTP 503")

    with pytest.raises(FetchError):
        _list(Down())


def test_the_list_resumes_from_the_answers_already_saved(tmp_path):
    client = FakeBatch()
    options = {"passes": 1, "cache": tmp_path, "client_factory": lambda: client}
    first = eurlex_lote.list_missing(set(), 1973, 1973, **options)
    client.asked.clear()
    assert eurlex_lote.list_missing(set(), 1973, 1973, **options) == first
    assert client.asked == []


def test_download_prefers_portuguese_and_takes_the_pdf_when_the_html_lost_tables(tmp_path):
    client = FakeBatch()
    summary = eurlex_lote.download(_list(client), tmp_path, client_factory=lambda: client)
    assert (summary.done, summary.failures) == (4, [])
    assert summary.languages == {"por": 2, "eng": 1, "fra": 1}
    entries = {entry["celex"]: entry for entry, _ in eurlex_lote.replay(tmp_path)}
    assert entries["31973R0001"]["pdf"] is None
    assert entries["31973R0002"]["lost_content"] and entries["31973R0002"]["pdf"]["pages"] == []
    assert entries["31973R0004"]["pdf"]["url"].endswith("/FRA/pdfa1b/DOC_1")


def test_replay_converts_without_network_and_keeps_the_status(tmp_path):
    client = FakeBatch()
    eurlex_lote.download(_list(client), tmp_path, client_factory=lambda: client)
    records = {}
    for entry, source in eurlex_lote.replay(tmp_path):
        records[entry["celex"]] = source.collect(entry["celex"], language=entry["language"])
    first = records["31973R0001"].record
    assert first.legal_status == "not_in_force"
    assert (first.official_number, first.publication.reference) == ("1973/1", "JO L 12 de 16.1.1973")
    assert "Texto do ato." in records["31973R0001"].body
    # Marcado na fonte como de duração limitada: fora de vigor, com a nota que diz de onde vem.
    ephemeral = records["31973R0004"].record
    assert ephemeral.legal_status == "not_in_force" and "EPH" in ephemeral.notes[0]
    # Sem indicação na fonte não se inventa que deixou de vigorar.
    assert records["31973R0003"].record.legal_status == "unknown"
    assert records["31973R0003"].record.notes == []
    assert records["31973R0003"].record.id == "eu:celex:31973R0003:eng"
    with pytest.raises(MetadataError):
        source.client.sparql("SELECT")


def test_download_resumes_and_retries_only_the_failures(tmp_path):
    client = FakeBatch(broken={"31973R0001"})
    items = _list(client)
    summary = eurlex_lote.download(items, tmp_path, client_factory=lambda: client)
    assert (summary.done, [item["celex"] for item in summary.failures]) == (3, ["31973R0001"])
    assert len(list(eurlex_lote.replay(tmp_path))) == 3
    client.broken.clear()
    client.files.clear()
    summary = eurlex_lote.download(items, tmp_path, client_factory=lambda: client)
    assert (summary.done, summary.skipped, summary.failures) == (1, 3, [])
    assert client.files == ["http://c/31973R0001/POR/html/DOC_1"]


def test_download_pauses_when_most_of_a_group_fails(tmp_path):
    client = FakeBatch(broken={"31973R0001", "31973R0002"})
    items = [item for item in _list(client) if item["celex"] <= "31973R0002"]
    waits: list[float] = []
    summary = eurlex_lote.download(items, tmp_path, client_factory=lambda: client, sleep=waits.append)
    assert (len(summary.failures), waits) == (2, [180])


def test_an_answer_without_the_listed_language_is_a_failure(tmp_path):
    """A fonte às vezes responde incompleto: não se troca o português pelo inglês por causa disso."""
    client = FakeBatch()
    items = [{**item, "lingua": "por"} for item in _list(client) if item["celex"] == "31973R0003"]
    summary = eurlex_lote.download(items, tmp_path, client_factory=lambda: client)
    assert summary.done == 0 and "A lista dá por" in summary.failures[0]["error"]


def test_pdf_lines_keep_the_position_of_each_line():
    boxes = '''<page width="595.32" height="842.04"><flow><block xMin="1" yMin="1" xMax="2" yMax="2">
<line xMin="50.4" yMin="100.2" xMax="280.0" yMax="110.0"><word xMin="50.4" yMin="1" xMax="2" yMax="2">Artigo</word>
<word xMin="1" yMin="1" xMax="2" yMax="2">1&amp;2</word></line></block></flow></page>
<page width="595" height="842"></page>'''
    assert eurlex_lote.pdf_lines(boxes) == [
        {"width": 595, "height": 842, "lines": [[50, 100, 280, 110, "Artigo 1&2"]]},
        {"width": 595, "height": 842, "lines": []},
    ]


def test_groups_do_not_mix_years():
    items = [{"celex": f"3{year}R{number:04}", "ano": year} for year in (1973, 1974) for number in range(1, 4)]
    assert [[item["celex"][1:5] for item in group] for group in eurlex_lote.groups_of(items, size=2)] == [["1973"] * 2, ["1973"], ["1974"] * 2, ["1974"]]


def test_pack_keeps_the_bytes():
    for body in ("ção".encode(), "ção".encode("latin-1")):
        content = SourceContent(url="u", content=body, media_type="text/html", sha256="x")
        assert unpack(json.loads(json.dumps(pack(content)))) == content


def test_quarters_cover_the_year():
    assert eurlex_lote.quarters(1973, 1973)[0] == (date(1973, 1, 1), date(1973, 3, 31))
    assert eurlex_lote.quarters(1973, 1974)[-1] == (date(1974, 10, 1), date(1974, 12, 31))


def test_cli_lists_and_downloads_outside_the_repository(repo_root: Path, tmp_path, monkeypatch, capsys):
    client = FakeBatch()
    listing, downloading = eurlex_lote.list_missing, eurlex_lote.download
    monkeypatch.setattr(eurlex_lote, "list_missing", lambda *args, **options: listing(*args, client_factory=lambda: client, **options))
    monkeypatch.setattr(eurlex_lote, "download", lambda *args, **options: downloading(*args, client_factory=lambda: client, **options))
    target = tmp_path / "fora" / "lista.jsonl"
    root = ["--root", str(repo_root), "collect"]
    assert main([*root, "eurlex-lista", "--saida", str(target), "--de", "1973", "--ate", "1973"]) == 0
    assert len(target.read_text(encoding="utf-8").splitlines()) == 4
    assert main([*root, "eurlex-lote", "--lista", str(target), "--destino", str(repo_root / "bruto")]) == 2
    assert main([*root, "eurlex-lote", "--lista", str(target), "--destino", str(tmp_path / "fora" / "bruto")]) == 0
    assert "Descarregados: 4 (eng: 1, fra: 1, por: 2)" in capsys.readouterr().out


def test_images_beside_the_text_are_skipped_and_counted():
    class Response:
        def __init__(self, url: str, kind: str) -> None:
            self.url, self.content, self.headers = url, HTML if kind == "text/html" else b"\xff\xd8", {"Content-Type": kind}

    class Http:
        def __init__(self, *kinds: str) -> None:
            self.kinds = iter(kinds)

        def get(self, url: str, **_: object) -> Response:
            return Response(url, next(self.kinds))

    expression = Expression(uri="http://c/x", title="t", short_title=None, last_modified=None, text_items=["http://c/1", "http://c/2"], pdf_url=None)
    content = CellarClient(Http("text/html", "image/jpeg")).fetch_text(expression)
    assert (content.content, content.skipped_images) == (HTML, 1)
    assert unpack(pack(content)) == content
    with pytest.raises(FetchError):
        CellarClient(Http("image/jpeg", "image/jpeg")).fetch_text(expression)


def test_only_the_chosen_portuguese_acts_missing_from_the_collection_are_stored(repo_root: Path, tmp_path, capsys):
    client = FakeBatch()
    eurlex_lote.download(_list(client), tmp_path / "bruto", client_factory=lambda: client)
    chosen = tmp_path / "celex.txt"
    chosen.write_text("31973R0001\n", encoding="utf-8")
    command = ["--root", str(repo_root), "collect", "eurlex-lote-gravar", "--origem", str(tmp_path / "bruto"), "--celex", str(chosen), "--workers", "1"]
    assert main(command) == 0
    [stored] = (repo_root / "data" / "european_union").rglob("*.md")
    text = stored.read_text(encoding="utf-8")
    assert "eu:celex:31973R0001:por" in text and "Texto do ato." in text
    # O que já está no acervo não se toca; um ato sem português ou por descarregar não entra.
    stored.write_text(text.replace("Texto do ato.", "Versão mais recente."), encoding="utf-8")
    chosen.write_text("31973R0001\n31973R0003\n31973R0099\n", encoding="utf-8")
    assert main(command) == 1
    assert "Gravados: 0; já existiam: 1; não descarregados: 1; falhas: 1" in capsys.readouterr().out
    assert "Versão mais recente." in stored.read_text(encoding="utf-8")
