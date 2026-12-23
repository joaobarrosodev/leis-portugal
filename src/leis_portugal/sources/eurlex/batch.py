"""Recolha do CELLAR em lote: os metadados de muitos atos por consulta, e a releitura sem rede.

Ato a ato, cada registo custa cinco ou mais consultas SPARQL. `BatchCellarClient` pede os mesmos
dados para um grupo de CELEX de cada vez. O que a fonte respondeu guarda-se em bruto, e o
`ReplayCellarClient` devolve-o pelas mesmas funções do `CellarClient`: a conversão para o acervo é a
da recolha normal (`EurLexSource.collect`) e pode repetir-se sem voltar à fonte.
"""

from __future__ import annotations

import base64
import threading
from collections.abc import Iterable
from datetime import date
from typing import Any

from leis_portugal.domain.identifiers import parse_celex
from leis_portugal.errors import MetadataError
from leis_portugal.sources.content import SourceContent
from leis_portugal.sources.eurlex.client import (
    EPHEMERAL,
    INCOMING_PREDICATES,
    OUTGOING_PREDICATES,
    CellarClient,
    Expression,
    GraphRelation,
    expression_from_rows,
    relations_from_rows,
    values_from_rows,
)
from leis_portugal.sources.eurlex.pdf import act_text, to_markdown


Rows = list[dict[str, str]]
_LANGUAGE = "http://publications.europa.eu/resource/authority/language/"


def _values(celex_list: Iterable[str]) -> str:
    return " ".join(f'"{celex}"^^xsd:string' for celex in celex_list)


def _by_celex(rows: Rows, celex_list: Iterable[str]) -> dict[str, Rows]:
    """As linhas de cada ato, sem a coluna que o identifica."""
    grouped: dict[str, Rows] = {celex: [] for celex in celex_list}
    for row in rows:
        owner = row.pop("act", None)
        if owner in grouped:
            grouped[owner].append(row)
    return grouped


class BatchCellarClient(CellarClient):
    """As consultas do `CellarClient`, para um grupo de CELEX de cada vez (recomendado: 50).

    As consultas SPARQL fazem-se uma a uma, mesmo com várias sessões: o serviço é partilhado por toda a
    gente e fica lento com muitas ao mesmo tempo. Só os ficheiros se pedem em paralelo."""

    _one_query = threading.Lock()

    def sparql(self, query: str) -> list[dict[str, str]]:
        with self._one_query:
            return super().sparql(query)

    # ------------------------------------------------------------------------- listas

    def list_acts(self, start: date, end: date) -> Rows:
        """CELEX do sector 3 com data do ato no intervalo, vigência e fim de validade."""
        return self.sparql(f"""
SELECT DISTINCT ?celex ?date ?in_force ?end_date WHERE {{
  {self._dated(start, end)}
  OPTIONAL {{ ?work cdm:resource_legal_in-force ?in_force }}
  OPTIONAL {{ ?work cdm:resource_legal_date_end-of-validity ?end_date }}
}}""")

    def list_formats(self, start: date, end: date, language: str) -> Rows:
        """CELEX com expressão nessa língua e os formatos dos ficheiros (`html`, `pdfa1b`, …)."""
        return self.sparql(f"""
SELECT DISTINCT ?celex ?mtype WHERE {{
  {self._dated(start, end)}
  ?expr cdm:expression_belongs_to_work ?work ;
        cdm:expression_uses_language <{_LANGUAGE}{language.upper()}> .
  OPTIONAL {{ ?manifestation cdm:manifestation_manifests_expression ?expr ; cdm:manifestation_type ?mtype }}
}}""")

    @staticmethod
    def _dated(start: date, end: date) -> str:
        return (
            f'?work cdm:work_date_document ?date . FILTER(?date >= "{start.isoformat()}"^^xsd:date && ?date <= "{end.isoformat()}"^^xsd:date) '
            '?work cdm:resource_legal_id_celex ?celex . FILTER(STRSTARTS(STR(?celex), "3"))'
        )

    # -------------------------------------------------------------------- metadados

    def expressions(self, celex_list: list[str], language: str) -> dict[str, Rows]:
        return _by_celex(
            self.sparql(f"""
SELECT ?act ?expr ?title ?short ?modified ?mtype ?item WHERE {{
  VALUES ?act {{ {_values(celex_list)} }}
  ?work cdm:resource_legal_id_celex ?act .
  ?expr cdm:expression_belongs_to_work ?work ;
        cdm:expression_uses_language <{_LANGUAGE}{language.upper()}> .
  OPTIONAL {{ ?expr cdm:expression_title ?title }}
  OPTIONAL {{ ?expr cdm:expression_title_short ?short }}
  OPTIONAL {{ ?expr cmr:lastModificationDate ?modified }}
  OPTIONAL {{ ?manifestation cdm:manifestation_manifests_expression ?expr ;
                             cdm:manifestation_type ?mtype .
             ?item cdm:item_belongs_to_manifestation ?manifestation . }}
}}"""),
            celex_list,
        )

    def works(self, celex_list: list[str]) -> dict[str, Rows]:
        """Uma linha por campo e valor: juntar tudo numa só linha multiplicava os autores pelas datas."""
        fields = {
            "eli": "cdm:resource_legal_eli",
            "signature_date": "cdm:resource_legal_date_signature",
            "entry_date": "cdm:resource_legal_date_entry-into-force",
            "end_date": "cdm:resource_legal_date_end-of-validity",
            "in_force": "cdm:resource_legal_in-force",
            "type_code": "cdm:resource_legal_type",
            "year": "cdm:resource_legal_year",
            "number": "cdm:resource_legal_number_natural",
            "published": "cdm:work_date_creation_legacy",
            "oj_act_number": "cdm:official-journal-act_number",
            "act_date": "cdm:official-journal-act_date_publication",
            "oj_id": "cdm:work_id_document",
            "author": "cdm:work_created_by_agent",
            "comment": "cdm:resource_legal_comment_internal",
        }
        names = {f"http://publications.europa.eu/ontology/cdm#{value.split(':', 1)[1]}": key for key, value in fields.items()}
        rows = self.sparql(f"""
SELECT DISTINCT ?act ?work ?field ?value ?oj_date ?oj_number WHERE {{
  VALUES ?act {{ {_values(celex_list)} }}
  ?work cdm:resource_legal_id_celex ?act .
  {{
    VALUES ?field {{ {" ".join(fields.values())} }}
    ?work ?field ?value .
  }} UNION {{
    ?work cdm:resource_legal_published_in_official-journal ?oj .
    OPTIONAL {{ ?oj cdm:publication_general_date_publication ?oj_date . }}
    OPTIONAL {{ ?oj cdm:official-journal_number ?oj_number . }}
  }}
}} ORDER BY ?act ?work ?field ?value""")
        flat: Rows = []
        for row in rows:
            line = {"act": row["act"], "work": row["work"]}
            name = names.get(row.get("field") or "")
            if name:
                if name == "oj_id" and not (row.get("value") or "").startswith("oj:"):
                    continue
                if name == "comment" and row.get("value") != EPHEMERAL:
                    continue
                line[name] = row["value"]
            line.update({key: row[key] for key in ("oj_date", "oj_number") if row.get(key)})
            flat.append(line)
        return _by_celex(flat, celex_list)

    def relations_of(self, celex_list: list[str]) -> dict[str, Rows]:
        outgoing = " ".join(f"cdm:{name}" for name in OUTGOING_PREDICATES)
        incoming = " ".join(f"cdm:{name}" for name in INCOMING_PREDICATES)
        return _by_celex(
            self.sparql(f"""
SELECT DISTINCT ?act ?direction ?relation ?target ?celex ?date WHERE {{
  VALUES ?act {{ {_values(celex_list)} }}
  ?work cdm:resource_legal_id_celex ?act .
  {{
    VALUES ?relation {{ {outgoing} }}
    ?work ?relation ?target .
    BIND("out" AS ?direction)
  }} UNION {{
    VALUES ?relation {{ {incoming} }}
    ?target ?relation ?work .
    BIND("in" AS ?direction)
  }}
  ?target cdm:resource_legal_id_celex ?celex .
  OPTIONAL {{ ?target cdm:work_date_creation_legacy ?date . }}
}} ORDER BY ?act ?direction ?relation ?celex"""),
            celex_list,
        )

    def eurovoc_of(self, celex_list: list[str], *, language: str = "pt") -> dict[str, Rows]:
        return _by_celex(
            self.sparql(f"""
SELECT DISTINCT ?act ?label WHERE {{
  VALUES ?act {{ {_values(celex_list)} }}
  ?work cdm:resource_legal_id_celex ?act ; cdm:work_is_about_concept_eurovoc ?concept .
  ?concept skos:prefLabel ?label .
  FILTER(LANG(?label) = "{language}")
}} ORDER BY ?act ?label"""),
            celex_list,
        )

    def consolidations_of(self, celex_list: list[str]) -> dict[str, Rows]:
        return _by_celex(
            self.sparql(f"""
SELECT DISTINCT ?act ?celex WHERE {{
  VALUES ?act {{ {_values(celex_list)} }}
  ?work cdm:resource_legal_id_celex ?act .
  ?consolidated cdm:act_consolidated_consolidates_resource_legal ?work ;
                cdm:resource_legal_id_celex ?celex .
}} ORDER BY ?act ?celex"""),
            celex_list,
        )


def pack(content: SourceContent) -> dict[str, Any]:
    """Um ficheiro da fonte em JSON. Só os bytes que não são UTF-8 vão em base64."""
    try:
        body = {"text": content.content.decode("utf-8")}
    except UnicodeDecodeError:
        body = {"base64": base64.b64encode(content.content).decode("ascii")}
    return {"url": content.url, "media_type": content.media_type, "sha256": content.sha256, **body, **({"skipped_images": content.skipped_images} if content.skipped_images else {})}


def unpack(data: dict[str, Any]) -> SourceContent:
    content = data["text"].encode("utf-8") if "text" in data else base64.b64decode(data.get("base64", ""))
    return SourceContent(
        url=data["url"], content=content, media_type=data["media_type"], sha256=data["sha256"], skipped_images=data.get("skipped_images", 0)
    )


class ReplayCellarClient(CellarClient):
    """Responde com o que a recolha em lote guardou de um ato. Não faz pedidos."""

    def __init__(self, entry: dict[str, Any]) -> None:
        super().__init__()
        self.entry = entry

    def sparql(self, query: str) -> list[dict[str, str]]:
        raise MetadataError("A releitura de um lote não consulta o CELLAR.")

    def expression(self, celex: str, *, language: str = "por") -> Expression:
        return expression_from_rows(self.entry["expressions"].get(f"{celex}:{language}") or [], celex, language)

    def work(self, celex: str) -> dict[str, Any]:
        return values_from_rows(self.entry["work"])

    def relations(self, work_uri: str) -> list[GraphRelation]:
        return relations_from_rows(self.entry["relations"])

    def eurovoc(self, work_uri: str, *, language: str = "pt") -> list[str]:
        return [label for label in ((row.get("label") or "").strip() for row in self.entry["eurovoc"]) if label]

    def consolidations(self, work_uri: str) -> list[str]:
        return [row["celex"] for row in self.entry["consolidations"] if row.get("celex")]

    def fetch_text(self, expression: Expression) -> SourceContent:
        stored = self.entry["texts"].get(expression.uri or "")
        if not stored:
            raise MetadataError("A expressão não tem manifestação XHTML nem HTML.")
        return unpack(stored)

    def fetch_pdf(self, url: str) -> SourceContent:
        stored = self.entry.get("pdf")
        if not stored or stored["url"] != url:
            raise MetadataError(f"O lote não tem o PDF {url}.")
        # Os bytes não se guardam (são centenas de KB por ato): ficam o SHA-256 e o texto. Sem o título do ato no
        # texto, não se sabe onde começa, e o registo liga só ao PDF.
        parts = parse_celex(self.entry["celex"])
        rows = [row for group in self.entry["expressions"].values() for row in group]
        title = next((row["title"] for row in rows if row.get("title") and row.get("item") == url), "")
        cut = act_text(stored["pages"], year=parts.year, number=parts.number, title=title)
        markdown, articles = to_markdown(cut.lines) if cut.start_found else (None, 0)
        return SourceContent(
            url=url, content=b"", media_type="application/pdf", sha256=stored["sha256"], pdf_markdown=markdown, pdf_articles=articles
        )
