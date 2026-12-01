"""Iniciativas legislativas dos dados abertos da Assembleia da República."""

from __future__ import annotations

import io
import json
import zipfile
from pathlib import Path

import yaml

from conftest import record_dict
from leis_portugal.infrastructure.markdown import render_markdown
from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.decisions import ParlamentoIngestion
from leis_portugal.services.validation import validate_repository
from leis_portugal.sources import parlamento
from leis_portugal.sources.content import SourceContent
from leis_portugal.sources.decisions import sha256


FOLDER_PAGE = """
<a title="Pasta XVI Legislatura" class="x" href="/Cidadania/Paginas/DAIniciativas.aspx?t=1&amp;Path=abc%2fdef">XVI</a>
<a title="Pasta Constituinte" class="x" href="/Cidadania/Paginas/DAIniciativas.aspx?t=2&amp;Path=zzz">Constituinte</a>
"""
FILES_PAGE = """
<a href="https://app.parlamento.pt/webutils/docs/doc.xml?path=AAA&amp;fich=IniciativasXVI.xml&amp;Inline=true">xml</a>
<a href="https://app.parlamento.pt/webutils/docs/doc.txt?path=BBB&amp;fich=IniciativasXVI_json.txt&amp;Inline=true">json</a>
"""

INITIATIVE = {
    "IniId": "130001",
    "IniNr": "12",
    "IniLeg": "XVI",
    "IniSel": "1",
    "IniDescTipo": "Proposta de Lei",
    "IniTitulo": "Altera o regime do arrendamento urbano.",
    "IniAutorOutros": {"nome": "Governo", "sigla": "V"},
    "IniAutorDeputados": None,
    "IniAutorGruposParlamentares": None,
    "IniLinkTexto": "https://app.parlamento.pt/webutils/docs/doc.docx?path=CCC&fich=ppl12.docx",
    "IniEventos": [
        {
            "DataFase": "2024-05-02", "Fase": "Entrada",
            "PublicacaoFase": [{"pubTipo": "DAR II série A", "pubNr": "30", "pubdt": "2024-05-03", "pag": ["2-10"], "URLDiario": "https://debates.parlamento.pt/x"}],
        },
        {
            "DataFase": "2024-06-07", "Fase": "Votação na generalidade",
            "Votacao": [{"resultado": "Aprovado", "detalhe": "A Favor: <I>PSD</I>, <I> CDS-PP</I><BR>Contra:<I>PCP</I>", "unanime": None}],
        },
        {
            "DataFase": "2024-05-10", "Fase": "Baixa comissão distribuição inicial generalidade",
            "Comissao": [{
                "Nome": "Comissão de Economia", "Competente": "S",
                "Relatores": [{"nome": "Ana Silva", "gp": "PS"}],
                "Votacao": [{"resultado": "Aprovado", "detalhe": None, "unanime": "unanime"}],
                "Audicoes": [{"nome": "Cidadão Convidado"}],
            }],
            "Intervencoesdebates": [{"oradores": [{
                "deputadosOradores": [{"nome": "Rui Costa", "GP": "IL"}],
                "membrosGoverno": {"nome": "Maria Lopes", "cargo": "MINISTRA DA HABITAÇÃO"},
                "convidados": {"nome": "Pessoa Convidada"},
                "publicacao": [],
            }]}],
        },
        {"DataFase": "2024-07-20", "Fase": "Lei (Publicação DR)", "TextosAprovados": "900"},
    ],
}
OTHER = {
    "IniId": "130002", "IniNr": "3", "IniLeg": "XVI", "IniDescTipo": "Projeto de Resolução",
    "IniTitulo": "Recomenda ao Governo...", "IniAutorGruposParlamentares": [{"GP": "PS"}],
    "IniAutorDeputados": [{"nome": "Ana Silva", "GP": "PS"}], "IniEventos": [{"DataFase": "2024-04-01", "Fase": "Entrada"}],
}
DIPLOMAS = [{"Id": "900", "Tipo": "Lei", "Numero": "15", "AnoCivil": "2024", "Titulo": "Altera o regime...",
             "Publicacao": [{"pubTipo": "DR I série", "pubNr": "140", "pubdt": "2024-07-20", "URLDiario": "http://data.dre.pt/eli/diario/1/140/2024/0/pt/html"}]}]


def docx(*paragraphs: str) -> bytes:
    body = "".join(f"<w:p><w:r><w:t>{text}</w:t></w:r></w:p>" for text in paragraphs)
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
        f"<w:body>{body}<w:tbl><w:tr><w:tc><w:p><w:r><w:t>Célula</w:t></w:r></w:p></w:tc></w:tr></w:tbl></w:body></w:document>"
    )
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("word/document.xml", xml)
    return buffer.getvalue()


def test_folders_and_files_are_read_by_name():
    folders = parlamento.parse_folders(FOLDER_PAGE)
    assert folders["XVI Legislatura"] == "https://www.parlamento.pt/Cidadania/Paginas/DAIniciativas.aspx?t=1&Path=abc%2fdef"
    assert [parlamento.legislature_of(name) for name in folders] == ["XVI", None]
    files = parlamento.parse_files(FILES_PAGE)
    assert files["IniciativasXVI_json.txt"].endswith("path=BBB&fich=IniciativasXVI_json.txt&Inline=true")


def test_docx_text_keeps_paragraphs_and_tables():
    assert parlamento.docx_text(docx("Exposição de motivos", "Artigo 1.º")) == "Exposição de motivos\n\nArtigo 1.º\n\nCélula"
    assert parlamento.docx_text(b"PK nada") is None


def test_votes_are_plain_text():
    assert parlamento._plain("A Favor: <I>PS</I>, <I> PSD</I><BR>Contra:<I>PCP</I>") == "A Favor: PS, PSD; Contra:PCP"


def _initiative(raw=INITIATIVE) -> parlamento.Initiative:
    return parlamento.Initiative(raw, "https://app.parlamento.pt/webutils/docs/doc.txt?path=BBB&fich=IniciativasXVI_json.txt", "a" * 64, parlamento.parse_diplomas(DIPLOMAS))


def test_document_has_procedure_text_and_the_law_it_originated():
    content = docx("Exposição de motivos", "Artigo 1.º Objeto")
    text = SourceContent(url=INITIATIVE["IniLinkTexto"], content=content, media_type="application/octet-stream", sha256=sha256(content))
    document = parlamento.to_document(_initiative(), text, acervo_ids={"pt:numero:lei:15/2024": "pt:dre:777:por"})
    record = document.record
    assert (record.id, record.title, record.official_number, record.official_date) == (
        "pt:ar:iniciativa:130001", "Proposta de Lei n.º 12/XVI", "12/XVI", "2024-05-02",
    )
    assert record.proposing_entity == "Governo"
    assert [(item.type, item.target) for item in record.relationships] == [("originated", "pt:dre:777:por")]
    body = document.body
    assert "## Diploma publicado\n\n- Lei n.º 15/2024 — [DR I série n.º 140, 2024-07-20]" in body
    assert "  - Votação: Aprovado. A Favor: PSD, CDS-PP; Contra:PCP" in body
    assert "    - Relator: Ana Silva (PS)" in body
    assert "  - Intervenção: Rui Costa (IL), Maria Lopes (Ministra da habitação)" in body
    assert "Exposição de motivos\n\nArtigo 1.º Objeto" in body
    # Os convidados (audições e debates) não entram.
    assert "Convidad" not in body
    assert record.integrity.source_sha256 == sha256(content)


def test_document_without_text_link_keeps_the_procedure():
    document = parlamento.to_document(_initiative(OTHER), None)
    assert "Os dados abertos da AR não têm ligação ao texto desta iniciativa." in document.body
    assert document.record.proposing_entity == "PS"
    assert document.record.relationships == []
    assert document.warnings == []


def test_diploma_number_keeps_the_letter():
    [diploma] = parlamento.parse_diplomas([{"Id": "1", "Tipo": "Lei", "Numero": "45", "Numero2": "A", "AnoCivil": "2024"}]).values()
    assert (diploma.label, diploma.numbered_target) == ("Lei n.º 45-A/2024", "pt:numero:lei:45-A/2024")


def test_acervo_path_of_a_law_with_a_letter(tmp_path: Path):
    path = tmp_path / "portugal" / "leis" / "2024" / "lei-45-a-2024.md"
    path.parent.mkdir(parents=True)
    path.write_text("x", encoding="utf-8")
    (path.parent / "lei-45-2024.md").write_text("x", encoding="utf-8")
    diploma = parlamento.Diploma(id="1", kind="Lei", number="45-A", year="2024", title=None)
    assert parlamento.acervo_diploma_path(tmp_path, diploma) == path


def test_unknown_law_is_linked_by_number():
    document = parlamento.to_document(_initiative(), None)
    assert [item.target for item in document.record.relationships] == ["pt:numero:lei:15/2024"]


class FakeClient:
    def __init__(self) -> None:
        self.texts: list[str] = []

    def diplomas(self, legislature):
        content = json.dumps(DIPLOMAS).encode()
        return SourceContent(url="https://app.parlamento.pt/d", content=content, media_type="application/json", sha256=sha256(content))

    def initiatives(self, legislature):
        content = json.dumps([OTHER, INITIATIVE]).encode()
        return SourceContent(
            url="https://app.parlamento.pt/webutils/docs/doc.txt?path=BBB&fich=IniciativasXVI_json.txt",
            content=content, media_type="application/json", sha256=sha256(content),
        )

    def text(self, initiative):
        if not initiative.text_url:
            return None
        self.texts.append(initiative.id)
        content = docx("Texto da proposta")
        return SourceContent(url=initiative.text_url, content=content, media_type="application/octet-stream", sha256=sha256(content))


def test_ingestion_writes_valid_records_linked_to_the_law_and_resumes(repo_root: Path):
    law = repo_root / "data" / "portugal" / "leis" / "2024" / "lei-15-2024.md"
    law.parent.mkdir(parents=True)
    law.write_text(render_markdown(record_dict("pt:dre:777:por", document_type="lei", official_number="15/2024"), "Texto"), encoding="utf-8")
    client = FakeClient()
    acervo = Acervo(repo_root)
    summary = ParlamentoIngestion(acervo, client_factory=lambda: client).ingest(
        legislatures=["XVI"], types=["Proposta de Lei", "Projeto de Lei"]
    )
    [result] = summary.results
    assert acervo.relative(result.path) == "data/parlamento/iniciativas/xvi/propostas-de-lei/proposta-de-lei-12-xvi.md"
    metadata = yaml.safe_load(result.path.read_text(encoding="utf-8").split("---\n")[1])
    assert metadata["relationships"][0]["target"] == "pt:dre:777:por"
    assert metadata["source"]["id"] == "parlamento"
    assert validate_repository(acervo) == []

    again = ParlamentoIngestion(Acervo(repo_root), client_factory=lambda: client).ingest(legislatures=["XVI"], types=None)
    assert (again.skipped, len(again.results), client.texts) == (1, 1, ["130001"])
    assert (repo_root / "data/parlamento/iniciativas/xvi/projetos-de-resolucao/projeto-de-resolucao-3-xvi.md").exists()


def test_page_headers_and_page_numbers_are_removed():
    head = "PRESIDÊNCIA DO CONSELHO DE MINISTROS\nProposta de Lei n.º 30/XVI/1.ª\n"
    pages = [
        head + "Exposição de Motivos\nO Governo apresenta à 1",
        head + "Assembleia da República a seguinte proposta:\nArtigo 1.º\nObjeto 2",
        head + "Artigo 2.º\nNos termos do n.º 3",
        head + "Artigo 3.º\nVer a PRESIDÊNCIA DO CONSELHO DE MINISTROS\n4",
    ]
    assert parlamento.strip_page_furniture(pages) == [
        "Exposição de Motivos\nO Governo apresenta à",
        "Assembleia da República a seguinte proposta:\nArtigo 1.º\nObjeto",
        "Artigo 2.º\nNos termos do n.º 3",
        "Artigo 3.º\nVer a PRESIDÊNCIA DO CONSELHO DE MINISTROS",
    ]


NUMBERING = (
    '<w:numbering xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
    '<w:abstractNum w:abstractNumId="0">'
    '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1 - "/></w:lvl>'
    '<w:lvl w:ilvl="1"><w:start w:val="1"/><w:numFmt w:val="lowerLetter"/><w:lvlText w:val="%2)"/></w:lvl>'
    "</w:abstractNum>"
    '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>'
    '<w:num w:numId="2"><w:abstractNumId w:val="0"/></w:num>'
    "</w:numbering>"
)


def _numbered(text: str, num_id: str, level: str = "0") -> str:
    return (
        f'<w:p><w:pPr><w:numPr><w:ilvl w:val="{level}"/><w:numId w:val="{num_id}"/></w:numPr></w:pPr>'
        f"<w:r><w:t>{text}</w:t></w:r></w:p>"
    )


def test_docx_text_writes_the_automatic_word_numbering():
    body = (
        "<w:p><w:r><w:t>Artigo 1.º</w:t></w:r></w:p>"
        + _numbered("Primeiro número:", "1") + _numbered("alínea", "1", "1") + _numbered("outra alínea", "1", "1")
        + _numbered("Segundo número.", "1")
        + "<w:p><w:r><w:t>Artigo 2.º</w:t></w:r></w:p>"
        + _numbered("Recomeça.", "2")
    )
    xml = (
        '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006">'
        f"<w:body>{body}<mc:AlternateContent><mc:Fallback><w:p><w:r><w:t>Repetido</w:t></w:r></w:p></mc:Fallback>"
        "</mc:AlternateContent></w:body></w:document>"
    )
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr("word/document.xml", xml)
        archive.writestr("word/numbering.xml", NUMBERING)
    assert parlamento.docx_text(buffer.getvalue()).split("\n\n") == [
        "Artigo 1.º", "1 - Primeiro número:", "a) alínea", "b) outra alínea", "2 - Segundo número.", "Artigo 2.º", "1 - Recomeça.",
    ]


def test_the_original_document_is_asked_instead_of_the_pdf_conversion():
    base = "https://app.parlamento.pt/webutils/docs/doc.pdf?path=AB12&fich="
    assert parlamento.original_url(base + "x.docx&Inline=true") == "https://app.parlamento.pt/webutils/docs/doc.docx?path=AB12&fich=x.docx&Inline=true"
    assert parlamento.original_url(base + "x.doc&Inline=true", word_reader=True).startswith("https://app.parlamento.pt/webutils/docs/doc.doc?")
    assert parlamento.original_url(base + "x.doc&Inline=true", word_reader=False) is None
    assert parlamento.original_url(base + "x.pdf&Inline=true") is None


class BrokenTextClient(FakeClient):
    def text(self, initiative):
        if not initiative.text_url:
            return None
        self.texts.append(initiative.id)
        return SourceContent(url=initiative.text_url, content=b"<html>erro</html>", media_type="text/html", sha256=sha256(b"x"))


def test_initiatives_without_text_can_be_collected_again(repo_root: Path):
    from leis_portugal.services.decisions import ids_without_text

    acervo = Acervo(repo_root)
    ParlamentoIngestion(acervo, client_factory=BrokenTextClient).ingest(legislatures=["XVI"], types=None)
    only = ids_without_text(repo_root / "data" / "parlamento")
    assert only == {"pt:ar:iniciativa:130001"}
    client = FakeClient()
    summary = ParlamentoIngestion(Acervo(repo_root), client_factory=lambda: client, only=only).ingest(legislatures=["XVI"], types=None)
    assert (len(summary.results), client.texts) == (1, ["130001"])
    assert ids_without_text(repo_root / "data" / "parlamento") == set()


def test_doc_text_drops_link_field_instructions(monkeypatch):
    raw = (
        'Contacto:  HYPERLINK "mailto:gab@ar.parlamento.pt" gab@ar.parlamento.pt seguinte\n'
        'a escolha de  HYPERLINK "https://exemplo.pt/x" \\h leite\n'
        'ver  HYPERLINK \\l "_ftn1" [1]\n'
        "Quadro 1 \\* MERGEFORMAT fim\n"
        "na  HYPERLINK http://freguesia.de freguesia de Samora"
    )
    monkeypatch.setattr(parlamento, "word_text", lambda _content: raw)
    assert parlamento.doc_text(b"x") == (
        "Contacto: gab@ar.parlamento.pt\nseguinte\na escolha de leite\nver [1]\nQuadro 1 fim\nna freguesia de Samora"
    )


def test_numbering_fields_are_detected():
    assert parlamento.NUMBER_FIELD.search("Artigo  AUTONUMLGL  \\* Arabic º")
    assert parlamento.NUMBER_FIELD.search("Quadro SEQ Quadro \\* ARABIC")
    assert not parlamento.NUMBER_FIELD.search("Artigo 1.º — consequência")


def test_laws_before_2000_have_two_digit_years_in_the_acervo(tmp_path: Path):
    path = tmp_path / "portugal" / "leis" / "1999" / "lei-165-99.md"
    path.parent.mkdir(parents=True)
    path.write_text("x", encoding="utf-8")
    diploma = parlamento.Diploma(id="1", kind="Lei", number="165", year="1999", title=None)
    assert parlamento.acervo_diploma_path(tmp_path, diploma) == path
    assert parlamento.numbered_target_path(tmp_path, "pt:numero:lei:165/1999") == path


def test_relink_replaces_numbered_targets_and_keeps_one_relation(repo_root: Path):
    acervo = Acervo(repo_root)
    ParlamentoIngestion(acervo, client_factory=FakeClient).ingest(legislatures=["XVI"], types=["Proposta de Lei"])
    record_path = repo_root / "data/parlamento/iniciativas/xvi/propostas-de-lei/proposta-de-lei-12-xvi.md"
    assert yaml.safe_load(record_path.read_text(encoding="utf-8").split("---\n")[1])["relationships"][0]["target"] == "pt:numero:lei:15/2024"

    law = repo_root / "data" / "portugal" / "leis" / "2024" / "lei-15-2024.md"
    law.parent.mkdir(parents=True)
    law.write_text(render_markdown(record_dict("pt:dre:777:por", document_type="lei", official_number="15/2024"), "Texto"), encoding="utf-8")
    assert ParlamentoIngestion(Acervo(repo_root), client_factory=FakeClient).relink() == (1, 1)
    metadata = yaml.safe_load(record_path.read_text(encoding="utf-8").split("---\n")[1])
    assert [item["target"] for item in metadata["relationships"]] == ["pt:dre:777:por"]

    # Recolhida de novo, a iniciativa fica com uma só ligação (a antiga não se junta à nova).
    ParlamentoIngestion(Acervo(repo_root), client_factory=FakeClient, refresh=True).ingest(legislatures=["XVI"], types=["Proposta de Lei"])
    metadata = yaml.safe_load(record_path.read_text(encoding="utf-8").split("---\n")[1])
    assert [item["target"] for item in metadata["relationships"]] == ["pt:dre:777:por"]


def test_garbled_textutil_output_is_detected():
    assert parlamento.garbled("texto " * 50 + "\x00\x01" * 40)
    assert parlamento.garbled("Artigo 1.º " + "ˇ" * 500)
    assert not parlamento.garbled("Artigo 1.º\tObjeto\n" * 100)
