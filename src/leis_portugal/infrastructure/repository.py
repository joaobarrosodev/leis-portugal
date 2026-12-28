"""Repositório do acervo: onde e como os registos vivem em disco.

Concentra a estrutura de pastas, o índice id -> ficheiro, a leitura e a escrita
(com validação, colisões, precedência entre fontes e preservação de datas) e os
ficheiros de histórico de versões. Os serviços não tocam no sistema de ficheiros
diretamente.
"""

from __future__ import annotations

import json
import os
import re
import threading
from collections.abc import Callable, Iterator
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field, replace
from pathlib import Path
from typing import Any

from leis_portugal.domain.document_types import DocumentTypeRegistry
from leis_portugal.domain.history import FRAGMENT_BLOCK_BYTES, FRAGMENT_BLOCK_SCHEMA, HISTORY_MAX_BYTES, fragment_sizes, split_fragments
from leis_portugal.domain.identifiers import parse_celex, slugify
from leis_portugal.domain.record import SOURCE_GAP_PREFIX, LegalRecord, Relationship, merge_relationships
from leis_portugal.errors import InvalidRecord, StorageError
from leis_portugal.infrastructure.clean_summaries import apply_clean_summary, load_clean_summaries
from leis_portugal.infrastructure.config import load_document_types
from leis_portugal.infrastructure.manual_texts import ManualText, apply_manual_text, load_manual_texts
from leis_portugal.infrastructure.markdown import read_markdown_record, read_record_id, render_markdown, write_if_changed
from leis_portugal.infrastructure.particulares import limpar_registo, repor_cortes
from leis_portugal.infrastructure.schema import SchemaValidator


HISTORY_SUFFIX = ".versoes.json"
HISTORY_BLOCKS_SUFFIX = ".versoes"
PORTUGUESE_SCOPES = ("portugal", "regional")
# Texto tirado por OCR do PDF oficial (`leis-portugal collect dre-ocr`).
OCR_NOTE_PREFIX = "Texto obtido por OCR do PDF oficial"
OCR_WARNING = "Texto obtido por OCR do PDF oficial; pode ter erros de reconhecimento."
_PDF_ONLY_WARNING = "o registo liga apenas ao PDF oficial"
# Texto tirado do número completo do Jornal Oficial dos Açores (`leis-portugal collect joacores --aplicar`).
ISSUE_NOTE_PREFIX = "Texto tirado do PDF do número completo"
ISSUE_WARNING = "Texto tirado do PDF do número completo do jornal; os quadros podem estar desformatados."
NO_TEXT_WARNING = "Sem texto e sem PDF no DRE"
EU_SCOPE = "european_union"
_EU_DIRECTORIES = {"regulation": "regulations", "directive": "directives", "decision": "decisions", "treaty": "treaties"}
# Coleções separadas da legislação (fora de `paths()` por omissão): decisões de entidades
# administrativas, jurisprudência recolhida dos sites dos tribunais e o processo legislativo
# (iniciativas dos dados abertos da Assembleia da República).
ENTITIES_SCOPE = "entidades"
CASE_LAW_SCOPE = "jurisprudencia"
PARLIAMENT_SCOPE = "parlamento"
# Documentos dos sites das câmaras municipais (`services/camaras_registos.py`).
MUNICIPAL_SCOPE = "municipios"
MUNICIPAL_SOURCE = "camaras-municipais"
DECISION_SCOPES = (ENTITIES_SCOPE, CASE_LAW_SCOPE, PARLIAMENT_SCOPE, MUNICIPAL_SCOPE)
TCONTAS_SOURCE = "tribunal-contas"
PGR_SOURCE = "pgr"
# Pareceres da CADA e da CITE (`services/pareceres_registos.py`).
CADA_SOURCE = "cada"
CITE_SOURCE = "cite"
DECISION_SOURCES = frozenset({"cnpd", "tribunal-constitucional", "parlamento", MUNICIPAL_SOURCE, TCONTAS_SOURCE, CADA_SOURCE, CITE_SOURCE, PGR_SOURCE})
# Tipo da iniciativa (document_type sem o sufixo "-ar") -> pasta em `data/parlamento/iniciativas/<legislatura>/`.
PARLIAMENT_DIRECTORIES = {
    "proposta-de-lei": "propostas-de-lei",
    "projeto-de-lei": "projetos-de-lei",
    "projeto-de-resolucao": "projetos-de-resolucao",
    "proposta-de-resolucao": "propostas-de-resolucao",
    "apreciacao-parlamentar": "apreciacoes-parlamentares",
    "projeto-de-revisao-constitucional": "projetos-de-revisao-constitucional",
    "projeto-de-deliberacao": "projetos-de-deliberacao",
    "inquerito-parlamentar": "inqueritos-parlamentares",
    "projeto-de-regimento": "projetos-de-regimento",
}
_CNPD_DIRECTORIES = {
    "parecer": "pareceres",
    "deliberacao": "deliberacoes",
    "diretriz": "diretrizes",
    "regulamento": "regulamentos",
    "registo": "registos",
    "autorizacao": "autorizacoes",
}


@dataclass(frozen=True)
class WriteResult:
    path: Path
    action: str  # "written", "unchanged", "kept_existing"
    warnings: list[str] = field(default_factory=list)

    @property
    def changed(self) -> bool:
        return self.action == "written"


@dataclass(frozen=True)
class SavePolicy:
    """Como juntar um registo novo com o que já está em disco.

    - `keep_relationship`: que relações do registo existente se mantêm;
    - `respect_precedence`: se um registo existente com mais precedência (p. ex.
      texto consolidado) se mantém, recebendo só relações e descritores novos;
    - `enrich`: ajuste final sobre o registo e o texto que ficam (p. ex. relações
      detetadas no texto).
    """

    keep_relationship: Callable[[Relationship], bool] = lambda _relation: True
    respect_precedence: bool = True
    enrich: Callable[[LegalRecord, str], None] | None = None


DEFAULT_POLICY = SavePolicy()


CUTS_KEPT_WARNING = "A fonte mudou o texto e os cortes de dados de particulares não encaixam nele: ficou o texto anterior."


def _scan_id(path: str) -> tuple[str | None, str]:
    return read_record_id(path), path


class Acervo:
    """O acervo em disco, a partir da raiz do repositório."""

    def __init__(self, root: str | Path, *, types: DocumentTypeRegistry | None = None, index: dict[str, Path] | None = None) -> None:
        """`index` evita ler todos os registos a quem já sabe quais lhe interessam."""
        self.root = Path(root).resolve()
        self.data = self.root / "data"
        self.types = types or load_document_types(self.root)
        self.schema = SchemaValidator(self.root)
        self._index = index
        self._manual_texts: dict[str, ManualText] | None = None
        self._clean_summaries: dict[str, str] | None = None
        self._first_names: frozenset[str] | None = None
        self._surnames: frozenset[str] | None = None
        self._lock = threading.Lock()
        self._path_locks: dict[Path, threading.Lock] = {}
        self._path_locks_lock = threading.Lock()

    def _path_lock(self, path: Path) -> threading.Lock:
        """Um trinco por ficheiro: ler o que lá está e gravar por cima é uma só operação entre threads."""
        with self._path_locks_lock:
            return self._path_locks.setdefault(path, threading.Lock())

    # --------------------------------------------------------------------- caminhos

    def relative(self, path: Path) -> str:
        return path.resolve().relative_to(self.root).as_posix()

    def path_for(self, record: LegalRecord, *, disambiguate: bool = False) -> Path:
        """Caminho canónico de um registo."""
        if record.source.id in DECISION_SOURCES:
            return self._decision_path(record, disambiguate=disambiguate)
        if record.jurisdiction == EU_SCOPE:
            year = parse_celex(record.identifiers.celex).year if record.identifiers.celex else int((record.official_date or "0")[:4])
            directory = _EU_DIRECTORIES.get(record.document_type, "other")
            # O nome usa o tipo base ("Regulamento"), não o subtipo ("Regulamento Delegado"),
            # para se manter estável entre recolhas.
            label = (record.document_type_label or record.document_type).split(" ")[0]
            slug = slugify(f"{label} UE {record.official_number or 'sem-numero'}")
            if disambiguate and record.identifiers.celex:
                # Dois atos com o mesmo número no mesmo ano (p. ex. a Decisão 2014/541/UE do BCE
                # e a Decisão n.º 541/2014/UE): o segundo leva o CELEX no nome.
                slug = f"{slug}-{record.identifiers.celex.lower()}"
            return self.data / EU_SCOPE / directory / str(year) / f"{slug}.md"

        document_type = self.types.resolve(record.document_type)
        year = (record.publication_date or record.official_date or "0000")[:4]
        dre_id = record.identifiers.dre
        if record.official_number:
            stem = slugify(f"{document_type.slug} {record.official_number}")
        else:
            stem = slugify(f"{document_type.slug} {record.publication_date or 'sem-data'} {dre_id}")
        if disambiguate and dre_id and not stem.endswith(str(dre_id)):
            stem = f"{stem}-{dre_id}"
        base = self.data / "regional" / record.territory if record.territory else self.data / "portugal"
        # A 2.ª Série tem numeração própria (Portaria n.º 1/2009 existe nas duas séries).
        series = str((record.publication.series if record.publication else None) or "I").strip().upper()
        if series not in {"", "I"}:
            base = base / f"serie-{slugify(series)}"
        return base / document_type.path / year / f"{stem}.md"

    def _decision_path(self, record: LegalRecord, *, disambiguate: bool) -> Path:
        """Decisões fora da legislação: `data/entidades/cnpd/<tipo>/<ano>/`, `data/entidades/{cada,cite}/<ano>/`, `data/entidades/pgr/pareceres/<ano>/`,
        `data/jurisprudencia/tribunal-contas/<coleção>/<ano>/` e
        `data/jurisprudencia/tribunal-constitucional/<ano>/` (as decisões sumárias em
        `decisoes-sumarias/<ano>/`), `data/parlamento/iniciativas/<legislatura>/<tipo>/` e `data/municipios/<câmara>/`."""
        number = record.official_number or ""
        if record.source.id == "parlamento":
            kind = record.document_type.removesuffix("-ar")
            legislature = number.split("/")[-1].lower() if "/" in number else "sem-legislatura"
            directory = self.data / PARLIAMENT_SCOPE / "iniciativas" / legislature / PARLIAMENT_DIRECTORIES.get(kind, "outras")
            stem = slugify(f"{kind} {number}") if number else f"{kind}-{record.id.rsplit(':', 1)[-1]}"
            if disambiguate:
                stem = f"{stem}-{record.id.rsplit(':', 1)[-1]}"
            return directory / f"{stem}.md"
        if record.source.id == TCONTAS_SOURCE:
            # `pt:tcontas:<coleção>:<item>`: o item é único em cada coleção do site; o número oficial repete-se entre secções.
            _, _, collection, item = record.id.split(":", 3)
            year = (record.official_date or "0000")[:4]
            kind = record.document_type.removesuffix("-tribunal-contas")
            stem = slugify(f"{kind} {record.official_number} {item}") if record.official_number else f"{kind}-{item}"
            return self.data / CASE_LAW_SCOPE / "tribunal-contas" / collection / year / f"{stem}.md"
        if record.source.id == MUNICIPAL_SOURCE:
            # `pt:camara:<câmara>:<document|writer_file>/<n>`: o número é único em cada câmara e tipo de ficheiro.
            _, _, council, document = record.id.split(":", 3)
            suffix = document.replace("writer_file/", "w").replace("document/", "")
            return self.data / MUNICIPAL_SCOPE / council / f"{slugify(record.title, max_length=70)}-{suffix}.md"
        if record.source.id == PGR_SOURCE:
            # O número repete-se (pareceres complementares) e nem sempre tem o ano; o id da página é único.
            year = match.group(0) if (match := re.search(r"(?<!\d)(?:18|19|20)\d{2}(?!\d)", number)) else (record.official_date or "sem-ano")
            return self.data / ENTITIES_SCOPE / "pgr" / "pareceres" / (year if year == "sem-ano" else year[:4]) / f"{slugify(f'parecer {number}')}-{record.id.rsplit(':', 1)[-1]}.md"
        if record.source.id in (CADA_SOURCE, CITE_SOURCE):
            # `pt:<fonte>:<ano ou anos da lista>:<item>`: a CITE junta os pareceres de 1981 a 1990.
            _, _, year, item = record.id.split(":", 3)
            stem = slugify(f"parecer {number}") if number else f"documento-{item}"
            return self.data / ENTITIES_SCOPE / record.source.id / year / f"{stem}{f'-{item}' if disambiguate else ''}.md"
        year = number.split("/")[-1] if "/" in number else (record.official_date or "0000")[:4]
        local_id = record.id.rsplit(":", 1)[-1]
        if record.source.id == "cnpd":
            kind = record.document_type.removesuffix("-cnpd")
            directory = self.data / ENTITIES_SCOPE / "cnpd" / _CNPD_DIRECTORIES.get(kind, "outros")
            stem = slugify(f"{kind} {number}") if number else f"{kind}-{local_id}"
        else:
            directory = self.data / CASE_LAW_SCOPE / "tribunal-constitucional"
            stem = slugify(f"acordao tc {number}")
            if record.document_type == "decisao-sumaria-tribunal-constitucional":
                directory = directory / "decisoes-sumarias"
                stem = slugify(f"decisao sumaria tc {number}")
        if disambiguate:
            stem = f"{stem}-{local_id}"
        return directory / year / f"{stem}.md"

    def resolve_target(self, record: LegalRecord) -> Path:
        """Caminho onde gravar; desambigua com o id do DRE (ou o CELEX, na UE) se outro
        diploma já o ocupa."""
        preferred = self.path_for(record)
        occupant = read_record_id(preferred) if preferred.exists() else None
        if occupant is None or record.same_document(occupant):
            return preferred
        alternative = self.path_for(record, disambiguate=True)
        occupant = read_record_id(alternative) if alternative.exists() else None
        if occupant is not None and not record.same_document(occupant):
            raise StorageError(f"Colisão de caminho: {alternative} já contém {occupant}")
        return alternative

    def locate(self, record: LegalRecord) -> Path:
        """Onde gravar um registo: o ficheiro onde já está (mesmo que o caminho canónico
        tenha mudado, p. ex. numeração escrita de outra forma) ou um caminho novo."""
        preferred = self.path_for(record)
        if preferred.exists() and record.same_document(read_record_id(preferred)):
            return preferred
        known = self.index().get(record.id)
        if known is not None and known.exists():
            return known
        return self.resolve_target(record)

    def history_path(self, record_path: Path) -> Path:
        return record_path.with_name(record_path.stem + HISTORY_SUFFIX)

    # ---------------------------------------------------------------------- leitura

    def read(self, path: Path) -> tuple[LegalRecord, str]:
        metadata, body = read_markdown_record(path)
        return LegalRecord.from_dict(metadata), body

    def paths(self, scopes: tuple[str, ...] = (*PORTUGUESE_SCOPES, EU_SCOPE)) -> list[Path]:
        return sorted(path for scope in scopes for path in (self.data / scope).rglob("*.md"))

    def index(self, *, workers: int | None = None) -> dict[str, Path]:
        """id -> ficheiro de todos os registos (lido uma vez por instância)."""
        with self._lock:
            if self._index is None:
                paths = [str(path) for path in self.paths()]
                index: dict[str, Path] = {}
                with ProcessPoolExecutor(max_workers=workers or max(1, (os.cpu_count() or 2) - 1)) as pool:
                    for record_id, path in pool.map(_scan_id, paths, chunksize=512):
                        if record_id:
                            index[record_id] = Path(path)
                self._index = index
            return self._index

    def remember(self, record_id: str, path: Path) -> None:
        with self._lock:
            if self._index is not None:
                self._index[record_id] = path

    def find(self, reference: str) -> Path | None:
        """Um registo por caminho ou por id (`pt:dre:<id>:por`, `eu:celex:<CELEX>:por`)."""
        candidate = Path(reference)
        if not candidate.is_absolute():
            candidate = self.root / candidate
        if candidate.exists():
            return candidate
        return self.index().get(reference)

    def eu_records(self) -> dict[str, Path]:
        """CELEX -> ficheiro, para os atos da UE presentes."""
        records: dict[str, Path] = {}
        for path in self.paths((EU_SCOPE,)):
            record, _ = self.read(path)
            if record.identifiers.celex:
                records[record.identifiers.celex] = path
        return records

    def iter_front_matter(self, scopes: tuple[str, ...] = (*PORTUGUESE_SCOPES, EU_SCOPE)) -> Iterator[tuple[Path, dict[str, Any]]]:
        for path in self.paths(scopes):
            metadata, _ = read_markdown_record(path)
            yield path, metadata

    # ---------------------------------------------------------------------- escrita

    def validate(self, record: LegalRecord) -> None:
        record.validation.errors = []
        errors = self.schema.record_errors(record.to_dict())
        if errors:
            raise InvalidRecord(f"{record.id}: metadados inválidos: " + "; ".join(errors))
        record.validation.status = "validated"

    def manual_texts(self) -> dict[str, ManualText]:
        """Os textos transcritos do PDF oficial (`reports/textos-manuais.jsonl`), lidos uma vez."""
        if self._manual_texts is None:
            self._manual_texts = load_manual_texts(self.root)
        return self._manual_texts

    def clean_summaries(self) -> dict[str, str]:
        """Os sumários sem dados de particulares (`reports/sumarios-sem-particulares.jsonl`), lidos uma vez."""
        if self._clean_summaries is None:
            self._clean_summaries = load_clean_summaries(self.root)
        return self._clean_summaries

    def first_names(self) -> frozenset[str]:
        """Os nomes próprios de `config/nomes-proprios.txt`, em minúsculas, lidos uma vez."""
        if self._first_names is None:
            self._first_names = self._name_list("nomes-proprios.txt")
        return self._first_names

    def surnames(self) -> frozenset[str]:
        """Os apelidos de `config/apelidos.txt`, em minúsculas, lidos uma vez."""
        if self._surnames is None:
            self._surnames = self._name_list("apelidos.txt")
        return self._surnames

    def _name_list(self, filename: str) -> frozenset[str]:
        path = self.root / "config" / filename
        lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
        return frozenset(line.strip().casefold() for line in lines if line.strip() and not line.startswith("#"))

    def cut_private_data(self, record: LegalRecord, body: str, path: Path) -> str:
        """Tira os dados de particulares que a fonte volta a servir: os cortes já feitos no ficheiro, e os tipos de ato com regra."""
        if path.exists():
            existing, existing_body = self.read(path)
            if record.same_document(existing.id):
                kept = repor_cortes(body, existing_body)
                if kept is None:
                    record.validation.warnings.append(CUTS_KEPT_WARNING)
                body = existing_body if kept is None else kept
                if existing.summary and record.summary:
                    record.summary = repor_cortes(record.summary, existing.summary) or existing.summary
                if existing.title and record.title:
                    record.title = repor_cortes(record.title, existing.title) or existing.title
                if existing.short_title and record.short_title:
                    record.short_title = repor_cortes(record.short_title, existing.short_title) or existing.short_title
                labels = [relation.label for relation in existing.relationships or [] if relation.label]
                record.relationships = [
                    replace(relation, label=_label_as_cut(relation.label, labels)) for relation in record.relationships or []
                ]
        return limpar_registo(record, body, self.first_names(), self.surnames())[0]

    def write(self, record: LegalRecord, body: str, path: Path) -> bool:
        """Valida e grava tal como está (sem juntar com o existente), salvo o texto de um registo da
        lista de textos manuais, que é sempre o transcrito, e o sumário de um da lista de sumários limpos."""
        body = apply_manual_text(record, body, self.manual_texts())
        body = apply_clean_summary(record, body, self.clean_summaries())
        body = self.cut_private_data(record, body, path)
        self.validate(record)
        changed = write_if_changed(path, render_markdown(record.to_dict(), body))
        self.remember(record.id, path)
        return changed

    def save(self, record: LegalRecord, body: str, *, target: Path | None = None, policy: SavePolicy = DEFAULT_POLICY) -> WriteResult:
        """Grava um registo, juntando-o com o que já existe no mesmo caminho."""
        record.add_relationships()
        self.validate(record)
        target = target or self.locate(record)
        # Sem o trinco, duas threads com registos diferentes no mesmo caminho viam ambas o
        # ficheiro por criar e a segunda gravava por cima da primeira, sem a colisão.
        with self._path_lock(target):
            return self._save_at(record, body, target, policy)

    def _save_at(self, record: LegalRecord, body: str, target: Path, policy: SavePolicy) -> WriteResult:
        action = "written"
        if target.exists():
            existing, existing_body = self.read(target)
            if not record.same_document(existing.id):
                raise StorageError(f"Colisão de caminho: {target} já contém {existing.id}")
            kept = [relation for relation in existing.relationships if policy.keep_relationship(relation)]
            if policy.respect_precedence and existing.precedence > record.precedence:
                # Ex.: o texto consolidado já está gravado e a fonte só tem o texto publicado.
                existing.add_relationships(record.relationships)
                if record.subjects and not existing.subjects:
                    existing.subjects = record.subjects
                record, body, action = existing, existing_body, "kept_existing"
            else:
                record.relationships = merge_relationships(kept, record.relationships)
                if existing.subjects and not record.subjects:
                    record.subjects = existing.subjects
                _preserve_derived(record, existing)
                _preserve_timestamps(record, existing)

            body = keep_ocr_text(record, body, existing, existing_body)

        # O texto transcrito do PDF oficial prevalece sobre o que a fonte serve (`reports/textos-manuais.jsonl`).
        body = apply_manual_text(record, body, self.manual_texts())
        body = apply_clean_summary(record, body, self.clean_summaries())
        body = self.cut_private_data(record, body, target)
        if policy.enrich:
            policy.enrich(record, body)
        changed = write_if_changed(target, render_markdown(record.to_dict(), body))
        self.remember(record.id, target)
        if action == "written" and not changed:
            action = "unchanged"
        return WriteResult(path=target, action=action, warnings=list(record.validation.warnings))

    # ------------------------------------------------------------ histórico de versões

    def history_blocks_path(self, record_path: Path) -> Path:
        return record_path.with_name(record_path.stem + HISTORY_BLOCKS_SUFFIX)

    def read_history(self, record_path: Path) -> dict[str, Any] | None:
        """O histórico completo, com os fragmentos dos blocos quando está dividido."""
        path = self.history_path(record_path)
        if not path.exists():
            return None
        history = json.loads(path.read_text(encoding="utf-8"))
        if "fragment_blocks" not in history:
            return history
        fragments: dict[str, Any] = {}
        for name in history["fragment_blocks"]:
            fragments.update(json.loads((path.parent / name).read_text(encoding="utf-8"))["fragments"])
        return _rename_key(history, "fragment_blocks", "fragments", fragments)

    @staticmethod
    def render_history(history: dict[str, Any]) -> str:
        return json.dumps(history, ensure_ascii=False, indent=1) + "\n"

    def write_history(self, record_path: Path, history: dict[str, Any]) -> bool:
        """Grava o histórico num só ficheiro ou, se passar de `HISTORY_MAX_BYTES`, num
        índice e em blocos de fragmentos (ver `leis_portugal.domain.history`)."""
        path = self.history_path(record_path)
        _keep_history_cuts(history, self.read_history(record_path))
        blocks_dir = self.history_blocks_path(record_path)
        fragments = history.get("fragments") or {}
        sizes = fragment_sizes(fragments)
        index_bytes = len(self.render_history({key: value for key, value in history.items() if key != "fragments"}).encode("utf-8"))
        if index_bytes + sum(sizes.values()) <= HISTORY_MAX_BYTES:
            changed = write_if_changed(path, self.render_history(history))
            names: list[str] = []
        else:
            names = []
            changed = False
            for number, block in enumerate(split_fragments(fragments, sizes, FRAGMENT_BLOCK_BYTES), start=1):
                names.append(f"{blocks_dir.name}/{number:03d}.json")
                content = {"schema": FRAGMENT_BLOCK_SCHEMA, "id": history.get("id"), "fragments": block}
                changed |= write_if_changed(path.parent / names[-1], self.render_history(content))
            # Os blocos primeiro e o índice no fim: o índice nunca aponta para um bloco por gravar.
            changed |= write_if_changed(path, self.render_history(_rename_key(history, "fragments", "fragment_blocks", names)))
        # Blocos que deixaram de ser usados (menos blocos, ou o histórico voltou a caber num ficheiro).
        if blocks_dir.is_dir():
            for stale in sorted(blocks_dir.glob("*.json")):
                if f"{blocks_dir.name}/{stale.name}" not in names:
                    stale.unlink()
                    changed = True
            if not any(blocks_dir.iterdir()):
                blocks_dir.rmdir()
        return changed

    def histories(self) -> Iterator[tuple[Path, dict[str, Any]]]:
        """Cada ficheiro de histórico como está gravado: num histórico dividido em blocos,
        só o índice (sem os fragmentos)."""
        for path in sorted(self.data.rglob(f"*{HISTORY_SUFFIX}")):
            try:
                yield path, json.loads(path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue


def _label_as_cut(label: str | None, existing: list[str]) -> str | None:
    """O rótulo de uma relação, com os cortes do mesmo rótulo já gravado."""
    if not label or label in existing:
        return label
    return next((kept for old in existing if (kept := repor_cortes(label, old)) not in (None, label)), label)


def _keep_history_cuts(history: dict[str, Any], existing: dict[str, Any] | None) -> None:
    """Tira de cada fragmento o que já se tinha tirado do fragmento gravado com a mesma chave."""
    saved = (existing or {}).get("fragments") or {}
    for key, fragment in (history.get("fragments") or {}).items():
        for name in ("heading", "markdown"):
            before = saved.get(key, {}).get(name)
            if before and fragment.get(name):
                kept = repor_cortes(fragment[name], before)
                fragment[name] = before if kept is None else kept


def _rename_key(data: dict[str, Any], old: str, new: str, value: Any) -> dict[str, Any]:
    """Cópia de `data` com `old` trocado por `new` (e `value`) na mesma posição."""
    return {new if key == old else key: value if key == old else item for key, item in data.items()}


def keep_ocr_text(new: LegalRecord, body: str, existing: LegalRecord, existing_body: str) -> str:
    """Quando a fonte volta a trazer só a ligação ao PDF, ou nada, e o registo já tem o texto do PDF oficial (por OCR ou
    do número completo do jornal), fica esse texto, com a nota, o aviso e o conteúdo-fonte (o PDF) que o acompanham."""
    gaps, prefixes = (_PDF_ONLY_WARNING, NO_TEXT_WARNING), (OCR_NOTE_PREFIX, ISSUE_NOTE_PREFIX)
    if not any(gap in warning for warning in new.validation.warnings for gap in gaps):
        return body
    kept = [note for note in existing.notes if note.startswith(prefixes)]
    if not kept:
        return body
    new.notes = [note for note in new.notes if not note.startswith((*prefixes, SOURCE_GAP_PREFIX))] + kept
    new.validation.warnings = [warning for warning in new.validation.warnings if not any(gap in warning for gap in gaps)]
    warning = OCR_WARNING if kept[0].startswith(OCR_NOTE_PREFIX) else ISSUE_WARNING
    if warning not in new.validation.warnings:
        new.validation.warnings.append(warning)
    if new.publication and existing.publication and not new.publication.pdf_url:
        new.publication.pdf_url = existing.publication.pdf_url
    new.integrity = existing.integrity
    new.source.content_url = existing.source.content_url
    new.derived_material = existing.derived_material
    new.article_structure = existing.article_structure
    return existing_body


def _preserve_derived(new: LegalRecord, existing: LegalRecord) -> None:
    """O que `leis-portugal structure` tirou do texto e a fonte não traz: a entrada em vigor
    e o estado de vigência provado, enquanto a fonte não indicar outro estado."""
    if new.entry_into_force is None and existing.entry_into_force is not None:
        new.entry_into_force = existing.entry_into_force
        if not new.entry_into_force_dates:
            new.entry_into_force_dates = list(existing.entry_into_force_dates)
    basis = existing.legal_status_basis or {}
    if basis.get("source") == "prova_manual":
        # Uma prova manual sobrepõe-se ao estado da fonte: guarda-se o que a fonte diz agora
        # (volta se a prova for retirada) e mantém-se a relação que a prova juntou.
        manual = [relation for relation in existing.relationships if relation.source and "vigencia-manual" in relation.source]
        new.legal_status_basis = {**basis, "dre_status": new.legal_status}
        new.legal_status = existing.legal_status
        new.add_relationships(manual)
    elif basis.get("source") == "norma_revogatoria_contra_dre":
        # A norma revogatória de outro diploma, num segmento de precisão medida, sobrepõe-se ao estado do
        # DRE da mesma forma: o que a fonte diz agora fica em `dre_status`.
        new.legal_status_basis = {**basis, "dre_status": new.legal_status}
        new.legal_status = existing.legal_status
    elif new.legal_status == "unknown" and basis:
        new.legal_status, new.legal_status_basis = existing.legal_status, existing.legal_status_basis


def _preserve_timestamps(new: LegalRecord, existing: LegalRecord) -> None:
    """Sem mudança nos bytes da fonte, uma nova recolha não gera diffs só de datas."""
    if (
        existing.integrity.source_sha256 != new.integrity.source_sha256
        or existing.source.id != new.source.id
        or existing.source.source_modified_at != new.source.source_modified_at
    ):
        return
    new.source.retrieved_at = existing.source.retrieved_at
    new.provenance.generated_at = existing.provenance.generated_at
    new.validation.checked_at = existing.validation.checked_at
