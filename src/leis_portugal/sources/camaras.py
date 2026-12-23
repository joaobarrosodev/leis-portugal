"""Regulamentos publicados nos sites das câmaras municipais que usam a plataforma da Wiremaze.

Pelo levantamento de 23/12/2026 (`reports/camaras-levantamento.md`), 77 das 308 câmaras têm endereços
desta plataforma. A página dos regulamentos tem sempre as mesmas peças:

- as pastas são ligações para a própria página com `folders_list_<n>_folder_id=<id>`, ou páginas abaixo dela;
- as páginas seguintes de uma pasta são ligações com `folder_id=<id>&page_documents=<p>`, às vezes num `<nav>`;
- os documentos estão em `/<câmara>/uploads/document/file/<id>/<nome>` ou
  `/<câmara>/uploads/writer_file/document/<id>/<nome>`.

**Condições.** Cada câmara é uma fonte com as suas condições. Só se recolhe das que estão em `SITES`
sem `impedimento`, depois de lidas as condições do site, e o `robots.txt` é lido e respeitado em cada
corrida. Um site com barreira a robôs falha e fica registado; não se contorna.

**Dados pessoais.** O texto guarda-se como vem, só em local e fora do git (por omissão em
`recolhas/camaras/<câmara>.jsonl`), com a contagem do que parece ser um contacto ou um nome em
`alertas_dados_pessoais`. Nada se publica sem a limpeza comum e sem medir o que escapa.
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterator
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from typing import Any
from urllib.parse import parse_qs, urljoin, urlsplit
from urllib.robotparser import RobotFileParser

from bs4 import BeautifulSoup

from leis_portugal.errors import FetchError, MetadataError
from leis_portugal.infrastructure.http import USER_AGENT, HttpClient
from leis_portugal.sources import pdftext
from leis_portugal.sources.decisions import sha256
from leis_portugal.sources.dgsi import personal_data_alerts
from leis_portugal.sources.recolha_local import JsonlStore
from leis_portugal.sources.tcontas import safe_extract


MIN_INTERVAL = 2.0
# Uma lista de regulamentos tem dezenas de pastas; mais do que isto é sinal de que se saiu dela.
MAX_PAGES = 300


@dataclass(frozen=True)
class Site:
    slug: str
    nome: str
    lista: str  # endereço da página dos regulamentos
    impedimento: str | None = None  # condição do site que obriga a pedir autorização antes de recolher
    outras: tuple[str, ...] = ()  # mais páginas de regulamentos, quando o site não as junta numa só

    @property
    def host(self) -> str:
        return urlsplit(self.lista).netloc


_INCORPORAR = "o conteúdo não pode ser integrado noutro site sem autorização expressa do município"

SITES: dict[str, Site] = {
    site.slug: site
    for site in (
        Site("caminha", "Município de Caminha", "https://www.cm-caminha.pt/viver/documentacao/regulamentos"),
        Site("leiria", "Município de Leiria", "https://www.cm-leiria.pt/apoio-ao-municipe/balcao-virtual/documentos/regulamentos-municipais"),
        Site("montalegre", "Município de Montalegre", "https://www.cm-montalegre.pt/cidadao/balcao-online/regulamentos"),
        Site(
            "odivelas", "Município de Odivelas",
            "https://www.cm-odivelas.pt/transparencia-e-participacao/documentos-e-informacao-publica/regulamentos-e-normativos",
        ),
        Site("palmela", "Município de Palmela", "https://www.cm-palmela.pt/balcao-unico/regulamentos"),
        Site(
            "ponta-delgada", "Município de Ponta Delgada",
            "https://www.cm-pontadelgada.pt/municipe/regulamentos-codigos-regimentos-e-formularios/regulamentos",
        ),
        Site("vinhais", "Município de Vinhais", "https://www.cm-vinhais.pt/balcao-virtual/normas-e-regulamentos"),
        Site(
            "alfandega-da-fe", "Município de Alfândega da Fé",
            "https://www.cm-alfandegadafe.pt/viver/documentacao/regulamentos-municipais",
        ),
        Site("alijo", "Município de Alijó", "https://www.cm-alijo.pt/municipio/documentacao/regulamentos-municipais"),
        Site("alvaiazere", "Município de Alvaiázere", "https://www.cm-alvaiazere.pt/balcao-virtual/regulamentos"),
        Site("anadia", "Município de Anadia", "https://www.cm-anadia.pt/balcao-virtual/loja-do-municipe/regulamentos"),
        Site(
            "arcos-de-valdevez", "Município de Arcos de Valdevez",
            "https://www.cmav.pt/viver/administracao-e-territorio/administracao-municipal/normas-e-regulamentos/regulamentos",
        ),
        Site("armamar", "Município de Armamar", "https://www.cm-armamar.pt/municipio/regulamentos-e-consulta-publica"),
        Site("aveiro", "Município de Aveiro", "https://www.cm-aveiro.pt/servicos/regulamentos"),
        Site(
            "carrazeda-de-ansiaes", "Município de Carrazeda de Ansiães",
            "https://www.cm-carrazedadeansiaes.pt/balcao-virtual/documentos-online/regulamentos-municipais",
        ),
        Site(
            "carregal-do-sal", "Município de Carregal do Sal",
            "https://www.cm-carregal.pt/municipio/camara-municipal/documentacao/regulamentos-e-planos",
        ),
        Site("chaves", "Município de Chaves", "https://www.chaves.pt/viver/normas-e-regulamentos-municipais"),
        Site(
            "esposende", "Município de Esposende",
            "https://www.municipio.esposende.pt/municipio/camara-municipal/atos-oficiais-e-documentacao/regulamentos",
        ),
        Site("gois", "Município de Góis", "https://www.cm-gois.pt/balcao-digital/regulamentos-municipais"),
        Site(
            "grandola", "Município de Grândola",
            "https://www.cm-grandola.pt/autarquia/concursos-procedimentos-concursais-avisos-editais-regulamentos-documentos-varios?folders_list_122_folder_id=39",
        ),
        Site("ilhavo", "Município de Ílhavo", "https://www.cm-ilhavo.pt/viver/edificio-regulamentar-do-municipio-de-ilhavo"),
        Site("macedo-de-cavaleiros", "Município de Macedo de Cavaleiros", "https://www.cm-macedodecavaleiros.pt/informar/regulamentos"),
        Site(
            "marinha-grande", "Município da Marinha Grande",
            "https://www.cm-mgrande.pt/agir/documentos/regulamentos-e-editais/regulamentos",
        ),
        Site("matosinhos", "Município de Matosinhos", "https://www.cm-matosinhos.pt/municipe/divulgacao-legal/regulamentos"),
        Site("mesao-frio", "Município de Mesão Frio", "https://www.cm-mesaofrio.pt/pages/517"),
        Site(
            "mirandela", "Município de Mirandela",
            "https://www.cm-mirandela.pt/viver/cidadania-e-participacao/apoio-ao-municipe/regulamentos",
        ),
        Site("mogadouro", "Município de Mogadouro", "https://www.mogadouro.pt/municipio/documentacao-15?folders_list_80_folder_id=16"),
        Site(
            "moimenta-da-beira", "Município de Moimenta da Beira",
            "https://www.cm-moimenta.pt/municipio/camara-municipal/administracao-e-gestao-municipal/regulamentos-municipais",
        ),
        Site("moita", "Município da Moita", "https://www.cm-moita.pt/balcao-virtual/regulamentos"),
        Site("mortagua", "Município de Mortágua", "https://www.cm-mortagua.pt/autarquia/camara-municipal/regulamentos-e-taxas"),
        Site("murtosa", "Município da Murtosa", "https://www.cm-murtosa.pt/pages/685"),
        Site("nazare", "Município da Nazaré", "https://www.cm-nazare.pt/informar/apoio-ao-municipe/regulamentos"),
        Site(
            "obidos", "Município de Óbidos",
            "https://www.cm-obidos.pt/municipio/transparencia-e-participacao-publica/regulamentos-e-planos",
        ),
        Site(
            "odemira", "Município de Odemira",
            "https://www.cm-odemira.pt/municipio/gestao-municipal/documentos-e-transparencia/regulamentos",
        ),
        Site(
            "oliveira-do-bairro", "Município de Oliveira do Bairro",
            "https://www.cm-olb.pt/municipio/camara-municipal/documentos-e-regulamentos/regulamentos",
        ),
        Site("pampilhosa-da-serra", "Município de Pampilhosa da Serra", "https://www.cm-pampilhosadaserra.pt/balcao-virtual/regulamentos"),
        Site(
            "paredes", "Município de Paredes",
            "https://www.cm-paredes.pt/apoio-ao-cidadao/documentacao/regulamentos-normas-e-resolucoes",
        ),
        Site("penamacor", "Município de Penamacor", "https://www.cm-penamacor.pt/autarquia/camara-municipal/regulamentos"),
        Site(
            "peniche", "Município de Peniche",
            "https://www.cm-peniche.pt/municipio/camara-municipal/documentacao/regulamentos-municipais",
        ),
        Site(
            "peso-da-regua", "Município do Peso da Régua",
            "https://www.cm-pesoregua.pt/municipio/documentacao/regulamentos-planos-e-taxas",
        ),
        Site(
            "ponte-de-lima", "Município de Ponte de Lima",
            "https://www.cm-pontedelima.pt/servicos/apoio-ao-municipe/documentos/normas-e-regulamentos",
        ),
        Site(
            "porto-de-mos", "Município de Porto de Mós", "https://www.municipio-portodemos.pt/pages/1345",
            outras=(
                "https://www.municipio-portodemos.pt/pages/1674",
                "https://www.municipio-portodemos.pt/pages/1027",
                "https://www.municipio-portodemos.pt/pages/1210",
                "https://www.municipio-portodemos.pt/pages/868?folders_list_20_folder_id=273",
                "https://www.municipio-portodemos.pt/pages/868?folders_list_20_folder_id=229",
                "https://www.municipio-portodemos.pt/pages/868?folders_list_20_folder_id=226",
            ),
        ),
        Site(
            "santa-cruz-da-graciosa", "Município de Santa Cruz da Graciosa",
            "https://www.cm-graciosa.pt/municipio/camara-municipal/documentacao/regulamentos-e-tarifarios",
        ),
        Site(
            "sao-joao-da-pesqueira", "Município de São João da Pesqueira",
            "https://www.sjpesqueira.pt/participar/regulamentos-e-documentacao/regulamentos",
        ),
        Site("satao", "Município de Sátão", "https://www.cm-satao.pt/balcao-virtual/documentos/regulamentos"),
        Site("sesimbra", "Município de Sesimbra", "https://www.sesimbra.pt/municipio/camara-municipal/normas-e-regulamentos"),
        Site(
            "sever-do-vouga", "Município de Sever do Vouga",
            "https://www.cm-sever.pt/atender/atendimento-balcao-unico/procedimentos-regulamentados/regulamentos",
        ),
        Site("sines", "Município de Sines", "https://www.sines.pt/pages/299"),
        Site("tarouca", "Município de Tarouca", "https://www.cm-tarouca.pt/pages/203?folders_list_12_folder_id=38"),
        Site(
            "vagos", "Município de Vagos",
            "https://www.cm-vagos.pt/municipio/camara-municipal/documentacao?folders_list_85_folder_id=62",
        ),
        Site("vale-de-cambra", "Município de Vale de Cambra", "https://www.cm-valedecambra.pt/p/regulamentos"),
        Site("valongo", "Município de Valongo", "https://www.cm-valongo.pt/servicos/documentacao?folders_list_60_folder_id=44"),
        Site("valpacos", "Município de Valpaços", "https://valpacos.pt/municipio/documentacao/regulamentos-municipais"),
        Site(
            "vila-do-conde", "Município de Vila do Conde",
            "https://www.cm-viladoconde.pt/municipio/camara-municipal/documentos/regulamentos-e-taxas",
        ),
        Site("vila-flor", "Município de Vila Flor", "https://www.cm-vilaflor.pt/viver/balcao-virtual/documentos/regulamentos-municipais"),
        Site(
            "vila-franca-de-xira", "Município de Vila Franca de Xira",
            "https://www.cm-vfxira.pt/municipio/camara-municipal/regulamentos-e-editais/regulamentos",
        ),
        Site("vila-nova-de-cerveira", "Município de Vila Nova de Cerveira", "https://www.cm-vncerveira.pt/pages/139"),
        Site(
            "vimioso", "Município de Vimioso",
            "https://www.cm-vimioso.pt/municipio/camara-municipal/documentacao-autarquica/publicacoes?folders_list_3_folder_id=20",
        ),
        Site(
            "agueda", "Município de Águeda",
            "https://www.cm-agueda.pt/balcao-virtual/requerimentos-e-informacoes/regulamentos",
            impedimento="as condições autorizam a reprodução com indicação da fonte, mas noutro ponto exigem autorização escrita",
        ),
        Site(
            "guimaraes", "Município de Guimarães",
            "https://www.cm-guimaraes.pt/municipio/camara-municipal/publicacoes/regulamentos",
            impedimento=_INCORPORAR,
        ),
        Site(
            "braganca", "Município de Bragança",
            "https://www.cm-braganca.pt/transparencia/comunicacao/regulamentos-e-despachos",
            impedimento="os termos de utilização proíbem copiar ou publicar os textos sem autorização prévia, por escrito",
        ),
        Site(
            "figueira-da-foz", "Município da Figueira da Foz",
            "https://www.cm-figfoz.pt/pages/726",
            impedimento="o robots.txt fecha o site aos agentes de IA, entre eles os da Anthropic",
        ),
        Site(
            "lagoa-algarve", "Município de Lagoa",
            "https://www.cm-lagoa.pt/ficha-tecnica/avisos-legais/termos-de-utilizacao-e-condicoes-gerais-de-acesso",
            impedimento=_INCORPORAR,
        ),
        Site(
            "murca", "Município de Murça",
            "https://www.cm-murca.pt/ficha-tecnica/avisos-legais/termos-de-utilizacao-e-condicoes-gerais-de-acesso",
            impedimento=_INCORPORAR,
        ),
        Site(
            "sabrosa", "Município de Sabrosa",
            "https://www.sabrosa.pt/autarquia/documentacao/documentos-municipais/regulamentos",
            impedimento=_INCORPORAR,
        ),
        Site(
            "santo-tirso", "Município de Santo Tirso",
            "https://www.cm-stirso.pt/termos-de-utilizacao-e-condicoes-gerais-de-acesso",
            impedimento=_INCORPORAR,
        ),
    )
}


@dataclass(frozen=True)
class Listed:
    url: str
    titulo: str
    pasta: str | None

    @property
    def doc_id(self) -> str:
        """«document/2058» ou «writer_file/17»: os dois tipos de ficheiro numeram-se à parte."""
        match = _DOCUMENT.search(urlsplit(self.url).path)
        assert match is not None
        return f"{'writer_file' if match.group('writer') else 'document'}/{match.group('writer') or match.group('file')}"


@dataclass
class Regulation:
    """Um documento da página de regulamentos, como se grava em `recolhas/camaras/`."""

    id: str
    doc_id: str
    municipio: str
    titulo: str
    pasta: str | None
    url: str
    lista: str
    projeto: bool = False
    pagina_do_dr: bool = False
    texto: str | None = None
    paginas: int | None = None
    alertas_dados_pessoais: dict[str, int] = field(default_factory=dict)
    sha256: str = ""
    recolhido_em: str = ""

    def to_record(self) -> dict[str, Any]:
        return asdict(self)


_DOCUMENT = re.compile(r"/uploads/(?:document/file/(?P<file>\d+)|writer_file/document/(?P<writer>\d+))/[^/]+$")
_FOLDER_KEY = re.compile(r"^(?:folders_list_\d+_)?folder_id$")
_DRAFT = re.compile(r"\bproje[c]?to\s+d[eo]\b|\bconsulta\s+p[úu]blica\b|\bin[íi]cio\s+d[eo]\s+procedimento\b|\bproposta\s+de\b", re.I)
_GAZETTE = re.compile(r"Di[áa]rio\s+da\s+Rep[úu]blica\s*,?\s*(?:[-–—]\s*)?2\.?\s*[ªa]\s*s[ée]rie", re.I)
GAZETTE_HEAD = 1500


def parse_page(content: str, url: str, lista: str | None = None) -> tuple[list[Listed], list[str]]:
    """Os documentos de uma página da lista e as ligações para as pastas e páginas seguintes."""
    soup = BeautifulSoup(content, "html.parser")
    pages = [link["href"] for link in soup.select("nav a[href*='page_documents=']")]
    for tag in soup(["script", "style", "nav", "header", "footer"]):
        tag.decompose()
    host = urlsplit(url).netloc
    below = urlsplit(lista or url).path.rstrip("/") + "/"  # há câmaras com uma página por tema, abaixo da lista
    # Quando a lista é uma pasta de uma página com mais documentos, só se desce: a ligação para a pasta
    # de cima levaria às atas, aos concursos e ao resto. A mesma página pode ter outras listas de pastas,
    # com outro número em «folders_list_<n>», que também não são dos regulamentos (Vimioso).
    inside_folder = _folder_id(lista or url) is not None
    documents: dict[str, Listed] = {}
    following: list[str] = []
    for link in soup("a", href=True):
        target = urljoin(url, link["href"])
        parts = urlsplit(target)
        if parts.netloc != host:
            continue
        label = re.sub(r"\s+", " ", link.get_text(" ", strip=True))
        if _DOCUMENT.search(parts.path):
            if label and target not in documents:
                documents[target] = Listed(url=target, titulo=label, pasta=None)
        elif inside_folder:
            below_this = "folder" in link.get("class", []) and _folder_key(target) == _folder_key(lista or url)
            if _folder_id(target) and _same_list(url, parts.path) and (below_this or _folder_id(target) == _folder_id(url)):
                following.append(target)
        elif parts.path.startswith(below) or (_folder_id(target) and _same_list(url, parts.path)):
            following.append(target)
    for href in pages:
        target = urljoin(url, href)
        same_folder = not inside_folder or _folder_id(target) == _folder_id(url)
        if urlsplit(target).netloc == host and _folder_id(target) and _same_list(url, urlsplit(target).path) and same_folder:
            following.append(target)
    return list(documents.values()), list(dict.fromkeys(target.partition("#")[0] for target in following))


def _folder_key(url: str) -> str | None:
    """«folder_id» ou «folders_list_<n>_folder_id», conforme o que o endereço traz."""
    return next((key for key in parse_qs(urlsplit(url).query) if _FOLDER_KEY.match(key)), None)


def _folder_id(url: str) -> str | None:
    key = _folder_key(url)
    return parse_qs(urlsplit(url).query)[key][0] if key else None


def _same_list(url: str, path: str) -> bool:
    """A pasta é da mesma página, ou é a paginação, que a plataforma escreve como «/726?folder_id=…»."""
    return path == urlsplit(url).path or re.fullmatch(r"/(?:pages/)?\d+", path) is not None


def is_draft(titulo: str, pasta: str | None) -> bool:
    return bool(_DRAFT.search(titulo) or (pasta and _DRAFT.search(pasta)))


def is_gazette_page(text: str | None) -> bool:
    """O PDF é a própria página do Diário da República (o cabeçalho vem no princípio do texto)."""
    return bool(text and _GAZETTE.search(text[:GAZETTE_HEAD]))


class CamarasClient:
    def __init__(self, http: HttpClient | None = None) -> None:
        self.http = http or HttpClient(min_interval=MIN_INTERVAL)
        self._robots: dict[str, RobotFileParser] = {}

    def allowed(self, url: str) -> bool:
        host = urlsplit(url).netloc
        if host not in self._robots:
            parser = RobotFileParser()
            try:
                parser.parse(self.http.get(f"https://{host}/robots.txt").text.splitlines())
            except FetchError as exc:
                if "HTTP 404" not in str(exc):
                    raise  # sem saber o que o site permite, não se recolhe
                parser.parse([])
            self._robots[host] = parser
        return self._robots[host].can_fetch(USER_AGENT, url)

    def _get(self, url: str):
        if not self.allowed(url):
            raise FetchError(f"O robots.txt não permite {url}")
        return self.http.get(url)

    def listing(self, site: Site) -> Iterator[Listed]:
        """Percorre as pastas e as páginas da lista; cada documento sai uma vez."""
        queue: list[tuple[str, str | None, str]] = [(start, None, start) for start in (site.lista, *site.outras)]
        seen_pages = {site.lista, *site.outras}
        seen_documents: set[str] = set()
        visited = 0
        while queue:
            url, folder, start = queue.pop(0)
            visited += 1
            if visited > MAX_PAGES:
                raise MetadataError(f"{site.slug}: mais de {MAX_PAGES} páginas na lista de regulamentos")
            content = self._get(url).text
            documents, following = parse_page(content, url, start)
            for item in documents:
                if item.doc_id not in seen_documents:
                    seen_documents.add(item.doc_id)
                    yield Listed(url=item.url, titulo=item.titulo, pasta=folder)
            names = folder_names(content, url)
            for target in following:
                if target not in seen_pages:
                    seen_pages.add(target)
                    queue.append((target, names.get(target) or folder, start))

    def document(self, listed: Listed) -> bytes:
        return self._get(listed.url).content


def folder_names(content: str, url: str) -> dict[str, str]:
    soup = BeautifulSoup(content, "html.parser")
    return {
        urljoin(url, link["href"]): re.sub(r"\s+", " ", link.get_text(" ", strip=True))
        for link in soup.select("a.folder[href]")
    }


def to_regulation(site: Site, listed: Listed, content: bytes, *, retrieved_at: str | None = None) -> Regulation:
    extracted = safe_extract(content) if content.startswith(b"%PDF") else None
    text = extracted.text if extracted else None
    return Regulation(
        id=f"pt:camara:{site.slug}:{listed.doc_id}",
        doc_id=listed.doc_id,
        municipio=site.nome,
        titulo=listed.titulo,
        pasta=listed.pasta,
        url=listed.url,
        lista=site.lista,
        projeto=is_draft(listed.titulo, listed.pasta),
        pagina_do_dr=is_gazette_page(text),
        texto=text,
        paginas=extracted.pages if extracted else None,
        alertas_dados_pessoais=personal_data_alerts(None, text),
        sha256=sha256(content),
        recolhido_em=retrieved_at or datetime.now(UTC).replace(microsecond=0).isoformat(),
    )


@dataclass
class RunSummary:
    listed: int = 0
    skipped: int = 0
    saved: int = 0
    failed: int = 0
    with_text: int = 0
    from_gazette: int = 0
    drafts: int = 0


def collect(
    client: CamarasClient,
    store: JsonlStore,
    slugs: list[str],
    *,
    limit: int | None = None,
    progress: Callable[[str], None] = lambda message: None,
) -> RunSummary:
    """Recolhe o que ainda não está gravado, câmara a câmara; `limit` conta por câmara."""
    summary = RunSummary()
    for slug in slugs:
        site = SITES[slug]
        if site.impedimento:
            progress(f"{slug}: não se recolhe ({site.impedimento})")
            continue
        done = store.collected(slug)
        taken = 0
        try:
            for listed in client.listing(site):
                summary.listed += 1
                if listed.doc_id in done:
                    summary.skipped += 1
                    continue
                if limit is not None and taken >= limit:
                    break
                taken += 1
                try:
                    regulation = to_regulation(site, listed, client.document(listed))
                except (FetchError, MetadataError, pdftext.OcrTimeout) as exc:
                    store.fail(slug, {"doc_id": listed.doc_id, "url": listed.url, "erro": str(exc)})
                    summary.failed += 1
                    continue
                store.append(slug, regulation.to_record())
                summary.saved += 1
                summary.with_text += bool(regulation.texto)
                summary.from_gazette += regulation.pagina_do_dr
                summary.drafts += regulation.projeto
        except (FetchError, MetadataError) as exc:
            store.fail(slug, {"url": site.lista, "erro": str(exc)})
            summary.failed += 1
            progress(f"{slug}: a lista falhou ({exc})")
            continue
        progress(f"{slug}: {taken} documentos pedidos nesta corrida")
    return summary
