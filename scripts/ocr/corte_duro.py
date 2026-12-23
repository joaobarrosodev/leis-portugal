"""Segundo corte dos diplomas lidos por OCR: sai tudo o que tem forma de nome e não se prova que é público.

    python scripts/ocr/corte_duro.py /mnt/project-files/dre-ocr/final LISTA.jsonl.gz [LISTA.jsonl.gz …] --saida PASTA [--amostra N]

O `cortar_nomes.py` corta o que parece um particular; aqui é ao contrário. Cada palavra com maiúscula fica só se for palavra
corrente, terra conhecida, instituição, ou o nome de um governante ou de quem assina o ato. O resto passa a iniciais. Corta a
mais de propósito: o PDF oficial está ligado em cada registo. Escreve cada lista com o mesmo nome em PASTA, com `cortes_duros`.

A lista de saída continua a ter nomes públicos e pode ter algum que escapou: fica fora do git até ser medida."""

from __future__ import annotations

import argparse
import gzip
import json
import os
import pickle
import random
import re
import sys
import unicodedata
from collections import Counter
from difflib import get_close_matches
from functools import cache
from multiprocessing import Pool
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parent))

import cortar_nomes as cortar  # noqa: E402
import cortar_partes as partes  # noqa: E402

from leis_portugal.services import anonimizacao as anon  # noqa: E402
from leis_portugal.services import joacores_nomes as nomes  # noqa: E402


_WORD = r"[A-ZÀ-Ü][\wà-ÿ'’]*(?:-[ \t]*\n\s*[a-zà-ÿ]+)?(?:-[A-ZÀ-Ü]?[a-zà-ÿ]+)*"
_JOIN = r"(?:[ \t]*\n(?!\n)[ \t]*|[ \t]+)(?:(?:d[aeou]s?|e|y|van|von|del?|la)\s+)?"
_RUN = re.compile(rf"(?:(?<![\w-])|(?<=[\s,(][oae])|(?<=\W-))(?<!\w\.){_WORD}(?:(?:(?<=\b[A-ZÀ-Ü])\.)?{_JOIN}{_WORD})*")
_TOKEN = re.compile(_WORD)
# O que vem antes diz que é uma terra, uma rua, uma escola ou um navio.
_NAMED = re.compile(
    r"(?i)\b(?:escolas?|liceus?|hospita(?:l|is)|asilos?|museus?|avenidas?|ruas?|pra[çc]as?|largo|travessa|navios?|vapor(?:es)?|canhoneiras?|cruzador(?:es)?|contratorpedeiros?"
    r"|lanchas?|caça-minas|rebocador|instituto|sanat[óo]rio|bairro|biblioteca|teatro|freguesias?|concelhos?|comarcas?|distritos?|vilas?|cidades?|ilhas?|rios?|ribeiras?|portos?"
    r"|ponte|barra|serra|esta[çc][ãa]o|apeadeiro|circunscri[çc][ãa]o|col[óo]nias?|prov[íi]ncias?|capela|igreja|convento|mosteiro|par[óo]quia|miseric[óo]rdia|pr[ée]mio|forte|farol"
    r"|barragem|monumento|est[áa]tua|ef[íi]gie|quartel|S\.|Santo|Santa|São|Nossa Senhora)(?:\s+[a-zà-ÿ-]{4,}){0,3}(?:\s+(?:d[aeou]s?|Dr\.|D\.|S\.))*\s*[«\"]?\s*$"
)
_PERSON = re.compile(
    r"(?i)(?:\b(?:sra?|dra?|d|dona|cidad[ãa]os?|vi[úu]va|bacharel|padre|engenheiro|professora?|capit[ãa]o|tenente|alferes|major|coronel|sargento|soldado|cabo|primeiro|segundo"
    r"|terceiro|m[ée]dico|juiz|delegado|escriv[ãa]o|not[áa]rio|amanuense|oficial|filh[oa]|casad[oa]|recorrentes?|recorrid[oa]s?|r[ée]u|testador|menor|marido|mulher|senhor|irm[ãa]os?"
    r"|herdeiros|dit[oa]|tabeli[ãa]o|sobrinh[oa]|net[oa]|genro|sogr[oa]|cunhad[oa]|sr\.ª)\b\.?\s*(?:d[aeou]s?\s+)?,?\s*|\.\.\.\s*(?:d[aeou]s?\s+|e\s+)?)$"
)
_TO_PLACE = re.compile(r"(?:\b(?:em|n[ao]s?|d[aeou]s?|para|entre|por|at[ée]|e|a|ao|à|com|sobre)\s+|[,(]\s*|[—–-]\s*)$")
_INITIALS = re.compile(r"[A-ZÀ-Ü]\.\.\.")
# Depois do travessão já acabou uma frase: o nome a seguir não é o de quem assina («— O Ministro, Fulano. Para Beltrano …»).
_NEW_SENTENCE = re.compile(r"[—–=][^—–=]*[a-zà-ÿ]{4,}[.:]\s+\S[^—–=]*$|\b(?:Para|Tendo|Sendo|Atendendo)\b[^—–=]*$")
_IN_OFFICE = re.compile(
    r"[—–=]\W*(?:[A-ZÀ-Ü0-9]\.\s*)*$|\b(?:Ministr|Presidente|Governador|Alto Comiss|Secret[áa]rio de Estado|Subsecret|Sub-Secret|Direc?tor[ -]Geral|vogal|relator|deputado|senador|Doutor|Dr\.|almirante|general)"
    r"[^.;:]{0,60}\W*$"
)
# «C. Xarepe», «J. M Xarepe», «A... F, Xarepe»: iniciais por cortar, ou uma letra solta, antes de um apelido.
_LOOSE_INITIAL = re.compile(r"(?<![\w.])(?:[A-ZÀ-Ü][.,]?\s*(?:d[aeou]s?\s+)?){1,3}$")
# «vicente» partido pelo OCR em «cente Xarepe»: um pedaço que não é palavra, antes do apelido.
_FRAGMENT = re.compile(r"(?<![\w-])([a-zà-ÿ]{2,9})\s+(?:d[aeou]s?\s+)?$")
_AFTER_INITIALS = re.compile(r"[A-ZÀ-Ü]\.{3,4}:?\s+(?:d[aeou]s?:?\s+|e\s+)?$")
_BROKEN_QUOTE = re.compile(r"([A-ZÀ-Ü][a-zà-ÿ]+)\s*[“”„\"'«*|]\s*$")
_TWO_INITIALS = re.compile(r"(?<![\w.])(?:[A-ZÀ-Ü]\.\s*){2,3}$")
_SUFFIX = frozenset("junior filho sobrinho neto".split())
# O cargo logo antes do nome de quem assina.
_OFFICE_BEFORE = re.compile(
    r"\b(?:Ministr|Director|Dire[ct]+or|Chefe|Inspector|Secret[áa]rio|Presidente|Administrador|Engenheiro|Comiss[áa]rio|Governador|General|Almirante|Reitor|Comandante|Relator|Vogal|Provedor"
    r"|Intendente|Auditor|C[ôo]nsul|Encarregado|Subsecret|Sub)[^.;]{0,70}[,:]\W*$|[—–=]\W*$"
)
_TAIL = re.compile(r"\s+([a-zà-ÿ]{5,})(?![\w-])")
_FREQUENT = 400
# O que vem depois diz que é uma pessoa: um despacho sobre ela, o que requereu, ou o que recebeu na folha.
_ACTED_ON = re.compile(
    r"\W{0,4}\s*(?:nomead|exonerad|transferid|licen[çc]a|promovid|aposentad|demitid|colocad|reformad|concedid|requere|pediu|pede\b|recorreu|alegou)|\s*(?:[.…+]\s*){4,}"
)
_PLURAL = re.compile(r"(?i)\b(?:escolas|liceus|hospitais|asilos|museus)\s*$")
_ROYAL = re.compile(r"\bD\.\s*$")
_BULLETIN = re.compile(r"(?:Boletim|Bol\.) Oficial.{0,60}[—–-]\s*(?:[A-Z&]\.\s*)*$")
_ENOUGH = 3
_KNOWN_WORD = 8
_OF_LAND = re.compile(
    rf"\b(?:[Cc]oncelhos?|[Cc]omarcas?|[Dd]istritos?|[Ff]reguesias?|[Vv]ilas?|[Cc]idades?|[Cc]ol[óo]nias?|[Pp]rov[íi]ncias?|[Ii]lhas?|[Rr]ios?|[Pp]ortos?|[Aa]lf[âa]ndega|[Cc][âa]mara Municipal|[Ee]sta[çc][ãa]o|[Bb]arra)\s+(?:d[aeou]s?\s+)({_WORD}(?:\s+(?:d[aeou]s?\s+)?{_WORD})*)"
)


def _plain(word: str) -> str:
    word = re.sub(r"-\s*\n\s*", "", word).lower().replace("’", "'")
    return "".join(char for char in unicodedata.normalize("NFD", word) if not unicodedata.combining(char))


# Em maiúsculas o «DE», o «E» e o «DO» contam como palavras.
_SMALL = frozenset("de da do das dos e em ex a o as os no na nos nas ao aos por para que um uma se sr dr exmo hei nao sao sim art".split())
_names = frozenset(_plain(word) for word in partes._first_names | partes._surnames | partes._GENERIC) - _SMALL
_INSTITUTION = frozenset("ministerio ministerios camara camaras direccao junta comissao nacional".split())
# Apelidos que não estão nas listas por serem palavras de todos os dias: contam só logo a seguir a um nome.
_ALSO_SURNAME = frozenset(
    "pessoa leal bravo guerra campos branco franco rosa rocha prata valente velho novo grande moreno calado delgado amado gordo".split()
)
# Palavras correntes que também são nome («Fazenda», «Trigo»): só contam como nome ao lado de outro ou depois de «Sr.».
_COMMON_TOO = 60
_NEVER_NAME = 1500
_config = Path(partes.ROOT / "config")
_state: dict = {}


def _counts(text: str) -> tuple[set[str], set[str]]:
    """As palavras em minúsculas e as terras de um diploma."""
    lower = {_plain(word) for word in re.findall(r"(?<![\w-])[a-zà-ÿ]{3,}(?![\w-])", text)}
    lands = {" ".join(_plain(word) for word in _TOKEN.findall(match[1])) for match in _OF_LAND.finditer(text)}
    return lower, lands


def knowledge(folder: Path, texts: list[str], pool) -> dict:
    """O que se prova público, contado nos próprios diplomas: palavras correntes, terras, patronos e governantes."""
    lower: Counter[str] = Counter()
    lands: Counter[str] = Counter()
    for words, places in pool.imap_unordered(_counts, texts, chunksize=200):
        lower.update(words)
        lands.update(places)
    common = {word for word, acts in lower.items() if acts >= _KNOWN_WORD}
    for name in ("palavras-comuns.txt", "palavras-institucionais.txt"):
        common |= {_plain(word) for word in partes._words(name)}
    places = {land for land, acts in lands.items() if acts >= _ENOUGH}
    lines = (_config / "lugares-compostos.txt").read_text(encoding="utf-8").splitlines()
    places |= {" ".join(_plain(word) for word in _TOKEN.findall(line)) for line in lines if not line.startswith("#")}
    holders = [line.split("\t")[1] for line in (folder / "nomes-comuns.txt").read_text(encoding="utf-8").splitlines()]
    signers = Counter(name for found in pool.imap_unordered(partes._signers, texts, chunksize=200) for name in found)
    holders += [name for name, acts in signers.items() if acts >= 5 and not set(name.split()) <= partes._GENERIC]
    named = Counter(name for found in pool.imap_unordered(cortar._patrons, texts, chunksize=200) for name in found)
    patrons = {name for name, acts in named.items() if acts >= _ENOUGH and len(name.split()) >= 2}
    both = {word for word in _names if lower[word] >= _COMMON_TOO} | {_plain(word) for word in cortar._NOT_FIRST}
    # «Ministério» e «Câmara» estão na lista de nomes próprios, mas aqui nunca são nome de ninguém.
    sure = {word for word in _names if lower[word] >= _NEVER_NAME} - {_plain(word) for word in partes._GENERIC} | {
        "ministerio",
        "ministerios",
        "camara",
    }
    both -= sure
    frequent = {word for word, acts in lower.items() if acts >= _FREQUENT}
    return {
        "common": common - (_names - sure),
        "sure": sure,
        "frequent": frequent,
        "both": both,
        "places": places,
        "holders": sorted(set(holders)),
        "patrons": patrons,
    }


def init(known: dict) -> None:
    _state.update(known, public=cortar.Public(known["holders"]), by_size={})
    _state["public"].by_name = set(known["holders"])
    for word in known["common"] | {place for place in known["places"] if " " not in place}:
        _state["by_size"].setdefault((word[:1], len(word)), []).append(word)


@cache
def _ordinary(word: str) -> bool:
    """Palavra corrente, também se o OCR lhe trocou uma letra («Govôrno»), desde que não pareça mais um nome."""
    plain = _plain(word)
    if plain in _state["common"] or plain in _SMALL:
        return True
    if "-" in plain:
        return all(part in _state["common"] | _state["both"] | _SMALL or _ordinary(part) for part in plain.split("-"))
    if plain in _names or len(plain) < 6:
        return bool(re.fullmatch(r"[ivxlcdm]+", plain)) and plain not in _names
    near = [other for size in (-1, 0, 1) for other in _state["by_size"].get((plain[0], len(plain) + size), ())]
    return bool(get_close_matches(plain, near, 1, 0.87)) and not get_close_matches(plain, _near_names(plain), 1, 0.8)


@cache
def _both(word: str) -> bool:
    return _plain(word) in _state["both"]


@cache
def _like_name(word: str) -> bool:
    plain = _plain(word)
    return plain in _names - _state["sure"] or bool(get_close_matches(plain, _near_names(plain), 1, 0.8))


def _near_names(plain: str) -> list[str]:
    return [name for name in _by_first().get(plain[0], ()) if abs(len(name) - len(plain)) < 2]


@cache
def _by_first() -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for name in _names - _state["sure"]:
        found.setdefault(name[0], []).append(name)
    return found


def _is_public(text: str, words: list[re.Match[str]], own: set[str], signed: list[tuple[int, int]]) -> bool:
    start, end = words[0].start(), words[-1].end()
    before = re.sub(r"\s+", " ", text[max(0, start - 90) : start])
    key = " ".join(_plain(word[0]) for word in words)
    name = nomes._key(text[start:end])
    if _ROYAL.search(before) and (
        cortar._REGNAL.match(text[end : end + 14]) or re.search(r"(?:Rainha|Infant[ea]|Rei|Princesa|Liceu|Liceu de) D\.\s*$", before)
    ):
        return True
    if _BULLETIN.search(before):
        return True
    person = _PERSON.search(before)
    if re.search(r"(?:^|[\s(\"«])[S8]\.\s*$", before) and not person:
        return True
    initial = re.match(r"\s*(?:d[aeou]s?\s+)?[A-ZÀ-Ü]\.\.\.", text[end : end + 12])
    if initial or re.search(r"[A-ZÀ-Ü]\.\.\.[\s.,;:'\"*()«»“”„-]{0,4}(?:d[aeou]s?\W+|\w{1,2}\s+)?$", before):
        return False
    if (
        len(words) <= 2
        and any(_like_name(word[0]) for word in words)
        and len(_INITIALS.findall(text[max(0, start - 45) : end + 45])) >= 3
        and not _NAMED.search(before)
    ):
        return False  # no meio de uma lista de pessoas já cortadas
    if (
        len(words) > 1
        and key not in _state["places"]
        and _ACTED_ON.match(text[end : end + 30])
        and any(cortar._is_first_name(word[0]) for word in words)
    ):
        if name not in own and not _NAMED.search(before) or _PLURAL.search(before):
            return False
    if (
        cortar._COMPANY.match(text[end : end + 20])
        and not re.match(r"\s*&\s*[úu]nico", text[end : end + 12])
        and not (person and re.match(r"\s*,?\s*e\s+outr", text[end : end + 12]))
    ):
        return True
    if key in _state["places"] and not person and (len(words) > 1 or key not in _names or _TO_PLACE.search(before)):
        return True
    if len(words) == 1:
        # Uma palavra só: fica depois de «Rua de», no meio de uma lista de terras, ou se não se parece com nenhum nome.
        if person or _broken_name(before, words[0][0]) and not any(begin <= start < stop for begin, stop in signed):
            return False
        return bool(_NAMED.search(before)) or _both(words[0][0]) or not _like_name(words[0][0]) or _among_lands(text, start, end)
    if name in _state["patrons"] and not person or _NAMED.search(before) and not partes._PRIVATE_WORD.search(before):
        return True
    if _state["public"].exactly(name) or cortar._known(name, _state["public"]):
        # Fora do cargo e da assinatura, só o nome inteiro e bem lido, e que não seja de muita gente.
        if (
            name in own
            or _IN_OFFICE.search(before)
            or name in _state["public"].by_name
            and len(name.split()) > 2
            and not partes._GENERIC >= set(name.split())
        ):
            return True
    if _NEW_SENTENCE.search(before) and not re.search(r"(?:Ministr|Direc|Chefe|Secret|Inspec|Admin|Govern)[^.;]{0,60},\s*$", before):
        return False
    inside = any(begin <= start < stop for begin, stop in signed)
    if inside and not cortar._told(text, start, end) and all(_of_holder(word[0]) for word in words):
        return True
    if inside and re.search(r"[—–=-][^—–=.;]{0,45}$", before) and not cortar._told(text, start, end):
        return True
    return bool(_OFFICE_BEFORE.search(before)) and cortar._signs(text, start, end, _state["public"]) and not cortar._told(text, start, end)


def _broken_name(before: str, word: str) -> bool:
    """Um apelido sozinho, com o resto do nome em iniciais ou desfeito pelo OCR."""
    if _NAMED.search(before):
        return False
    if _TWO_INITIALS.search(before) or _LOOSE_INITIAL.search(before) and not _ordinary(word):
        return True
    first = _BROKEN_QUOTE.search(before)
    if first and cortar._is_first_name(first[1]) and _like_name(word):
        return True
    if not _like_name(word):
        return False
    piece = _FRAGMENT.search(before)
    return bool(_LOOSE_INITIAL.search(before)) or bool(piece) and len(piece[1]) > 2 and _plain(piece[1]) not in _state["frequent"]


@cache
def _of_holder(word: str) -> bool:
    """«AxTÓNIO», «Guimardes»: dentro da assinatura, uma palavra do nome de um governante, mesmo mal lida."""
    plain = _plain(word)
    return plain in _holder_words() or bool(get_close_matches(plain, _holder_words(), 1, 0.7))


@cache
def _holder_words() -> tuple[str, ...]:
    return tuple(sorted({_plain(word) for name in _state["holders"] for word in name.split() if len(word) > 2}))


def _among_lands(text: str, start: int, end: int) -> bool:
    """«Barroças. Bela. Cambezes. Ceivães. Lapela.»: uma lista de freguesias."""
    near = [_plain(word) for word in _TOKEN.findall(text[max(0, start - 90) : start] + " " + text[end : end + 90])]
    lands = [word for word in near if word in _state["places"]]
    return len(lands) >= 3 and len(lands) * 3 >= len(near)


def spans(text: str) -> list[tuple[int, int]]:
    """Os pedaços com forma de nome que não se provam públicos."""
    signed = [match.span() for match in partes._SIGNATURE.finditer(text)]
    own = partes._signers(text)
    found = []
    for run in _RUN.finditer(text):
        words = list(_TOKEN.finditer(text, run.start(), run.end()))
        doubt = [index for index, word in enumerate(words) if not _ordinary(word[0]) and len(word[0]) > 1]
        # «M... Xarepe»: logo a seguir às iniciais só fica uma palavra muito corrente.
        if (
            0 not in doubt
            and len(words[0][0]) > 3
            and _plain(words[0][0]) not in _state["frequent"]
            and _AFTER_INITIALS.search(text[max(0, run.start() - 12) : run.start()])
        ):
            doubt.insert(0, 0)
        # «Xarepe Júnior»: o que vem depois do apelido leva-o atrás.
        doubt = sorted(set(doubt) | {index - 1 for index in doubt if index and _plain(words[index][0]) in _SUFFIX})
        if any(not _both(words[index][0]) for index in doubt) or len(doubt) == 1:
            pass
        elif not any(cortar._is_first_name(words[index][0]) for index in doubt) and not re.search(
            r"[A-ZÀ-Ü]\.\.\.\W{0,4}(?:d[aeou]s?\W+)?$", text[max(0, run.start() - 12) : run.start()]
        ):
            continue
        if not doubt:
            continue
        # As palavras correntes dentro do nome ficam com ele; as das pontas não.
        groups, first = [], doubt[0]
        for one, other in zip(doubt, doubt[1:] + [10**6], strict=True):
            if other - one > 2:
                groups.append(words[first : one + 1])
                first = other
        for group in groups:
            # «André Pessoa», «João Leal»: o apelido que também é palavra corrente vai com o nome.
            after = words.index(group[-1]) + 1
            while after < len(words) and _plain(words[after][0]) in _names | _ALSO_SURNAME and _plain(words[after][0]) not in _INSTITUTION:
                group.append(words[after])
                after += 1
            if cortar._is_first_name(group[0][0]) or len(group) > 1 and _like_name(group[0][0]):
                # «Joaquim do Espírito Xarepe»: a seguir a um nome próprio vai tudo até ao último apelido.
                rest = [
                    index
                    for index in range(after, min(after + 4, len(words)))
                    if _plain(words[index][0]) in _names - _INSTITUTION and _like_name(words[index][0])
                ]
                group += words[after : rest[-1] + 1] if rest else []
            alone = len(group) == 1 and len(group[0][0]) < 3
            # «António xarepe»: o apelido que o OCR leu com minúscula.
            tail = _TAIL.match(text, group[-1].end())
            follows = tail and not _ordinary(tail[1]) and (_like_name(tail[1]) or cortar._is_first_name(group[-1][0]))
            broken = (
                follows
                and len(group) == 1
                and cortar._is_first_name(group[0][0])
                and not _NAMED.search(text[max(0, group[0].start() - 90) : group[0].start()])
            )
            if not alone and (broken or not _is_public(text, group, own, signed)):
                found.append((group[0].start(), tail.end() if follows else group[-1].end()))
    return found


def harden(act: dict) -> dict:
    text = act["texto"]
    pieces, position = [], 0
    found = spans(text)
    for start, end in found:
        pieces += [text[position:start], anon.initials(re.sub(r"-[ \t]*\n\s*", "", text[start:end]))]
        position = end
    # sem o «sumario_limpo»: os das listas retidas cortam a mais; valem os de `reports/sumarios-sem-particulares.jsonl`
    kept = {key: value for key, value in act.items() if key != "sumario_limpo"}
    return kept | {"texto": "".join([*pieces, text[position:]]), "cortes": act.get("cortes", 0) + len(found), "cortes_duros": len(found)}


def read(path: Path) -> list[dict]:
    with gzip.open(path, "rt", encoding="utf-8") as lines:
        return [json.loads(line) for line in lines]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pasta", type=Path)
    parser.add_argument("listas", type=Path, nargs="+")
    parser.add_argument("--saida", type=Path, required=True)
    parser.add_argument("--amostra", type=int, help="só este número de diplomas de cada lista, sorteados")
    args = parser.parse_args()
    args.saida.mkdir(parents=True, exist_ok=True)
    lists = {path: read(path) for path in args.listas}
    saved = args.saida / "saber.pkl"
    processes = os.cpu_count() or 2
    if saved.exists():
        known = pickle.loads(saved.read_bytes())
    else:
        with Pool(processes) as pool:
            known = knowledge(args.pasta, [act["texto"] for acts in lists.values() for act in acts], pool)
        saved.write_bytes(pickle.dumps(known))
    with Pool(processes, initializer=init, initargs=(known,)) as pool:
        for path, acts in lists.items():
            if args.amostra:
                acts = random.Random(23).sample(acts, min(args.amostra, len(acts)))
            done = pool.map(harden, acts, chunksize=20)
            with gzip.open(args.saida / path.name, "wt", encoding="utf-8", compresslevel=5) as out:
                out.writelines(json.dumps(act, ensure_ascii=False) + "\n" for act in done)
            touched = sum(act["cortes_duros"] > 0 for act in done)
            print(f"{path.name}: {len(done)} diplomas, {touched} com cortes novos ({sum(act['cortes_duros'] for act in done)})", flush=True)


if __name__ == "__main__":
    main()
