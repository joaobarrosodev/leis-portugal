"""Catálogo do Jornal Oficial dos Açores e diplomas sem texto na fonte."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from conftest import record_dict
from leis_portugal.infrastructure.markdown import read_markdown_record, render_markdown
from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.dre import NO_TEXT_NOTE, DreIngestion
from leis_portugal.sources.dre.client import DreClient, DreEmptyRecord
from leis_portugal.sources.dre.mapper import regional_publication
from leis_portugal.sources.dre.source import DreSource
from test_dre_source import FakeSession, _fixture


AZORES_REF = "/dr/detalhe/declaracao-rectificacao/9-2020-137352194"
SOURCE = "JORNAL OFICIAL DOS AÇORES - 1.ª SÉRIE, Nº 101, de 2020-07-06, Pág. 2755 - 2757"


def _azores(**changes: Any) -> dict[str, Any]:
    detail = {
        "Id": "137352194",
        "Titulo": "Declaração de Rectificação n.º 9/2020 ",
        "Numero": "9/2020",
        "Resumo": "Retifica o Anexo da Portaria n.º 89/2020, de 30 de Junho (calendário venatório da ilha do Pico).",
        "Texto": "Declaração de Retificação n.º 9/2020 de 6 de julho de 2020\n\nNos termos do artigo 5.º...",
        "DataPublicacao": "2020-07-06",
        "DataAssinatura": "2020-07-02",
        "Vigencia": "NAO_VIGENTE",
        "URL_PDF": "https://files.diariodarepublica.pt/bases_especiais/legacor/2020/07/06/137352194.pdf",
        "TipoConteudo": "DiplomaLegacor",
        "LinkSitemap": AZORES_REF,
        "DiplomaLegacor": {"FonteRegional": SOURCE, "EntidadeEmitente_AJ": {"List": ["SECRETÁRIO REGIONAL ADJUNTO DA PRESIDÊNCIA"]}},
    }
    detail.update(changes)
    return detail


class CatalogueClient(DreClient):
    """Detalhes gravados por caminho; o resto vem da FakeSession (DL 202/2026)."""

    def __init__(self, details: dict[str, dict[str, Any]]) -> None:
        super().__init__(FakeSession())
        self.details = details

    def published_detail(self, ref: str) -> dict[str, Any]:
        return self.details[ref] if ref in self.details else super().published_detail(ref)


def _service(acervo: Acervo, details: dict[str, dict[str, Any]]) -> DreIngestion:
    return DreIngestion(acervo, source_factory=lambda: DreSource(acervo.types, CatalogueClient(details)))


def test_regional_publication_reference():
    assert regional_publication(SOURCE) == {
        "territory": "acores", "series": "I", "number": "101", "pages": "2755-2757", "reference": SOURCE,
    }
    assert regional_publication("JORNAL OFICIAL DOS AÇORES - 2.ª SÉRIE, Nº 7, de 1981-03-10, Pág. 43")["series"] == "II"


def test_azores_catalogue_is_a_regional_record(repo_root: Path):
    acervo = Acervo(repo_root)
    summary = _service(acervo, {AZORES_REF: _azores()}).ingest_many([AZORES_REF])
    assert not summary.failures and not summary.skipped
    path = summary.documents[0].path
    assert acervo.relative(path) == "data/regional/acores/declaracoes-retificacao/2020/declaracao-retificacao-9-2020.md"
    metadata, body = read_markdown_record(path)
    assert (metadata["jurisdiction"], metadata["territory"]) == ("regional", "acores")
    assert metadata["publication"]["gazette"] == "Jornal Oficial dos Açores"
    assert (metadata["publication"]["series"], metadata["publication"]["number"], metadata["publication"]["pages"]) == ("I", "101", "2755-2757")
    assert metadata["issuing_authority"] == ["SECRETÁRIO REGIONAL ADJUNTO DA PRESIDÊNCIA"]
    assert metadata["summary"].startswith("Retifica o Anexo da Portaria n.º 89/2020")
    assert metadata["legal_status"] == "not_in_force"
    assert metadata["version"]["label"] == "Texto publicado no Jornal Oficial dos Açores"
    assert "Nos termos do artigo 5.º" in body


def test_without_text_a_new_record_keeps_the_metadata(repo_root: Path):
    acervo = Acervo(repo_root)
    detail = _azores(Texto="", URL_PDF="")
    summary = _service(acervo, {AZORES_REF: detail}).ingest_many([AZORES_REF])
    assert [failure["motivo"] for failure in summary.failures] == ["sem_texto_na_fonte"]
    metadata, body = read_markdown_record(summary.documents[0].path)
    assert metadata["title"] == "Declaração de Rectificação n.º 9/2020"
    assert metadata["notes"][-1].startswith("Fonte sem texto: o DRE não tem texto eletrónico nem PDF deste diploma; o registo tem só os metadados")
    assert "só os metadados" in body
    assert metadata["integrity"]["source_sha256_scope"] == "official_source_content_bytes"


def test_without_text_an_existing_record_keeps_its_text(repo_root: Path):
    path = repo_root / "data" / "regional" / "acores" / "declaracoes-retificacao" / "2020" / "declaracao-retificacao-9-2020.md"
    path.parent.mkdir(parents=True)
    record = record_dict("pt:dre:137352194:por", identifiers={"dre": "137352194", "internal": "pt:dre:137352194:por"})
    path.write_text(render_markdown(record, "# Texto que já existia"), encoding="utf-8")
    acervo = Acervo(repo_root)
    summary = _service(acervo, {AZORES_REF: _azores(Texto="", URL_PDF="")}).ingest_many([AZORES_REF])
    assert summary.documents == [] and len(summary.failures) == 1
    metadata, body = read_markdown_record(path)
    assert body.strip() == "# Texto que já existia"
    assert metadata["notes"][-1].startswith(f"Fonte sem texto: {NO_TEXT_NOTE}")


def test_published_detail_without_text_by_date(repo_root: Path):
    # Também na recolha por datas: um diploma do DR sem texto entra só com os metadados.
    acervo = Acervo(repo_root)
    detail = {**_fixture("detail_decreto_lei.json"), "TextoFormatado": "", "Texto": "", "URL_PDF": ""}
    service = DreIngestion(acervo, DreSource(acervo.types, CatalogueClient({"/dr/detalhe/decreto-lei/202-2026-1183482554": detail})))
    summary = service.ingest_dates(*[__import__("datetime").date(2026, 10, 20)] * 2)
    assert [failure["motivo"] for failure in summary.failures] == ["sem_texto_na_fonte"]
    assert acervo.relative(summary.documents[0].path) == "data/portugal/decretos-leis/2026/decreto-lei-202-2026.md"


def test_cli_ref_without_text_keeps_the_metadata_like_the_other_collections(repo_root: Path, monkeypatch, capsys):
    """`collect dre --ref` de um diploma sem texto nem PDF (o Regimento n.º 1/2010, a 30/11/2026) dava erro."""
    from leis_portugal.cli import main

    details = {AZORES_REF: _azores(Texto="", URL_PDF="")}
    monkeypatch.setattr("leis_portugal.cli.collect.DreIngestion", lambda acervo, **options: _service(acervo, details))
    path = repo_root / "data" / "regional" / "acores" / "declaracoes-retificacao" / "2020" / "declaracao-retificacao-9-2020.md"

    assert main(["--root", str(repo_root), "collect", "dre", "--ref", AZORES_REF]) == 0
    assert "sem texto na fonte, só metadados: data/regional/acores/declaracoes-retificacao/2020/declaracao-retificacao-9-2020.md" in capsys.readouterr().out
    metadata, _ = read_markdown_record(path)
    assert metadata["notes"][-1].startswith("Fonte sem texto: o DRE não tem texto eletrónico nem PDF deste diploma; o registo tem só os metadados")

    # Segunda vez: o registo já existe e fica como está.
    before = path.read_text(encoding="utf-8")
    assert main(["--root", str(repo_root), "collect", "dre", "--ref", AZORES_REF]) == 0
    assert "sem texto na fonte, mantém-se o texto anterior: data/regional/acores/" in capsys.readouterr().out
    assert path.read_text(encoding="utf-8").split("---\n", 2)[2] == before.split("---\n", 2)[2]


LISTED_REF = "/dr/detalhe/decreto-presidente-republica/17-2021-158052097"
ISSUE_PDF = "https://files.diariodarepublica.pt/gratuitos/1s/2021/02/03600.pdf"
# A lista de 22/02/2021 como o DRE a dá (só os campos preenchidos e as sentinelas das datas).
LISTED_DAY = [
    {
        "Title": "Diário da República n.º 36/2021, de 22 de fevereiro de 2021",
        "Numero": "36",
        "DataPublicacao": "2021-02-22",
        "VersaoPDF": ISSUE_PDF,
        "LinkSitemap": "/dr/detalhe/diario-republica/36-2021-158052095",
        "DiplomaLegiList": {"List": [
            {
                "Emissor": "Presidência da República", "DataPublicacao": "2021-02-22", "DataAssinatura": "1900-01-01",
                "Numero": "17/2021", "DbId": "158052097", "Id": "", "Vigencia": "",
                "ConteudoTitle": "Decreto do Presidente da República n.º 17/2021 ",
                "Tipo": "Decreto do Presidente da República",
                "Sumario": "<p>É exonerada, sob proposta do Governo, a Embaixadora de Portugal em Maputo</p>",
                "LinkSitemap": LISTED_REF,
            },
        ]},
    },
    {"Title": "Suplemento do Diário da República n.º 36/2021", "Numero": "36", "DiplomaLegiList": {"List": []}},
]


class EmptyPageClient(DreClient):
    """A página do diploma vem vazia; a lista do dia tem-no."""

    def __init__(self, *, empty: bool = True) -> None:
        super().__init__(FakeSession())
        self.empty = empty

    def published_detail(self, ref: str) -> dict[str, Any]:
        if self.empty:
            raise DreEmptyRecord(f"published_detail devolveu um registo vazio para {ref}.")
        return super().published_detail(ref)

    def issues_by_date(self, iso_date: str) -> list[dict[str, Any]]:
        return LISTED_DAY if iso_date == "2021-02-22" else []


def _listed_cli(monkeypatch, client: DreClient) -> None:
    monkeypatch.setattr(
        "leis_portugal.cli.collect.DreIngestion",
        lambda acervo, **options: DreIngestion(acervo, source_factory=lambda: DreSource(acervo.types, client)),
    )


def test_cli_ref_with_an_empty_page_keeps_what_the_list_of_the_day_gives(repo_root: Path, monkeypatch, capsys):
    """Os Decretos do Presidente da República n.ºs 17, 19 e 20/2021: o DRE só os dá na lista do dia."""
    from leis_portugal.cli import main

    _listed_cli(monkeypatch, EmptyPageClient())
    relative = "data/portugal/decretos-presidente-republica/2021/decreto-presidente-republica-17-2021.md"

    # Sem --listed-on, a página vazia continua a ser um erro.
    assert main(["--root", str(repo_root), "collect", "dre", "--ref", LISTED_REF]) == 1
    assert "registo vazio" in capsys.readouterr().err
    assert not (repo_root / relative).exists()

    assert main(["--root", str(repo_root), "collect", "dre", "--ref", LISTED_REF, "--listed-on", "2021-02-22"]) == 0
    assert f"página vazia no DRE, só os dados da lista de 2021-02-22: {relative}" in capsys.readouterr().out
    metadata, body = read_markdown_record(repo_root / relative)
    assert metadata["id"] == "pt:dre:158052097:por"
    assert metadata["title"] == "Decreto do Presidente da República n.º 17/2021"
    assert metadata["summary"] == "É exonerada, sob proposta do Governo, a Embaixadora de Portugal em Maputo"
    assert (metadata["official_number"], metadata["official_date"], metadata["publication_date"]) == ("17/2021", None, "2021-02-22")
    assert metadata["issuing_authority"] == ["Presidência da República"]
    assert metadata["legal_status"] == "unknown"
    publication = metadata["publication"]
    assert publication["reference"] == "Diário da República n.º 36/2021, de 22 de fevereiro de 2021"
    assert (publication["gazette"], publication["number"], publication["series"]) == ("Diário da República", "36", "I")
    assert (publication["pages"], publication["pdf_url"]) == (None, ISSUE_PDF)
    assert metadata["identifiers"]["dre_path"] == LISTED_REF
    assert metadata["source"]["official_url"].endswith("/dr/detalhe/diario-republica/36-2021-158052095")
    assert metadata["notes"][-1].startswith("Fonte sem texto: a página deste diploma vem vazia no DRE; o registo tem só os dados da lista")
    assert "número completo" in metadata["derived_material"]["notes"]
    assert "só os dados da lista do dia (Diário da República n.º 36/2021, de 22 de fevereiro de 2021)" in body
    assert f"]({ISSUE_PDF})" in body

    # Segunda vez: o acervo já tem o diploma e o registo fica como está.
    before = (repo_root / relative).read_text(encoding="utf-8")
    assert main(["--root", str(repo_root), "collect", "dre", "--ref", LISTED_REF, "--listed-on", "2021-02-22"]) == 0
    assert f"página vazia no DRE, o acervo já tem o diploma: {relative}" in capsys.readouterr().out
    assert (repo_root / relative).read_text(encoding="utf-8") == before


def test_cli_listed_on_does_not_invent_a_record(repo_root: Path, monkeypatch, capsys):
    from leis_portugal.cli import main

    # O diploma não está na lista desse dia: erro, nada gravado.
    _listed_cli(monkeypatch, EmptyPageClient())
    assert main(["--root", str(repo_root), "collect", "dre", "--ref", LISTED_REF, "--listed-on", "2021-02-23"]) == 1
    assert "não está na lista do Diário da República de 2021-02-23" in capsys.readouterr().err
    assert not list((repo_root / "data").rglob("*17-2021*"))

    # --listed-on sem --ref não faz nada.
    assert main(["--root", str(repo_root), "collect", "dre", "--date", "2021-02-22", "--listed-on", "2021-02-22"]) == 1
    assert "--listed-on só se usa com --ref" in capsys.readouterr().err


def test_cli_listed_on_prefers_the_page_when_the_dre_has_it(repo_root: Path, monkeypatch, capsys):
    from leis_portugal.cli import main

    # Com a página do diploma a responder, grava-se o registo completo e a lista não se usa.
    _listed_cli(monkeypatch, EmptyPageClient(empty=False))
    ref = "/dr/detalhe/decreto-lei/202-2026-1183482554"
    assert main(["--root", str(repo_root), "collect", "dre", "--ref", ref, "--listed-on", "2021-02-22"]) == 0
    assert "página vazia" not in capsys.readouterr().out

