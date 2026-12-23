"""2.ª Série do Diário da República: índice por número e recolha dos textos, para uma pasta local.

Os sitemaps do DRE só dão o tipo, o número e o ano de cada ato, e não listam uma boa parte dos avisos e
despachos (ver `reports/serie-ii-por-recolher.md`). Este módulo lê o sumário de cada número do Diário, que
num só pedido traz o tipo, o emissor, o sumário e o caminho de todos os atos. São duas fases:

1. **índice** (`collect_index`): para cada dia, os números publicados e os atos de cada um. Não traz textos;
2. **textos** (`collect_texts`): só os atos das classes pedidas que ainda não estão no acervo.

A `classify` separa, pelo sumário, os atos que trazem regras gerais dos que são sobre pessoas (nomeações,
concursos, contratos). É uma triagem para ordenar a recolha, não uma qualificação jurídica do ato.

Os sumários e os textos trazem nomes de particulares. Ficam em `recolhas/dr-serie2/`, que o git ignora, e
não passam para o `data/` antes da limpeza de nomes, contactos e identificadores estar feita e medida.
"""

from __future__ import annotations

import json
import re
import time
from collections import deque
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Any, Protocol

from leis_portugal.errors import LeisPortugalError, NoSourceText
from leis_portugal.sources.dre.client import dre_id_from_ref
from leis_portugal.sources.recolha_local import JsonlStore


MIN_INTERVAL = 2.0
FIRST_DAY = date(1977, 1, 1)
# Falhas seguidas, ou média de segundos por pedido nos últimos pedidos, que param a recolha: a
# atualização diária depende do mesmo site.
MAX_CONSECUTIVE_FAILURES = 5
SLOW_WINDOW = 20
SLOW_SECONDS = 15.0


class SourceUnwell(LeisPortugalError):
    """A fonte está a falhar ou lenta: a recolha para, em vez de insistir."""


# --- classificação pelo sumário ------------------------------------------------------------------

RULES = "regras"
CONSULTATION = "consulta-publica"
DELEGATION = "competencias"
STUDIES = "ensino"
PEOPLE = "pessoas"
OTHER = "outros"
NO_SUMMARY = "sem-sumario"
CLASSES = (RULES, CONSULTATION, DELEGATION, STUDIES, PEOPLE, OTHER, NO_SUMMARY)

_flags = re.IGNORECASE
_CONSULTATION = re.compile(
    r"(consulta|discuss[ãa]o|aprecia[çc][ãa]o|audi[çc][ãa]o|participa[çc][ãa]o)\s+(p[úu]blica|preventiva|dos\s+interessados)|inqu[ée]rito\s+p[úu]blico"
    r"|\bprojet?c?to\s+d[eo]s?\s+(altera[çc][ãa]o\s+(ao|d[eo])\s+)?(regulamento|postura|c[óo]digo\s+regulamentar)",
    _flags,
)
_NORMATIVE = (
    r"(regulamentos?|regimentos?|estatutos?|posturas?|c[óo]digo\s+(regulamentar|de\s+(conduta|[ée]tica|boa))|normas?|tabelas?\s+de\s+(taxas|pre[çc]os|emolumentos|tarifas)"
    r"|tarif[áa]rios?|plano\s+(diret?c?tor|de\s+(pormenor|urbaniza[çc][ãa]o|ordenamento))|PDM|medidas\s+preventivas|manual\s+d)"
)
# O ato é sobre pessoas mesmo que cite um regulamento.
_PEOPLE_START = re.compile(
    r"^\W*(despacho\s+(de|que)\s+|aviso\s+(de|relativo\s+a)\s+|publica[çc][ãa]o\s+(de|da)\s+|publicita[çc][ãa]o\s+(de|da|do)\s+|autoriza(da|do|das|dos|[çc][ãa]o)?\s+(a|as|da|de|para)?\s*|concedid[oa]s?\s+|conclus[ãa]o\s+(com\s+sucesso\s+)?d[oae]s?\s+)?"
    r"(nome(ia|a[çc]|ad)|(re)?design(a|ad[oa]|a[çc][ãa]o)\b|exonera|cessa(?!r)|(re)?abertura\s+d[eo]s?\s+(procediment|concurs|process)|procedimentos?\s+concursa|concursos?\b|recrutamento"
    r"|homologa[çc][ãa]o\s+d[aeo]s?\s+(lista|contrat|avalia|classific)|listas?\b|celebra[çc]|contrat(o|os|a[çc][ãa]o)\s+(de\s+trabalho|administrativ|a\s+termo|por\s+tempo|individua|de\s+doc|de\s+pessoal|com)"
    r"|renova|prorroga[çc][ãa]o\s+d[ao]s?\s+(contrat|comiss|mobil|licen)|consolida[çc]|mobilidade|per[íi]odo\s+experimental|promo[çv]|promove|progress[ãa]o|reclassifica[çc][ãa]o\s+profissional|transfer[êe]ncias?\s+(de|entre)\s+(prof|quadro|pessoal|func)"
    r"|aposenta|licen[çc]a\s+(sem|para|sab)|equipara[çc][ãa]o\s+a\s+bolseir|j[úu]ri|passagem\s+[àa]\s+(situa|reserva|reforma)|ingresso|louvor|condecora|concess[ãa]o\s+da\s+(medalha|gr[ãa]-cruz)|acumula[çc][ãa]o\s+de\s+fun"
    r"|tomada\s+de\s+posse|posse\b|provimento|requisi[çc][ãa]o|destacamento|afeta[çc][ãa]o\s+d|comiss[ãa]o\s+de\s+servi[çc]o|reconhecimento\s+de\s+(grau|habilita)|provas\s+(de\s+agrega|acad)|t[ée]cnic[oa]\s|secret[áa]ri[oa]s?\s)",
    _flags,
)
_PEOPLE_ANYWHERE = re.compile(
    r"procedimentos?\s+concursa|lista\s+(unit[áa]ria|de\s+(antiguidade|ordena|candidat|classifica))|contratos?\s+de\s+trabalho|comiss[ãa]o\s+de\s+servi[çc]o|per[íi]odo\s+experimental|contratos?\s+administrativos?\s+de\s+(provimento|servi)"
    r"|mobilidade\s+(interna|intercarreiras|na\s+categoria|intercategorias)|mapa\s+de\s+pessoal|regime\s+de\s+substitui[çc][ãa]o|posto\s+de\s+\w+-?\w*\s+(d[oae]|ao)\b|situa[çc][ãa]o\s+de\s+(reserva|reforma)|postos?\s+de\s+trabalho"
    r"|\bexonera|\bnomea[çc]|\bnomeia\b|equiparad[oa]\s+a|equipara[çc][ãa]o\s+a\s+bolseir|professor(a|es)?\s+(adjunt|auxiliar|catedr|coordenador|associad)|vagas?\b.*\bconcurso|concurso\s+(interno|externo|p[úu]blico\s+de\s+(ingresso|provas))"
    r"|equipara[çc][õo]es\s+a\s+bolseir|contratos?\s+de\s+servi[çc]o\s+docente|contratos?\s+(a\s+termo|administrativ)|contratar\s+\w+\s+assistentes|posicionamento\s+remunerat|(altera[çc][ãa]o|estatuto)\s+remunerat"
    r"|\baposentad[oa]|licen[çc]as?\s+(sem|para\s+f[ée]rias)|\bj[úu]ri\b|classifica[çc][ãa]o\s+profissional|nacionalidade\s+portuguesa|estatuto\s+de\s+igualdade|demiss[ãa]o|den[úu]ncia\s+d[eo]\s+contrato"
    r"|(horas?|dias)\s+semana(l|is)|hora\s+semanal|quadro\s+permanente|medalha|trabalhador[a]?\s+[A-ZÁÉÍÓÚ]|\bd(o|a)s?\s+(Dr|Dra|Doutor|Doutora|Prof)\b|\b(ao|à|[oa])\s+(Dr|Doutor)|oficiais\s+de\s+justi[çc]a|per[íi]odos\s+experimentais"
    r"|transfer[êe]ncias?\s+d[eo]s?\s+(docente|prof)|transfer[êe]ncia\s+de\s+[A-ZÁÉÍÓÚ]|mapa\s+anual\s+global|fun[çc][õo]es\s+(m[ée]dicas|como\s+nomead)|\bexercer\s+fun[çc][õo]es"
    r"|pena\s+(disciplinar|de\s+(demiss|suspens|despedimento))|procedimento\s+disciplinar|processo\s+disciplinar|licenciad[oa]s?\s+[A-ZÁÉÍÓÚ]",
    _flags,
)
# Citam um estatuto ou um regime, mas decidem um caso.
_CONCRETE = re.compile(
    r"estatuto\s+de\s+(igualdade|utilidade|benef)|estatuto\s+(do\s+mecenato|dos\s+benef|remunerat)|\bdonativos\b|compromissos\s+plurianuais|contratos?-programa|(horas?|dias)\s+semana(l|is)|loteamento\b|alvar[áa]",
    _flags,
)
_DELEGATION = re.compile(
    r"(sub)?delega(m|[çc][ãa]o|[çc][õo]es)?\b.*(compet[êe]ncia|poderes|presid[êe]ncia|assinatura)|^\W*(sub)?delega[çc]|distribui[çc][ãa]o\s+de\s+(pelouros|fun)",
    _flags,
)
_STUDIES = re.compile(
    r"ciclos?\s+de\s+estudos|plano\s+de\s+estudos|estrutura\s+curricular|\bmestrado|\blicenciatura|\bdoutoramento|p[óo]s-gradua|\bCTeSP\b|\bCET\b|curso\s+(t[ée]cnico|de\s+(especializa|mestr|licenc|forma))",
    _flags,
)
_RULES = re.compile(
    rf"\b{_NORMATIVE}|\b(crit[ée]rios|condi[çc][õo]es\s+(de|para|gerais)|regras|requisitos|limites?\s+m[áa]xim|valores?\s+(m[áa]xim|m[íi]nim|de\s+refer|das?\s+(taxa|propina|bolsa))|propinas|calend[áa]rio\s+(escolar|de\s+exames|ven)"
    r"|regime\s+(de|do|da|aplic|jur)|tabelas?\s+de\s+reten|coeficientes?|fatores\s+de|[íi]ndices?\s+de\s+pre|taxa\s+(de|do)\s+juro|modelos?\s+(de|d[oa]s?)\s+(declara|impress|cart|formul|requerimento|uniforme))"
    r"|taxas?\s+de\s+refer[êe]ncia|cr[ée]dito\s+hor[áa]rio|medidas\s+aplic[áa]veis|programa\s+nacional|\baltera[çc][ãa]o\s+[^.]{0,40}\b(ao|do)\s+despacho\s+n\."
    r"|^\W*(estabelece|define|fixa|regula|regulamenta|cria\s+o\s+(sistema|programa|regime)|determina\s+(que|as|os|a\s+aplica))\b"
    r"|orienta[çc][õo]es\s+(t[ée]cnicas|gen[ée]ricas|para)|[áa]reas?\s+de\s+reabilita[çc][ãa]o\s+urbana|reserva\s+(ecol[óo]gica|agr[íi]cola)|estrutura\s+org[âa]nica|estrutura\s+(nuclear|flex[íi]vel)|organiza[çc][ãa]o\s+dos\s+servi[çc]os",
    _flags,
)


def classify(summary: str | None) -> str:
    """A classe de um ato da 2.ª Série, lida no sumário.

    Primeiro os atos que começam por uma decisão sobre pessoas («Nomeação de…», «Procedimento
    concursal…»), que muitas vezes citam o regulamento que aplicam; depois as consultas públicas, as
    regras, as delegações e os cursos. O que não se reconhece fica em «outros»."""
    text = re.sub(r"\s+", " ", (summary or "").replace("\u00ad", "")).strip()
    if not text:
        return NO_SUMMARY
    strong_rule = re.match(
        rf"^\W*(despacho\s+de\s+|aviso\s+de\s+|publica[çc][ãa]o\s+d[aeo]s?\s+)?((\d+\.?ª\s+)?(aprova|altera|revis|republica|retifica|suspens|revoga|corre[çc])\w*\s+(\w+\s+){{0,4}}?)?{_NORMATIVE}",
        text,
        _flags,
    )
    if _CONCRETE.search(text):
        return PEOPLE if _PEOPLE_ANYWHERE.search(text) else OTHER
    if _DELEGATION.search(text):
        return DELEGATION
    if _PEOPLE_START.search(text):
        return PEOPLE
    if _CONSULTATION.search(text):
        return CONSULTATION
    if strong_rule:
        return RULES
    if _PEOPLE_ANYWHERE.search(text):
        return PEOPLE
    if _STUDIES.search(text):
        return STUDIES
    if _RULES.search(text):
        return RULES
    return OTHER


# --- índice ----------------------------------------------------------------------------------------


class IndexClient(Protocol):
    def series2_issues(self, iso_date: str) -> list[dict[str, Any]]: ...

    def issue_acts(self, issue_id: str) -> list[dict[str, Any]]: ...


def publication_days(start: date, end: date, *, weekend: bool = False) -> Iterator[date]:
    """Os dias úteis entre duas datas, do mais recente para o mais antigo.

    Com `weekend`, só os sábados e domingos: também houve Diário ao fim de semana, mas são muitos dias
    vazios, por isso leem-se numa segunda passagem."""
    day = end
    while day >= start:
        if (day.weekday() >= 5) == weekend:
            yield day
        day -= timedelta(days=1)


def act_entry(item: dict[str, Any]) -> dict[str, Any]:
    """O que se guarda de cada ato no índice."""
    ref = (item.get("LinkSitemap") or "").strip()
    return {
        "ref": ref,
        "id": dre_id_from_ref(ref) if ref else None,
        "tipo": (item.get("TipoDiploma") or "").strip() or None,
        "titulo": (item.get("Titulo") or "").strip(),
        "emissor": (item.get("Emissor") or "").strip() or None,
        "sumario": (item.get("Sumario") or "").strip() or None,
    }


@dataclass
class RunSummary:
    listed: int = 0
    skipped: int = 0
    saved: int = 0
    failed: int = 0
    acts: int = 0
    without_text: int = 0
    stopped: str | None = None
    classes: dict[str, int] = field(default_factory=dict)


class Health:
    """Para a recolha quando a fonte falha várias vezes seguidas ou fica lenta."""

    def __init__(self, *, clock: Callable[[], float] = time.monotonic) -> None:
        self.clock = clock
        self.failures = 0
        self.durations: deque[float] = deque(maxlen=SLOW_WINDOW)

    def ok(self, seconds: float) -> None:
        self.failures = 0
        self.durations.append(seconds)
        if len(self.durations) == SLOW_WINDOW and sum(self.durations) / SLOW_WINDOW > SLOW_SECONDS:
            raise SourceUnwell(f"o DRE está lento ({sum(self.durations) / SLOW_WINDOW:.0f} s por registo, em média)")

    def failed(self, exc: Exception) -> None:
        self.failures += 1
        if self.failures >= MAX_CONSECUTIVE_FAILURES:
            raise SourceUnwell(f"{self.failures} falhas seguidas; a última: {exc}")


def collect_index(
    client: IndexClient,
    store: JsonlStore,
    days: Iterable[date],
    *,
    limit: int | None = None,
    max_seconds: float | None = None,
    progress: Callable[[str], None] = lambda message: None,
    clock: Callable[[], float] = time.monotonic,
) -> RunSummary:
    """Um registo por dia, em `indice-<ano>.jsonl`, com os números publicados e os atos de cada um.

    Retoma onde parou: um dia só se grava depois de lidos todos os seus números, e um dia gravado não se
    volta a pedir. `max_seconds` acaba a corrida a tempo, entre dois dias."""
    summary = RunSummary()
    health = Health(clock=clock)
    done: dict[int, set[str]] = {}
    begin = clock()
    for day in days:
        iso = day.isoformat()
        collection = f"indice-{day.year}"
        summary.listed += 1
        if day.year not in done:
            done[day.year] = store.collected(collection)
        if iso in done[day.year]:
            summary.skipped += 1
            continue
        if (limit is not None and summary.saved + summary.failed >= limit) or (max_seconds is not None and clock() - begin >= max_seconds):
            break
        started = clock()
        try:
            issues = []
            for issue in client.series2_issues(iso):
                acts = [act_entry(item) for item in client.issue_acts(issue["id"])]
                issues.append({**issue, "atos": acts})
        except LeisPortugalError as exc:
            summary.failed += 1
            store.fail(collection, {"dia": iso, "error": str(exc)[:300]})
            progress(f"{iso}: falhou ({exc})")
            try:
                health.failed(exc)
            except SourceUnwell as unwell:
                summary.stopped = str(unwell)
                break
            continue
        store.append(collection, {"dia": iso, "numeros": issues})
        summary.saved += 1
        found = sum(len(issue["atos"]) for issue in issues)
        summary.acts += found
        progress(f"{iso}: {len(issues)} número(s), {found} ato(s)")
        try:
            health.ok((clock() - started) / (1 + len(issues)))
        except SourceUnwell as unwell:
            summary.stopped = str(unwell)
            break
    return summary


def read_index(store: JsonlStore, *, years: set[int] | None = None) -> Iterator[dict[str, Any]]:
    """Os atos do índice, cada um uma vez, com o dia, o número do Diário e a classe."""
    seen: set[str] = set()
    for path in sorted(store.folder.glob("indice-[0-9][0-9][0-9][0-9].jsonl")):
        if years is not None and int(path.stem.rsplit("-", 1)[-1]) not in years:
            continue
        with path.open(encoding="utf-8") as handle:
            for line in handle:
                try:
                    row = json.loads(line)
                except json.JSONDecodeError:
                    continue
                for issue in row["numeros"]:
                    for act in issue["atos"]:
                        if not act["id"] or act["id"] in seen:
                            continue
                        seen.add(act["id"])
                        yield {**act, "dia": row["dia"], "diario": issue["titulo"], "classe": classify(act["sumario"])}


# --- textos ----------------------------------------------------------------------------------------


def collect_texts(
    source,
    store: JsonlStore,
    acts: Iterable[dict[str, Any]],
    *,
    limit: int | None = None,
    max_seconds: float | None = None,
    progress: Callable[[str], None] = lambda message: None,
    clock: Callable[[], float] = time.monotonic,
) -> RunSummary:
    """O texto de cada ato, em `textos-<classe>-<ano>.jsonl`, com o registo e o corpo em Markdown.

    Faz um pedido por ato: as relações e os descritores da análise jurídica são mais três e, na 2.ª
    Série, só interessam às regras gerais; pedem-se depois, com o registo já no acervo."""
    summary = RunSummary()
    health = Health(clock=clock)
    done: dict[str, set[str]] = {}
    begin = clock()
    for act in acts:
        collection = f"textos-{act['classe']}-{act['dia'][:4]}"
        summary.listed += 1
        if collection not in done:
            done[collection] = store.collected(collection)
        if act["id"] in done[collection]:
            summary.skipped += 1
            continue
        if (limit is not None and summary.saved + summary.failed >= limit) or (max_seconds is not None and clock() - begin >= max_seconds):
            break
        started = clock()
        try:
            try:
                document = source.collect(act["ref"], with_relations=False, with_subjects=False)
            except NoSourceText as exc:
                if exc.document is None:
                    raise
                document = exc.document
                summary.without_text += 1
        except LeisPortugalError as exc:
            summary.failed += 1
            store.fail(collection, {"id": act["id"], "ref": act["ref"], "error": str(exc)[:300]})
            try:
                health.failed(exc)
            except SourceUnwell as unwell:
                summary.stopped = str(unwell)
                break
            continue
        store.append(
            collection,
            {"id": act["id"], "ref": act["ref"], "classe": act["classe"], "registo": document.record.to_dict(), "corpo": document.body},
        )
        done[collection].add(act["id"])
        summary.saved += 1
        summary.classes[act["classe"]] = summary.classes.get(act["classe"], 0) + 1
        if summary.saved % 100 == 0:
            progress(f"{summary.saved} textos gravados ({act['dia']})")
        try:
            health.ok(clock() - started)
        except SourceUnwell as unwell:
            summary.stopped = str(unwell)
            break
    return summary
