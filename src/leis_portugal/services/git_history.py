"""Histórico git das versões consolidadas: um ficheiro por artigo, um commit por versão.

Cada diploma com histórico (`<registo>.versoes.json`) passa a ser uma pasta no
repositório gerado, com o mesmo caminho que tem em `data/` (sem `data/` nem a extensão):

- um ficheiro por artigo (`artigo-0001.md`, `artigo-0012-a.md`, `base-xii.md`…), e um por
  cada fragmento com texto que não é um artigo (`preambulo.md`, `assinatura.md`, o texto
  de um anexo sem artigos…);
- os artigos de um anexo numa subpasta com o nome do anexo (`anexo/artigo-0001.md`), para
  que o artigo 1.º de uma lei de aprovação e o artigo 1.º do código que ela aprova não se
  confundam;
- `indice.md`: o título e a estrutura (capítulos, secções…) pela ordem do texto, com uma
  ligação a cada ficheiro. Trocar cada ligação pelo ficheiro dá o texto da versão, como
  o `version-at` o mostra;
- `README.md`: o que é o diploma, de onde vem o texto e a lista das versões.

Cada versão é um commit, por ordem de data de todos os diplomas juntos:

- data do autor: a data da versão (a data de entrada em vigor que o DRE dá à alteração;
  no texto original, a data de publicação). O git não aceita datas antes de 1970: essas
  versões ficam com 1970-01-01, e a data verdadeira vai no `Data:` da mensagem;
- autor: o ato que fez a alteração. No texto original, o próprio diploma. Quando os dados
  não dizem que ato foi (uma versão sem atos, ou uma primeira versão que já é consolidada
  e junta alterações anteriores que não estão no histórico), o autor é o editor
  (`EDITOR`), para não atribuir a um ato o que ele não escreveu.

Assim, `git blame <artigo>` diz que ato escreveu cada linha e `git log --follow <artigo>`
lista as versões do artigo. As regras de cada caso estão nas funções abaixo, e os números
de uma geração no relatório (`reports/historico-git.md`).
"""

from __future__ import annotations

import json
import re
import subprocess
import unicodedata
from collections import Counter
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import IO, Any
from urllib.parse import quote

import yaml


HISTORY_SUFFIX = ".versoes.json"
DRE_BASE_URL = "https://diariodarepublica.pt"
EURLEX_URL = "https://eur-lex.europa.eu/legal-content/PT/TXT/?uri=CELEX%3A{}"

EDITOR_NAME = "leis-portugal (ato por identificar)"
COMMITTER = "leis-portugal <>"
INDEX_FILE = "indice.md"
README_FILE = "README.md"
MAX_CHANGES_IN_MESSAGE = 40

# Tipos de fragmento do DRE (`TipoFragmentoId`, ver `sources/dre/consolidated.py`) e do EUR-Lex.
_ARTICLE_TYPES = {11, 2, "artigo"}
_PREAMBLE_TYPES = {15, "preambulo"}
_ANNEX_TYPES = {14}
_ARTICLE_LABEL = re.compile(r"^(artigo|base)\b", re.IGNORECASE)
_ANNEX_LABEL = re.compile(r"^anexo\b", re.IGNORECASE)
_PREAMBLE_LABELS = {"diploma", "ato"}
_DIVISION_WORDS = {
    "princípios",
    "parte",
    "livro",
    "título",
    "subtítulo",
    "capítulo",
    "subcapítulo",
    "secção",
    "subsecção",
    "divisão",
    "disposições",
    "assinatura",
    "nota",
    "notas",
}
_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")
_INDEX_LINK = re.compile(r"^\[[^\n]*\]\(([a-z0-9][a-z0-9/-]*\.md)\)$")


# ------------------------------------------------------------------------- leitura


def load_history(path: Path) -> dict[str, Any]:
    """O histórico completo, também quando os fragmentos estão em blocos (`fragment_blocks`)."""
    history = json.loads(path.read_text(encoding="utf-8"))
    if "fragment_blocks" in history:
        fragments: dict[str, Any] = {}
        for name in history.pop("fragment_blocks"):
            fragments.update(json.loads((path.parent / name).read_text(encoding="utf-8"))["fragments"])
        history["fragments"] = fragments
    return history


def read_front_matter(record: Path) -> dict[str, Any]:
    """Só os campos simples do front matter que o histórico usa (título, sumário…), sem ler o resto."""
    wanted = ("id:", "title:", "short_title:", "summary:", "publication_date:")
    lines: list[str] = []
    with open(record, encoding="utf-8") as handle:
        if handle.readline().strip() != "---":
            return {}
        for line in handle:
            if line.strip() == "---":
                break
            if line.startswith(wanted):
                lines.append(line)
    try:
        data = yaml.safe_load("".join(lines)) or {}
    except yaml.YAMLError:
        return {}
    return {key: str(value) for key, value in data.items() if value is not None}


# ------------------------------------------------------------------ nomes dos ficheiros


def plain(text: str | None) -> str:
    """Texto de um cabeçalho sem ligações Markdown nem quebras de linha."""
    return " ".join(_LINK.sub(r"\1", text or "").split())


def label_of(fragment: dict[str, Any]) -> str:
    """O rótulo do fragmento sem a epígrafe: «Artigo 12.º-A — Objeto» -> «Artigo 12.º-A»."""
    return plain(fragment.get("heading")).split(" — ")[0].strip()


def slugify(text: str, *, max_length: int = 60) -> str:
    text = text.replace("º", "o").replace("ª", "a")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")[:max_length].strip("-")


def article_slug(label: str) -> str:
    """«Artigo 12.º-A» -> «artigo-0012-a»: o número com quatro algarismos, para os ficheiros
    ficarem pela ordem dos artigos; «Base XII» -> «base-xii»; «Artigo único» -> «artigo-unico»."""
    label = re.sub(r"(\d)\s*(?:\.\s*[ºª°o]|[ºª°])", r"\1", label)  # o «.º» de «12.º», «5ºD», «5.º-D»
    slug = slugify(label)
    match = re.match(r"^(artigo|base)-(\d+)-?(.*)$", slug)
    if match:
        word, number, rest = match.groups()
        return f"{word}-{int(number):04d}" + (f"-{rest}" if rest else "")
    return slug


def is_article(fragment: dict[str, Any], label: str) -> bool:
    return fragment.get("type") in _ARTICLE_TYPES or bool(_ARTICLE_LABEL.match(label))


def is_annex(fragment: dict[str, Any], label: str) -> bool:
    """Se o fragmento abre um anexo (os artigos seguintes ficam numa subpasta).

    O DRE usa o tipo 14 sobretudo para anexos («Anexo», «Mapa», «Regulamento», «Código»…),
    mas às vezes também para divisões comuns (na Constituição, «Princípios fundamentais»):
    essas não abrem subpasta."""
    if is_article(fragment, label):
        return False
    if _ANNEX_LABEL.match(label):
        return True
    first = label.split(" ")[0].lower() if label else ""
    return fragment.get("type") in _ANNEX_TYPES and first not in _DIVISION_WORDS


def has_body(markdown: str) -> bool:
    """Se o fragmento tem texto além do cabeçalho e das notas (`> …`)."""
    lines = markdown.split("\n")
    if lines and lines[0].startswith("#"):
        lines = lines[1:]
    return any(line.strip() and not line.startswith(">") for line in lines)


@dataclass
class VersionTree:
    """Os ficheiros de uma versão de um diploma (sem o `README.md`)."""

    files: dict[str, str]
    index: str
    paths: dict[str, str] = field(default_factory=dict)  # chave do fragmento -> ficheiro
    repeated: int = 0  # fragmentos repetidos na mesma versão (defeito da fonte), deixados de fora
    collisions: int = 0  # dois fragmentos com o mesmo nome na mesma versão (o segundo leva «-2»)
    renamed: int = 0  # fragmentos com o nome da versão mais recente, diferente do do seu rótulo
    articles: int = 0  # artigos (e bases) da versão


def is_source_repeat(key: str, seen: set[str]) -> bool:
    """Se o fragmento é uma repetição a deixar de fora.

    No DRE, a chave é o identificador da versão do fragmento (um número): a mesma chave duas
    vezes na mesma versão é um defeito da fonte (em algumas versões o DRE devolve o texto
    inteiro duas ou três vezes). No EUR-Lex e nos históricos sem identificadores, a chave é
    o hash do texto, e dois fragmentos iguais em sítios diferentes (o mesmo título em dois
    anexos) são legítimos: ficam os dois."""
    return key.isdigit() and key in seen


def version_tree(history: dict[str, Any], version: dict[str, Any], *, title: str, preferred: dict[str, str] | None = None) -> VersionTree:
    """Divide uma versão em ficheiros, um por artigo, e o índice com a ordem.

    O nome de cada ficheiro vem do rótulo do fragmento («Artigo 5.º» -> `artigo-0005.md`, e
    `anexo/…` depois de um anexo). `preferred` (identificador do fragmento no DRE -> ficheiro)
    fixa o nome dos fragmentos que o DRE identifica: o gerador dá a cada um o nome que tem
    na versão mais recente, para o mesmo artigo ficar no mesmo ficheiro em todas as versões
    (ver `stable_names`). Os outros ficam com o nome do rótulo, sem ocupar esses."""
    fragments = history["fragments"]
    preferred = preferred or {}
    items: list[tuple[str, str, str, str]] = []  # (chave, nome base, texto da ligação, markdown)
    articles = 0
    entries: list[str | int] = [f"# {title}"]
    seen: set[str] = set()
    annexes: Counter[str] = Counter()
    namespace = ""
    repeated = 0
    article_seen = False
    for key in version["fragments"]:
        if is_source_repeat(key, seen):
            repeated += 1
            continue
        seen.add(key)
        fragment = fragments[key]
        markdown = fragment.get("markdown") or ""
        label = label_of(fragment)
        if is_annex(fragment, label):
            name = slugify(label) or "anexo"
            annexes[name] += 1
            namespace = name if annexes[name] == 1 else f"{name}-{annexes[name]}"
        article = is_article(fragment, label)
        if not markdown:
            continue
        if not (article or has_body(markdown)):
            entries.append(markdown)
            continue
        if article:
            name = article_slug(label) or "artigo"
            article_seen = True
            articles += 1
        elif fragment.get("type") in _PREAMBLE_TYPES or label.lower() in _PREAMBLE_LABELS or (not label and not article_seen):
            name = "preambulo"
        else:
            name = slugify(label) or "texto"
        if is_annex(fragment, label):
            name = "anexo"
        entries.append(len(items))
        items.append((key, f"{namespace}/{name}" if namespace else name, plain(fragment.get("heading")) or name, markdown))

    taken = {INDEX_FILE, README_FILE}
    chosen: dict[int, str] = {}
    renamed = 0
    for position, (key, _, _, _) in enumerate(items):  # primeiro, os nomes fixados
        wanted = preferred.get(str(fragments[key].get("fragment_id") or ""))
        if wanted and wanted not in taken:
            chosen[position] = wanted
            taken.add(wanted)
            renamed += wanted != f"{items[position][1]}.md"
    collisions = 0
    for position, (_, base, _, _) in enumerate(items):  # depois, os outros, pela ordem do texto
        if position in chosen:
            continue
        path, n = f"{base}.md", 1
        while path in taken:
            n += 1
            path = f"{base}-{n}.md"
        if n > 1:
            collisions += 1
        chosen[position] = path
        taken.add(path)

    files: dict[str, str] = {}
    paths: dict[str, str] = {}
    lines = []
    for entry in entries:
        if isinstance(entry, str):
            lines.append(entry)
            continue
        key, _, text, markdown = items[entry]
        path = chosen[entry]
        files[path] = markdown + "\n"
        paths[key] = path
        lines.append(f"[{text}]({path})")
    return VersionTree(
        files=files,
        index="\n\n".join(lines) + "\n",
        paths=paths,
        repeated=repeated,
        collisions=collisions,
        renamed=renamed,
        articles=articles,
    )


def has_articles(tree: VersionTree) -> bool:
    """Pelos fragmentos, não pelos nomes: com `preferred`, um fragmento que ainda não era um
    artigo pode já ter o nome de artigo que tem na versão mais recente."""
    return tree.articles > 0


def structure_changes(trees: list[VersionTree], keys: list[Any]) -> set[Any]:
    """As chaves (`keys`) das versões em que a divisão em artigos aparece ou desaparece.

    Em 638 diplomas portugueses o DRE dá o texto original num só bloco e as versões seguintes
    divididas em artigos; em centenas de atos da UE, a consolidação mais recente veio do
    EUR-Lex sem divisão. Nessa passagem, todos os ficheiros mudam: o commit fica do editor,
    para o texto inteiro não ser atribuído ao ato dessa versão (os atos vão na mensagem)."""
    present = [has_articles(tree) for tree in trees]
    return {keys[i] for i in range(1, len(trees)) if present[i] != present[i - 1]}


def stable_names(history: dict[str, Any], versions: list[dict[str, Any]], *, title: str) -> dict[str, str]:
    """Identificador do fragmento no DRE -> o ficheiro que ele tem na versão mais recente em que aparece.

    O DRE mantém o identificador de um artigo de versão para versão, também quando a
    estrutura à volta muda: na primeira versão de muitos diplomas falta o fragmento «Anexo»,
    e os artigos do anexo aparecem fora dele; noutros, uma revisão renumera os artigos. Com
    o nome da versão mais recente, o artigo fica sempre no mesmo ficheiro e `git log --follow`
    dá todas as suas versões. Só no DRE: no EUR-Lex o identificador é o próprio cabeçalho."""
    names: dict[str, str] = {}
    for version in reversed(versions):
        tree = version_tree(history, version, title=title)
        for key, path in tree.paths.items():
            fragment_id = history["fragments"][key].get("fragment_id")
            if fragment_id:
                names.setdefault(str(fragment_id), path)
    return names


def rebuild_text(index: str, read: Callable[[str], str]) -> str:
    """O texto de uma versão a partir do índice e dos ficheiros (o inverso de `version_tree`)."""
    parts = []
    for paragraph in index.split("\n\n"):
        match = _INDEX_LINK.match(paragraph)
        parts.append(read(match.group(1))[:-1] if match else paragraph)
    return "\n\n".join(parts).strip() + "\n"


def expected_text(history: dict[str, Any], version: dict[str, Any], *, title: str) -> str:
    """O texto da versão como o `version-at` o mostra, sem os fragmentos repetidos na fonte."""
    seen: set[str] = set()
    keys = []
    for key in version["fragments"]:
        if not is_source_repeat(key, seen):
            keys.append(key)
            seen.add(key)
    blocks = [history["fragments"][key]["markdown"] for key in keys if history["fragments"][key].get("markdown")]
    return "\n\n".join([f"# {title}", *blocks]).strip() + "\n"


_NUMBER_PREFIX = re.compile(r"^(\d+)\s*[.\-–—]\s*(?=\S)")


def paragraph_key(line: str) -> str:
    """Um parágrafo sem a forma do número nem os espaços: «1. Os requisitos», «1- Os requisitos»
    e «1 - Os  requisitos» dão o mesmo. Só isto: a pontuação e as letras do texto contam."""
    return " ".join(_NUMBER_PREFIX.sub(r"\1 - ", line.strip()).split())


def keep_paragraph_numbers(old: str, new: str) -> tuple[str, int]:
    """Os parágrafos que só mudam na forma do número (ou nos espaços) ficam como estavam.

    Quando o DRE regista uma alteração a um artigo, volta a escrever o artigo inteiro e às
    vezes muda a forma dos números dos parágrafos que não foram alterados («1.» passa a «1 -»).
    Sem isto, `git blame` daria esses parágrafos ao ato, que não os escreveu."""
    old_lines = set(old.split("\n"))
    by_key = {paragraph_key(line): line for line in old_lines if line.strip()}
    kept = 0
    lines = []
    for line in new.split("\n"):
        previous = by_key.get(paragraph_key(line)) if line.strip() and line not in old_lines else None
        if previous is not None and previous != line:
            line = previous
            kept += 1
        lines.append(line)
    return "\n".join(lines), kept


def normalized(text: str) -> str:
    """Só letras e algarismos: como `eu_versions._normalized`, para comparar sem a formatação."""
    return re.sub(r"[\W_]+", "", text.replace("º", "o").replace("ª", "a")).lower()


# ----------------------------------------------------------------------------- autores


@dataclass(frozen=True)
class Author:
    name: str
    email: str
    kind: str  # original | ato | atos | ato_separado | sem_ato | inicio_consolidado | mudanca_de_estrutura | editor


def short_act_title(title: str) -> str:
    """Título curto para o autor: os títulos da UE vêm por extenso («REGULAMENTO (UE) 2024/1157
    DO PARLAMENTO EUROPEU E DO CONSELHO de 11 de abril de 2024» -> «REGULAMENTO (UE) 2024/1157»)."""
    title = " ".join(title.split())
    match = re.match(r"^(.*?\b\d{2,4}/\d+(?:/[A-Z]+)?)\b", title)
    if match and len(title) > 60:
        return match.group(1)
    return title


def _clean(text: str) -> str:
    return re.sub(r"[<>\n]", "", text).strip()


def is_original(history: dict[str, Any], version: dict[str, Any]) -> bool:
    """Se a primeira versão é o texto original do diploma.

    No DRE, a primeira data é a de publicação e não tem atos; se o DRE não tinha texto nessa
    data, a primeira versão é a de uma alteração (tem atos) e já junta as anteriores. No
    EUR-Lex, o texto original tem o CELEX do ato (começa por 3); uma consolidação começa por 0."""
    if version.get("acts"):
        return False
    celex = version.get("celex")
    return not celex or str(celex).startswith("3")


def version_author(history: dict[str, Any], index: int, version: dict[str, Any], *, title: str) -> Author:
    acts = [act for act in version.get("acts") or [] if act.get("title") or act.get("id")]
    if index == 0:
        if is_original(history, version):
            return Author(_clean(title), _clean(history.get("id") or ""), "original")
        return Author(EDITOR_NAME, "", "inicio_consolidado")
    if not acts:
        return Author(EDITOR_NAME, "", "sem_ato")
    first = acts[0]
    name = short_act_title(first.get("title") or first.get("id") or "")
    if len(acts) > 1:
        name += f" e mais {len(acts) - 1} ato" + ("s" if len(acts) > 2 else "")
    return Author(_clean(name), _clean(first.get("id") or ""), "ato" if len(acts) == 1 else "atos")


def act_url(act: dict[str, Any]) -> str | None:
    if act.get("dre_path"):
        return f"{DRE_BASE_URL}{act['dre_path']}"
    if act.get("celex"):
        return EURLEX_URL.format(quote(str(act["celex"])))
    return None


# ----------------------------------------------------------------------------- commits


@dataclass(frozen=True)
class Diploma:
    folder: str  # caminho da pasta no repositório gerado
    record: str  # caminho do registo no leis-portugal (data/…)
    id: str
    title: str
    summary: str | None
    source_url: str | None
    eu: bool


@dataclass
class VersionCommit:
    date: str
    folder: str
    author: Author
    message: str
    changes: list[tuple[str, Any]]  # (caminho, conteúdo ou marca; None = apagar)


def git_timestamp(day: str) -> int:
    """Meio-dia UTC da data (o dia é o mesmo em qualquer fuso da Europa e das Américas);
    1970-01-01 para as datas anteriores, que o git não aceita."""
    moment = datetime.fromisoformat(day).replace(hour=12, tzinfo=UTC)
    return max(int(moment.timestamp()), 12 * 3600)


def commit_message(
    diploma: Diploma, version: dict[str, Any], author: Author, *, number: int, previous_date: str | None, note: str | None = None
) -> str:
    """A mensagem do commit; `number` é o número da versão no histórico (1 = a primeira), que
    identifica a versão também quando há duas com a mesma data (o original e uma retificação)."""
    when = version["date"]
    subject = {
        "original": f"{diploma.title}: texto original",
        "mudanca_de_estrutura": f"{diploma.title}: versão de {when} (a fonte mudou a divisão em artigos)",
        "inicio_consolidado": f"{diploma.title}: primeira versão no histórico ({when})",
        "sem_ato": f"{diploma.title}: versão de {when} (ato por identificar)",
    }.get(author.kind, f"{diploma.title}: alteração pelo/a {author.name}")
    lines = [subject, ""]
    if author.kind == "original":
        lines.append(f"Texto original, de {when}.")
    elif author.kind == "inicio_consolidado":
        lines.append(f"Versão consolidada de {when}. É a primeira que a fonte tem: junta o texto original e as")
        lines.append("alterações anteriores, que o histórico não separa. Por isso fica atribuída ao editor.")
    else:
        lines.append(f"Versão em vigor desde {when}.")
    if note:
        lines += ["", note]
    acts = version.get("acts") or []
    if acts:
        lines += ["", "Atos que produziram esta versão:"]
        for act in acts:
            parts = [act.get("title") or "(sem título)"]
            if act.get("id"):
                parts.append(f"`{act['id']}`")
            if act.get("published"):
                parts.append(f"publicado em {act['published']}")
            url = act_url(act)
            lines.append("- " + ", ".join(parts) + (f": {url}" if url else ""))
    if author.kind == "sem_ato":
        lines += ["", "A fonte não identifica o ato que produziu esta versão."]
    if author.kind == "mudanca_de_estrutura":
        lines += [
            "",
            "Nesta versão a fonte passou a dividir o texto em artigos (ou deixou de o dividir), e todos os",
            "ficheiros mudam. O commit fica atribuído ao editor, para o texto inteiro não ser atribuído aos",
            "atos acima, que só alteraram parte dele.",
        ]
    changes = version.get("changes") or []
    if changes:
        lines += ["", "Modificações registadas na fonte:"]
        lines += [f"- {change}" for change in changes[:MAX_CHANGES_IN_MESSAGE]]
        if len(changes) > MAX_CHANGES_IN_MESSAGE:
            lines.append(f"- … e mais {len(changes) - MAX_CHANGES_IN_MESSAGE}")
    if when < "1970-01-01":
        lines += ["", "O git não aceita datas anteriores a 1970: a data do commit é 1970-01-01, e a verdadeira é a do campo Data."]
    lines += ["", f"Diploma: {diploma.id}", f"Pasta: {diploma.folder}", f"Versao: {number}", f"Data: {when}"]
    if previous_date:
        lines.append(f"Versao-anterior: {previous_date}")
    if diploma.source_url:
        lines.append(f"Fonte: {diploma.source_url}")
    return "\n".join(lines) + "\n"


def diploma_readme(diploma: Diploma, rows: list[tuple[str, str]]) -> str:
    source = "EUR-Lex" if diploma.eu else "Diário da República Eletrónico (DRE)"
    lines = [f"# {diploma.title}", ""]
    if diploma.summary:
        lines += [diploma.summary, ""]
    lines += [
        f"- Identificador: `{diploma.id}`",
        f"- Texto consolidado: {f'[{source}]({diploma.source_url})' if diploma.source_url else source}",
        f"- Registo no leis-portugal: `{diploma.record}`",
        "",
        "Versões consolidadas pela fonte, sem valor oficial: o texto que faz fé é o publicado no "
        + ("Jornal Oficial da União Europeia." if diploma.eu else "Diário da República."),
        f"A estrutura e a ordem dos artigos estão em [`{INDEX_FILE}`]({INDEX_FILE}).",
        "",
        "## Versões",
        "",
        "| Data | Autor da versão |",
        "| --- | --- |",
    ]
    lines += [f"| {when} | {who.replace('|', '/')} |" for when, who in rows]
    return "\n".join(lines) + "\n"


@dataclass
class DiplomaResult:
    diploma: Diploma
    commits: list[VersionCommit]
    stats: Counter[str] = field(default_factory=Counter)


def split_by_act(
    version: dict[str, Any], changes: list[tuple[str, Any]], previous: dict[str, str], folder: str
) -> list[tuple[int, list[tuple[str, Any]]]]:
    """Numa versão produzida por vários atos, os ficheiros que as notas do DRE atribuem a um só.

    Cada fragmento alterado traz uma nota («Alterado pelo/a Artigo 2.º do/a [Lei n.º 23/2012 …](…/23-2012-178501)»).
    Um ficheiro em que as notas novas (as que não estavam na versão anterior) ligam a um só
    dos atos da versão vai num commit desse ato, com a mesma data. Os outros (nenhum ou
    vários atos nas notas, o índice, o README) ficam no commit da versão, com todos os atos."""
    patterns = [re.compile(re.escape(act["dre_path"]) + r"(?![\w-])") if act.get("dre_path") else None for act in version.get("acts") or []]
    groups: dict[int, list[tuple[str, Any]]] = {}
    for path, content in changes:
        name = path[len(folder) + 1 :]
        if content is None or name in (INDEX_FILE, README_FILE):
            continue
        old_notes = {line for line in (previous.get(name) or "").split("\n") if line.startswith(">")}
        new_notes = [line for line in content.split("\n") if line.startswith(">") and line not in old_notes]
        found = {i for i, pattern in enumerate(patterns) if pattern and any(pattern.search(line) for line in new_notes)}
        if len(found) == 1:
            groups.setdefault(found.pop(), []).append((path, content))
    return sorted(groups.items())


def diploma_folder(history_path: Path, data_root: Path) -> str:
    relative = history_path.relative_to(data_root).as_posix()
    return relative[: -len(HISTORY_SUFFIX)]


def diploma_commits(history_path: Path, data_root: Path, *, until: str, keep_formatting: bool | None = None) -> DiplomaResult:
    """Os commits de um diploma, com as mudanças de cada versão em relação à anterior.

    `keep_formatting`: quando um ficheiro só muda na formatação (as mesmas letras e
    algarismos), fica como estava e a linha não passa para o ato seguinte. Por omissão,
    só na UE: o texto original do Jornal Oficial e as consolidações vêm de HTML diferente.
    No DRE, cada versão de um fragmento é uma alteração registada, e fica tal como está."""
    history = load_history(history_path)
    folder = diploma_folder(history_path, data_root)
    record = history_path.with_name(history_path.name[: -len(HISTORY_SUFFIX)] + ".md")
    meta = read_front_matter(record) if record.exists() else {}
    eu = str(history.get("id", "")).startswith("eu:")
    diploma = Diploma(
        folder=folder,
        record=record.relative_to(data_root.parent).as_posix() if record.exists() else f"{folder}.md",
        id=str(history.get("id") or meta.get("id") or ""),
        title=" ".join((meta.get("title") or history.get("id") or folder).split()),
        summary=" ".join(meta["summary"].split()) if meta.get("summary") else None,
        source_url=history.get("consolidated_url"),
        eu=eu,
    )
    if keep_formatting is None:
        keep_formatting = eu
    result = DiplomaResult(diploma=diploma, commits=[])
    stats = result.stats
    stats["diplomas"] += 1
    current: dict[str, str] = {}
    names: dict[str, set[str]] = {}
    ids_by_file: dict[str, set[str]] = {}
    rows: list[tuple[str, str]] = []
    previous_date: str | None = None
    kept = [version for version in history["versions"] if version["date"] <= until]
    preferred = {} if eu else stable_names(history, kept, title=diploma.title)
    trees = {id(version): version_tree(history, version, title=diploma.title, preferred=preferred) for version in kept}
    breaks = structure_changes([trees[id(version)] for version in kept], [id(version) for version in kept])
    for index, version in enumerate(history["versions"]):
        stats["versoes"] += 1
        if version["date"] > until:
            stats["versoes_futuras"] += 1
            continue
        tree = trees[id(version)]
        stats["fragmentos_repetidos"] += tree.repeated
        stats["colisoes_de_nome"] += tree.collisions
        stats["fragmentos_com_o_nome_da_versao_recente"] += tree.renamed
        if not eu:
            for key, path in tree.paths.items():
                fragment_id = history["fragments"][key].get("fragment_id")
                if fragment_id:
                    names.setdefault(str(fragment_id), set()).add(path)
                    ids_by_file.setdefault(path, set()).add(str(fragment_id))
        author = version_author(history, index, version, title=diploma.title)
        if id(version) in breaks:
            stats[f"mudanca_de_estrutura_em_vez_de_{author.kind}"] += 1
            author = Author(EDITOR_NAME, "", "mudanca_de_estrutura")
        stats[f"autor_{author.kind}"] += 1
        if author.kind in ("ato", "atos") and not author.email:
            stats["ato_sem_identificador"] += 1
        if version["date"] < "1970-01-01":
            stats["versoes_antes_de_1970"] += 1
        rows.append((version["date"], author.name))
        wanted = dict(tree.files)
        wanted[INDEX_FILE] = tree.index
        wanted[README_FILE] = diploma_readme(diploma, rows)
        changes: list[tuple[str, Any]] = []
        for path, content in wanted.items():
            old = current.get(path)
            if old == content:
                continue
            if old is not None and path not in (INDEX_FILE, README_FILE):
                if keep_formatting and normalized(old) == normalized(content):
                    stats["ficheiros_so_formatacao"] += 1
                    wanted[path] = old
                    continue
                content, kept = keep_paragraph_numbers(old, content)
                if kept:
                    stats["paragrafos_so_com_outra_numeracao"] += kept
                    wanted[path] = content
                    if content == old:
                        continue
            changes.append((f"{folder}/{path}", content))
        changes += [(f"{folder}/{path}", None) for path in current if path not in wanted]
        groups = split_by_act(version, changes, current, folder) if author.kind == "atos" else []
        for act_index, act_changes in groups:
            act = version["acts"][act_index]
            act_author = Author(
                _clean(short_act_title(act.get("title") or act.get("id") or "")), _clean(act.get("id") or ""), "ato_separado"
            )
            note = (
                f"Esta versão foi produzida por {len(version['acts'])} atos. Este commit tem só os ficheiros em que "
                f"as notas da fonte indicam o/a {act_author.name}; o resto da versão vai no último commit desta data."
            )
            result.commits.append(
                VersionCommit(
                    date=version["date"],
                    folder=folder,
                    author=act_author,
                    message=commit_message(diploma, version, act_author, number=index + 1, previous_date=previous_date, note=note),
                    changes=act_changes,
                )
            )
            stats["commits_separados_por_ato"] += 1
            stats["ficheiros_atribuidos_pelas_notas"] += len(act_changes)
        separated = {path for _, act_changes in groups for path, _ in act_changes}
        current = wanted
        result.commits.append(
            VersionCommit(
                date=version["date"],
                folder=folder,
                author=author,
                message=commit_message(diploma, version, author, number=index + 1, previous_date=previous_date),
                changes=[change for change in changes if change[0] not in separated],
            )
        )
        stats["commits"] += 1 + len(groups)
        stats["ficheiros_alterados"] += len(changes)
        stats["ficheiros_apagados"] += sum(1 for _, content in changes if content is None)
        previous_date = version["date"]
    stats["fragmentos_dre_com_id"] += len(names)
    stats["diplomas_sem_ids"] += not eu and not names
    # O mesmo fragmento do DRE em ficheiros diferentes ao longo das versões: só quando o
    # nome da versão recente estava ocupado nessa versão por outro fragmento (ver `stable_names`).
    stats["fragmentos_dre_em_mais_de_um_ficheiro"] += sum(1 for paths in names.values() if len(paths) > 1)
    # O mesmo ficheiro com fragmentos diferentes do DRE ao longo das versões: o DRE deu um
    # identificador novo ao artigo (substituição, republicação), ou outro artigo passou a usar o nome.
    stats["ficheiros_dre_com_mais_de_um_fragmento"] += sum(1 for ids in ids_by_file.values() if len(ids) > 1)
    stats["ficheiros_dre_com_id"] += len(ids_by_file)
    stats["artigos_na_ultima_versao"] += sum(1 for path in current if path not in (INDEX_FILE, README_FILE))
    return result


# ------------------------------------------------------------------------ fast-import


def _quote_path(path: str) -> str:
    if re.fullmatch(r"[A-Za-z0-9._/-]+", path):
        return path
    return '"' + path.replace("\\", "\\\\").replace('"', '\\"').replace("\n", "\\n") + '"'


class FastImport:
    """Escreve blobs e commits num `git fast-import` (um ramo, `main`, linear)."""

    def __init__(self, repository: Path, *, stream: IO[bytes] | None = None) -> None:
        self.process = None
        if stream is None:
            self.process = subprocess.Popen(
                ["git", "-C", str(repository), "fast-import", "--quiet", "--done"],
                stdin=subprocess.PIPE,
            )
            stream = self.process.stdin
        assert stream is not None
        self.stream = stream
        self.next_mark = 1
        self.last_commit: int | None = None

    def _data(self, payload: bytes) -> None:
        self.stream.write(b"data %d\n" % len(payload))
        self.stream.write(payload)
        self.stream.write(b"\n")

    def blob(self, content: str) -> int:
        mark = self.next_mark
        self.next_mark += 1
        self.stream.write(b"blob\nmark :%d\n" % mark)
        self._data(content.encode("utf-8"))
        return mark

    def commit(self, *, author: Author, when: str, message: str, changes: Iterable[tuple[str, int | None]]) -> int:
        mark = self.next_mark
        self.next_mark += 1
        stamp = git_timestamp(when)
        head = [
            "commit refs/heads/main",
            f"mark :{mark}",
            f"author {author.name} <{author.email}> {stamp} +0000",
            f"committer {COMMITTER} {stamp} +0000",
        ]
        self.stream.write(("\n".join(head) + "\n").encode("utf-8"))
        self._data(message.encode("utf-8"))
        if self.last_commit is not None:
            self.stream.write(b"from :%d\n" % self.last_commit)
        for path, blob in changes:
            line = f"D {_quote_path(path)}" if blob is None else f"M 100644 :{blob} {_quote_path(path)}"
            self.stream.write((line + "\n").encode("utf-8"))
        self.stream.write(b"\n")
        self.last_commit = mark
        return mark

    def close(self) -> None:
        self.stream.write(b"done\n")
        self.stream.close()
        if self.process is not None and self.process.wait() != 0:
            raise RuntimeError(f"git fast-import terminou com o código {self.process.returncode}")


# --------------------------------------------------------------------------- geração


def history_paths(data_root: Path, only: list[str] | None = None) -> list[Path]:
    """Os históricos a converter: todos, ou só os dos registos/pastas/ids pedidos."""
    paths = sorted(data_root.rglob(f"*{HISTORY_SUFFIX}"))
    if not only:
        return paths
    chosen = []
    for path in paths:
        folder = diploma_folder(path, data_root)
        if any(item in (folder, f"{folder}.md", f"data/{folder}.md", f"data/{folder}", str(path)) for item in only):
            chosen.append(path)
    return chosen


def order_commits(results: Iterable[DiplomaResult]) -> Iterator[VersionCommit]:
    """Todos os commits por data e, na mesma data, pela pasta do diploma."""
    commits = [commit for result in results for commit in result.commits]
    commits.sort(key=lambda commit: (commit.date, commit.folder))
    return iter(commits)


def _diploma_work(task: tuple[Path, Path, str]) -> DiplomaResult:
    path, data_root, until = task
    return diploma_commits(path, data_root, until=until)


def _git(repository: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repository), *args], check=True, capture_output=True, text=True).stdout


def generate(
    data_root: Path,
    output: Path,
    *,
    until: str,
    only: list[str] | None = None,
    workers: int = 4,
    readme: Callable[[Counter[str]], str] | None = None,
    checkout: bool = True,
    progress: Callable[[str], None] = lambda message: None,
) -> Counter[str]:
    """Gera o repositório em `output` (que tem de não existir ou estar vazio).

    Os diplomas leem-se em paralelo; os blobs vão para o `git fast-import` à medida que
    chegam, e os commits no fim, por ordem de data. `readme`, se dado, escreve o `README.md`
    da raiz a partir dos números, num último commit do editor com a data `until`."""
    from multiprocessing import Pool

    if output.exists() and any(output.iterdir()):
        raise FileExistsError(f"{output} já existe e não está vazio")
    output.mkdir(parents=True, exist_ok=True)
    _git(output, "init", "-q", "--template=", "-b", "main")
    paths = history_paths(data_root, only)
    progress(f"{len(paths)} histórico(s) a converter")
    stats: Counter[str] = Counter()
    writer = FastImport(output)
    commits: list[VersionCommit] = []
    try:
        with Pool(workers) as pool:
            tasks = [(path, data_root, until) for path in paths]
            for done, result in enumerate(pool.imap(_diploma_work, tasks, chunksize=4), 1):
                stats.update(result.stats)
                scope = "ue" if result.diploma.eu else "pt"
                stats.update({f"{scope}_{key}": value for key, value in result.stats.items()})
                for commit in result.commits:
                    commit.changes = [(path, None if content is None else writer.blob(content)) for path, content in commit.changes]
                commits.extend(result.commits)
                if done % 500 == 0:
                    progress(f"{done}/{len(paths)} diplomas lidos, {len(commits)} commits por escrever")
        commits.sort(key=lambda commit: (commit.date, commit.folder))
        for commit in commits:
            writer.commit(author=commit.author, when=commit.date, message=commit.message, changes=commit.changes)
        if readme is not None:
            blob = writer.blob(readme(stats))
            editor = Author("leis-portugal", "", "editor")
            message = f"README do repositório (histórico gerado com os dados até {until})\n"
            writer.commit(author=editor, when=until, message=message, changes=[(README_FILE, blob)])
    finally:
        writer.close()
    if checkout and commits:
        _git(output, "reset", "-q", "--hard", "main")
    return stats


# ------------------------------------------------------------------------- verificação


class CatFile:
    """`git cat-file --batch`: lê muitos objetos sem um processo por objeto."""

    def __init__(self, repository: Path) -> None:
        self.process = subprocess.Popen(
            ["git", "-C", str(repository), "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE
        )

    def read(self, spec: str) -> str | None:
        assert self.process.stdin is not None and self.process.stdout is not None
        self.process.stdin.write(spec.encode("utf-8") + b"\n")
        self.process.stdin.flush()
        header = self.process.stdout.readline().decode("utf-8").split()
        if len(header) < 3 or header[-1] == "missing":
            return None
        payload = self.process.stdout.read(int(header[2]) + 1)
        return payload[:-1].decode("utf-8")

    def close(self) -> None:
        assert self.process.stdin is not None
        self.process.stdin.close()
        self.process.wait()


def commit_map(repository: Path) -> dict[tuple[str, str], tuple[str, str, str]]:
    """(pasta, número da versão) -> (commit, nome do autor, email do autor), a partir dos campos da
    mensagem. Numa versão separada por atos, fica o último commit (o que tem a versão inteira)."""
    fmt = "%H%x1f%(trailers:key=Pasta,valueonly,separator=%x2C)%x1f%(trailers:key=Versao,valueonly,separator=%x2C)%x1f%an%x1f%ae%x1e"
    found: dict[tuple[str, str], tuple[str, str, str]] = {}
    for entry in _git(repository, "log", f"--format={fmt}", "HEAD").split("\x1e"):
        parts = entry.strip("\n").split("\x1f")
        if len(parts) == 5 and parts[1] and parts[2]:
            found.setdefault((parts[1].strip(), parts[2].strip()), (parts[0], parts[3], parts[4]))
    return found


def verify(
    repository: Path,
    data_root: Path,
    *,
    until: str,
    only: list[str] | None = None,
    progress: Callable[[str], None] = lambda message: None,
) -> tuple[Counter[str], list[str]]:
    """Confere o repositório contra os históricos, versão a versão.

    Para cada versão: há um commit com a pasta e a data; o texto refeito a partir do
    `indice.md` e dos ficheiros desse commit é igual ao do histórico (`expected_text`,
    o texto do `version-at`), exatamente ou a menos da formatação; e o autor é o primeiro
    ato da versão (ou o diploma, no texto original). Devolve as contagens e as falhas."""
    stats: Counter[str] = Counter()
    failures: list[str] = []
    commits = commit_map(repository)
    cat = CatFile(repository)
    paths = history_paths(data_root, only)
    try:
        for done, path in enumerate(paths, 1):
            history = load_history(path)
            folder = diploma_folder(path, data_root)
            record = path.with_name(path.name[: -len(HISTORY_SUFFIX)] + ".md")
            meta = read_front_matter(record) if record.exists() else {}
            title = " ".join((meta.get("title") or history.get("id") or folder).split())
            kept = [version for version in history["versions"] if version["date"] <= until]
            trees = [version_tree(history, version, title=title) for version in kept]
            breaks = structure_changes(trees, [id(version) for version in kept])
            for index, version in enumerate(history["versions"]):
                if version["date"] > until:
                    continue
                stats["versoes"] += 1
                found = commits.get((folder, str(index + 1)))
                if found is None:
                    failures.append(f"{folder} {version['date']}: sem commit")
                    continue
                sha, _name, email = found
                index_text = cat.read(f"{sha}:{folder}/{INDEX_FILE}")
                if index_text is None:
                    failures.append(f"{folder} {version['date']}: sem {INDEX_FILE}")
                    continue
                missing: list[str] = []

                def read(name: str, sha: str = sha, folder: str = folder, missing: list[str] = missing) -> str:
                    content = cat.read(f"{sha}:{folder}/{name}")
                    if content is None:
                        missing.append(name)
                        return "\n"
                    return content

                text = rebuild_text(index_text, read)
                expected = expected_text(history, version, title=title)
                if missing:
                    failures.append(f"{folder} {version['date']}: ficheiros em falta {missing[:3]}")
                elif text == expected:
                    stats["texto_igual"] += 1
                elif [paragraph_key(line) for line in text.split("\n")] == [paragraph_key(line) for line in expected.split("\n")]:
                    stats["texto_igual_a_menos_da_numeracao_dos_paragrafos"] += 1
                elif normalized(text) == normalized(expected):
                    stats["texto_igual_a_menos_da_formatacao"] += 1
                else:
                    failures.append(f"{folder} {version['date']}: texto diferente")
                acts = version.get("acts") or []
                if id(version) in breaks:
                    expected_email = ""
                elif index == 0 and is_original(history, version):
                    expected_email = history.get("id") or ""
                elif index > 0 and acts:
                    expected_email = acts[0].get("id") or ""
                else:
                    expected_email = ""
                if email == expected_email:
                    stats["autor_certo"] += 1
                else:
                    failures.append(f"{folder} {version['date']}: autor <{email}>, esperado <{expected_email}>")
            if done % 1000 == 0:
                progress(f"{done}/{len(paths)} diplomas conferidos")
    finally:
        cat.close()
    stats["versoes_com_commit"] = len(commits)
    stats["commits_no_repositorio"] = int(_git(repository, "rev-list", "--count", "HEAD").strip())
    return stats, failures
