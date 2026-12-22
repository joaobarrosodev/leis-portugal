"""Mede a pesquisa (e a resposta, se houver LLM) com o conjunto de avaliação.

    PYTHONPATH=src python -m rag.avaliar --nome bm25
    PYTHONPATH=src python -m rag.avaliar --nome cruzado --reranker cruzado --limiar 0

Por tipo de pergunta:

- `artigo@k`: o artigo certo (`fonte.documento` e `fonte.artigo`) está nos k primeiros;
- `texto@k`: e o pedaço tem o excerto, isto é, é a redação em vigor na `data_referencia`
  (nas temporais é a "versão certa");
- revogadas: se o primeiro resultado avisa da revogação e nomeia o diploma revogatório certo (com `artigo_revogado`,
  em que só o artigo está revogado, o primeiro tem de ser esse artigo);
- sem resposta: a taxa de "não sei";
- "não sei", respondidas, certas e fiabilidade (certas / respondidas). Sem LLM, uma resposta
  é certa quando o primeiro artigo é o certo e tem o excerto (nas revogadas: é do diploma
  certo e avisa da revogação por X); com LLM, quando cita o artigo certo e a resposta tem
  o mesmo sentido que a certa (`verifica.mesmo_sentido`).
- `certas@3`: sem LLM, a aplicação mostra os 3 primeiros artigos; conta as respondidas em que o artigo
  certo, com o excerto, está entre esses 3 (nas compostas, todos os artigos pedidos). É a única medida
  sem LLM em que uma composta pode estar certa: `certas` exige o artigo em 1.º, e uma composta pede dois.

O resumo (só números) vai para `rag/resultados/<nome>.json`; o detalhe por pergunta, com o
texto das perguntas reais, para `rag/resultados/privado/` (fora do git).

Cada pergunta fica gravada logo em `rag/resultados/privado/<nome>-parcial.jsonl`. Se a medição
parar a meio (um corte de luz, um reinício), correr o mesmo comando retoma onde parou; com
`--recomecar` começa do zero. O parcial apaga-se quando a medição acaba.

Com `--consultas PASTA`, cada consulta (os artigos encontrados, com as notas do reranker) fica em
`PASTA/<id>.pickle` e é lida nas corridas seguintes. O `rag.passo_llm --consultas PASTA` lê as
mesmas: o LLM responde sobre a pesquisa que aqui se mediu. Uma pasta por configuração da pesquisa.
"""

from __future__ import annotations

import argparse
import json
import os
import pickle
import re
import sys
import time
from collections import defaultdict
from pathlib import Path

from rag import reescrita
from rag.fontes import RAIZ, acertar_fontes, normalizar
from rag.pesquisa import Consulta, Pesquisa
from rag.resposta import Resposta, llm_disponivel, responder


TIPOS = ("literal", "temporal", "revogada", "sem_resposta", "real")
KS = (1, 5, 10)
MOSTRADOS_SEM_LLM = 3  # os artigos que a aplicação sem IA mostra em cima (`SEM_IA_HIPOTESES` em rag/pagina/app.js)
RESULTADOS = RAIZ / "rag" / "resultados"


def perguntas_reais() -> Path | None:
    for pasta in (RAIZ, *RAIZ.parents):
        caminho = pasta / "avaliacao" / "privado" / "perguntas-reais.jsonl"
        if caminho.exists():
            return caminho
    return None


def ler_perguntas(incluir_reais: bool = True, ficheiro: Path | None = None) -> list[dict]:
    """As perguntas do conjunto (e as reais e coloquiais, se existirem), ou só as de `ficheiro`.

    As chaves dos artigos das fontes vêm acertadas pelo leitor de hoje (`rag.fontes.acertar_fontes`)."""
    if ficheiro is not None:
        return acertar_fontes([json.loads(linha) for linha in ficheiro.read_text(encoding="utf-8").splitlines() if linha.strip()])
    ficheiros = [RAIZ / "avaliacao" / "perguntas.jsonl"]
    reais = perguntas_reais()
    if incluir_reais and reais:
        ficheiros.append(reais)
        coloquiais = reais.parent / "perguntas-coloquiais.jsonl"  # as reais reescritas como as escreve um utilizador
        if coloquiais.exists():
            ficheiros.append(coloquiais)
    return acertar_fontes([json.loads(linha) for f in ficheiros for linha in f.read_text(encoding="utf-8").splitlines() if linha.strip()])


def _mesmo_sentido():
    sys.path.insert(0, str(RAIZ / "avaliacao"))
    from verifica import mesmo_sentido  # noqa: PLC0415

    return mesmo_sentido


def consulta_guardada(pasta: Path | None, id_: str, k: int, fazer) -> Consulta:
    """A consulta de `pasta/<id>.pickle`, se a houver com pelo menos `k` resultados pedidos; senão
    faz-a com `fazer()` e guarda-a. Sem `pasta`, só a faz."""
    guardada = pasta / f"{id_}.pickle" if pasta is not None else None
    if guardada is not None and guardada.exists():
        k_guardado, consulta = pickle.loads(guardada.read_bytes())
        if k_guardado >= k:
            return consulta
    consulta = fazer()
    if guardada is not None:
        guardada.parent.mkdir(parents=True, exist_ok=True)
        temporario = guardada.with_suffix(".tmp")
        temporario.write_bytes(pickle.dumps((k, consulta)))
        os.replace(temporario, guardada)  # um corte a meio não deixa uma consulta pela metade
    return consulta


def avaliar_pergunta(
    pesquisa: Pesquisa, p: dict, *, limiar: float | None, usar_llm: bool, usar_reescrita: bool = False, consultas: Path | None = None,
) -> dict:
    def fazer() -> Consulta:
        if usar_reescrita:
            return reescrita.pesquisar(pesquisa, p["pergunta"], p["data_referencia"], k=max(KS))
        return pesquisa.pesquisar(p["pergunta"], p["data_referencia"], k=max(KS))

    consulta = consulta_guardada(consultas, p["id"], max(KS), fazer)
    return pontuar(p, consulta, responder(consulta, limiar=limiar, usar_llm=usar_llm))


def pontuar(p: dict, consulta: Consulta, resposta: Resposta) -> dict:
    """A linha de resultado de uma pergunta, dada a consulta e a resposta (com ou sem LLM)."""
    fonte = p.get("fonte")
    pos_artigo = pos_texto = None
    if fonte:
        # Compostas têm vários artigos e vários excertos: a posição é a do último a aparecer (todos têm de estar).
        composta = p["tipo"] == "composta"
        alvos = [a["artigo"] for a in fonte["artigos"]] if composta else [fonte["artigo"]]
        excertos = [normalizar(e) for e in p["excerto"]] if composta else [normalizar(p.get("excerto") or "")]
        pa: list[int | None] = [None] * len(alvos)
        pt: list[int | None] = [None] * len(alvos)
        for n, r in enumerate(consulta.resultados, 1):
            if r.documento != fonte["documento"]:
                continue
            for i, alvo in enumerate(alvos):
                if r.chave == alvo:
                    pa[i] = pa[i] or n
                    if i < len(excertos) and excertos[i] in normalizar(r.texto):
                        pt[i] = pt[i] or n
        pos_artigo = max(pa) if all(pa) else None
        pos_texto = max(pt) if all(pt) else None
    topo = consulta.resultados[0] if consulta.resultados else None
    avisa_revogacao = bool(topo and topo.revogado_por) or bool(topo and any("revogad" in a.lower() for a in topo.avisos))
    revogado_por_certo = bool(topo and p.get("revogado_por") and p["revogado_por"]["documento"] in topo.revogado_por)
    if p.get("artigo_revogado"):
        # Só o artigo está revogado e o diploma vigora em parte (o Código Comercial): `topo.revogado_por` é do diploma
        # e vem vazio. Conta o próprio artigo no topo, com o aviso e com o diploma certo nas notas ou no texto.
        numero = re.escape(p["revogado_por"]["titulo"].split("n.º")[-1].strip())
        revogado_por_certo = bool(topo and avisa_revogacao and topo.documento == fonte["documento"] and topo.chave == fonte["artigo"]
                                  and re.search(rf"n\.º {numero}(?![\w/-])", f"{topo.notas}\n{topo.texto}"))

    # O primeiro resultado está certo (artigo e redação; nas revogadas, diploma e aviso), responda ou não.
    if p["tipo"] == "sem_resposta":
        acerta_topo = False
    elif p["tipo"] == "revogada":
        acerta_topo = bool(topo and topo.documento == fonte["documento"] and revogado_por_certo)
    else:
        acerta_topo = pos_texto == 1

    if p["tipo"] == "sem_resposta":
        certa = not resposta.responde
    elif not resposta.responde:
        certa = False
    elif resposta.com_llm:
        alvos = [a["artigo"] for a in fonte["artigos"]] if p["tipo"] == "composta" else [fonte["artigo"]]
        citado = any(r.documento == fonte["documento"] and (r.chave in alvos or (p["tipo"] == "revogada" and not p.get("artigo_revogado"))) for r in resposta.citacoes)
        if p["tipo"] == "revogada":
            certa = citado and "revogad" in resposta.texto.lower() and p["revogado_por"]["titulo"].split("n.º")[-1].strip() in resposta.texto
        else:
            certa = citado and _mesmo_sentido()(p["resposta"], resposta.texto)
    else:
        certa = acerta_topo

    return {
        "id": p["id"],
        "tipo": p["tipo"],
        "pergunta": p["pergunta"],
        "data": p["data_referencia"],
        "fonte": (f"{fonte['titulo']} › {fonte['artigo'] if 'artigo' in fonte else ' + '.join(a['artigo'] for a in fonte['artigos'])}") if fonte else None,
        "posicao_artigo": pos_artigo,
        "posicao_texto": pos_texto,
        "topo": topo.rotulo if topo else None,
        "topo_origem": topo.origem if topo else None,
        "topo_reranker": topo.reranker if topo else None,
        "avisos": topo.avisos if topo else [],
        "avisa_revogacao": avisa_revogacao,
        "revogado_por_certo": revogado_por_certo,
        "referencias": {"diplomas": [d[2] for d in consulta.referencias.diplomas], "codigos": consulta.referencias.codigos,
                        "artigos": consulta.referencias.artigos, "em_falta": consulta.diplomas_em_falta},
        "responde": resposta.responde,
        "motivo": resposta.motivo,
        "resposta": resposta.texto[:500] if resposta.com_llm else None,
        "certa": certa,
        "acerta_topo": acerta_topo,
        # Nas revogadas conta o aviso no 1.º, como em `certa`.
        "mostrada": certa if p["tipo"] == "revogada" else (
            p["tipo"] != "sem_resposta" and resposta.responde and pos_texto is not None and pos_texto <= MOSTRADOS_SEM_LLM
        ),
    }


def resumir(linhas: list[dict]) -> dict[str, dict]:
    grupos: dict[str, list[dict]] = defaultdict(list)
    for linha in linhas:
        grupos[linha["tipo"]].append(linha)
    grupos["total"] = linhas
    resumo = {}
    for tipo, xs in grupos.items():
        n = len(xs)
        com_fonte = [x for x in xs if x["tipo"] != "sem_resposta"]
        respondidas = [x for x in xs if x["responde"]]
        r = {"n": n, "nao_sei": sum(not x["responde"] for x in xs), "respondidas": len(respondidas),
             "certas": sum(x["certa"] for x in respondidas) if tipo != "sem_resposta" else 0}
        if tipo == "sem_resposta":
            r["certas_nao_sei"] = sum(x["certa"] for x in xs)
        else:
            # As linhas de medições antigas não têm «mostrada».
            r[f"certas@{MOSTRADOS_SEM_LLM}"] = sum(bool(x.get("mostrada")) for x in respondidas)
        for k in KS:
            r[f"artigo@{k}"] = sum(x["posicao_artigo"] is not None and x["posicao_artigo"] <= k for x in com_fonte)
            r[f"texto@{k}"] = sum(x["posicao_texto"] is not None and x["posicao_texto"] <= k for x in com_fonte)
        r["com_fonte"] = len(com_fonte)
        rev = [x for x in xs if x["tipo"] == "revogada"]
        if rev:
            r["avisa_revogacao@1"] = sum(x["avisa_revogacao"] for x in rev)
            r["revogado_por_certo@1"] = sum(x["revogado_por_certo"] for x in rev)
        resumo[tipo] = r
    return resumo


def curva(linhas: list[dict], limiares: list[float]) -> str:
    """"Não sei" e fiabilidade sem LLM se se recusar quando o reranker dá ao melhor artigo menos do que o limiar."""
    texto = ["| Limiar | \"não sei\" nas que têm resposta | \"não sei\" nas sem resposta | fiabilidade (certas/respondidas) |",
             "|--:|--:|--:|--:|"]
    com = [x for x in linhas if x["tipo"] != "sem_resposta"]
    sem = [x for x in linhas if x["tipo"] == "sem_resposta"]
    def responde(x: dict, limiar: float) -> bool:
        return x["responde"] and (x["topo_reranker"] is None or x["topo_reranker"] >= limiar)

    for limiar in limiares:
        respondidas = [x for x in linhas if responde(x, limiar)]
        certas = sum(x["acerta_topo"] for x in respondidas)
        texto.append(f"| {limiar:g} | {100 * sum(not responde(x, limiar) for x in com) / max(len(com), 1):.0f}% | "
                     f"{100 * sum(not responde(x, limiar) for x in sem) / max(len(sem), 1):.0f}% | "
                     f"{100 * certas / max(len(respondidas), 1):.0f}% ({certas}/{len(respondidas)}) |")
    return "\n".join(texto)


def tabela(resumo: dict[str, dict]) -> str:
    def pct(a: int, b: int) -> str:
        return f"{100 * a / b:.0f}%" if b else "—"

    linhas = ["| Tipo | n | artigo@1 | artigo@5 | artigo@10 | texto@1 | texto@10 | \"não sei\" | fiabilidade (certas/respondidas) |",
              "|---|--:|--:|--:|--:|--:|--:|--:|--:|"]
    for tipo in (*TIPOS, "total"):
        r = resumo.get(tipo)
        if not r:
            continue
        cf = r["com_fonte"]
        artigos = [pct(r[f"artigo@{k}"], cf) for k in KS] + [pct(r["texto@1"], cf), pct(r["texto@10"], cf)]
        certas = r["certas"] if tipo != "total" else r["certas"]
        linhas.append(f"| {tipo} | {r['n']} | {' | '.join(artigos)} | {pct(r['nao_sei'], r['n'])} | "
                      f"{pct(certas, r['respondidas'])} ({certas}/{r['respondidas']}) |")
    return "\n".join(linhas)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--nome", default="bm25")
    parser.add_argument("--indice", type=Path)
    parser.add_argument("--reranker", choices=("cruzado", "denso"), help="Reordena os candidatos com um modelo multilingue (extra `rag`).")
    parser.add_argument("--maximo", type=int, default=30, help="Quantos candidatos o reranker lê.")
    parser.add_argument(
        "--estavel", action="store_true",
        help="O reranker pontua cada texto sozinho: a nota deixa de depender dos outros textos do lote (rag.modelos.Reranker).",
    )
    parser.add_argument(
        "--reranker-passagens", action="store_true",
        help="O reranker lê também as passagens seguintes dos artigos compridos e o artigo fica com a melhor nota (rag.modelos.Reranker).",
    )
    parser.add_argument("--passagens-artigo", type=int, help="Com --reranker-passagens: textos lidos por artigo, no máximo, contando o início.")
    parser.add_argument("--passagens-pergunta", type=int, help="Com --reranker-passagens: passagens a mais por pergunta, no máximo.")
    parser.add_argument("--candidatos", type=int, default=100, help="Candidatos de cada BM25.")
    parser.add_argument("--limiar", type=float, help="'Não sei' quando o reranker dá ao melhor artigo menos do que isto.")
    parser.add_argument(
        "--reranker-com-perguntas", action="store_true",
        help="O reranker também lê as perguntas de leigo do artigo (piloto rag.perguntas_por_artigo).",
    )
    parser.add_argument(
        "--semantica", action="store_true",
        help="Juntar aos candidatos do reranker os da pesquisa semântica (rag.semantica; precisa de rag/indice/semantica.npz).",
    )
    parser.add_argument("--sem-llm", action="store_true", help="Não usar o LLM mesmo que haja chave.")
    parser.add_argument("--sem-reescrita", action="store_true", help="Com LLM, pesquisar pela pergunta tal como está, sem a reescrever (rag.reescrita).")
    parser.add_argument("--sem-reais", action="store_true")
    parser.add_argument("--sem-coloquial", action="store_true", help="Sem desfazer abreviaturas nem juntar os termos da lei (rag.coloquial).")
    parser.add_argument("--tipos", help="Só estes tipos de pergunta, separados por vírgulas (p. ex. `real`), para medir depressa.")
    parser.add_argument("--limite", type=int)
    parser.add_argument(
        "--perguntas", type=Path, action="append",
        help="Só as perguntas deste ficheiro (p. ex. avaliacao/perguntas-ue.jsonl); pode repetir-se.",
    )
    parser.add_argument("--recomecar", action="store_true", help="Ignorar o parcial de uma medição interrompida e começar do zero.")
    parser.add_argument(
        "--consultas", type=Path,
        help="Pasta onde guardar e de onde ler cada consulta (<id>.pickle); a mesma do rag.passo_llm. Uma por configuração da pesquisa.",
    )
    args = parser.parse_args(argv)

    reranker = None
    if args.reranker:
        from rag.modelos import PASSAGENS_ARTIGO, PASSAGENS_PERGUNTA, Reranker

        reranker = Reranker(
            args.reranker, maximo=args.maximo, estavel=args.estavel, passagens=args.reranker_passagens,
            passagens_artigo=args.passagens_artigo or PASSAGENS_ARTIGO, passagens_pergunta=args.passagens_pergunta or PASSAGENS_PERGUNTA,
        )
    semantica = None
    if args.semantica:
        from rag.semantica import Semantica

        semantica = Semantica(args.indice)
    pesquisa = Pesquisa(
        args.indice, reranker=reranker, candidatos=args.candidatos, reranker_com_perguntas=args.reranker_com_perguntas, semantica=semantica,
        coloquial=not args.sem_coloquial,
    )
    usar_llm = llm_disponivel() and not args.sem_llm
    usar_reescrita = usar_llm and not args.sem_reescrita
    if args.perguntas:
        perguntas = [p for ficheiro in args.perguntas for p in ler_perguntas(ficheiro=ficheiro)]
    else:
        perguntas = ler_perguntas(not args.sem_reais)
    if args.tipos:
        perguntas = [p for p in perguntas if p["tipo"] in args.tipos.split(",")]
    perguntas = perguntas[: args.limite]
    print(f"{len(perguntas)} perguntas; LLM: {'sim' if usar_llm else 'não'}", file=sys.stderr)

    configuracao = {"reranker": args.reranker, "limiar": args.limiar, "llm": usar_llm, "reescrita": usar_reescrita,
                    **({"reranker_com_perguntas": True} if args.reranker_com_perguntas else {}),
                    **({"semantica": True} if args.semantica else {}), **({"maximo": args.maximo} if args.maximo != 30 else {}),
                    **({"estavel": True} if args.estavel else {}),
                    "coloquial": not args.sem_coloquial,
                    **({"passagens": [reranker.passagens_artigo, reranker.passagens_pergunta]} if reranker is not None and reranker.passagens else {})}
    parcial = RESULTADOS / "privado" / f"{args.nome}-parcial.jsonl"
    cabecalho = {"configuracao": configuracao, "indice": str(args.indice) if args.indice else None,
                 "maximo": args.maximo, "candidatos": args.candidatos, "ids": [p["id"] for p in perguntas]}
    linhas = [] if args.recomecar else retomar(parcial, cabecalho)
    if linhas:
        print(f"Retoma {parcial.name}: {len(linhas)} de {len(perguntas)} já feitas", file=sys.stderr)

    inicio = time.time()
    parcial.parent.mkdir(parents=True, exist_ok=True)
    with parcial.open("w", encoding="utf-8") as f:
        for linha in (cabecalho, *linhas):  # reescreve-o sem a linha que tenha ficado a meio
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")
        f.flush()
        for n, p in enumerate(perguntas[len(linhas):], len(linhas) + 1):
            linha = avaliar_pergunta(
                pesquisa, p, limiar=args.limiar, usar_llm=usar_llm, usar_reescrita=usar_reescrita, **({"consultas": args.consultas} if args.consultas else {}),
            )
            linhas.append(linha)
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")
            f.flush()
            if n % 50 == 0:
                print(f"{n}/{len(perguntas)} ({time.time() - inicio:.0f} s)", file=sys.stderr, flush=True)

    resumo = guardar(args.nome, configuracao, linhas)
    parcial.unlink()
    print(tabela(resumo))
    for tipo in ("revogada",):
        r = resumo.get(tipo)
        if r:
            print(f"\nRevogadas: avisa da revogação no 1.º resultado {r['avisa_revogacao@1']}/{r['n']}, "
                  f"com o diploma revogatório certo {r['revogado_por_certo@1']}/{r['n']}")
    if reranker is not None and reranker.tipo == "cruzado" and not usar_llm:
        print("\n" + curva(linhas, [-6, -4, -2, -1, 0, 1, 2, 3, 4]))
    print(f"\n{time.time() - inicio:.0f} s", file=sys.stderr)
    return 0


def retomar(parcial: Path, cabecalho: dict) -> list[dict]:
    """As linhas já feitas de uma medição interrompida, se `parcial` for desta mesma medição.

    Só conta as linhas seguidas que correspondem, pela ordem, às perguntas de agora; a última pode
    ter ficado a meio no corte, e essa e as seguintes voltam a fazer-se."""
    if not parcial.exists():
        return []
    texto = parcial.read_text(encoding="utf-8").splitlines()
    try:
        guardado = json.loads(texto[0])
    except (IndexError, json.JSONDecodeError):
        return []
    if guardado != cabecalho:
        raise SystemExit(f"{parcial} é de outra medição (outra configuração, índice ou perguntas): "
                         "use --recomecar ou outro --nome.")
    ids = cabecalho["ids"]
    linhas: list[dict] = []
    for linha in texto[1:]:
        try:
            x = json.loads(linha)
        except json.JSONDecodeError:
            break
        if len(linhas) >= len(ids) or x.get("id") != ids[len(linhas)]:
            break
        linhas.append(x)
    return linhas


def guardar(nome: str, configuracao: dict, linhas: list[dict]) -> dict[str, dict]:
    """Escreve o resumo em `rag/resultados/<nome>.json` e o detalhe em `rag/resultados/privado/<nome>-detalhe.jsonl`."""
    resumo = resumir(linhas)
    (RESULTADOS / "privado").mkdir(parents=True, exist_ok=True)
    (RESULTADOS / f"{nome}.json").write_text(
        json.dumps({"configuracao": configuracao, "resumo": resumo}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    with (RESULTADOS / "privado" / f"{nome}-detalhe.jsonl").open("w", encoding="utf-8") as f:
        for linha in linhas:
            f.write(json.dumps(linha, ensure_ascii=False) + "\n")
    return resumo


if __name__ == "__main__":
    raise SystemExit(main())
