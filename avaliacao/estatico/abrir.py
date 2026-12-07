"""A leitura de páginas para os agentes da medição do acervo estático: faz de conta que é o assistente a abrir um URL.

Como a leitura de páginas dos assistentes (o `web_fetch` do Claude, por exemplo), só abre a página de entrada e os
endereços que já apareceram numa página aberta nesta sessão. Cada sessão (um lote) guarda o que já viu em
`.cache/estatico/sessoes/<sessão>.json`.

    python3 avaliacao/estatico/abrir.py <sessão> https://leis.exemplo/index.md
    python3 avaliacao/estatico/abrir.py <sessão> /d/pt-dre-632906.md

As ligações saem já como endereços completos, para se poderem abrir tal como estão.
"""

from __future__ import annotations

import json
import os
import posixpath
import re
import sys
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[2]
SITE = Path(os.environ.get("ESTATICO_SITE", RAIZ / ".cache" / "estatico" / "site"))
SESSOES = Path(os.environ.get("ESTATICO_SESSOES", RAIZ / ".cache" / "estatico" / "sessoes"))
BASE = "https://leis.exemplo"
ENTRADA = "/index.md"
MAXIMO = 100_000  # caracteres devolvidos de uma página; o resto corta-se, como fazem os assistentes
_LIGACAO = re.compile(r"\]\(([^)\s]+)\)")


def caminho(endereco: str) -> tuple[str, str]:
    """(caminho absoluto no site, âncora) de um endereço completo, absoluto ou relativo à raiz."""
    e = endereco.strip()
    if e.startswith(BASE):
        e = e[len(BASE):]
    e, _, ancora = e.partition("#")
    if not e.startswith("/"):
        e = "/" + e
    return posixpath.normpath(e), ancora


def absolutas(texto: str, pagina: str) -> tuple[str, list[str]]:
    """O texto com as ligações relativas à página feitas completas, e os caminhos dessas ligações."""
    pasta = posixpath.dirname(pagina)
    vistos = []

    def trocar(m: re.Match) -> str:
        destino = m.group(1)
        if destino.startswith(("http://", "https://")) and not destino.startswith(BASE):
            return m.group(0)
        alvo, _, ancora = destino.partition("#")
        if destino.startswith(BASE):
            absoluto = caminho(destino)[0]
        elif alvo:
            absoluto = posixpath.normpath(posixpath.join(pasta, alvo))
        else:
            absoluto = pagina
        vistos.append(absoluto)
        return f"]({BASE}{absoluto}" + (f"#{ancora}" if ancora else "") + ")"

    return _LIGACAO.sub(trocar, texto), vistos


def abrir(sessao: str, endereco: str) -> str:
    estado_f = SESSOES / f"{re.sub(r'[^A-Za-z0-9_.-]', '_', sessao)}.json"
    vistos = set(json.loads(estado_f.read_text(encoding="utf-8"))) if estado_f.exists() else {ENTRADA}
    pagina, _ = caminho(endereco)
    if pagina not in vistos:
        return (f"Erro: {BASE}{pagina} não apareceu em nenhuma página aberta nesta sessão. Só se abrem a entrada "
                f"({BASE}{ENTRADA}) e as ligações das páginas já abertas.")
    ficheiro = (SITE / pagina.lstrip("/")).resolve()
    if SITE.resolve() not in ficheiro.parents or not ficheiro.is_file():
        return f"Erro 404: {BASE}{pagina} não existe."
    texto, novos = absolutas(ficheiro.read_text(encoding="utf-8"), pagina)
    vistos.update(novos)
    SESSOES.mkdir(parents=True, exist_ok=True)
    estado_f.write_text(json.dumps(sorted(vistos)), encoding="utf-8")
    if len(texto) > MAXIMO:
        texto = texto[:MAXIMO] + f"\n\n[… página cortada aos {MAXIMO} caracteres]"
    return f"Endereço: {BASE}{pagina}\n\n{texto}"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    print(abrir(argv[0], argv[1]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
