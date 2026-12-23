"""Corta dos diplomas lidos por OCR só o que é de particulares, e deixa o resto do texto à vista.

    python scripts/ocr/cortar_nomes.py /mnt/project-files/dre-ocr/final [--revistos nomes.jsonl] [--so prontos|retidos]

Lê o que `cortar_partes.py` escreveu e junta, na mesma pasta (fora do git):
- `prontos-limpos.jsonl`: os que já não tinham particulares à vista, com uma terceira passagem (`_titled`);
- `retidos-limpos.jsonl`: os que tinham, agora com o nome em iniciais («João Vargas» → «J... V...», como no resto do
  acervo) e as moradas e os números de identificação em reticências.
Os que têm OCR mau (`ocr_mau`) ficam de fora: nem os nomes se conseguem ler. Cada registo diz quantos cortes teve (`cortes`).

Ficam as entidades públicas: quem assina, os governantes, as terras, as escolas e outras instituições com nome de pessoa.
`--revistos` traz os nomes achados à mão, um por linha: {"id": …, "nome": …}. Tem nomes, por isso também não vai para o git."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from functools import cache
from multiprocessing import Pool
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parent))

import cortar_partes as partes  # noqa: E402

from leis_portugal.services import anonimizacao as anon  # noqa: E402
from leis_portugal.services import joacores_nomes as nomes  # noqa: E402


_CAP = r"[A-ZÀ-Ü][A-Za-zà-ÿÀ-Ü'’]+(?:-[A-ZÀ-Ü][a-zà-ÿ]+)*"
_JOIN = r"\s+(?:(?:d[aeo]s?|e|y|de\s+la)\s+)?"
_NAME = rf"{_CAP}(?:{_JOIN}(?:{_CAP}|[A-Z]\.(?=\s+(?:d[aeo]s?\s+)?[A-ZÀ-Ü])))*"
# Quem vem a seguir a estas palavras é um particular, ou só não o é se tiver um cargo.
_TITLED = re.compile(
    r"\b(?:cidad[ãa]os?|s[úu]bdit[oa](?:\s+[a-zà-ÿ]+)?|comerciante|falecid[oa]|vi[úu]va|benem[ée]rit[oa]|testamento\s+(?:com\s+que\s+faleceu|de)"
    r"|legado\s+(?:de|por)|herdeiros\s+de|propriedade\s+de|pertencente\s+a|filh[oa]\s+de|casad[oa]\s+com|natural\s+de\s+[^,\n]{3,40},"
    r"|licen[çc]a\s+a|adjudicad[oa]s?\s+a[o]?(?:\s+(?:engenheiro|arquitecto|empreiteiro))?|arrematad[oa]\s+por|requereu|requerido\s+(?:por|o|a)"
    r"|recorrentes?|recorrid[oa]s?|professora?|regente|amanuense|porteiro|cont[íi]nuo|servente|empreiteiro|exonerad[oa]|nomead[oa])\s*,?\s*(?:[oa]\s+)?"
    r"(?:(?:Sra?\.ª?|Dra?\.ª?|D\.?|Dona|marqu[êe]sa?|visconde(?:ssa)?|conde(?:ssa)?|bar[ãa]o|padre)\s+(?:d[aeo]\s+)?)?"
    rf"(?P<nome>(?:(?:[A-Z]\.\s?){{1,3}}(?:d[aeo]\s+)?)?{_NAME})"
)
_PUBLIC_WORD = re.compile(
    r"(?i)^(?:c[âa]maras?|juntas?|comiss\w+|companhias?|sociedades?|empresas?|associa\w+|irmandades?|confrarias?|miseric[óo]rdias?|sant[ao]s?|s[ãa]o"
    r"|sub-\w+|estados?|govern\w+|gov[êe]rno|minist\w+|direc\w+|administra\w+|conselhos?|direito|fazenda|rep[úu]blica|portug\w+|uni[ãa]o|bancos?|caixas?"
    r"|institutos?|escolas?|liceus?|hospita\w+|asilos?|gr[ée]mios?|sindicatos?|federa\w+|corpora\w+|ordem|parceria|firma|casas?|presidente"
    r"|senador|deputados?|noss[ao]|senhor\w*|col[óo]nias?|prov[íi]ncias?|mesa|guarda|f[áa]bricas?|cooperativas?|clubes?|montepio|tribuna\w+"
    r"|supremo|art|artigos?|decretos?|leis?|portarias?|chefe|sua|excel\w+|pa[çc]os?|bispos?|cabido|arquicon\w+|vener[áa]vel|real|museus?"
    r"|bibliotecas?|arquivos?|igrejas?|capelas?|infant[ea]|rei|rainha|servi[çc]os?|reparti\w+|inspec\w+|secret\w+|imprensa|exposi\w+|cruz|the"
    r"|[rb]uas?|avenidas?|teatros?|creches?|bairros?|vilas?|ro[çc]as?|quintas?|largo|pra[çc]a|travessa|bacharel|conselheiro|para|doutor|dr|sr)$"
)
_COMPANY = re.compile(r"^\W{0,3}(?:&|e\s+(?:C\.|Filhos|Irm[ãa]os)|,?\s*(?:Lda|Limitada|L\.d?[ªa]|S\.\s?A\.|SARL))")
# «A casa de João Xarepe», ao contrário de «a Escola de João Xarepe».
_OF_PEOPLE = re.compile(
    r"(?i)(?:casa|lugar|companhia|forte|ordem|aviso|s[ée]rie|central|banco|distrito|cidade|concelho|comarca)\s+(?:\S+\s+){0,3}?$"
)
_LINKS = r"(?:d[aeo]s?|e|y)"
# Onde mora ou nasceu a pessoa que se cortou.
_WHERE = re.compile(
    r"\b((?:natural|residente|morador[a]?|domiciliad[oa]|nascid[oa])\s+(?:d[aeo]|em|n[ao])\s+)((?:(?:cidade|vila|freguesia|concelho|lugar|rua|travessa|largo)"
    rf"\s+d[aeo]\s+|[Rr]ua\s+)?{_NAME}(?:\s*,\s*(?:n\.º\s*)?\d+[^\s,;.]*)?)"
)
# «Fulano, de Alguidares»: a terra logo a seguir ao nome cortado.
_FROM = re.compile(rf"\s*,\s*(?:resident\w*\s+\w{{2}}\s+|d[aeo]\s+)((?:[S8]\.\s+)?{_NAME}(?:-\s+d[aeo]\s+{_CAP})?)")
_LAND = re.compile(
    r"(?i)^(?:portugal|continente|território|col[óo]nia|ultramar|continente|estrangeiro|pa[íi]s|macau|brasil|europa|angola|mo[çc]ambique|guin[ée]|timor)"
)
_MIN_FUZZY = 0.86


class Public:
    """Os nomes de quem governa e das terras, com tolerância ao OCR («Vieira Muchado»)."""

    def __init__(self, common: list[str]) -> None:
        self.by_word: dict[str, list[str]] = defaultdict(list)
        self.sets = [set(name.split()) for name in common]
        for name in common:
            for word in set(name.split()):
                self.by_word[word].append(name)
        self.seen: dict[str, bool] = {}

    def __contains__(self, key: str) -> bool:
        if key not in self.seen:
            words = set(key.split())
            near = {name for word in words if len(word) > 3 for name in self.by_word.get(word, ())}
            self.seen[key] = len(words) >= 2 and any(
                words <= set(name.split()) or SequenceMatcher(None, key, name).ratio() >= _MIN_FUZZY for name in near
            )
        return self.seen[key]

    def exactly(self, key: str) -> bool:
        """Sem aceitar só parte do nome: «Manuel Silva» não é o ministro «Manuel da Silva Xarepe»."""
        near = {name for word in set(key.split()) if len(word) > 3 for name in self.by_word.get(word, ())}
        return any(SequenceMatcher(None, key, name).ratio() >= _MIN_FUZZY for name in near)


def _pattern(name: str) -> re.Pattern[str]:
    """O nome no texto como o OCR o deixou: com mudanças de linha e palavras partidas."""
    broken = r"(?:-[ \t]*\n\s*)?"
    words = [broken.join(re.escape(char) for char in word) for word in name.split()]
    return re.compile(r"(?<![\w])" + r"\s+".join(words) + r"(?![a-zà-ÿ])")


def _grow(text: str, start: int, end: int, vocabulary: set[str]) -> tuple[int, int]:
    """Junta as palavras com maiúscula coladas ao nome («Abílio Xarepe» achado em «Hermínio Abílio Xarepe Zambujo»)."""

    def ordinary(word: str) -> bool:
        plain = word.lower()
        listed = plain in partes._first_names or plain in partes._surnames
        return bool(_PUBLIC_WORD.match(word)) or plain in vocabulary and not listed or partes._PLACE_WORD.match(plain) is not None

    while match := re.match(rf"\s+(?:{_LINKS}\s+)?({_CAP})", text[end : end + 60]):
        # «João Xarepe da Maia»: depois de «da», a terra faz parte do apelido.
        of_place = re.match(r"\s+d[aeo]s?\s", match[0]) and partes._PLACE_WORD.match(match[1].lower()) and not _PUBLIC_WORD.match(match[1])
        if ordinary(match[1]) and not of_place or "\n\n" in match[0]:
            break
        end += match.end()
    while match := re.search(rf"(?<![\w.])({_CAP})\s+(?:{_LINKS}\s+)?$", text[max(0, start - 40) : start]):
        if ordinary(match[1]) or "\n\n" in match[0] or partes._TITLE.match(match[1].lower()):
            break
        start -= len(match[0])
    return start, end


@cache
def _is_first_name(word: str) -> bool:
    """Também sem acento e na grafia de 1911: «Jeronimo», «Theophilo», «Joaquina»."""
    plain = "".join(char for char in unicodedata.normalize("NFD", word.lower()) if not unicodedata.combining(char))
    modern = re.sub(r"([b-df-hj-np-tv-z])\1", r"\1", plain.replace("ph", "f").replace("th", "t").replace("y", "i"))
    return bool({plain, modern} & _plain_first_names())


@cache
def _plain_first_names() -> frozenset[str]:
    return frozenset(
        "".join(char for char in unicodedata.normalize("NFD", word) if not unicodedata.combining(char)) for word in partes._first_names
    )


# Estão nas listas de nomes próprios, mas nestes textos são outra coisa («Torre do Tombo», «Ministério da Guerra»).
_NOT_FIRST = set(
    "mãe santos artigo domingos marina angra flores nossa bom cruz abril julho nacional natal luz ministério ministerio torre tôrre tórre horta paço"
    " família familia pátria são sao loulé jesus não nao essa barra francês inglês chá chã chão dão águeda júri réis vitória mérito belém áries ásia"
    " esperança constância trindade assunção guimarães bragança leiria marquês deo naa sim hei some cella".split()
)


def _any_name(text: str, public: Public, own: set[str]) -> list[str]:
    """Nos atos que já têm particulares: qualquer nome próprio seguido de outra palavra com maiúscula («Manuel da Horta»)."""
    found = []
    for match in partes._SEQUENCE.finditer(text):
        words = list(re.finditer(r"\S+", match[0]))
        first = next((word for word in words[:-1] if word[0].lower() not in _NOT_FIRST and _is_first_name(word[0])), None)
        if first is None or partes._NOISE.search(match[0]) or _PUBLIC_WORD.match(words[0][0]) and first is not words[0]:
            continue
        last = max(index for index, word in enumerate(words) if word is first or not _PUBLIC_WORD.match(word[0]))
        name, start = match[0][first.start() : words[last].end()], match.start() + first.start()
        if " " not in name or name.startswith("Lourenço Marques"):
            continue
        key = nomes._key(name)
        before = re.sub(r"\s+", " ", text[max(0, start - 130) : start])
        if key in public or any(set(key.split()) <= set(other.split()) for other in own) or partes._HOLY.search(before):
            continue
        if not partes._PRIVATE_WORD.search(before[-60:]) and partes._NAMED_PLACE.search(before[-60:]):
            continue
        if not _COMPANY.match(text[match.end() : match.end() + 20]) and not _signs(text, start, match.end(), public):
            found.append(name)
    return found


def _titled(text: str, public: Public, own: set[str]) -> list[str]:
    """Terceira passagem: o nome a seguir a uma palavra de particular, esteja ou não nas listas."""
    found = []
    for match in _TITLED.finditer(text):
        name = re.sub(r"\s+", " ", match["nome"])
        first = name.split()[0]
        if " " not in name and not re.search(
            r"\b(?:Sra?|Dra?|marqu\w+|visconde\w*|cidad\w+|s[úu]bdit\w+ \w+)\.?ª?\s+(?:de\s+)?$", text[: match.start("nome")][-30:]
        ):
            continue  # um nome próprio sozinho, um rei ou o princípio de uma firma («Roldão, Silva & …»)
        if (
            _PUBLIC_WORD.match(first)
            or _COMPANY.match(text[match.end() : match.end() + 20])
            or partes._NOISE.search(name)
            or re.search(r"\bMinistro\b", name)
        ):
            continue
        key = nomes._key(name)
        if public.exactly(key) or any(set(key.split()) <= set(other.split()) for other in own):
            continue
        listed = any(word in partes._first_names or word in partes._surnames for word in key.split())
        if listed or "-" in name or " " not in name:
            found.append(name)
    return found


# «Ministério do Fomento, 27 de Março de 1911. — O Director Geral, Fulano»: quem assina fora de «Paços do Governo».
_DATED_OFFICE = re.compile(
    r"1\s?[89]\s?\d\s?\d[^\n]{0,40}?(?:(?:Pel)?[Oo0]s?\b|\(\))[^.;\n]{0,25}?(?:[MN]inistr|Dir\w*ct|Ch.{1,3}e|Secret|Presid|Govern|Admin|Inspec|Comiss)"
    r"[^\n]{0,90}[,.:—–=-]\W*$"
)


def _signs(text: str, start: int, end: int, public: Public | None) -> bool:
    """Assina o ato: vem depois da data e do cargo, ou entre travessões ao lado de um governante conhecido."""
    before = re.sub(r"\s+", " ", text[max(0, start - 190) : start])
    if _DATED_OFFICE.search(before) and not partes._PRIVATE_WORD.search(before[-60:]):
        return True
    if public is None or not re.search(r"[—–=]\W*$|-\s+$", before) or not re.match(r"\W*(?:[—–=]|\.|$)", text[end:]):
        return False
    around = re.split(r"\s*[—–=]+\s*|\s-+\s", text[max(0, start - 190) : start] + "—" + text[end : end + 150])
    return any(2 <= len(piece.split()) <= 8 and nomes._key(piece.strip(" .,;*'\n")) in public for piece in around)


def _strip(text: str, start: int, end: int) -> tuple[int, int]:
    """«Bacharel João Xarepe» → «João Xarepe»."""
    while (match := re.match(r"([\wÀ-ÿ]+)\.?\s+(?:d[aeo]s?\s+)?", text[start:end])) and _PUBLIC_WORD.match(match[1]):
        start += match.end()
    return start, end


def cut_text(text: str, names: list[str], values: list[str], vocabulary: set[str], public: Public | None = None) -> tuple[str, int]:
    """Troca os nomes por iniciais e os outros dados por reticências, fora da assinatura. Devolve também quantos trocou."""
    signed = [match.span() for match in partes._SIGNATURE.finditer(text)]
    spans: list[tuple[int, int, str]] = []
    surnames: set[str] = set()

    def free(start: int, end: int) -> bool:
        return not any(start < stop and end > begin for begin, stop in signed)

    for name in sorted(set(names), key=len, reverse=True):
        for match in _pattern(name).finditer(text):
            start, end = _strip(text, *_grow(text, match.start(), match.end(), vocabulary))
            before = re.sub(r"\s+", " ", text[max(0, start - 60) : start])
            named_after = partes._NAMED_PLACE.search(before) and not partes._PRIVATE_WORD.search(before) and not _OF_PEOPLE.search(before)
            if start < end and not named_after and free(start, end) and not _signs(text, start, end, public):
                spans.append((start, end, "nome"))
                words = re.sub(r"-[ \t]*\n\s*", "", text[start:end]).split()
                surnames |= {word.strip(".,;:") for word in words[1:] if len(word) > 3 and word[0].isupper()}
    surnames = {word for word in surnames if word.lower() not in partes._first_names and not _PUBLIC_WORD.match(word)}
    for value in set(values):
        for match in _pattern(value).finditer(text):
            if free(*match.span()):
                spans.append((*match.span(), "dado"))
    if any(kind == "nome" for *_, kind in spans):
        people = [(start, end) for start, end, kind in spans if kind == "nome"]
        for match in _WHERE.finditer(text):
            near = any(start - 200 < match.start() < end + 200 for start, end in people)
            if near and not _LAND.match(match[2]) and free(*match.span(2)):
                spans.append((*match.span(2), "dado"))
        for _start, stop in people:
            after = _FROM.match(text, stop)
            if after and not _PUBLIC_WORD.match(after[1].split()[0]) and not _LAND.match(after[1]) and free(*after.span(1)):
                spans.append((*after.span(1), "dado"))
        # O apelido sozinho, depois do nome inteiro: «o referido Xarepe».
        for word in surnames:
            if word.lower() not in vocabulary:
                for match in re.finditer(rf"(?<![\w]){re.escape(word)}(?!\w)", text):
                    start, end = _strip(text, *_grow(text, *match.span(), vocabulary))
                    if start >= end or not free(start, end) or _signs(text, start, end, public):
                        continue
                    whole = nomes._key(text[start:end])
                    if public is not None and whole in public and set(whole.split()) - set(partes._GENERIC):
                        continue
                    if not partes._NAMED_PLACE.search(text[max(0, start - 60) : start]):
                        spans.append((start, end, "nome"))
    pieces, position, number = [], 0, 0
    merged: list[list] = []
    for start, end, kind in sorted(spans):
        if merged and start < merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end, kind])
    for start, end, kind in merged:
        value = re.sub(r"-[ \t]*\n\s*", "", text[start:end])
        pieces += [text[position:start], anon.initials(value) if kind == "nome" else "..."]
        position, number = end, number + 1
    return "".join([*pieces, text[position:]]), number


_state: dict = {}


def _init(public: list[str], vocabulary: set[str], reviewed: dict[str, list[str]]) -> None:
    _state.update(public=Public(public), vocabulary=vocabulary, reviewed=reviewed)


def _clean(act: dict) -> dict:
    public, vocabulary = _state["public"], _state["vocabulary"]
    text, own = act["texto"], partes._signers(act["texto"])
    plain = nomes.joined(partes._SIGNATURE.sub(" ", text))
    found = [(kind, value) for kind, value in act.get("achados", [])]
    found += [(item.kind, item.value) for item in partes._leftovers(plain, public.sets)] if act.get("achados") else []
    names = [value for kind, value in found if kind == "nome" and _is_private(value, plain, public, own)]
    names += _any_name(plain, public, own) if act.get("achados") else []
    names += _titled(plain, public, own) + _state["reviewed"].get(act["id"], [])
    values = [value for kind, value in found if kind != "nome"]
    text, number = cut_text(text, names, values, vocabulary, public)
    summary, in_summary = cut_text(act["sumario"] or "", names, values, vocabulary, public)
    out = {key: value for key, value in act.items() if key not in ("motivos", "achados")} | {"texto": text, "cortes": number}
    return out | ({"sumario_limpo": summary} if in_summary else {})


def _patrons(text: str) -> set[str]:
    """As terras e quem dá o nome a escolas, ruas e navios: o que vem logo a seguir a essas palavras."""
    found = set()
    for match in partes._SEQUENCE.finditer(text):
        before = re.sub(r"\s+", " ", text[max(0, match.start() - 60) : match.start()])
        if partes._NAMED_PLACE.search(before) and not re.search(r"(?i)(?:casa|companhia|doa\w+|lugar) (?:d[aeo]s? )?$", before):
            found.add(nomes._key(match[0]))
    return found


def _is_private(name: str, text: str, public: Public, own: set[str]) -> bool:
    key = nomes._key(name)
    if re.search(r"\b(?:p[áa]tria|pa[íi]s|brasil|cruz genebra)\b", key):
        return False
    if set(key.split()) <= partes._GENERIC:
        return True
    if _PUBLIC_WORD.match(name.split()[0]) and not re.match(r"(?i)bacharel|conselheiro|para|doutor|dr|sr|senhor", name):
        return False
    if key in public or partes._NOT_PEOPLE.search(key) or partes._NOISE.search(name) and not name.isupper():
        return False
    return not all(_COMPANY.match(text[match.end() : match.end() + 20]) for match in re.finditer(re.escape(name), text)) or name not in text


def _read(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("pasta", type=Path)
    parser.add_argument("--revistos", type=Path)
    parser.add_argument("--so", choices=("prontos", "retidos"), help="limpa só uma das listas")
    parser.add_argument("--processos", type=int, default=os.cpu_count() or 2)
    args = parser.parse_args()
    ready, held = _read(args.pasta / "prontos.jsonl"), _read(args.pasta / "por-rever.jsonl")
    held = [act for act in held if "ocr_mau" not in act["motivos"]]
    public = [line.split("\t")[1] for line in (args.pasta / "nomes-comuns.txt").read_text(encoding="utf-8").splitlines()]
    signers = Counter(name for act in ready + held for name in partes._signers(act["texto"]))
    public += [name for name, acts in signers.items() if acts >= nomes.HOLDER_ACTS and not set(name.split()) <= partes._GENERIC]
    with Pool(args.processos) as pool:
        named = Counter(
            name for found in pool.imap_unordered(_patrons, (act["texto"] for act in ready + held), chunksize=100) for name in found
        )
    public += [name for name, acts in named.items() if acts >= 3 and len(name.split()) >= 2 and not set(name.split()) <= partes._GENERIC]
    words = Counter(word for act in ready for word in set(re.findall(r"(?<![\w-])[a-zà-ÿ]{3,}(?![\w-])", act["texto"])))
    vocabulary = {word for word, acts in words.items() if acts >= 10}
    reviewed: dict[str, list[str]] = defaultdict(list)
    for item in _read(args.revistos) if args.revistos else []:
        reviewed[item["id"]].append(item["nome"])
    with Pool(args.processos, initializer=_init, initargs=(sorted(set(public)), vocabulary, dict(reviewed))) as pool:
        for name, acts in (("prontos-limpos", ready), ("retidos-limpos", held)):
            if args.so and not name.startswith(args.so):
                continue
            cleaned = list(pool.imap(_clean, acts, chunksize=50))
            path = args.pasta / f"{name}.jsonl"
            path.write_text("".join(json.dumps(act, ensure_ascii=False) + "\n" for act in cleaned), encoding="utf-8")
            with_cuts = sum(act["cortes"] > 0 for act in cleaned)
            total, summaries = sum(act["cortes"] for act in cleaned), sum("sumario_limpo" in act for act in cleaned)
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            print(f"{name}: {len(cleaned)} diplomas, {with_cuts} com cortes ({total}), {summaries} sumários; sha256 {digest}", flush=True)


if __name__ == "__main__":
    main()
