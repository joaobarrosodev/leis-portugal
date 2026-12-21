"""Código Comercial de 1888: texto original e consolidado pelo leis-portugal, sem valor oficial.

O DRE só tem a Carta de Lei de 28/6/1888 que aprova o código (`pt:dre:321492`), sem o articulado. Este script
junta-lhe o código, a partir de duas peças de `consolidacao/codigo-comercial/`:

- `original-1896.txt`: a transcrição diplomática da edição oficial (Imprensa Nacional, 2.ª ed., 1896, «publicação
  official ordenada por decreto de 23 de agosto de 1888»), um parágrafo por linha, como está impresso;
- `alteracoes.yaml`: as alterações e revogações publicadas, cada uma com uma frase do alterador que se confirma letra a
  letra no texto do acervo, e o texto em vigor dos artigos cuja redação mudou, parágrafo a parágrafo, cada um com a
  fonte de onde vem (o original ou um alterador), também confirmado letra a letra.

Gera em `consolidacao/codigo-comercial/`:

- `carta-lei-1888-09-06-321492.md`: o registo da Carta de Lei com o código em anexo, no texto em vigor, com as notas
  «> Alterado/Revogado pelo/a …» em cada artigo e o rótulo de consolidação sem valor oficial;
- `consolidacao.json`: o estado de cada artigo (em vigor, alterado, revogado, revogado em parte, revogado
  tacitamente), para o relatório.

Não escreve no `data/` (regra do `CLAUDE.md`: o `data/` só muda no checkout principal). Com `--aplicar`, grava o registo
em `data/portugal/outros/carta-lei/1888/` e, ao lado, o histórico `carta-lei-1888-09-06-321492.versoes.json`, com duas
versões, a original (1/1/1889) e a consolidada. Isso faz-se no checkout principal, depois da revisão.

Uso: `python consolidacao/codigo_comercial.py [--aplicar]`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path

import yaml


sys.path.insert(0, str(Path(__file__).resolve().parent))

from texto import RAIZ, corpo, front_matter  # noqa: E402


PASTA = RAIZ / "consolidacao" / "codigo-comercial"
REGISTO = RAIZ / "data" / "portugal" / "outros" / "carta-lei" / "1888" / "carta-lei-1888-09-06-321492.md"
NOME = REGISTO.name
ROTULO = (
    "Versão consolidada pelo leis-portugal, sem valor oficial: código transcrito da edição oficial de 1896 "
    "e alterações aplicadas à mão, com cada texto confirmado no alterador"
)
INICIO_VIGENCIA = "1889-01-01"
ANEXO = "## Anexo — Código Comercial"

_ARTIGO_IMPRESSO = re.compile(r"^(?:Artigo|Art\.)\s*(\d+)\.?\s*º?\s*(.*)$")
_DIVISAO = re.compile(r"^(LIVRO|TITULO|TILULO|CAPITULO|SECÇÃO|SUB-SECÇÃO)\s+(\S+)$")
_NIVEL = {"LIVRO": "##", "TITULO": "##", "TILULO": "##", "CAPITULO": "###", "SECÇÃO": "####", "SUB-SECÇÃO": "#####"}
_NOME_DIVISAO = {
    "LIVRO": "Livro",
    "TITULO": "Título",
    "TILULO": "Título",
    "CAPITULO": "Capítulo",
    "SECÇÃO": "Secção",
    "SUB-SECÇÃO": "Subsecção",
}
_ARTIGO_ALTERADOR = re.compile(r"^(?:#{6} )?(?:Artigo|ARTIGO|Art\.)\s+(\d+\.º(?:-[A-Z])?|único)", re.M)


# --- leitura -------------------------------------------------------------------------------------------------


@dataclass
class Artigo:
    numero: int
    paragrafos: list[str]  # o primeiro é o corpo, sem o «Art. N.º» impresso
    impresso: str  # o «Art. N.º» como está impresso
    epigrafe: str | None = None
    notas: list[str] = field(default_factory=list)
    estado: str = "original"


@dataclass
class Divisao:
    tipo: str  # LIVRO, TITULO, …
    numero: str
    epigrafe: str


def ler_original(texto: str, numeracao: list[dict]) -> tuple[list[str], list[Divisao | Artigo], list[str]]:
    """O código em blocos, pela ordem: cabeçalho, divisões e artigos, fecho (a data e a assinatura)."""
    linhas = [linha.strip() for linha in texto.splitlines() if linha.strip()]
    cabecalho: list[str] = []
    blocos: list[Divisao | Artigo] = []
    fecho: list[str] = []
    correcoes = {(c["impresso"], c["depois_de"]): c["certo"] for c in numeracao}
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        divisao = _DIVISAO.match(linha)
        artigo = _ARTIGO_IMPRESSO.match(linha)
        if divisao:
            epigrafe = linhas[i + 1] if i + 1 < len(linhas) else ""
            blocos.append(Divisao(divisao.group(1), divisao.group(2), epigrafe))
            i += 2
            continue
        if artigo:
            anterior = next((b.numero for b in reversed(blocos) if isinstance(b, Artigo)), 0)
            impresso = linha[: len(linha) - len(artigo.group(2))].strip()
            numero = correcoes.get((impresso, anterior), int(artigo.group(1)))
            if numero != anterior + 1:
                raise ValueError(f"numeração fora de ordem: {impresso} depois do art. {anterior}.º")
            blocos.append(Artigo(numero, [artigo.group(2)], impresso))
        elif linha.startswith("Paço, em "):
            fecho.append(linha)
        elif not blocos:
            cabecalho.append(linha)
        elif isinstance(blocos[-1], Artigo):
            blocos[-1].paragrafos.append(linha)
        else:
            raise ValueError(f"texto fora de um artigo: {linha[:60]}")
        i += 1
    return cabecalho, blocos, fecho


def intervalo(texto: str) -> list[int]:
    """«21-23, 104-206» → [21, 22, 23, 104, …]."""
    numeros: list[int] = []
    for parte in texto.split(","):
        a, _, b = parte.strip().partition("-")
        numeros.extend(range(int(a), int(b or a) + 1))
    return numeros


def normalizar(texto: str) -> str:
    texto = re.sub(r"\[([^\]]*)\]\((?:[^()]|\([^()]*\))*\)", r"\1", texto)  # ligações do markdown
    texto = texto.replace("«", "").replace("»", "")
    texto = re.sub(r"§\s*", "§ ", texto)
    return re.sub(r"\s+", " ", texto).strip()


class Acervo:
    """Os alteradores, lidos do `data/` pelo id do DRE."""

    def __init__(self, raiz: Path = RAIZ / "data" / "portugal") -> None:
        self.raiz = raiz
        self._caminhos: dict[str, Path] = {}
        self._cache: dict[str, tuple[dict, str]] = {}

    def caminho(self, id_: str) -> Path:
        if not self._caminhos:
            for f in self.raiz.rglob("*.md"):
                with f.open(encoding="utf-8") as fh:
                    cabeca = fh.read(6000)
                m = re.search(r"^id: (pt:dre:\d+:por)$", cabeca, re.M)
                if m:
                    self._caminhos.setdefault(m.group(1), f)
        if id_ not in self._caminhos:
            raise KeyError(f"{id_} não está no acervo")
        return self._caminhos[id_]

    def ler(self, id_: str) -> tuple[dict, str]:
        if id_ not in self._cache:
            texto = self.caminho(id_).read_text(encoding="utf-8")
            self._cache[id_] = (front_matter(texto), corpo(texto))
        return self._cache[id_]


# --- verificação e notas ------------------------------------------------------------------------------------


def artigo_do_alterador(texto: str, frase: str) -> str:
    """O artigo do alterador onde está a frase (o último título de artigo antes dela)."""
    pos = normalizar(texto).find(normalizar(frase))
    if pos < 0:
        raise ValueError(f"frase não encontrada no alterador: {frase[:80]}")
    # Procura no texto original a posição aproximada, linha a linha.
    alvo = normalizar(frase)[:60]
    artigo = "Artigo único"
    for linha in texto.splitlines():
        m = _ARTIGO_ALTERADOR.match(linha.strip())
        if m:
            artigo = f"Artigo {m.group(1)}"
        if alvo in normalizar(linha):
            return artigo
    return artigo


def em_vigor(meta: dict) -> str | None:
    entrada = (meta.get("entry_into_force") or {}).get("date")
    return entrada or (meta.get("entry_into_force_dates") or [None])[0]


def nota(evento: dict, meta: dict, artigo_alterador: str | None) -> str:
    verbo = {
        "alterado": "Alterado",
        "revogado": "Revogado",
        "revogado-paragrafo": "Revogado o § único",
        "revogado-em-parte": "Revogado em parte",
        "retificado": "Retificado",
        "estendido": "Aplicação alargada",
    }[evento["tipo"]]
    referencia = meta["publication"]["reference"]
    url = meta["source"]["official_url"]
    onde = f"{artigo_alterador} do/a " if artigo_alterador else ""
    texto = f"> {verbo} pelo/a {onde}[{meta['title']} - {referencia}]({url})"
    vigor = evento.get("vigor") or em_vigor(meta)
    if vigor:
        texto += f", em vigor a partir de {vigor}"
    if evento.get("ambito"):
        texto += f": {evento['ambito']}"
    return texto


def verificar_e_anotar(dados: dict, artigos: dict[int, Artigo], divisoes: list[Divisao], acervo: Acervo, original: str) -> list[dict]:
    """Confirma cada frase e cada texto nas fontes e acrescenta as notas e os estados aos artigos.

    Devolve a lista de alteradores aplicados, por data, para o histórico."""
    aplicados: dict[str, dict] = {}
    original_norm = normalizar(original)
    for evento in dados["eventos"]:
        meta, texto = acervo.ler(evento["alterador"])
        artigo_alterador = None
        if not evento.get("sem_texto"):
            if normalizar(evento["prova"]) not in normalizar(texto):
                raise ValueError(f"{evento['alterador']}: a frase não está no texto do acervo: {evento['prova'][:80]}")
            if evento["tipo"] != "retificado":
                artigo_alterador = artigo_do_alterador(texto, evento["prova"])
        aplicados.setdefault(
            evento["alterador"],
            {"id": evento["alterador"], "title": meta["title"], "date": evento.get("vigor") or em_vigor(meta) or meta["publication_date"]},
        )
        if evento["tipo"] == "epigrafe":
            divisao = next(d for d in divisoes if f"{d.tipo} {d.numero}".replace("TILULO", "TITULO") == evento["titulo"])
            divisao.epigrafe = evento["texto"]
            continue
        linha = nota(evento, meta, artigo_alterador)
        for n in intervalo(evento["artigos"]):
            artigo = artigos[n]
            artigo.notas.append(linha)
            if evento["tipo"] == "revogado":
                artigo.estado = "revogado"
            elif evento["tipo"] == "revogado-paragrafo" and artigo.estado != "revogado":
                # O parágrafo vai do «§ …» até ao parágrafo seguinte («§ …») ou ao fim do artigo, com os números.
                inicio = [i for i, p in enumerate(artigo.paragrafos) if p.startswith(evento["paragrafo"])]
                if len(inicio) != 1:
                    raise ValueError(f"art. {n}.º: não encontrei o {evento['paragrafo']} a revogar")
                fim = next(
                    (i for i in range(inicio[0] + 1, len(artigo.paragrafos)) if artigo.paragrafos[i].startswith("§")),
                    len(artigo.paragrafos),
                )
                artigo.paragrafos[inicio[0] : fim] = [f"{evento['paragrafo']} (Revogado.)"]
                artigo.estado = "revogado-em-parte" if artigo.estado == "original" else artigo.estado
            elif evento["tipo"] == "revogado-em-parte" and artigo.estado in ("original", "alterado"):
                artigo.estado = "revogado-em-parte"
            elif evento["tipo"] == "alterado" and artigo.estado == "original":
                artigo.estado = "alterado"
    # Redações em vigor.
    for chave, partes in dados["redacoes"].items():
        artigo = artigos[int(chave)]
        if artigo.estado == "revogado":
            raise ValueError(f"art. {chave}.º tem redação nova mas está revogado")
        if not any(n.startswith("> Alterado") for n in artigo.notas):
            raise ValueError(f"art. {chave}.º tem redação nova mas nenhum evento «alterado»")
        paragrafos = []
        for parte in partes:
            if isinstance(parte, dict):
                fonte, epigrafe = parte["epigrafe"]
                _confirmar(fonte, epigrafe, acervo, original_norm, chave)
                artigo.epigrafe = epigrafe
                continue
            fonte, *resto = parte
            texto_parte = resto[-1]
            _confirmar(fonte, texto_parte, acervo, original_norm, chave)
            if len(resto) == 2:  # renumeração: [original, "4.º", "3.º …"]
                numero_novo = resto[0]
                texto_parte = re.sub(r"^\d+\.º", numero_novo, texto_parte)
            paragrafos.append(texto_parte)
        artigo.paragrafos = paragrafos
    # Revogações tácitas: matéria regulada de novo por inteiro, sem norma revogatória no DRE (decisão do João, 21/12/2026).
    for bloco in dados.get("revogacao_tacita", []):
        for n in intervalo(bloco["artigos"]):
            artigo = artigos[n]
            if artigo.estado != "original":
                raise ValueError(f"art. {n}.º já tem o estado «{artigo.estado}» e também está na revogação tácita")
            artigo.notas.append(f"> Nota do leis-portugal: {bloco['nota']}")
            artigo.estado = "revogado-tacitamente"
    return sorted(aplicados.values(), key=lambda a: a["date"])


def _confirmar(fonte: str, texto: str, acervo: Acervo, original_norm: str, chave: str) -> None:
    alvo = normalizar(texto)
    onde = original_norm if fonte == "original" else normalizar(acervo.ler(fonte)[1])
    if alvo not in onde:
        raise ValueError(f"art. {chave}.º: texto não encontrado em {fonte}: {texto[:80]}")


# --- escrita ---------------------------------------------------------------------------------------------------


def _titulo_artigo(artigo: Artigo) -> str:
    titulo = f"###### Artigo {artigo.numero}.º"
    return f"{titulo} — {artigo.epigrafe}" if artigo.epigrafe else titulo


def _divisao(divisao: Divisao) -> str:
    nome = _NOME_DIVISAO[divisao.tipo]
    numero = divisao.numero.capitalize() if divisao.tipo == "LIVRO" else divisao.numero
    return f"{_NIVEL[divisao.tipo]} {nome} {numero} — {divisao.epigrafe}"


def markdown_codigo(cabecalho: list[str], blocos: list[Divisao | Artigo], fecho: list[str], *, consolidado: bool) -> str:
    partes = [ANEXO]
    if not consolidado:
        partes.extend(cabecalho[1:])  # «CODIGO COMMERCIAL» já está no título do anexo
    for bloco in blocos:
        if isinstance(bloco, Divisao):
            partes.append(_divisao(bloco))
            continue
        partes.append(_titulo_artigo(bloco))
        if consolidado and bloco.estado in ("revogado", "revogado-tacitamente"):
            partes.append("(Revogado.)")
        else:
            partes.extend(bloco.paragrafos)
        if consolidado:
            partes.extend(reversed(bloco.notas))  # a mais recente primeiro, como no DRE
    partes.extend(fecho)
    return "\n\n".join(p for p in partes if p)


def _sem_anexo(corpo_registo: str) -> str:
    """O corpo do registo da Carta de Lei sem um anexo do código que já lá esteja."""
    return corpo_registo.split(f"\n{ANEXO}\n", 1)[0].rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--aplicar", action="store_true", help="copia o registo e o histórico para o data/")
    args = parser.parse_args(argv)

    sys.path.insert(0, str(RAIZ / "src"))
    from acervo import historico  # noqa: E402  (consolidacao/acervo.py)

    from leis_portugal.domain.history import render_version, summarize  # noqa: E402
    from leis_portugal.domain.record import LegalRecord  # noqa: E402
    from leis_portugal.infrastructure.markdown import render_markdown  # noqa: E402
    from leis_portugal.infrastructure.repository import Acervo as AcervoRepo  # noqa: E402

    dados = yaml.safe_load((PASTA / "alteracoes.yaml").read_text(encoding="utf-8"))
    original = (PASTA / "original-1896.txt").read_text(encoding="utf-8")
    cabecalho, blocos, fecho = ler_original(original, dados["numeracao_impressa"])
    artigos = {b.numero: b for b in blocos if isinstance(b, Artigo)}
    if sorted(artigos) != list(range(1, 750)):
        raise ValueError("o código não tem os artigos 1.º a 749.º")
    markdown_original = markdown_codigo(cabecalho, blocos, fecho, consolidado=False)

    acervo = Acervo()
    aplicados = verificar_e_anotar(dados, artigos, [b for b in blocos if isinstance(b, Divisao)], acervo, original)
    markdown_consolidado = markdown_codigo(cabecalho, blocos, fecho, consolidado=True)

    texto_registo = REGISTO.read_text(encoding="utf-8")
    meta = front_matter(texto_registo)
    carta = _sem_anexo(corpo(texto_registo)).strip()
    corpo_original = f"{carta}\n\n{markdown_original}\n"
    corpo_consolidado = f"{carta}\n\n{markdown_consolidado}\n"

    ultima = aplicados[-1]["date"]
    versoes = [
        {"date": INICIO_VIGENCIA, "future": False, "acts": [], "changes": []},
        {
            "date": ultima,
            "future": False,
            "acts": [{"id": a["id"], "title": a["title"]} for a in aplicados],
            "changes": [f"{a['title']} ({a['date']})" for a in aplicados],
        },
    ]
    dados_hist = historico(meta["id"], meta["title"], corpo_original, corpo_consolidado, versoes)
    dados_hist["consolidated_by"] = (
        "leis-portugal (consolidacao/codigo_comercial.py): edição oficial de 1896 e alterações confirmadas no acervo"
    )
    assert render_version(dados_hist, dados_hist["versions"][-1], title=meta["title"]).strip().endswith(markdown_consolidado.strip()[-200:])

    meta["legal_status"] = "partially_in_force"
    ja = {r["target"] for r in meta.get("relationships") or []}
    for evento in dados["eventos"]:
        if evento["alterador"] in ja:
            continue
        ja.add(evento["alterador"])
        meta_alt, _ = acervo.ler(evento["alterador"])
        meta.setdefault("relationships", []).append(
            {
                "type": "repealed_by" if evento["tipo"].startswith("revogado") else "amended_by",
                "target": evento["alterador"],
                "label": f"{nota(evento, meta_alt, None)[2:]} (relação acrescentada pelo leis-portugal: não está na lista do DRE)",
                "source": meta_alt["source"]["official_url"],
                "date": meta_alt["publication_date"],
            }
        )
    meta["version"] = {"kind": "consolidated", "label": ROTULO, "language": "por", "consolidation_date": ultima}
    resumo = summarize(dados_hist, NOME.replace(".md", ".versoes.json"))
    meta["version_history"] = asdict(resumo)
    meta.setdefault("provenance", {})["notes"] = (
        "Texto do Código Comercial transcrito da edição oficial (Imprensa Nacional, 2.ª ed., 1896, publicação ordenada "
        "pelo Decreto de 23/8/1888; digitalização do Google Livros, id gg4yAQAAMAAJ) e consolidado pelo leis-portugal, "
        "sem valor oficial, com as alterações publicadas no Diário do Governo e no Diário da República. Método, fontes e "
        "lacunas: consolidacao/codigo-comercial/README.md."
    )
    registo = LegalRecord.from_dict(meta)
    AcervoRepo(RAIZ).validate(registo)
    saida = PASTA / NOME
    saida.write_text(render_markdown(registo.to_dict(), corpo_consolidado), encoding="utf-8")

    estados: dict[str, list[int]] = {}
    for artigo in artigos.values():
        estados.setdefault(artigo.estado, []).append(artigo.numero)
    (PASTA / "consolidacao.json").write_text(
        json.dumps({"alteradores": aplicados, "estados": estados}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    print(f"Artigos: {len(artigos)}. " + ", ".join(f"{k}: {len(v)}" for k, v in sorted(estados.items())))
    print(f"Alteradores confirmados no acervo: {len(aplicados)}; versão consolidada de {ultima}.")
    print(f"Escrito: {saida.relative_to(RAIZ)} (o histórico de versões só se grava com --aplicar)")
    if args.aplicar:
        repo = AcervoRepo(RAIZ)
        repo.save(registo, corpo_consolidado, target=REGISTO)
        repo.write_history(REGISTO, dados_hist)
        print(f"Aplicado a {REGISTO.relative_to(RAIZ)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
