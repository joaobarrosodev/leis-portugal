"""Servidor MCP do leis-portugal: liga o acervo ao Claude, ao Cursor ou a outro cliente MCP, sem dependências.

Corre sobre o índice de pesquisa (SQLite com FTS5, um pedaço por artigo), o mesmo que a aplicação descarrega do
Hugging Face. Não precisa de clonar o repositório nem de chave de IA: o LLM é o do cliente.

    python -m rag.dados descarregar --pasta ~/leis-portugal-indice   # uma vez (cerca de 2 GB comprimidos)
    RAG_INDICE=~/leis-portugal-indice python mcp/servidor.py          # fala MCP por stdin/stdout

Ferramentas:
- `pesquisar`: os artigos mais próximos de uma pergunta ou consulta (BM25; com o reranker da aplicação, que lê as perguntas do artigo, se o extra `rag` estiver
  instalado), com o rótulo, o texto e os avisos de vigência (revogado, redação antiga, texto original);
- `ler_artigo`: o texto de um artigo de um diploma, com as notas e as datas da redação;
- `diploma`: os metadados de um diploma pelo título ou número («Lei n.º 7/2009», «Código do Trabalho»);
- `relacoes`: o que um diploma altera, revoga ou transpõe, e o que o altera;
- `contar_prazo`: o fim de um prazo com as regras da lei (feriados, férias judiciais, dilação), de `rag/prazos.py`;
- `caso_pesquisar` e `caso_completar`: o fluxo de caso de `rag/caso.py`, com o LLM do cliente a fazer os passos de LLM.
  O cliente parte o caso em consultas (as regras de `rag/CASO-PARTIR.md` vão na descrição da ferramenta) e recebe os 16
  artigos intercalados e as regras da análise; depois pede os artigos em falta e as contas dos prazos, e analisa outra
  vez. O modo por omissão é o público (`rag/CASO-INFORMACAO.md`); o profissional (`rag/CASO-ANALISE.md`) é só para
  quem disser que é advogado ou solicitador.

Prompts (`prompts/list`), para os clientes que os mostram: `caso` (modo público) e `caso_profissional` (quem o escolhe
declara que é advogado ou solicitador inscrito).

Transporte stdio do MCP: uma mensagem JSON-RPC 2.0 por linha. Não é aconselhamento jurídico, e o texto deve
confirmar-se na fonte oficial (o `official_url` de cada diploma).
"""

from __future__ import annotations

import json
import sys
import traceback
from datetime import date
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ))

VERSAO_PROTOCOLO = "2025-06-18"
MAXIMO_TEXTO = 4000
AVISO = ("Texto do acervo leis-portugal, não oficial: confirma na fonte oficial (Diário da República, EUR-Lex) antes de "
         "o usar num contexto jurídico. Não é aconselhamento jurídico.")

# O enquadramento para o LLM do cliente: a consulta jurídica (interpretar e aplicar normas ao caso de quem pede) é
# competência de advogados e solicitadores (Lei n.º 10/2024, arts. 4.º e 6.º). Quem não é deve receber informação.
INSTRUCOES = (
    "Legislação portuguesa e da UE do acervo leis-portugal. Cita sempre o diploma e o artigo, respeita os avisos de "
    "vigência e lembra que o texto deve confirmar-se na fonte oficial. Quem pergunta pode não ser advogado: nesse caso "
    "explica o que a lei diz e de que factos depende, sem dizer o que a pessoa deve fazer no caso dela nem prever o "
    "resultado, e acaba a indicar um advogado ou solicitador e a proteção jurídica pedida no sítio da Segurança Social "
    "(Lei n.º 34/2004, art. 22.º). Aplicar a lei ao caso concreto é consulta jurídica, reservada a advogados e "
    "solicitadores (Lei n.º 10/2024): só o faças como apoio a quem disser que é advogado ou solicitador, e diz que não "
    "substitui o juízo profissional. Não é aconselhamento jurídico. Quando te descrevem uma situação ou um caso, e não "
    "uma pergunta solta, usa o fluxo de caso em vez de `pesquisar`: parte-o em consultas e chama `caso_pesquisar`, que "
    "devolve os artigos, as regras para os ler e os passos seguintes; `profissional: true` só para quem disser que é "
    "advogado ou solicitador."
)

_pesquisa = None


def pesquisa():
    """A pesquisa sobre o índice, aberta uma vez (com o reranker, se estiver instalado e RAG_RERANKER não for 0)."""
    global _pesquisa
    if _pesquisa is None:
        import os

        from rag import texto
        from rag.pesquisa import Pesquisa

        if texto.METODO != "snowball-pt-grafia":
            raise RuntimeError("Falta o radical Snowball com que o índice foi feito: pip install 'leis-portugal[mcp]' "
                               "(ou pip install py-rust-stemmers).")

        _pesquisa = None
        if os.environ.get("RAG_RERANKER", "1") != "0":
            try:
                from rag.pesquisa import abrir

                # A mesma pesquisa da aplicação desde a 0.1.2: notas estáveis e o reranker lê as perguntas do artigo.
                _pesquisa = abrir()
            except Exception:  # sem o extra `rag` (torch, transformers): fica só o BM25
                _pesquisa = None
        if _pesquisa is None:
            _pesquisa = Pesquisa()
    return _pesquisa


def _cortar(texto: str, maximo: int = MAXIMO_TEXTO) -> str:
    return texto if len(texto) <= maximo else texto[:maximo] + " […]"


def t_pesquisar(pergunta: str, data: str | None = None, k: int = 8) -> dict:
    k = max(1, min(int(k), 20))
    c = pesquisa().pesquisar(pergunta, data or date.today().isoformat(), k=k)
    return {
        "data_referencia": c.data,
        "diplomas_citados_em_falta": c.diplomas_em_falta,
        "artigos": [{"documento": r.documento, "titulo": r.titulo, "artigo": r.chave, "rotulo": r.rotulo,
                     "nota_reranker": round(r.reranker, 2) if r.reranker is not None else None,
                     "avisos": r.avisos, "texto": _cortar(r.texto, 1500)} for r in c.resultados[:k]],
        "aviso": AVISO,
    }


def _documento(documento: str) -> dict | None:
    return pesquisa().documento(documento)


def t_ler_artigo(documento: str, artigo: str) -> dict:
    con = pesquisa().con
    numero = artigo.strip()
    linhas = con.execute(
        "SELECT chave, rotulo, texto, notas, desde, ate FROM pedacos WHERE documento = ? AND (chave = ? OR numero = ? OR numero = ?) "
        "ORDER BY ordem", (documento, numero, numero, numero.rstrip("º.° ") + ".º")).fetchall()
    if not linhas:
        return {"erro": f"Não encontrei o artigo {artigo} em {documento}. Usa `diploma` para ver o id e `pesquisar` para o artigo."}
    return {"documento": _documento(documento), "aviso": AVISO, "redacoes": [
        {"artigo": ch, "rotulo": rot, "texto": _cortar(tx), "notas": _cortar(no or "", 1500), "desde": de, "ate": ate}
        for ch, rot, tx, no, de, ate in linhas]}


def t_diploma(referencia: str, limite: int = 5) -> dict:
    p = pesquisa()
    refs = __import__("rag.referencias", fromlist=["extrair"]).extrair(referencia)
    ids: list[str] = []
    for tipo, numero, _ in refs.diplomas:
        ids += p.diplomas(tipo, numero)
    for nome in refs.codigos:
        ids += [i for i, _ in p.codigo(nome)]
    if not ids:
        ids = [i for (i,) in p.con.execute("SELECT id FROM documentos WHERE titulo LIKE ? ORDER BY data DESC LIMIT ?",
                                           (f"%{referencia.strip()}%", int(limite)))]
    docs = [d for d in dict.fromkeys(ids) if d][: int(limite)]
    saida = []
    for i in docs:
        d = dict(p.documento(i) or {"id": i})
        d["artigos"] = p.con.execute("SELECT count(*) FROM pedacos WHERE documento = ?", (i,)).fetchone()[0]
        saida.append(d)
    return {"diplomas": saida} if saida else {"erro": f"Não encontrei «{referencia}» no índice."}


def t_relacoes(documento: str, limite: int = 50) -> dict:
    con = pesquisa().con
    de = con.execute("SELECT tipo, alvo, alvo_titulo, data FROM relacoes WHERE documento = ? ORDER BY data LIMIT ?", (documento, int(limite))).fetchall()
    para = con.execute("SELECT documento, tipo, data FROM relacoes WHERE alvo = ? ORDER BY data LIMIT ?", (documento, int(limite))).fetchall()
    titulo = {i: (pesquisa().documento(i) or {}).get("titulo") for i, _, _ in para}
    return {"documento": _documento(documento),
            "este_diploma": [{"tipo": t, "alvo": a, "titulo": ti, "data": d} for t, a, ti, d in de],
            "sobre_este_diploma": [{"documento": o, "titulo": titulo.get(o), "tipo": t, "data": d} for o, t, d in para]}


def t_contar_prazo(inicio: str, quantidade: int, regime: str, unidade: str = "dias", dilacao: int = 0, data_referencia: str | None = None) -> dict:
    from rag import prazos

    c = prazos.de_json({"inicio": inicio, "quantidade": quantidade, "unidade": unidade, "regime": regime, "dilacao": dilacao})
    if c is None:
        return {"erro": f"Conta inválida. inicio AAAA-MM-DD, quantidade > 0, unidade em {list(prazos.UNIDADES)}, regime em {list(prazos.REGIMES)}."}
    r = prazos.contar(c)
    ref = date.fromisoformat(data_referencia) if data_referencia else date.today()
    return {"fim": r.fim.isoformat(), "ja_passou": r.passou(ref), "data_referencia": ref.isoformat(), "passos": r.passos, "aviso": prazos.AVISO}


# ---------------------------------------------------------------------- o fluxo de caso (rag.caso), sem LLM do nosso lado
#
# O LLM do cliente faz os passos que no `rag.caso.analisar` são chamadas a um LLM (partir o caso, a 1.ª e a 2.ª análise);
# o servidor faz os outros (a pesquisa intercalada, os artigos em falta, as contas dos prazos) e entrega as regras de
# cada passo, tal como estão em `rag/CASO-PARTIR.md`, `rag/CASO-ANALISE.md` e `rag/CASO-INFORMACAO.md`. O servidor não
# guarda nada entre chamadas: `caso_pesquisar` devolve `artigos_dados` (os ids dos artigos) e o cliente passa-os a
# `caso_completar`.

MAXIMO_ARTIGOS_DADOS = 64
MODO_PUBLICO_PORQUE = (
    "Aplicar a lei ao caso concreto é consulta jurídica, reservada a advogados e solicitadores (Lei n.º 10/2024). O "
    "modo profissional (`profissional: true`) é só para quem disser que é advogado ou solicitador inscrito."
)


def _modo(profissional) -> str | None:
    """O modo do fluxo de caso; `None` se `profissional` não é um booleano (não se adivinha uma declaração)."""
    from rag import caso

    if profissional is True:
        return caso.PROFISSIONAL
    return caso.PUBLICO if profissional is False or profissional is None else None


def _data_do_caso(data: str | None) -> str | None:
    try:
        return date.fromisoformat(data).isoformat() if data else date.today().isoformat()
    except (TypeError, ValueError):
        return None


def _seccoes(modo: str) -> str:
    from rag import caso

    nomes = caso.SECCOES if modo == caso.PROFISSIONAL else caso.SECCOES_PUBLICO
    return "; ".join(caso.TITULOS[s] for s in nomes)


def _aviso_do_modo(modo: str) -> str:
    from rag import caso

    return caso.AVISO_PROFISSIONAL if modo == caso.PROFISSIONAL else caso.AVISO_PUBLICO


def _cabecalho_do_caso(modo: str, data: str) -> str:
    from rag import caso

    if modo == caso.PROFISSIONAL:
        quem = ("Fluxo de caso, modo profissional: apoio ao trabalho de quem declarou ser advogado ou solicitador. "
                "Não substitui o juízo profissional.")
    else:
        quem = ("Fluxo de caso, modo público: informação sobre o que a lei diz, sem a aplicar ao caso de quem pergunta. "
                + MODO_PUBLICO_PORQUE)
    return f"{quem}\nData de referência: {data}"


_LIMITE = "O limite de palavras das regras vale para as secções; a lista dos artigos e o aviso não contam."


def _como_seguir(modo: str) -> str:
    from rag import caso

    if modo == caso.PROFISSIONAL:
        return (
            "1. Faz a 1.ª análise para ti, sem a mostrar, só com os artigos acima e com as regras da análise. Dela saem "
            "duas listas, como as regras dizem: `falta` (uma consulta por artigo de que precisas e não tens) e `contas` "
            "(uma por prazo que conta no caso).\n"
            "2. Chama `caso_completar` uma vez, com `artigos_dados` (a lista acima), `falta`, `contas`, a mesma `data` e "
            "`profissional: true`. Recebes os artigos novos, numerados a seguir a estes, e as contas feitas pelo "
            "sistema. Se as duas listas ficarem vazias, salta este passo.\n"
            "3. Analisa o caso outra vez com todos os artigos e as contas, e escreve a análise em texto (não em JSON), "
            f"nas secções das regras: {_seccoes(modo)}. Acaba com a lista dos artigos citados (o [n] e o rótulo de cada "
            f"um) e com este aviso: «{_aviso_do_modo(modo)}» {_LIMITE}\n"
            "Se os artigos não permitem dizer nada de útil sobre o caso, diz que não sabes."
        )
    return (
        "1. Lê os artigos acima com as regras da explicação. Para cada artigo de que precisas e que não está na lista, "
        "escreve uma consulta em `falta`, como as regras dizem.\n"
        "2. Se `falta` tiver consultas, chama `caso_completar` uma vez, com `artigos_dados` (a lista acima), `falta` e a "
        "mesma `data`. Recebes os artigos novos, numerados a seguir a estes. Neste modo não se fazem contas de prazos do "
        "caso de quem pergunta.\n"
        f"3. Escreve a explicação em texto (não em JSON), nas secções das regras: {_seccoes(modo)}. Acaba com a lista dos "
        f"artigos citados (o [n] e o rótulo de cada um) e com este aviso: «{_aviso_do_modo(modo)}» {_LIMITE}\n"
        "Se os artigos não permitem dizer nada de útil sobre a situação, diz que não sabes."
    )


def t_caso_pesquisar(consultas: list, artigos_provaveis: list | None = None, data: str | None = None, profissional: bool = False):
    from rag import caso

    modo, dia = _modo(profissional), _data_do_caso(data)
    if modo is None:
        return {"erro": "`profissional` é true ou false. " + MODO_PUBLICO_PORQUE}
    if dia is None:
        return {"erro": "`data` é AAAA-MM-DD."}
    decomposto = caso.decomposicao({"consultas": consultas, "artigos_provaveis": artigos_provaveis})
    if decomposto is None:
        return {"erro": "Faltam as `consultas`: uma lista de 3 a 6 textos, um por questão jurídica do caso."}
    artigos = caso.pesquisar(pesquisa(), "", dia, decomposto)
    if not artigos:
        return {"erro": "A pesquisa não encontrou artigos para estas consultas. Escreve-as no vocabulário da lei e com o nome do diploma."}
    titulo = "Regras da análise" if modo == caso.PROFISSIONAL else "Regras da explicação"
    return "\n\n".join([
        _cabecalho_do_caso(modo, dia),
        f"artigos_dados: {json.dumps([r.id for r in artigos])}",
        f"== {titulo} ==\n\n{caso.regras_analise(modo)}",
        f"== Artigos ==\n\n{caso.contexto(artigos)}",
        f"== Como seguir ==\n\n{_como_seguir(modo)}",
    ])


def _ja_dados(ids) -> list[tuple[int, str, str]] | None:
    """Os artigos de `artigos_dados` (id, documento, chave), pela ordem dada; `None` se a lista não veio de `caso_pesquisar`."""
    if not isinstance(ids, list) or not ids or len(ids) > MAXIMO_ARTIGOS_DADOS or not all(isinstance(i, int) and not isinstance(i, bool) for i in ids):
        return None
    ids = list(dict.fromkeys(ids))
    marcas = ",".join("?" * len(ids))
    achados = {i: (d, c) for i, d, c in pesquisa().con.execute(f"SELECT id, documento, chave FROM pedacos WHERE id IN ({marcas})", ids)}
    return [(i, *achados[i]) for i in ids] if len(achados) == len(ids) else None


def t_caso_completar(artigos_dados: list, falta: list | None = None, contas: list | None = None, data: str | None = None,
                     profissional: bool = False):
    from rag import caso, prazos

    modo, dia = _modo(profissional), _data_do_caso(data)
    if modo is None:
        return {"erro": "`profissional` é true ou false. " + MODO_PUBLICO_PORQUE}
    if dia is None:
        return {"erro": "`data` é AAAA-MM-DD."}
    ja = _ja_dados(artigos_dados)
    if ja is None:
        return {"erro": "`artigos_dados` é a lista de números que `caso_pesquisar` devolveu, tal e qual."}
    consultas = caso._textos(falta, caso.MAXIMO_FALTA)
    novos = caso.completar(pesquisa(), {(d, c) for _, d, c in ja}, consultas, dia) if consultas else []
    blocos = [_cabecalho_do_caso(modo, dia)]
    if novos:
        blocos.append(f"== Artigos novos (numerados a seguir aos {len(ja)} que já tinhas) ==\n\n{caso.contexto(novos, inicio=len(ja) + 1)}")
    elif consultas:
        blocos.append("A pesquisa não trouxe artigos novos para as consultas em `falta`: diz que não os encontraste, em vez de os citar de cor.")
    pedidas = contas if isinstance(contas, list) else []
    if modo == caso.PROFISSIONAL:
        validas = [c for c in map(prazos.de_json, pedidas) if c][: caso.MAXIMO_CONTAS]
        feitas = caso.contas_feitas(validas, dia)
        if feitas:
            blocos.append(f"Contas de prazos feitas pelo sistema:\n{feitas}")
        if len(validas) < min(len(pedidas), caso.MAXIMO_CONTAS):
            blocos.append(
                f"{min(len(pedidas), caso.MAXIMO_CONTAS) - len(validas)} conta(s) ficaram por fazer, por não virem na forma pedida: `inicio` "
                f"AAAA-MM-DD, `quantidade` maior do que zero, `unidade` em {list(prazos.UNIDADES)}, `regime` em "
                f"{list(prazos.REGIMES)} e `dilacao` em dias.")
    elif pedidas:
        blocos.append("No modo público não se fazem contas de prazos do caso de quem pergunta: diz que prazos a lei fixa e a "
                      "partir de quando se contam, sem calcular a data.")
    blocos.append(f"artigos_dados: {json.dumps([i for i, _, _ in ja] + [r.id for r in novos])}")
    oque = "Analisa o caso outra vez" if modo == caso.PROFISSIONAL else "Lê a situação outra vez"
    blocos.append(
        f"== Como seguir ==\n\n{oque}, com as mesmas regras e com todos os artigos (os de antes e os novos)"
        + (" e as contas" if modo == caso.PROFISSIONAL else "")
        + f", e escreve a resposta em texto (não em JSON), nas secções das regras: {_seccoes(modo)}. Acaba com a lista dos "
        f"artigos citados (o [n] e o rótulo de cada um) e com este aviso: «{_aviso_do_modo(modo)}» {_LIMITE}")
    return "\n\n".join(blocos)


def _descricao_caso_pesquisar() -> str:
    from rag import caso

    return (
        "Fluxo de caso: para uma situação ou um caso narrado, e não para uma pergunta solta. Tu partes o caso em consultas, "
        "com as regras abaixo, e recebes os 16 artigos que a pesquisa junta para elas (o 1.º de cada consulta, depois o "
        "2.º de cada, …), com os avisos de vigência, as regras para os ler e os passos seguintes. " + MODO_PUBLICO_PORQUE
        + " Por omissão o modo é o público, que explica a lei sem a aplicar ao caso.\n\n" + caso.regras_partir()
    )


_LISTA_DE_TEXTOS = {"type": "array", "items": {"type": "string"}}
_PROFISSIONAL = {"type": "boolean", "description": "true só se quem pergunta disse que é advogado ou solicitador inscrito. Por omissão, false: o modo público."}
_DATA_DO_CASO = {"type": "string", "description": "Data de referência AAAA-MM-DD (por omissão, hoje)."}

FERRAMENTAS = {
    "pesquisar": (t_pesquisar, "Procura na legislação portuguesa e da UE os artigos que respondem a uma pergunta ou consulta, com os avisos de vigência.", {
        "pergunta": {"type": "string", "description": "A pergunta ou uma consulta no vocabulário da lei; citar o diploma ou o código ajuda."},
        "data": {"type": "string", "description": "Data de referência AAAA-MM-DD (por omissão, hoje): o texto em vigor nessa data."},
        "k": {"type": "integer", "description": "Quantos artigos (1 a 20, por omissão 8)."}}, ["pergunta"]),
    "ler_artigo": (t_ler_artigo, "O texto de um artigo de um diploma, com as notas e as datas de cada redação.", {
        "documento": {"type": "string", "description": "O id do diploma (p. ex. pt:dre:602073:por), de `diploma` ou `pesquisar`."},
        "artigo": {"type": "string", "description": "O número (p. ex. 351.º) ou a chave dada por `pesquisar`."}}, ["documento", "artigo"]),
    "diploma": (t_diploma, "Os metadados de um diploma (id, título, tipo, data, estado de vigência) pelo número ou nome.", {
        "referencia": {"type": "string", "description": "P. ex. «Lei n.º 7/2009», «Decreto-Lei n.º 47344», «Código do Trabalho»."},
        "limite": {"type": "integer"}}, ["referencia"]),
    "relacoes": (t_relacoes, "O que um diploma altera, revoga ou transpõe, e os diplomas que o alteram ou revogam.", {
        "documento": {"type": "string"}, "limite": {"type": "integer"}}, ["documento"]),
    "contar_prazo": (t_contar_prazo, "O fim de um prazo legal com as regras portuguesas: CC 279.º e 296.º (civil), CPC 138.º e 142.º "
                     "(processual, férias judiciais, dilação), CPA 87.º (dias úteis), feriados do CT 234.º.", {
        "inicio": {"type": "string", "description": "O dia do evento, AAAA-MM-DD (não conta)."},
        "quantidade": {"type": "integer"},
        "unidade": {"type": "string", "enum": ["dias", "semanas", "meses", "anos"]},
        "regime": {"type": "string", "enum": ["civil", "civil_em_juizo", "processual", "processual_urgente", "uteis", "periodo"]},
        "dilacao": {"type": "integer", "description": "Dias de dilação contados com o prazo (CPC 142.º)."},
        "data_referencia": {"type": "string", "description": "Para dizer se já passou (por omissão, hoje)."}},
        ["inicio", "quantidade", "regime"]),
    "caso_pesquisar": (t_caso_pesquisar, _descricao_caso_pesquisar, {
        "consultas": {**_LISTA_DE_TEXTOS, "description": "3 a 6 consultas, uma por questão jurídica do caso, escritas com as regras acima."},
        "artigos_provaveis": {**_LISTA_DE_TEXTOS, "description": "Os artigos que achas que decidem, como um advogado os citaria («o 394.º do Código do Trabalho»). Pode ficar vazio."},
        "data": _DATA_DO_CASO, "profissional": _PROFISSIONAL}, ["consultas"]),
    "caso_completar": (t_caso_completar, "Fluxo de caso, 2.º passo, depois de `caso_pesquisar`: os artigos que disseste que te faltavam (até 8 novos, "
                       "numerados a seguir aos que já tens) e, no modo profissional, as contas dos prazos feitas com as regras da lei "
                       "(feriados, férias judiciais, dilação), com avisos de prudência.", {
        "artigos_dados": {"type": "array", "items": {"type": "integer"}, "description": "A lista `artigos_dados` que `caso_pesquisar` devolveu, tal e qual."},
        "falta": {**_LISTA_DE_TEXTOS, "description": "Uma consulta por artigo em falta: 8 a 25 palavras, no vocabulário da lei, com o nome do diploma ou código e sem números de artigos."},
        "contas": {"type": "array", "description": "Só no modo profissional: uma conta por prazo que conta no caso.", "items": {
            "type": "object", "required": ["inicio", "quantidade", "regime"], "properties": {
                "o_que": {"type": "string", "description": "O que é o prazo (p. ex. «prescrição do direito de indemnização»)."},
                "inicio": {"type": "string", "description": "O dia do evento, AAAA-MM-DD (não conta)."},
                "quantidade": {"type": "integer"},
                "unidade": {"type": "string", "enum": ["dias", "semanas", "meses", "anos"]},
                "regime": {"type": "string", "enum": ["civil", "civil_em_juizo", "processual", "processual_urgente", "uteis", "periodo"]},
                "dilacao": {"type": "integer", "description": "Dias de dilação, ou 0."},
                "artigo": {"type": "string", "description": "O artigo que fixa o prazo."}}}},
        "data": _DATA_DO_CASO, "profissional": _PROFISSIONAL}, ["artigos_dados"]),
}


def lista_ferramentas() -> list[dict]:
    return [{"name": n, "description": d() if callable(d) else d, "inputSchema": {"type": "object", "properties": p, "required": r}}
            for n, (_, d, p, r) in FERRAMENTAS.items()]


# ---------------------------------------------------------------------- prompts: o fluxo de caso escolhido por quem usa
#
# Num cliente com `prompts` (o Claude Desktop, o Claude Code), quem usa escolhe o modo. Escolher `caso_profissional` é a
# declaração de que é advogado ou solicitador inscrito, como o `--profissional` do `rag.caso`.

PROMPTS = {
    "caso": ("Explicar o que a lei diz sobre uma situação",
             "Modo público: explica o que a lei diz sobre a situação que descreves, sem a aplicar ao teu caso nem dizer o que "
             "deves fazer, e indica onde procurar um advogado ou solicitador. É informação, não é aconselhamento jurídico.",
             "situacao", "A situação, pelas tuas palavras."),
    "caso_profissional": ("Analisar um caso (advogados e solicitadores)",
                          "Modo profissional: ao escolheres este prompt, declaras que és advogado ou solicitador inscrito. Analisa o "
                          "caso com os artigos encontrados: o que fazer, os prazos contados e o resultado previsível. É apoio ao "
                          "teu trabalho e não substitui o juízo profissional.",
                          "pedido", "O caso: a narrativa, as leis que pensas usar e as perguntas."),
}


def lista_prompts() -> list[dict]:
    return [{"name": n, "title": t, "description": d, "arguments": [
        {"name": a, "description": da, "required": True},
        {"name": "data", "description": "Data de referência AAAA-MM-DD (por omissão, hoje).", "required": False}]}
        for n, (t, d, a, da) in PROMPTS.items()]


def texto_prompt(nome: str, argumentos: dict) -> str | None:
    """A mensagem do prompt, com as regras de partir o caso; `None` se falta o texto do caso."""
    from rag import caso

    _, _, argumento, _ = PROMPTS[nome]
    pedido = argumentos.get(argumento)
    if not isinstance(pedido, str) or not pedido.strip():
        return None
    dia = _data_do_caso(argumentos.get("data") or None) or date.today().isoformat()
    if nome == "caso_profissional":
        abre = ("Sou advogado ou solicitador inscrito e quero apoio na análise deste caso. Usa o fluxo de caso do servidor "
                "leis-portugal no modo profissional: parte o pedido em consultas com as regras abaixo, chama `caso_pesquisar` "
                f"com `profissional: true` e `data: \"{dia}\"`, e segue os passos que a ferramenta devolver.")
        fecha = f"Pedido do advogado:\n{pedido.strip()}"
    else:
        abre = ("Quero perceber o que a lei diz sobre a situação abaixo. Usa o fluxo de caso do servidor leis-portugal no "
                "modo público: parte a situação em consultas com as regras abaixo, chama `caso_pesquisar` com "
                f"`data: \"{dia}\"` (sem `profissional`) e segue os passos que a ferramenta devolver. Explica o que a lei "
                "diz, sem a aplicar ao meu caso nem dizer o que devo fazer.")
        fecha = f"Situação descrita:\n{pedido.strip()}"
    return f"{abre}\n\n{caso.regras_partir()}\n\n{fecha}"


def responder(pedido: dict) -> dict | None:
    """A resposta a uma mensagem JSON-RPC; `None` para notificações."""
    metodo, id_ = pedido.get("method"), pedido.get("id")
    if id_ is None:
        return None
    try:
        if metodo == "initialize":
            resultado = {"protocolVersion": VERSAO_PROTOCOLO, "capabilities": {"tools": {}, "prompts": {}},
                         "serverInfo": {"name": "leis-portugal", "version": "0.2.0"},
                         "instructions": INSTRUCOES}
        elif metodo == "ping":
            resultado = {}
        elif metodo == "tools/list":
            resultado = {"tools": lista_ferramentas()}
        elif metodo == "tools/call":
            nome = (pedido.get("params") or {}).get("name")
            argumentos = (pedido.get("params") or {}).get("arguments") or {}
            if nome not in FERRAMENTAS:
                return {"jsonrpc": "2.0", "id": id_, "error": {"code": -32602, "message": f"Ferramenta desconhecida: {nome}"}}
            try:
                dados = FERRAMENTAS[nome][0](**argumentos)
                erro = not isinstance(dados, str) and "erro" in dados
            except TypeError as e:
                dados, erro = {"erro": f"Argumentos inválidos: {e}"}, True
            # As ferramentas do fluxo de caso devolvem texto corrido (regras e artigos); as outras, um objeto JSON.
            texto = dados if isinstance(dados, str) else json.dumps(dados, ensure_ascii=False, indent=1)
            resultado = {"content": [{"type": "text", "text": texto}], "isError": erro}
        elif metodo == "prompts/list":
            resultado = {"prompts": lista_prompts()}
        elif metodo == "prompts/get":
            nome = (pedido.get("params") or {}).get("name")
            if nome not in PROMPTS:
                return {"jsonrpc": "2.0", "id": id_, "error": {"code": -32602, "message": f"Prompt desconhecido: {nome}"}}
            texto = texto_prompt(nome, (pedido.get("params") or {}).get("arguments") or {})
            if texto is None:
                return {"jsonrpc": "2.0", "id": id_, "error": {"code": -32602, "message": f"Falta o argumento `{PROMPTS[nome][2]}`."}}
            resultado = {"description": PROMPTS[nome][1], "messages": [{"role": "user", "content": {"type": "text", "text": texto}}]}
        else:
            return {"jsonrpc": "2.0", "id": id_, "error": {"code": -32601, "message": f"Método desconhecido: {metodo}"}}
    except Exception as e:  # o servidor não cai por uma ferramenta: o erro vai ao cliente
        traceback.print_exc(file=sys.stderr)
        return {"jsonrpc": "2.0", "id": id_, "result": {"content": [{"type": "text", "text": f"Erro: {e}"}], "isError": True}}
    return {"jsonrpc": "2.0", "id": id_, "result": resultado}


def main() -> int:
    for linha in sys.stdin:
        if not linha.strip():
            continue
        try:
            pedido = json.loads(linha)
        except json.JSONDecodeError:
            print(json.dumps({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "JSON inválido"}}), flush=True)
            continue
        resposta = responder(pedido)
        if resposta is not None:
            print(json.dumps(resposta, ensure_ascii=False), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
