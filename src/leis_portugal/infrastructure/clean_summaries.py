"""Sumários com nomes, moradas ou números de particulares, gravados sem eles.

O DRE publica, em muitos atos dos Açores, sumários que dizem a quem foi dada uma casa, um empréstimo ou uma licença.
Nada disso pode ficar no acervo. A lista `reports/sumarios-sem-particulares.jsonl` tem, para cada registo, o sumário a
gravar, com `[nome]`, `[morada]` ou `[número]` no lugar do que se cortou. **Não tem os dados cortados.**

`Acervo.write` e `Acervo.save` aplicam-na, e por isso uma nova recolha não volta a pôr o que se tirou. O sumário que a
fonte serve, comparado com o da lista, diz o que se cortou: isso sai também do texto do registo.

Cada linha do JSONL:
- `id`: id do registo;
- `sumario`: o sumário sem os dados de particulares, com pelo menos uma das marcas.
"""

from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

from leis_portugal.domain.record import LegalRecord
from leis_portugal.errors import StorageError


CLEAN_SUMMARIES_FILE = "reports/sumarios-sem-particulares.jsonl"
CLEAN_NOTE = "Os dados de particulares foram cortados do sumário e, onde se repetiam, do texto."
_MARK = re.compile(r"\[(?:nome|morada|número)\]")
_PARTICLES = frozenset({"da", "das", "de", "do", "dos", "e"})
_PARTICLE = "|".join(sorted(_PARTICLES))
_ACCENTED = {"a": "aáàâã", "c": "cç", "e": "eéèê", "i": "ií", "o": "oóòôõ", "u": "uúü"}
_GAP = r"(?:[^\S\n]|\n(?!\n))+"  # espaços ou uma mudança de linha, sem passar de parágrafo
_MORE = rf"(?:{_GAP}(?:(?:{_PARTICLE}){_GAP})?(?!(?:Dr|Eng|Enf|Prof|Sr)\w{{0,2}}\b)[A-ZÀ-Ý][\w'’-]+){{0,6}}"


def _plain(text: str) -> str:
    """Sem caracteres de controlo (o DRE serve sumários acabados em NUL) nem espaços repetidos."""
    return " ".join(text.replace("\0", " ").split())


def load_clean_summaries(root: Path) -> dict[str, str]:
    """A lista de `CLEAN_SUMMARIES_FILE` por id; vazia se o ficheiro não existir. Uma linha mal formada é um erro."""
    path = Path(root) / CLEAN_SUMMARIES_FILE
    if not path.exists():
        return {}
    summaries: dict[str, str] = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        entry = json.loads(line)
        record_id, summary = entry.get("id"), entry.get("sumario")
        if not record_id or not summary or not _MARK.search(summary):
            raise StorageError(f"{CLEAN_SUMMARIES_FILE}:{number}: falta o id, ou o sumário não tem nenhuma marca do que se cortou")
        if record_id in summaries:
            raise StorageError(f"{CLEAN_SUMMARIES_FILE}:{number}: {record_id} repetido")
        summaries[record_id] = summary
    return summaries


def removed_data(served: str, clean: str) -> list[tuple[str, str]]:
    """O que o sumário da fonte tem no lugar de cada marca: pares (dado, marca). Vazio se um não corresponder ao outro."""
    marks = _MARK.findall(clean)
    pattern = "(.+?)".join(re.escape(part) for part in _MARK.split(_plain(clean)))
    match = re.fullmatch(pattern, _plain(served))
    if not match:
        return []
    return [(value.strip(" .,"), mark) for value, mark in zip(match.groups(), marks, strict=True) if not _MARK.search(value)]


def _values(value: str, mark: str) -> list[str]:
    """O dado inteiro e, quando a marca cobre várias pessoas, o nome de cada uma: «A e B», ou dois nomes seguidos, sem
    nada entre eles, que no texto vêm em linhas separadas (só com seis palavras ou mais)."""
    if mark != "[nome]":
        return [value]
    parts = [part.strip() for part in re.split(r",|\s+e\s+", value)]
    words = value.split()
    if len(words) >= 6:
        parts += [" ".join(half) for cut in range(2, len(words) - 1) for half in (words[:cut], words[cut:])]
    return [value, *(part for part in parts if len([word for word in part.split() if word.lower() not in _PARTICLES]) > 1)]


def _word(word: str) -> str:
    """A palavra com ou sem acentos: o DRE escreve alguns nomes sem eles no sumário e com eles no texto."""
    letters = (unicodedata.normalize("NFD", letter)[0] for letter in word)
    return "(?i:" + "".join(f"[{_ACCENTED[c.lower()]}]" if c.lower() in _ACCENTED else re.escape(c) for c in letters) + ")"


def _pattern(value: str, mark: str) -> str:
    """O dado tal como pode estar no texto. O texto traz muitas vezes o nome por inteiro onde o sumário o encurta
    («Zulmo Xarepe» é «Zulmo António da Silva Xarepe Ventura»), e por isso um nome aceita outros pelo meio e no fim."""
    words = value.split()
    if mark != "[nome]" or len(words) < 2:
        return rf"(?<!\w){_GAP.join(map(_word, words))}(?!\w)"
    words = [word for word in words if word.lower() not in _PARTICLES] or words
    joint = rf"{_MORE}?{_GAP}(?:(?i:{_PARTICLE}){_GAP})?"
    return rf"(?<!\w){joint.join(map(_word, words))}(?!\w){_MORE}"


def apply_clean_summary(record: LegalRecord, body: str, summaries: dict[str, str]) -> str:
    """Troca o sumário pelo da lista, tira do texto o que se cortou e junta a nota. Devolve o texto a gravar."""
    clean = summaries.get(record.id)
    if clean is None:
        return body
    values = [(item, mark) for value, mark in removed_data(record.summary or "", clean) for item in _values(value, mark)]
    for value, mark in sorted(set(values), key=lambda pair: -len(pair[0])):
        body = re.sub(_pattern(value, mark), mark, body)
    record.summary = clean
    if CLEAN_NOTE not in record.notes:
        record.notes.append(CLEAN_NOTE)
    return body
