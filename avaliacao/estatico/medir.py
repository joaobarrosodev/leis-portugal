"""Junta as saídas dos agentes do acervo estático e compara-as com a variante b da medição da lexifina.

As perguntas são os mesmos 12 lotes de 10 (`avaliacao/lexifina/saidas/lotes/`), com o mesmo critério estrito: o
artigo da fonte, pelo documento e pela chave de hoje (`avaliacao/lexifina/medir.py`). Cada endereço que o agente dá
(`…/d/<diploma>/<n>.md#a<ordem>`) converte-se no documento e na chave pelo `manifesto.tsv` do site.

    python3 avaliacao/estatico/medir.py resumo        # escreve rag/resultados/estatico-2026-12-07.json
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(RAIZ / "avaliacao" / "lexifina"), str(RAIZ), str(RAIZ / "src")]
import medir as lex  # noqa: E402  (avaliacao/lexifina/medir.py)


SITE = RAIZ / ".cache" / "estatico" / "site"
SAIDAS = RAIZ / "avaliacao" / "estatico" / "saidas"
RESULTADO = RAIZ / "rag" / "resultados" / "estatico-2026-12-07.json"
LEXIFINA = RAIZ / "rag" / "resultados" / "lexifina-2026-12-01.json"
_ENDERECO = re.compile(r"/d/([a-z0-9-]+)(?:/[^#]*)?(?:\.md)?#(a\d+)")


def manifesto(site: Path = SITE) -> dict[tuple[str, str], str]:
    """(diploma, âncora) → «<documento>|<chave>»."""
    saida = {}
    with (site / "manifesto.tsv").open(encoding="utf-8") as f:
        for linha in f:
            s, ancora, documento, chave = linha.rstrip("\n").split("\t")
            saida[(s, ancora)] = f"{documento}|{chave}"
    return saida


def converter(enderecos: list[str], mapa: dict[tuple[str, str], str]) -> list[str]:
    """Os endereços dos agentes em «<documento>|<chave>»; um endereço sem âncora conhecida fica como está (não conta)."""
    saida = []
    for e in enderecos:
        m = _ENDERECO.search(e)
        saida.append(mapa.get((m.group(1), m.group(2)), e) if m else e)
    return saida


def resumo() -> dict:
    ps = {p["id"]: p for p in lex.perguntas()}
    am = {p["id"] for p in lex.amostra()}
    mapa = manifesto()
    linhas = []
    for f in sorted((SAIDAS / "b-estatica").glob("lote-*.jsonl")):
        for linha in f.read_text(encoding="utf-8").splitlines():
            if not linha.strip():
                continue
            x = json.loads(linha)
            if x["id"] not in am:
                continue
            p = ps[x["id"]]
            artigos = converter(x.get("artigos") or [], mapa)
            linhas.append({"id": x["id"], "grupo": p["grupo"], "artigos": artigos,
                           "estatica": {**lex._posicoes_nossas(p, artigos), "nao_sei": bool(x.get("nao_sei")), "chamadas": x.get("chamadas")}})
    antes = json.loads(LEXIFINA.read_text(encoding="utf-8")) if LEXIFINA.exists() else {}
    chamadas = [x["estatica"]["chamadas"] for x in linhas if isinstance(x["estatica"]["chamadas"], int)]
    return {
        "data": "2026-12-07",
        "n": len(linhas),
        "chamadas_media": round(sum(chamadas) / len(chamadas), 2) if chamadas else None,
        "estatica": lex._resumo(linhas, "estatica"),
        "variante_b_de_01_12": antes.get("variante_b", {}),
        "_linhas": [{k: v for k, v in x.items() if k != "artigos"} for x in linhas],
    }


def main(argv: list[str]) -> int:
    if argv[:1] == ["resumo"]:
        r = resumo()
        RESULTADO.write_text(json.dumps(r, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(json.dumps({"n": r["n"], "chamadas_media": r["chamadas_media"], "total": r["estatica"].get("total")}, ensure_ascii=False))
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
