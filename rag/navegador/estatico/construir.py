"""O acervo em páginas estáticas ligadas entre si, para o assistente de quem pergunta as ler sem servidor nosso.

Protótipo de 07/12/2026, **não publicado** (`rag/navegador/estatico/README.md`). A ideia: o Claude, o ChatGPT ou o
Gemini de quem pergunta abre uma página de entrada e segue as ligações até ao artigo, como faria num site. A pergunta
fica na conversa da pessoa; o alojamento só vê que páginas se abrem, e nós não recebemos nada.

Lê o índice da pesquisa (o texto que a aplicação usa, com as redações anteriores e as notas de revogação) e escreve,
em `--saida` (por omissão `.cache/estatico/site`, fora do git):

- `index.md`: a entrada, com os tipos de diploma e a ligação aos códigos;
- `codigos.md`: os códigos e leis gerais pelo nome, com a ligação ao diploma;
- `t/<tipo>/index.md` e `t/<tipo>/<ano>.md`: os diplomas de cada tipo e ano, pelo número, com o estado e o sumário;
- `d/<diploma>.md`: o diploma inteiro, se couber numa página; se não, o índice dos artigos com a ligação para
  `d/<diploma>/<n>.md`, páginas de artigos seguidos com até `LIMITE` caracteres.

Cada artigo tem uma âncora `a<ordem>` (a ordem do pedaço no índice), que não muda entre páginas: `<diploma>#a<ordem>`
identifica o artigo. `manifesto.tsv` liga cada âncora ao documento e à chave do índice, para medir.

    python rag/navegador/estatico/construir.py [--indice rag/indice/indice.sqlite] [--catalogo exports/catalogo.jsonl.gz] [--saida …]
"""

from __future__ import annotations

import argparse
import gzip
import json
import re
import shutil
import sqlite3
import sys
from collections import defaultdict
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[3]
LIMITE = 40_000  # caracteres por página: cabe na leitura de páginas dos assistentes sem ser cortada
SUMARIO = 220  # caracteres do sumário nas listas
ESTADOS = {"in_force": "em vigor", "partially_in_force": "parcialmente em vigor", "not_in_force": "não está em vigor",
           "repealed": "revogado", "unknown": "vigência desconhecida"}
AVISO = ("Informação jurídica, não consulta jurídica: este texto não substitui a consulta do Diário da República nem um "
         "advogado. O que o projeto consolida não tem valor oficial; só os documentos oficiais fazem fé.")
_NAO_SLUG = re.compile(r"[^a-z0-9]+")


def slug(documento: str) -> str:
    """`pt:dre:632906:por` → `pt-dre-632906`; `eu:celex:32016R0679:por` → `eu-celex-32016r0679`."""
    partes = documento.split(":")
    if partes and partes[-1] == "por":
        partes = partes[:-1]
    return _NAO_SLUG.sub("-", ":".join(partes).lower()).strip("-")


def _numero_ordenavel(numero: str | None) -> tuple:
    """«7/2009» antes de «12/2009»; o que não é número vai para o fim, pela ordem do texto."""
    m = re.match(r"\D*(\d+)", numero or "")
    return (0, int(m.group(1)), numero or "") if m else (1, 0, numero or "")


def _linha_sumario(sumario: str | None) -> str:
    s = " ".join((sumario or "").split())
    return s if len(s) <= SUMARIO else s[: SUMARIO - 1].rstrip() + "…"


def _cabecalho(d: dict, oficial: str | None) -> list[str]:
    linhas = [f"# {d['titulo']}", ""]
    if d.get("sumario"):
        linhas += [" ".join(d["sumario"].split()), ""]
    estado = ESTADOS.get(d.get("legal_status") or "unknown", d.get("legal_status") or "")
    factos = [f"Tipo: {d['tipo']}", f"Número: {d['numero'] or '—'}", f"Data: {d['data'] or '—'}", f"Estado: {estado}"]
    if d.get("versao") == "consolidated":
        factos.append(f"Texto consolidado pelo projeto, até {d.get('data_consolidacao') or '—'} (sem valor oficial)")
    linhas += [" · ".join(factos), ""]
    if oficial:
        linhas += [f"Fonte oficial: {oficial}", ""]
    linhas += [f"> {AVISO}", ""]
    return linhas


def _artigo(pedaco: tuple, anteriores: list[tuple]) -> str:
    """Um artigo: a âncora, o rótulo, o texto, as notas e as redações anteriores."""
    ordem, parte, numero, epigrafe, chave, rotulo, texto, notas, desde, ate = pedaco
    if numero:
        titulo = f"Artigo {numero}" + (f" — {epigrafe}" if epigrafe else "")
    else:
        titulo = epigrafe or "Texto"
    linhas = [f'<a id="a{ordem}"></a>', f"### {titulo}", ""]
    if ate:
        linhas += [f"*Redação de {desde or '?'} a {ate}; não há redação posterior no acervo.*", ""]
    elif desde:
        linhas += [f"*Em vigor desde {desde}.*", ""]
    linhas += [(texto or "").strip(), ""]
    if notas and notas.strip():
        linhas += ["Notas: " + " ".join(notas.split()), ""]
    for _, _, _, _, _, _, t, n, de, a in anteriores:
        linhas += [f"Redação anterior (de {de or '?'} a {a or '?'}):", "", (t or "").strip(), ""]
        if n and n.strip():
            linhas += ["Notas: " + " ".join(n.split()), ""]
    return "\n".join(linhas)


def _artigos(pedacos: list[tuple]) -> list[tuple[str, tuple, str]]:
    """[(parte, pedaço, texto)] pela ordem do diploma: os em vigor com as suas redações anteriores juntas, e os que só
    têm redações passadas (sem redação em vigor) com a última."""
    por_chave: dict[str, list[tuple]] = defaultdict(list)
    for p in pedacos:
        por_chave[p[4]].append(p)
    saida = []
    vistos = set()
    for p in pedacos:
        chave = p[4]
        if chave in vistos:
            continue
        grupo = por_chave[chave]
        abertos = [x for x in grupo if x[9] is None]
        if p[9] is not None and abertos:
            continue  # a redação anterior sai com a em vigor
        if chave and p[2]:  # artigos numerados: uma entrada por chave
            vistos.add(chave)
            principal = abertos[0] if abertos else max(grupo, key=lambda x: (x[9] or "", x[0]))
            anteriores = sorted((x for x in grupo if x is not principal and x[9] is not None), key=lambda x: x[8] or "", reverse=True)
            saida.append((principal[1] or "", principal, _artigo(principal, anteriores)))
        else:  # blocos sem número: cada um por si
            saida.append((p[1] or "", p, _artigo(p, [])))
    return saida


def _paginas(artigos: list[tuple[str, tuple, str]]) -> list[list[tuple[str, tuple, str]]]:
    paginas, atual, tamanho = [], [], 0
    for a in artigos:
        if atual and tamanho + len(a[2]) > LIMITE:
            paginas.append(atual)
            atual, tamanho = [], 0
        atual.append(a)
        tamanho += len(a[2])
    if atual:
        paginas.append(atual)
    return paginas


def _corpo(artigos: list[tuple[str, tuple, str]]) -> list[str]:
    linhas, parte_atual = [], None
    for parte, _, texto in artigos:
        if parte != parte_atual:
            linhas += [f"## {parte or 'Articulado'}", ""]
            parte_atual = parte
        linhas.append(texto)
    return linhas


def escrever_diploma(saida: Path, d: dict, oficial: str | None, pedacos: list[tuple], manifesto) -> int:
    """Escreve a página do diploma (e as dos artigos, se for grande). Devolve o número de ficheiros."""
    s = slug(d["id"])
    cab = _cabecalho(d, oficial)
    voltar = f"[Lista de {d['tipo']} de {(d['data'] or '')[:4] or 'sem data'}](../t/{d['tipo']}/{(d['data'] or '')[:4] or 'sem-data'}.md) · [Entrada](../index.md)"
    if not pedacos:
        texto = cab + ["O texto deste diploma não está no acervo. Consulta-o na fonte oficial.", "", voltar, ""]
        (saida / "d" / f"{s}.md").write_text("\n".join(texto), encoding="utf-8")
        return 1
    artigos = _artigos(pedacos)
    for _, p, _ in artigos:
        manifesto.write(f"{s}\ta{p[0]}\t{d['id']}\t{p[4]}\n")
    if sum(len(a[2]) for a in artigos) <= LIMITE:
        (saida / "d" / f"{s}.md").write_text("\n".join(cab + [voltar, ""] + _corpo(artigos)), encoding="utf-8")
        return 1
    paginas = _paginas(artigos)
    (saida / "d" / s).mkdir(parents=True, exist_ok=True)
    entradas: list[tuple[int, str | None, str]] = []  # (página, parte nova ou None, linha do índice)
    parte_atual = None
    for n, pagina in enumerate(paginas, 1):
        for parte, p, _ in pagina:
            if parte != parte_atual:
                entradas.append((n, parte or "Articulado", ""))
                parte_atual = parte
            entradas.append((n, None, f"- [{_nome(p)}]({s}/{n}.md#a{p[0]})"))
        anterior = f"[página anterior]({n - 1}.md) · " if n > 1 else ""
        seguinte = f" · [página seguinte]({n + 1}.md)" if n < len(paginas) else ""
        topo = [f"# {d['titulo']} — página {n} de {len(paginas)}", "",
                f"{anterior}[índice do diploma](../{s}.md){seguinte}", "", f"> {AVISO}", ""]
        (saida / "d" / s / f"{n}.md").write_text("\n".join(topo + _corpo(pagina)), encoding="utf-8")
    completo = _linhas_indice(entradas)
    indice = cab + [voltar, ""]
    if sum(len(x) + 1 for x in completo) <= LIMITE:
        indice += [f"O texto está em {len(paginas)} páginas. Índice dos artigos (cada ligação abre o artigo):", ""] + completo
        (saida / "d" / f"{s}.md").write_text("\n".join(indice) + "\n", encoding="utf-8")
        return 1 + len(paginas)
    # Índice grande demais para uma página: aqui, as páginas com o intervalo de artigos; os nomes dos artigos
    # (as epígrafes) em páginas de índice à parte, para se procurar pelo tema.
    blocos = _paginas([("", None, linha) for linha in completo])
    indice += [f"O texto está em {len(paginas)} páginas, com estes artigos:", ""]
    for n, pagina in enumerate(paginas, 1):
        numerados = [p for _, p, _ in pagina if p[2]]
        if numerados:
            intervalo = f"artigos {numerados[0][2]} a {numerados[-1][2]}" if len(numerados) > 1 else f"artigo {numerados[0][2]}"
        else:
            intervalo = "texto sem artigos"
        partes = list(dict.fromkeys(parte or "Articulado" for parte, _, _ in pagina))
        indice.append(f"- [Página {n}]({s}/{n}.md): {intervalo} ({'; '.join(partes)})")
    indice += ["", f"Os nomes de todos os artigos, para procurar pelo tema, estão em {len(blocos)} páginas de índice:", ""]
    indice += [f"- [Índice {k}]({s}/indice-{k}.md)" for k in range(1, len(blocos) + 1)]
    for k, bloco in enumerate(blocos, 1):
        topo = [f"# {d['titulo']} — índice dos artigos, {k} de {len(blocos)}", "", f"[índice do diploma](../{s}.md)", ""]
        corpo = [linha.replace(f"]({s}/", "](") for _, _, linha in bloco]
        (saida / "d" / s / f"indice-{k}.md").write_text("\n".join(topo + corpo) + "\n", encoding="utf-8")
    (saida / "d" / f"{s}.md").write_text("\n".join(indice) + "\n", encoding="utf-8")
    return 1 + len(paginas) + len(blocos)


def _nome(p: tuple) -> str:
    numero, epigrafe = p[2], p[3]
    nome = f"Artigo {numero}" if numero else (epigrafe or "Texto")
    if numero and epigrafe:
        nome += f" — {epigrafe}"
    if p[9] is not None:
        nome += f" (sem redação em vigor desde {p[9]})"
    return nome


def _linhas_indice(entradas: list[tuple[int, str | None, str]]) -> list[str]:
    linhas = []
    for _, parte, linha in entradas:
        if parte is not None:
            linhas += ["", f"## {parte}", ""]
        else:
            linhas.append(linha)
    return linhas


def _listas(saida: Path, docs: list[dict]) -> int:
    por_tipo: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    for d in docs:
        por_tipo[d["tipo"]][(d["data"] or "")[:4] or "sem-data"].append(d)
    ficheiros = 0
    for tipo, anos in por_tipo.items():
        pasta = saida / "t" / tipo
        pasta.mkdir(parents=True, exist_ok=True)
        linhas = [f"# {tipo}", "", "[Entrada](../../index.md)", "",
                  "Por ano de publicação (número de diplomas). Os anos com muitos diplomas estão em várias páginas, pelo número.", ""]
        for ano in sorted(anos, reverse=True):
            lista = sorted(anos[ano], key=lambda d: _numero_ordenavel(d["numero"]))
            itens = [(d, f"- [{d['titulo']}](../../d/{slug(d['id'])}.md) — {d['data'] or '—'} — "
                         f"{ESTADOS.get(d.get('legal_status') or 'unknown', '')} — {_linha_sumario(d['sumario'])}") for d in lista]
            grupos, atual, tamanho = [], [], 0
            for d, linha in itens:
                if atual and tamanho + len(linha) > LIMITE:
                    grupos.append(atual)
                    atual, tamanho = [], 0
                atual.append((d, linha))
                tamanho += len(linha) + 1
            grupos.append(atual)
            nomes = [f"{ano}.md" if k == 0 else f"{ano}-{k + 1}.md" for k in range(len(grupos))]
            if len(grupos) == 1:
                linhas.append(f"- [{ano}]({ano}.md) ({len(lista)})")
            else:
                saltos = ", ".join(f"[n.º {g[0][0]['numero'] or '?'} a {g[-1][0]['numero'] or '?'}]({nomes[k]})" for k, g in enumerate(grupos))
                linhas.append(f"- {ano} ({len(lista)}): {saltos}")
            for k, grupo in enumerate(grupos):
                navegar = ["[Todos os anos](index.md)"]
                if k > 0:
                    navegar.append(f"[página anterior]({nomes[k - 1]})")
                if k < len(grupos) - 1:
                    navegar.append(f"[página seguinte]({nomes[k + 1]})")
                titulo = f"# {tipo} de {ano}" + (f", página {k + 1} de {len(grupos)}" if len(grupos) > 1 else "")
                corpo = [titulo, "", " · ".join(navegar) + " · [Entrada](../../index.md)", "",
                         "Cada linha: o diploma (ligação para o texto), a data, o estado e o sumário.", ""]
                corpo += [linha for _, linha in grupo]
                (pasta / nomes[k]).write_text("\n".join(corpo) + "\n", encoding="utf-8")
                ficheiros += 1
        (pasta / "index.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
        ficheiros += 1
    return ficheiros


def _codigos(con: sqlite3.Connection) -> list[tuple[str, str, str]]:
    """[(nome, documento, parte)] dos códigos em vigor com pelo menos 20 artigos, como a pesquisa os conhece."""
    sys.path.insert(0, str(RAIZ / "src"))
    sys.path.insert(0, str(RAIZ))
    from rag.pesquisa import Pesquisa  # noqa: PLC0415 (só aqui: a construção do resto não precisa da pesquisa)

    p = Pesquisa.__new__(Pesquisa)  # só o `codigos()`, sem abrir o reranker
    p.con, p._codigos = con, None
    saida, vistos = [], set()
    # Primeiro os nomes dos anexos («Anexo — CÓDIGO DO TRABALHO»), depois os tirados do sumário; um diploma só uma vez.
    pares = sorted(((nome, doc, parte) for nome, ps in Pesquisa.codigos(p).items() for doc, parte in ps
                    if nome.startswith(("codigo ", "constituicao"))), key=lambda x: (not x[2], x[0]))
    for nome, documento, parte in pares:
        if (documento, parte) in vistos or any(d == documento for d, _ in vistos if not parte):
            continue
        titulo, estado = con.execute("SELECT titulo, legal_status FROM documentos WHERE id = ?", (documento,)).fetchone()
        if estado in ("repealed", "not_in_force"):
            continue
        abertos = con.execute("SELECT count(*) FROM pedacos WHERE documento = ? AND parte = ? AND ate IS NULL AND numero != ''",
                              (documento, parte)).fetchone()[0]
        if abertos < 20:
            continue
        vistos.add((documento, parte))
        legivel = parte.removeprefix("Anexo — ").strip() if parte else nome
        if estado == "partially_in_force":
            titulo += " (parcialmente em vigor)"
        saida.append((legivel[:1].upper() + legivel[1:].lower(), documento, titulo))
    return sorted(saida)


def construir(indice: Path, catalogo: Path | None, saida: Path) -> dict:
    con = sqlite3.connect(f"file:{indice}?immutable=1", uri=True)
    oficiais = {}
    if catalogo and catalogo.exists():
        with gzip.open(catalogo, "rt", encoding="utf-8") as f:
            for linha in f:
                x = json.loads(linha)
                if x.get("official_url"):
                    oficiais[x["id"]] = x["official_url"]
    # Escreve numa pasta nova e só troca no fim: um erro a meio não deixa o site antigo apagado.
    final, saida = saida, saida.with_name(saida.name + ".novo")
    shutil.rmtree(saida, ignore_errors=True)
    (saida / "d").mkdir(parents=True)
    colunas = ("id", "titulo", "tipo", "numero", "data", "sumario", "legal_status", "versao", "data_consolidacao")
    docs = [dict(zip(colunas, linha, strict=True)) for linha in con.execute(f"SELECT {', '.join(colunas)} FROM documentos ORDER BY id")]
    ficheiros = 0
    paginas_grandes = 0
    com_texto = set()
    consulta = ("SELECT ordem, parte, numero, epigrafe, chave, rotulo, texto, notas, desde, ate "
                "FROM pedacos WHERE documento = ? ORDER BY ordem")  # pelo índice `pedacos_documento`
    with (saida / "manifesto.tsv").open("w", encoding="utf-8") as manifesto:
        for d in docs:
            pedacos = con.execute(consulta, (d["id"],)).fetchall()
            n = escrever_diploma(saida, d, oficiais.get(d["id"]), pedacos, manifesto)
            ficheiros += n
            paginas_grandes += n > 1
            if pedacos:
                com_texto.add(d["id"])
    ficheiros += _listas(saida, docs)
    codigos = _codigos(con)
    linhas = ["# Códigos e leis gerais", "", "[Entrada](index.md)", "",
              "Cada código está no diploma que o aprova; a ligação abre o índice dos artigos.", ""]
    linhas += [f"- {nome}: [{titulo}](d/{slug(doc)}.md)" for nome, doc, titulo in codigos]
    (saida / "codigos.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")
    tipos = defaultdict(int)
    for d in docs:
        tipos[d["tipo"]] += 1
    entrada = [
        "# Leis de Portugal: o acervo em páginas", "",
        "Legislação portuguesa (Diário da República desde 1833), direito da União Europeia em português, acórdãos do "
        "Tribunal Constitucional e decisões da CNPD, com o texto em vigor e as redações anteriores de cada artigo.", "",
        f"> {AVISO}", "",
        "## Como encontrar um artigo", "",
        "- **Um código** (Civil, do Trabalho, Penal, do IRS…): [lista dos códigos](codigos.md).",
        "- **Um diploma pelo número** (Lei n.º 7/2009, Portaria n.º 10/2024…): abre o tipo abaixo, depois o ano, e procura o número.",
        "- Cada diploma tem uma página com o texto, ou com o índice dos artigos e uma ligação para cada um.", "",
        "## Tipos de diploma (número de diplomas)", "",
    ]
    entrada += [f"- [{t}](t/{t}/index.md) ({n})" for t, n in sorted(tipos.items(), key=lambda x: -x[1])]
    (saida / "index.md").write_text("\n".join(entrada) + "\n", encoding="utf-8")
    antigo = final.with_name(final.name + ".antigo")
    shutil.rmtree(antigo, ignore_errors=True)
    if final.exists():
        final.rename(antigo)
    saida.rename(final)
    shutil.rmtree(antigo, ignore_errors=True)  # o Finder pode deixar um .DS_Store a meio: não faz mal ficar
    return {"diplomas": len(docs), "com_texto": len(com_texto), "partidos_em_paginas": paginas_grandes,
            "ficheiros": ficheiros + 3, "codigos": len(codigos)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--indice", type=Path, default=RAIZ / "rag" / "indice" / "indice.sqlite")
    ap.add_argument("--catalogo", type=Path, default=RAIZ / "exports" / "catalogo.jsonl.gz")
    ap.add_argument("--saida", type=Path, default=RAIZ / ".cache" / "estatico" / "site")
    a = ap.parse_args(argv)
    print(json.dumps(construir(a.indice, a.catalogo, a.saida), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
