"""Fazer corresponder os caminhos da lexifina aos nossos artigos (diploma e artigo).

Como a lexifina arruma os atos (cópia de 1/12/2026):
- `portugal/national/acts/legislacao/<tipo>/<ano>/<número>/`: os atos com texto consolidado do DRE têm um
  ficheiro por artigo (`artigo-017.md`) e os anexos numa subpasta (`anexo/`, `anexo-i/`…); os outros têm o ato
  inteiro num só ficheiro (`texto.md`) e um `record.json` com o id do DRE (`source_id`).
- `…/serie-2/<tipo>/<ano>/<número>/texto.md` e `…/regioes/joram/atos/<ano>/<tipo>/<número>/texto.md`: o ato inteiro.
- `…/codigos/<nome>/artigo-0288.md`: os códigos à parte; o `README.md` diz o diploma que os aprova.
- `portugal/{azores,madeira}/acts/dlr/<ano>/<número>/[anexo-]artigo-NNN.md`, com o ato no `README.md`.
- A jurisprudência (`jurisprudencia/`) e o parlamento (`parlamento/`) não são atos: nunca correspondem.

Do nosso lado, a pergunta tem o `documento` (o id do DRE), o `titulo` do diploma e a chave do artigo.

Dois critérios:
- **estrito**: o ficheiro é o artigo (o mesmo ato, o mesmo número de artigo e o mesmo lugar, articulado ou anexo;
  quando os dois acervos arrumam o diploma de maneira diferente, desempata o excerto da fonte no texto deles);
- **ato inteiro**: além disso, conta o `texto.md` do ato certo quando tem o excerto da fonte. Um ficheiro com o
  ato inteiro não aponta o artigo, por isso este critério é mais brando e vai à parte no relatório.
"""

from __future__ import annotations

import json
import re
import unicodedata
from functools import cache, lru_cache

from pesquisa import COPIA, palavras


def _sem_acentos(t: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", t) if not unicodedata.combining(c)).lower()


TIPOS = [
    ("decreto legislativo regional", "dlr"), ("decreto regulamentar regional", "drr"), ("decreto regulamentar", "dr"),
    ("decreto-lei", "dl"), ("decreto lei", "dl"), ("lei organica", "lo"), ("lei constitucional", "lc"), ("lei", "lei"),
    ("portaria", "portaria"), ("despacho normativo", "dn"), ("despacho", "despacho"), ("resolucao da assembleia da republica", "rar"),
    ("resolucao do conselho de ministros", "rcm"), ("regulamento da cmvm", "regcmvm"), ("regulamento", "regulamento"),
    ("aviso do banco de portugal", "avisobp"), ("aviso", "aviso"), ("deliberacao", "deliberacao"), ("edital", "edital"),
    ("declaracao", "declaracao"), ("decreto regional", "decreto"), ("decreto", "decreto"),
]
# As pastas de tipo da lexifina (`legislacao/<tipo>/`, `serie-2/<tipo>/`, `joram/atos/<ano>/<tipo>/`) para os mesmos nomes.
PASTAS = {
    "decreto-legislativo-regional": "dlr", "decreto-regulamentar-regional": "drr", "decreto-regulamentar": "dr",
    "decreto-lei": "dl", "lei-organica": "lo", "lei-constitucional": "lc", "lei": "lei", "portaria": "portaria",
    "despacho-normativo": "dn", "despacho": "despacho", "resolucao-assembleia-republica": "rar",
    "resolucao-conselho-ministros": "rcm", "regulamento": "regulamento", "aviso-banco-portugal": "avisobp",
    "aviso": "aviso", "regulamento-cmvm": "regcmvm", "deliberacao": "deliberacao", "edital": "edital", "declaracao": "declaracao",
    "decreto": "decreto", "decreto-regional": "decreto",
}
REGIONAIS = {"dlr", "drr", "decreto"}


def ato(titulo: str) -> str | None:
    """«Decreto-Lei n.º 433/99» → «dl 433/1999»; «Decreto Legislativo Regional n.º 23/2023/A» → «dlr 23/2023/a»."""
    t = re.sub(r"\s+", " ", _sem_acentos(titulo).strip())
    if t.startswith("constituicao"):
        return "crp"
    for nome, curto in TIPOS:
        if t.startswith(nome):
            resto = t[len(nome):]
            m = re.search(r"n\.?\s*[oº°]?\s*\.?\s*([0-9]+(?:-[a-z]+)?)\s*/\s*([0-9]{2,4})(?:\s*/\s*([am]))?", resto)
            if not m:
                m2 = re.search(r"n\.?\s*[oº°]?\s*\.?\s*([0-9]+(?:-[a-z]+)?)\b", resto)
                return f"{curto} {m2.group(1)}" if m2 else None
            ano = int(m.group(2))
            if ano < 100:
                ano += 1900 if ano > 30 else 2000
            return f"{curto} {m.group(1)}/{ano}" + (f"/{m.group(3)}" if m.group(3) else "")
    return None


def _ato_do_caminho(tipo: str, ano: str, numero: str) -> str | None:
    curto = PASTAS.get(tipo)
    if not curto or not ano.isdigit():
        return None
    numero = numero.lower()
    regiao = ""
    if curto in REGIONAIS:
        m = re.match(r"(.+)-([am])$", numero)
        if m:
            numero, regiao = m.group(1), f"/{m.group(2)}"
    numero = re.sub(r"^0+(?=\d)", "", numero)
    return f"{curto} {numero}/{int(ano)}{regiao}"


@cache
def _readme_ato(pasta: str) -> str | None:
    readme = COPIA / pasta / "README.md"
    if not readme.exists():
        return None
    for linha in readme.read_text(encoding="utf-8", errors="replace").splitlines()[:8]:
        linha = linha.lstrip("# ").strip()
        a = ato(linha.split(":")[0].split(" · ")[0]) if linha else None
        if a and a != "crp":
            return a
    return None


@cache
def _record(pasta: str) -> dict:
    f = COPIA / pasta / "record.json"
    if not f.exists():
        return {}
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except ValueError:
        return {}


def localizar(caminho: str) -> dict | None:
    """O que um caminho deles é: o ato, o id do DRE se o souber, e o artigo (ou o ato inteiro)."""
    partes = caminho.split("/")
    corpus, rel = "/".join(partes[:3]), partes[3:]
    nome = rel[-1] if rel else ""
    if not rel or rel[0] in ("jurisprudencia", "parlamento", "reguladores", "visualisations", "vulnerabilities"):
        return None
    pasta_ato, anexo_pasta = None, None
    a, dre = None, None
    if corpus == "portugal/national/acts":
        if rel[0] == "constituicao":
            pasta_ato, a = "/".join(partes[:4]), "crp"
        elif rel[0] == "codigos" and len(rel) >= 3:
            pasta_ato = "/".join(partes[:5])
            a = _readme_ato(pasta_ato)
            anexo_pasta = ""  # o articulado de um código é o anexo do diploma que o aprova
        elif rel[0] in ("legislacao", "serie-2") and len(rel) >= 5:
            # Os números grandes de anos com muitos atos estão num balde (`1963/45xxx/45104/`).
            balde = 1 if re.fullmatch(r"\d+x+", rel[3]) and len(rel) >= 6 else 0
            pasta_ato = "/".join(partes[:7 + balde])
            a = _ato_do_caminho(rel[1], rel[2], rel[3 + balde])
            if len(rel) >= 6 + balde and rel[4 + balde].startswith("anexo"):
                anexo_pasta = rel[4 + balde].removeprefix("anexo").lstrip("-")
        elif rel[:3] == ["regioes", "joram", "atos"] and len(rel) >= 7:
            pasta_ato = "/".join(partes[:9])
            a = _ato_do_caminho(rel[4], rel[3], rel[5])
        else:
            return None
    else:
        if len(rel) < 4:
            return None
        pasta_ato = "/".join(partes[:6])
        a = _readme_ato(pasta_ato)
    rec = _record(pasta_ato) if pasta_ato else {}
    if rec.get("title"):
        a = ato(rec["title"]) or a
    if rec.get("source_id"):
        dre = f"pt:dre:{rec['source_id']}:por"
    if nome == "texto.md":
        return {"ato": a, "documento": dre, "inteiro": True, "anexo": None, "num_anexo": None, "artigo": None}
    # (`artigo-070-40326175.md`: o mesmo número com o id do DRE do fragmento, quando o ato tem dois artigos 70.º)
    m = re.match(r"(?:(anexo)(?:-([ivxlc]+|[0-9]+))?-)?artigo-0*([0-9]+)(?:-([a-z]))?(?:-[0-9]{5,})?\.md$", nome)
    if not m:
        return {"ato": a, "documento": dre, "inteiro": False, "anexo": None, "num_anexo": None, "artigo": None}
    no_anexo = bool(m.group(1)) or anexo_pasta is not None
    num_anexo = m.group(2) or (anexo_pasta or None)
    return {"ato": a, "documento": dre, "inteiro": False, "anexo": no_anexo, "num_anexo": num_anexo,
            "artigo": m.group(3) + (f"-{m.group(4)}" if m.group(4) else "")}


def numero_artigo(chave: str) -> str | None:
    """«288.º» → «288»; «78.º-A» → «78-a»; «Anexo — …::12.º» → «12»."""
    parte = _sem_acentos(chave.split("::")[-1]).replace("º", "o")
    m = re.match(r"\s*(?:artigo\s+)?([0-9]+)\s*\.?\s*[o°]?\s*(?:[-‐–]\s*([a-z]))?", parte)
    if not m:
        return None
    return m.group(1).lstrip("0") + (f"-{m.group(2)}" if m.group(2) else "")


def anexo_nosso(chave: str) -> tuple[bool, str | None]:
    """Se a chave está num anexo, e o número do anexo quando o diz («Anexo V — …» → «v»)."""
    if "::" not in chave:
        return False, None
    cab = _sem_acentos(chave.split("::")[0])
    m = re.match(r"anexo\s+(?:n\.?\s*o\s*)?([ivxlc]+|[0-9]+)\b", cab)
    return cab.startswith("anexo"), (m.group(1) if m else None)


@lru_cache(maxsize=20000)
def _texto(caminho: str) -> str:
    return " ".join(palavras((COPIA / caminho).read_text(encoding="utf-8", errors="replace")))


def tem_excerto(caminho: str, excerto: str | None) -> bool:
    """Se o texto do ficheiro deles tem o excerto da fonte (palavras sem acentos nem maiúsculas, pela ordem)."""
    if not excerto:
        return False
    alvo = " ".join(palavras(excerto))
    return bool(alvo) and alvo in _texto(caminho)


def _iguais(a: str | None, b: str | None) -> bool:
    """O mesmo ato; quando um dos lados não tem ano («Decreto-Lei n.º 47344»), compara-se sem o ano."""
    if not a or not b:
        return False
    if a == b:
        return True
    if "/" in a and "/" in b:
        return False
    return a.split("/")[0] == b.split("/")[0]


def mesmo_ato(loc: dict, documento: str | None, titulo: str) -> bool:
    if loc.get("documento") and documento:
        return loc["documento"] == documento
    return _iguais(loc.get("ato"), ato(titulo))


_VAZIAS = {"de", "do", "da", "dos", "das", "e", "o", "a", "os", "as", "anexo", "em", "no", "na"}


@cache
def _nome_do_codigo(pasta: str) -> frozenset:
    """As palavras do nome de um código deles («# Código da Estrada» → {codigo, estrada})."""
    readme = COPIA / pasta / "README.md"
    if not readme.exists():
        return frozenset()
    primeira = readme.read_text(encoding="utf-8", errors="replace").splitlines()[0].lstrip("# ")
    return frozenset(palavras(primeira)) - _VAZIAS


def mesmo_codigo(caminho: str, chave: str) -> bool:
    """Um código deles (`codigos/<nome>/`) e a nossa chave «Anexo — CÓDIGO DA ESTRADA::122.º» com o mesmo nome.

    Os códigos que o acervo regista na lei que os republicou (o Código da Estrada na Lei n.º 72/2013, o CIRS na
    Lei n.º 82-E/2014) estão na lexifina pelo diploma que os aprovou (o DL n.º 114/94): o ato não bate, o código sim."""
    partes = caminho.split("/")
    if partes[3:4] != ["codigos"] or "::" not in chave:
        return False
    nosso = frozenset(palavras(chave.split("::")[0])) - _VAZIAS
    deles = _nome_do_codigo("/".join(partes[:5]))
    return bool(deles) and "codigo" in deles and nosso == deles


def corresponde(caminho: str, documento: str | None, titulo: str, chave: str, excerto: str | None = None,
                ato_inteiro: bool = False) -> bool:
    """Se o ficheiro da lexifina é o artigo `chave` do diploma (critério estrito, ou ato inteiro se pedido)."""
    loc = localizar(caminho)
    if not loc or not (mesmo_ato(loc, documento, titulo) or mesmo_codigo(caminho, chave)):
        return False
    if loc["inteiro"]:
        return ato_inteiro and tem_excerto(caminho, excerto)
    if loc["artigo"] is None or loc["artigo"] != numero_artigo(chave):
        return False
    nosso_anexo, nosso_num = anexo_nosso(chave)
    mesmo_lugar = loc["anexo"] == nosso_anexo and not (loc["num_anexo"] and nosso_num and loc["num_anexo"] != nosso_num)
    return mesmo_lugar or tem_excerto(caminho, excerto)


@lru_cache(maxsize=1)
def _pastas_por_ato() -> dict[str, tuple[str, ...]]:
    """ato → pastas deles (para a cobertura e a conferência à mão)."""
    saida: dict[str, list[str]] = {}
    nac = COPIA / "portugal/national/acts"
    for base in ("legislacao", "serie-2"):
        for tipo in sorted((nac / base).iterdir()):
            if not tipo.is_dir():
                continue
            for ano in tipo.iterdir():
                if not ano.is_dir():
                    continue
                nums = []
                for num in ano.iterdir():
                    if num.is_dir() and re.fullmatch(r"\d+x+", num.name):  # um balde (`2004/1xxx/1273/`)
                        nums += [x for x in num.iterdir() if x.is_dir()]
                    elif num.is_dir():
                        nums.append(num)
                for num in nums:
                    pasta = num.relative_to(COPIA).as_posix()
                    loc = localizar(pasta + "/x.md")
                    if loc and loc["ato"]:
                        saida.setdefault(loc["ato"], []).append(pasta)
    for joram in (nac / "regioes/joram/atos").glob("*/*/*"):
        pasta = joram.relative_to(COPIA).as_posix()
        loc = localizar(pasta + "/x.md")
        if loc and loc["ato"]:
            saida.setdefault(loc["ato"], []).append(pasta)
    for cod in (nac / "codigos").iterdir():
        pasta = cod.relative_to(COPIA).as_posix()
        a = _readme_ato(pasta)
        if a:
            saida.setdefault(a, []).append(pasta)
    saida.setdefault("crp", []).append((nac / "constituicao").relative_to(COPIA).as_posix())
    for corpus in ("portugal/azores/acts", "portugal/madeira/acts"):
        for readme in (COPIA / corpus).glob("*/*/*/README.md"):
            pasta = readme.parent.relative_to(COPIA).as_posix()
            a = _readme_ato(pasta)
            if a:
                saida.setdefault(a, []).append(pasta)
    return {a: tuple(p) for a, p in saida.items()}


@lru_cache(maxsize=1)
def _com_ano_por_prefixo() -> dict[str, tuple[str, ...]]:
    """«dl 47344» → as pastas de «dl 47344/1966», «dl 47344/…» (para um título nosso sem ano)."""
    saida: dict[str, list[str]] = {}
    for a, ps in _pastas_por_ato().items():
        if "/" in a:
            saida.setdefault(a.split("/")[0], []).extend(ps)
    return {a: tuple(p) for a, p in saida.items()}


def _pastas(titulo: str) -> tuple[str, ...]:
    a = ato(titulo)
    if not a:
        return ()
    t = _pastas_por_ato()
    if "/" in a:  # com ano: o ato desse ano, e o mesmo número registado sem ano (os códigos: «Decreto-Lei n.º 47344»)
        return tuple(dict.fromkeys(t.get(a, ()) + t.get(a.split("/")[0], ())))
    return tuple(dict.fromkeys(t.get(a, ()) + _com_ano_por_prefixo().get(a, ())))


def diploma_existe(titulo: str) -> bool:
    return bool(_pastas(titulo))


def caminho_do_artigo(documento: str | None, titulo: str, chave: str, excerto: str | None = None,
                      ato_inteiro: bool = False) -> list[str]:
    """Os ficheiros da lexifina que correspondem ao artigo."""
    saida = []
    for pasta in _pastas(titulo):
        for f in sorted((COPIA / pasta).rglob("*.md")):
            c = f.relative_to(COPIA).as_posix()
            if corresponde(c, documento, titulo, chave, excerto, ato_inteiro):
                saida.append(c)
    return saida
