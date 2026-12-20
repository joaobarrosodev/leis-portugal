"""Leitura dos registos do acervo para a consolidação: corpo, artigos e números.

O corpo de um registo divide-se em segmentos que, juntos, dão o texto original letra a letra:
os artigos (`###### Artigo N.º — Epígrafe` e as linhas até ao título seguinte) e o resto
(preâmbulo, títulos de capítulos e de anexos). Só os artigos alterados são reescritos, por
isso os outros ficam iguais por construção.

Cada artigo fica identificado pela parte onde está, como em `avaliacao/comum.py`: "" para o
diploma e o título do anexo (`## Anexo …`) para o resto. Aqui o título do anexo reconhece-se
também em maiúsculas (`## ANEXO`), que o `comum.py` não reconhece.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml


RAIZ = Path(__file__).resolve().parents[1]

_ARTIGO = re.compile(r"^#{6} Artigo (\S+)(?: — (.*))?$")
_ANEXO = re.compile(r"^## (Anexo\b.*)$", re.I)
_TITULO = re.compile(r"^#{1,5} ")
_NOTA = re.compile(r"^> (Alterado|Aditado|Revogado|Retificado|Republicado)", re.I)
_LIGACAO_MD = re.compile(r"\[([^\]]*)\]\((?:[^()]|\([^()]*\))*\)")
_LIGACAO_HTML = re.compile(r"<a [^>]*>(.*?)</a>")


def corpo(markdown: str) -> str:
    """O texto do registo sem o cabeçalho YAML."""
    if markdown.startswith("---\n"):
        fim = markdown.find("\n---\n", 4)
        if fim != -1:
            return markdown[fim + 5 :]
    return markdown


CONSOLIDADO_AQUI = "Versão consolidada pelo leis-portugal"
_PUBLICADOS: dict[str, str] = {}


def publicado(caminho: Path) -> str:
    """O corpo do registo como foi publicado.

    Os registos que `consolidacao/acervo.py` aplicou ao acervo têm em `data/` o texto em vigor;
    o publicado é o `texto_original` da entrada da verificação às cegas (a da última ronda em
    que o diploma esteve), que o `acervo.py` confirmou ser o que estava em `data/`.
    """
    markdown = caminho.read_text(encoding="utf-8")
    meta = front_matter(markdown)
    if not str((meta.get("version") or {}).get("label") or "").startswith(CONSOLIDADO_AQUI):
        return corpo(markdown)
    if not _PUBLICADOS:
        rondas = (RAIZ / "consolidacao" / "verificacao").glob("entrada-piloto*.jsonl")
        # Por ordem de ronda e, na escala, de lote: `entrada-piloto-6-lote-02.jsonl`.
        for entrada in sorted(rondas, key=lambda p: [int(n) for n in re.findall(r"\d+", p.name)] or [1]):
            for linha in entrada.read_text(encoding="utf-8").splitlines():
                d = json.loads(linha)
                _PUBLICADOS[d["id"]] = d["texto_original"]
    if meta["id"] not in _PUBLICADOS:
        # O Código Comercial (`consolidacao/codigo_comercial.py`) não passou pela verificação às cegas: o publicado
        # é a primeira versão do histórico, o texto da edição oficial.
        historico = caminho.with_name(caminho.stem + ".versoes.json")
        dados = json.loads(historico.read_text(encoding="utf-8")) if historico.exists() else {}
        if str(dados.get("consolidated_by") or "").startswith("leis-portugal (consolidacao/codigo_comercial.py"):
            fragmentos = dados["fragments"]
            blocos = [fragmentos[c]["markdown"] for c in dados["versions"][0]["fragments"] if fragmentos[c]["markdown"]]
            return "\n\n".join(blocos).strip() + "\n"
        raise ValueError(f"{caminho}: consolidado pelo leis-portugal sem entrada da verificação às cegas")
    return _PUBLICADOS[meta["id"]]


ANEXOS = RAIZ / "consolidacao" / "anexos"
# Uma ligação a uma imagem do DR como o DRE a escreve, às vezes com os parênteses repetidos:
# "[[(ver quadro no documento original)](https://files…pdf)](https://files…pdf)".
IMAGEM_DR = re.compile(r"\[+\(ver [^)\]]*\)(?:\]\(https://files\.diariodarepublica\.pt/[^)\s]+\))+")


def com_anexos(texto: str, id_: str) -> str:
    """O texto com as imagens do DR trocadas pela transcrição de `consolidacao/anexos/<id>.json`,
    quando existe (ver `consolidacao/anexos.py`). A transcrição diz quantas imagens o texto tem e
    a que ocorrência corresponde cada uma; se o texto não bate, é um erro e não uma troca às cegas."""
    caminho = ANEXOS / (id_.replace(":", "_") + ".json")
    if not caminho.exists():
        return texto
    dados = json.loads(caminho.read_text(encoding="utf-8"))
    imagens = list(IMAGEM_DR.finditer(texto))
    if len(imagens) != dados["imagens_no_texto"]:
        raise ValueError(f"{caminho.name}: o texto tem {len(imagens)} imagens e a transcrição espera {dados['imagens_no_texto']}")
    trocas = {t["ocorrencia"]: t["texto"] for t in dados["transcricoes"]}
    partes, fim = [], 0
    for n, m in enumerate(imagens, 1):
        if n in trocas:
            partes += [texto[fim : m.start()], trocas[n]]
            fim = m.end()
    return "".join(partes) + texto[fim:]


def alterador(caminho: Path) -> str:
    """O texto de um alterador para a consolidação: o publicado, com as imagens transcritas."""
    texto = publicado(caminho)
    return com_anexos(texto, str(front_matter(caminho.read_text(encoding="utf-8")).get("id") or ""))


def front_matter(markdown: str) -> dict:
    if not markdown.startswith("---\n"):
        return {}
    fim = markdown.find("\n---\n", 4)
    return yaml.safe_load(markdown[4:fim]) or {} if fim != -1 else {}


def sem_ligacoes(texto: str) -> str:
    """O texto sem as ligações Markdown e HTML (fica o texto da ligação)."""
    return _LIGACAO_HTML.sub(r"\1", _LIGACAO_MD.sub(r"\1", texto))


def normalizar(texto: str) -> str:
    """Espaços colapsados e aspas tipográficas uniformes, para comparar letra a letra."""
    texto = texto.replace(" ", " ").replace("’", "'").replace("“", '"').replace("”", '"')
    return re.sub(r"\s+", " ", texto).strip()


def sem_abreviaturas(texto: str) -> str:
    """"n.º", "n.os" e "art." sem o ponto, para as expressões que param no fim da frase."""
    return re.sub(r"\b(n|art|arts)\.\s*", r"\1 ", texto, flags=re.I)


def numero_artigo(numero: str) -> str:
    """`3.º`, `3º`, `3.°` e `3` ficam iguais: `3.º`; `4.º-A` e `4-A` ficam `4.º-A`."""
    m = re.match(r"^(\d+)\s*\.?\s*[º°o]?\s*(?:[-–]\s*([A-Z]{1,2}))?\.?$", numero.strip())
    if not m:
        return numero.strip()
    return f"{m.group(1)}.º" + (f"-{m.group(2)}" if m.group(2) else "")


# --- Segmentos do corpo ---------------------------------------------------------------------


@dataclass
class Artigo:
    parte: str
    numero: str
    epigrafe: str
    linhas: list[str]  # o bloco tal como está no registo, a começar pelo título

    @property
    def chave(self) -> str:
        return f"{self.parte}::{self.numero}" if self.parte else self.numero

    @property
    def texto(self) -> str:
        """O corpo do artigo sem o título e sem as notas do DRE."""
        return "\n".join(l for l in self.linhas[1:] if not _NOTA.match(l)).strip()

    @property
    def notas(self) -> list[str]:
        return [l for l in self.linhas[1:] if _NOTA.match(l)]


@dataclass
class Corpo:
    segmentos: list[Artigo | list[str]] = field(default_factory=list)

    @property
    def artigos(self) -> list[Artigo]:
        return [s for s in self.segmentos if isinstance(s, Artigo)]

    def artigo(self, parte: str, numero: str) -> Artigo | None:
        """O artigo com esta chave. Quando a chave se repete na mesma parte (o decreto que aprova
        e o regulamento que vem a seguir sem título de anexo), "4.º#2" é a segunda ocorrência."""
        numero, _, ordem = numero.partition("#")
        iguais = [a for a in self.artigos if a.parte == parte and a.numero == numero]
        k = int(ordem) if ordem.isdigit() else 1
        return iguais[k - 1] if 0 < k <= len(iguais) else None

    def chaves_unicas(self) -> dict[int, str]:
        """A chave de cada artigo (por `id`) com "#k" a partir da segunda ocorrência."""
        vistos: dict[str, int] = {}
        chaves = {}
        for a in self.artigos:
            vistos[a.chave] = vistos.get(a.chave, 0) + 1
            chaves[id(a)] = a.chave if vistos[a.chave] == 1 else f"{a.chave}#{vistos[a.chave]}"
        return chaves

    def partes(self) -> list[str]:
        return list(dict.fromkeys(a.parte for a in self.artigos))

    def texto(self) -> str:
        linhas: list[str] = []
        for s in self.segmentos:
            linhas.extend(s.linhas if isinstance(s, Artigo) else s)
        return "\n".join(linhas)


def dividir(texto: str) -> Corpo:
    """O corpo em segmentos; `dividir(t).texto() == t`."""
    resultado = Corpo()
    parte = ""
    atual: list[str] = []
    artigo: Artigo | None = None

    def fechar() -> None:
        nonlocal atual, artigo
        if artigo is not None:
            artigo.linhas = atual
            resultado.segmentos.append(artigo)
        elif atual:
            resultado.segmentos.append(atual)
        atual, artigo = [], None

    for linha in texto.split("\n"):
        cabecalho = _ARTIGO.match(linha)
        if cabecalho:
            fechar()
            artigo = Artigo(parte, numero_artigo(cabecalho.group(1)), (cabecalho.group(2) or "").strip(), [])
        elif _TITULO.match(linha):
            if artigo is not None:
                fechar()
            anexo = _ANEXO.match(linha)
            if anexo:
                parte = anexo.group(1).strip()
        atual.append(linha)
    fechar()
    return resultado


def com_titulos(texto: str) -> str | None:
    """Um corpo sem `###### Artigo` com os títulos que o parser da fase 3 encontra.

    `parse_articles` (`src/leis_portugal/domain/articles.py`) reconhece os artigos em texto
    corrido ("Artigo 1.º", "Art. 1.º - …", a epígrafe na linha seguinte) e os títulos noutros
    formatos ("###### ARTIGO 1.º"). Aqui só se reescrevem essas linhas: a linha do artigo passa
    a `###### Artigo N.º — Epígrafe` (o texto que vinha na mesma linha fica no parágrafo
    seguinte), a linha da epígrafe sai, e um anexo em texto corrido ("ANEXO I") passa a
    `## ANEXO I`. As outras linhas ficam como estão.

    Devolve None quando não há artigos, quando uma linha não se encontra ou quando a divisão
    resultante não dá os mesmos artigos (números repetidos sem anexo que os separe, por exemplo).
    """
    from leis_portugal.domain import articles as fase3

    artigos = [a for a in fase3.parse_articles(texto) if a.kind == "artigo" and not a.quoted]
    if not artigos:
        return None
    linhas = texto.split("\n")
    trocas: dict[int, list[str]] = {}
    i, parte = 0, ""
    for a in artigos:
        if a.part != parte:
            parte = a.part
            j = next((k for k in range(i, len(linhas)) if linhas[k].strip() == a.part), None)
            if j is not None and not linhas[j].startswith("#"):
                trocas[j] = [f"## {linhas[j].strip()}"]
            elif j is None and not any(re.match(rf"^##\s+{re.escape(a.part)}\s*$", l) for l in linhas[i:]):
                return None  # parte implícita (a numeração recomeça sem título)
        while i < len(linhas):
            s = linhas[i].strip()
            m = fase3._HEADING_ARTICLE.match(s) or (fase3._PLAIN_ARTICLE.match(s) if not s.startswith("#") else None)
            if m and fase3._clean_number(m.group("number")) == a.number and (not a.source_line or s == a.source_line):
                break
            i += 1
        else:
            return None
        if s.startswith("#"):
            epigrafe, primeira = (m.group("heading") or m.group("heading2") or "").strip(), ""
        else:
            epigrafe, primeira = fase3._plain_rest(m.group("rest"))
        novo = [f"###### Artigo {a.number}" + (f" — {a.heading}" if a.heading else "")]
        if a.heading and not epigrafe:
            # A epígrafe estava na linha seguinte: sai, com a linha vazia que a seguia.
            k = next((k for k in range(i + 1, len(linhas)) if linhas[k].strip()), None)
            if k is None or fase3._split_heading(linhas[k].strip()) != a.heading:
                return None
            trocas.update({x: [] for x in range(i + 1, k + 1)})
        elif epigrafe != a.heading:
            return None
        trocas[i] = novo + (["", primeira] if primeira else [])
        i += 1
    resultado = "\n".join(l for k, linha in enumerate(linhas) for l in trocas.get(k, [linha]))
    if _artigo_escapado(dividir(resultado)):
        return None
    esperado = [(a.part, numero_artigo(a.number)) for a in artigos]
    obtido = [(a.parte, a.numero) for a in dividir(resultado).artigos]
    if obtido != esperado or len(set(obtido)) != len(obtido):
        return None
    return resultado


_ARTIGO_SOLTO = re.compile(r"^Art(?:igo)?\.?\s*(\d+)\s*[.:]?\s*[º°]?\s*[.:-]?\s+\S")


def _artigo_escapado(corpo_: Corpo) -> bool:
    """Uma linha "Art. 12. …" ou "Art. 220:º …" dentro de outro artigo, com o número que falta
    entre o artigo e o seguinte: o parser não a reconheceu e o artigo ficaria colado ao anterior."""
    artigos = corpo_.artigos
    for atual, seguinte in zip(artigos, artigos[1:] + [None], strict=False):
        de = int(re.match(r"\d+", atual.numero).group()) if re.match(r"\d+", atual.numero) else None
        ate = int(re.match(r"\d+", seguinte.numero).group()) if seguinte and re.match(r"\d+", seguinte.numero) else None
        if de is None:
            continue
        for linha in atual.linhas[1:]:
            m = _ARTIGO_SOLTO.match(linha.strip())
            if m and int(m.group(1)) > de and (ate is None or int(m.group(1)) < ate):
                return True
    return False


# --- Referências a um diploma ---------------------------------------------------------------


def padrao_diploma(titulo: str) -> re.Pattern[str] | None:
    """Expressão que reconhece o diploma no texto de outro: `Decreto-Lei n.º 380/97` também
    como `Decreto-Lei n.o 380/97`, `Decreto-Lei 380/97` ou `Decreto-Lei n.º 380/1997`."""
    titulo = re.sub(r"\s*\(.*\)$", "", titulo).strip()
    m = re.match(r"^(.*?)\s+n\.?\s*[º°o]\s*(\S+)$", titulo)
    if not m:
        return None
    rotulo, numero = m.groups()
    rotulo_re = r"[\s-]+".join(re.escape(p) for p in re.split(r"[\s-]+", rotulo))
    partes = numero.split("/")
    if len(partes) >= 2 and re.fullmatch(r"\d{2}", partes[1]):
        partes[1] = f"(?:19|20)?{partes[1]}"
    elif len(partes) >= 2 and re.fullmatch(r"(19|20)\d{2}", partes[1]):
        partes[1] = f"(?:{partes[1][:2]})?{partes[1][2:]}"
    else:
        partes = [re.escape(p) for p in partes]
    numero_re = "/".join(p if p.startswith("(?:") else re.escape(p) for p in partes)
    return re.compile(
        rf"(?<![\w-]){rotulo_re}\s+(?:n\.?\s*[º°o]\.?\s*)?{numero_re}(?![\w/]|-[A-Z]\b)", re.I
    )


_QUALQUER_DIPLOMA = re.compile(
    r"(?<![\w-])(?:Decreto[\s-]Lei|Decreto Legislativo Regional|Decreto Regulamentar(?: Regional)?|Decreto|"
    r"Lei Orgânica|Lei Constitucional|Lei|Portaria|Despacho Normativo|Despacho|Resolução do Conselho de Ministros|"
    r"Resolução da Assembleia da República|Resolução|Regulamento|Aviso|Decreto do Governo)"
    r"\s+(?:n\.?\s*[º°o]\.?\s*)?\d+(?:-[A-Z]+)?(?:/\d{2,4})?(?:/[A-Z])?(?:/M)?",
    re.I,
)


def diplomas_em(texto: str) -> list[re.Match[str]]:
    """Todas as referências a diplomas num texto (sem ligações)."""
    return list(_QUALQUER_DIPLOMA.finditer(texto))


def artigos_alteradores(texto: str, titulo: str) -> list[Artigo]:
    """Os artigos do diploma que altera que mencionam o original."""
    padrao = padrao_diploma(titulo)
    if padrao is None:
        return []
    return [a for a in dividir(texto).artigos if padrao.search(sem_ligacoes("\n".join(a.linhas)))]


# Diplomas que o `juntar` de `llm_completo.py` e de `llm_corrido.py` não reescreve: as exclusões feitas
# à mão depois de ler a resposta (`llm/exclusoes.json`, id → motivo; p. ex. um revogado por inteiro que o
# LLM devolveu com todos os artigos "(Revogado.)") e os 18 grandes, juntados por `llm_gigantes.py`
# (`llm/gigantes-ids.txt`). Sem isto, voltar a correr `juntar` desfazia-os.
EXCLUSOES = RAIZ / "consolidacao" / "llm" / "exclusoes.json"
GIGANTES = RAIZ / "consolidacao" / "llm" / "gigantes-ids.txt"


def exclusoes() -> dict[str, str]:
    return json.loads(EXCLUSOES.read_text(encoding="utf-8")) if EXCLUSOES.exists() else {}


def gigantes() -> set[str]:
    return set(GIGANTES.read_text(encoding="utf-8").split()) if GIGANTES.exists() else set()


def linhas_anteriores(ficheiro: Path) -> dict[str, dict]:
    """As entradas de um `juntados-*.jsonl` como estão, para manter as que o `juntar` não refaz."""
    if not ficheiro.exists():
        return {}
    return {d["id"]: d for d in map(json.loads, ficheiro.read_text(encoding="utf-8").splitlines()) if d}
