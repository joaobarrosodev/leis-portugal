"""anonimizar-tjue: retira os nomes de particulares da recolha dos tribunais da UE (`collect tjue`) e das suas traduções."""

from __future__ import annotations

import gzip
import json
import multiprocessing
import re
from collections import Counter
from pathlib import Path

from leis_portugal.cli.output import progress, warn
from leis_portugal.services import anonimizacao_tjue as limpeza
from leis_portugal.services import nomes_publicos_ue as publicos


CONFIG = Path(__file__).resolve().parents[3] / "config"
CHUNKS = 8
GREEK_MODEL = "el_core_news_md"
# Campos que não passam para a cópia limpa: podem repetir os dados que se retiram.
DROPPED = ("alertas_dados_pessoais",)
# Línguas que declinam os nomes: o título traz o nominativo e o texto pode trazer outra terminação.
INFLECTED = {"LAV", "LIT", "EST", "FIN", "HUN", "POL", "CES", "SLK", "SLV", "HRV"}
_WORD = re.compile(r"[^\W\d_]{2,}")
_lexicon: limpeza.Lexicon | None = None
_public: publicos.PublicNames | None = None


def register(commands) -> None:
    parser = commands.add_parser(
        "anonimizar-tjue",
        help="Retirar os nomes de partes, advogados e outros particulares dos textos de recolhas/tjue, em todas as línguas.",
    )
    parser.add_argument("--entrada", type=Path, default=Path("recolhas/tjue"), help="Pasta com os <tipo>.jsonl da recolha (só se lê).")
    parser.add_argument("--saida", type=Path, default=Path("recolhas/tjue-limpo"), help="Pasta da cópia limpa (fora do git).")
    parser.add_argument("--processos", type=int, default=4, help="Processos em paralelo (por omissão 4).")
    parser.add_argument("--sem-ner", action="store_true", help="Sem o reconhecimento de nomes nos textos em grego. NÃO serve para publicar.")
    parser.add_argument(
        "--traducoes",
        type=Path,
        nargs="+",
        default=[],
        help="Ficheiros .jsonl.gz com traduções (celex, texto_pt). Só estes se limpam, para <saida>/traducoes; a recolha tem de já ter sido limpa.",
    )
    parser.add_argument(
        "--particulares",
        type=Path,
        help="Com --traducoes: particulares encontrados à mão, uma linha «celex<tab>palavra» («*» para todos os documentos). Tem nomes reais: fica fora do git.",
    )
    parser.set_defaults(handler=run)


def _records(path: Path, chunk: int):
    with path.open(encoding="utf-8") as handle:
        for number, line in enumerate(handle):
            if number % CHUNKS == chunk and line.strip():
                yield number, json.loads(line)


def _fields(record: dict) -> dict[str, str]:
    fields = {name: record.get(name) or "" for name in ("titulo", "texto", "resumo_pt")}
    fields |= {f"anexos.{name}": value for name, value in (record.get("anexos") or {}).items() if isinstance(value, str)}
    return {name: value for name, value in fields.items() if value}


def _count_words(job: tuple[Path, int]) -> tuple[Counter[str], Counter[str], Counter[str]]:
    """Quantas vezes aparece cada palavra e, para as que têm maiúscula, em quantos documentos alemães e em quantos dos outros."""
    words, german, others = Counter(), Counter(), Counter()
    for _, record in _records(*job):
        found = Counter(_WORD.findall(record.get("texto") or ""))
        words.update(found)
        (german if record.get("lingua") == "DEU" else others).update(word for word in found if word[0].isupper() and not word.isupper())
    return words, german, others


def _learn(job: tuple[Path, int]):
    """As partes e os juízes de uma fatia da recolha."""
    officers: Counter[tuple[str, str]] = Counter()
    people, companies, doubtful = [], [], []
    for _, record in _records(*job):
        text = f"{record.get('texto') or ''} {record.get('resumo_pt') or ''}"
        officers.update(limpeza.officers_in(text))
        people += [(record["celex"], name) for name in limpeza.residents_in(text) if _lexicon.is_person(name) is not False]
        for party in limpeza.title_parties(record.get("titulo")):
            person = _lexicon.is_person(party)
            if person is None:
                person = limpeza.named_as_person(text, party)
            (doubtful if person is None else people if person else companies).append((record["celex"], party))
    return officers, people, companies, doubtful


def _greek_names(args: tuple[Path, int]) -> dict[str, list[str]]:
    import spacy

    nlp = spacy.load(GREEK_MODEL, exclude=["parser", "lemmatizer", "tagger", "morphologizer", "attribute_ruler", "senter"])
    found = {}
    for _, record in _records(*args):
        if record.get("lingua") == "ELL":
            paragraphs = [part for part in (record.get("texto") or "").split("\n") if part.strip()]
            found[record["celex"]] = sorted({ent.text for doc in nlp.pipe(paragraphs) for ent in doc.ents if ent.label_ in ("PERSON", "PER")})
    return found


def _clean(job: tuple[Path, int, Path, dict[str, list[str]]]):
    path, chunk, out, names = job
    kinds: Counter[str] = Counter()
    documents = 0
    clean_path, log_path = out / f".{path.stem}.{chunk}.limpo", out / f".{path.stem}.{chunk}.registo"
    with clean_path.open("w", encoding="utf-8") as clean, log_path.open("w", encoding="utf-8") as log:
        for number, record in _records(path, chunk):
            documents += 1
            result, changes = limpeza.anonymize_document(_fields(record), _lexicon, celex=record["celex"], entities=names.get(record["celex"], ()), inflected=record.get("lingua") in INFLECTED)
            for name, value in result.items():
                if name.startswith("anexos."):
                    record["anexos"][name.split(".", 1)[1]] = value
                else:
                    record[name] = value
            for name in DROPPED:
                record.pop(name, None)
            record["anonimizacao"] = {"substituicoes": len(changes)}
            kinds.update(change.kind for change in changes)
            clean.write(f"{number}\t{json.dumps(record, ensure_ascii=False)}\n")
            pairs = sorted({(change.kind, change.original, change.replacement) for change in changes})
            log.write(f"{number}\t{json.dumps({'celex': record['celex'], 'substituicoes': pairs}, ensure_ascii=False)}\n")
    return documents, kinds


# Do que se cortou no original, o que é nome de pessoa: serve para o cortar também na tradução.
NAME_KINDS = {"parte", "apelido", "inicial", "nome", "tratamento", "particula", "advogado", "citacao"}


def _clean_translations(job: tuple[Path, int, Path]):
    """Uma fatia de um ficheiro de traduções: (linha, registo limpo, substituições)."""
    path, chunk, registry = job
    with gzip.open(path, "rt", encoding="utf-8") as handle:
        records = [(number, json.loads(line)) for number, line in enumerate(handle) if number % CHUNKS == chunk and line.strip()]
    wanted = {record["celex"] for _, record in records}
    known: dict[str, set[str]] = {celex: set() for celex in wanted}
    seen = set()
    for log in sorted(registry.glob("*.jsonl")):
        with log.open(encoding="utf-8") as handle:
            for line in handle:
                entry = json.loads(line)
                if entry["celex"] in wanted:
                    seen.add(entry["celex"])
                    known[entry["celex"]] |= {original for kind, original, _ in entry["substituicoes"] if kind in NAME_KINDS}
    if wanted - seen:
        raise ValueError(f"Traduções de documentos que não estão na recolha limpa: {', '.join(sorted(wanted - seen)[:5])}")
    done = []
    for number, record in records:
        result, changes = limpeza.anonymize_document({"texto_pt": record["texto_pt"]}, _lexicon, celex=record["celex"], known=known[record["celex"]])
        # Segunda passagem: do que sobrou, corta-se todo o nome que não se prove ser público.
        record["texto_pt"], unproven = _public.clean(result["texto_pt"], record["celex"])
        changes = [*changes, *unproven]
        record["anonimizacao"] = {"substituicoes": len(changes)}
        done.append((number, record, sorted({(change.kind, change.original, change.replacement) for change in changes}), Counter(change.kind for change in changes)))
    return done


def _run_translations(args, context) -> int:
    global _public
    registry = args.saida / "substituicoes"
    if not any(registry.glob("*.jsonl")):
        raise SystemExit(f"Falta a limpeza da recolha em {registry}: corre primeiro o comando sem --traducoes.")
    lowercase: Counter[str] = Counter()
    for path in args.traducoes:
        with gzip.open(path, "rt", encoding="utf-8") as handle:
            for line in handle:
                lowercase.update(word for word in _WORD.findall(json.loads(line)["texto_pt"]) if word.islower())
    reviewed, places = (publicos.read_list((CONFIG / name).read_text(encoding="utf-8")) for name in ("nomes-publicos-ue.txt", "terras-ue.txt"))
    private = publicos.read_private(args.particulares.read_text(encoding="utf-8")) if args.particulares else None
    _public = publicos.PublicNames(_lexicon, reviewed, places, lowercase, private)
    target, target_log = args.saida / "traducoes", registry / "traducoes"
    target.mkdir(exist_ok=True)
    target_log.mkdir(exist_ok=True)
    for path in args.traducoes:
        with context.Pool(args.processos) as pool:
            done = sorted((item for part in pool.imap_unordered(_clean_translations, [(path, chunk, registry) for chunk in range(CHUNKS)]) for item in part), key=lambda item: item[0])
        with gzip.open(target / path.name, "wt", encoding="utf-8") as clean, (target_log / path.name.removesuffix(".gz")).open("w", encoding="utf-8") as log:
            for _, record, pairs, _ in done:
                clean.write(json.dumps(record, ensure_ascii=False) + "\n")
                log.write(json.dumps({"celex": record["celex"], "substituicoes": pairs}, ensure_ascii=False) + "\n")
        kinds = sum((counts for *_, counts in done), Counter())
        print(f"anonimizar-tjue: {len(done)} traduções ({', '.join(f'{kind}: {count}' for kind, count in kinds.most_common())}); em {target / path.name}")
    return 0


def _join(out: Path, stem: str, suffix: str, target: Path) -> None:
    """Junta as fatias pela ordem do ficheiro original, uma linha de cada vez."""
    import heapq

    def lines(handle):
        for line in handle:
            number, _, rest = line.partition("\t")
            yield int(number), rest

    parts = [out / f".{stem}.{chunk}.{suffix}" for chunk in range(CHUNKS)]
    handles = [part.open(encoding="utf-8") for part in parts]
    with target.open("w", encoding="utf-8") as joined:
        joined.writelines(rest for _, rest in heapq.merge(*(lines(handle) for handle in handles)))
    for handle, part in zip(handles, parts, strict=True):
        handle.close()
        part.unlink()


def run(args) -> int:
    global _lexicon
    if args.saida.resolve() == args.entrada.resolve():
        raise SystemExit("A pasta de saída tem de ser outra: os originais não se alteram.")
    files = sorted(args.entrada.glob("*.jsonl"))
    if not files:
        raise SystemExit(f"Sem ficheiros .jsonl em {args.entrada}")
    args.saida.mkdir(parents=True, exist_ok=True)
    jobs = [(path, chunk) for path in files for chunk in range(CHUNKS)]
    first_names = {
        line.strip()
        for name in ("nomes-proprios.txt", "nomes-proprios-ue.txt")
        for line in (CONFIG / name).read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    }
    context = multiprocessing.get_context("fork")  # o léxico passa para os processos sem se copiar

    vocabulary, german, others = Counter(), Counter(), Counter()
    with context.Pool(args.processos) as pool:
        for counts in pool.imap_unordered(_count_words, jobs):
            for total, count in zip((vocabulary, german, others), counts, strict=True):
                total.update(count)
    _lexicon = limpeza.Lexicon(vocabulary, first_names)
    _lexicon.known_surnames = {limpeza.key(line) for line in (CONFIG / "apelidos.txt").read_text(encoding="utf-8").splitlines() if not line.startswith("#")}
    _lexicon.add_german_nouns(german, others)
    progress(f"Vocabulário: {len(vocabulary)} palavras diferentes")

    officers: Counter[tuple[str, str]] = Counter()
    with context.Pool(args.processos) as pool:
        learned = pool.map(_learn, jobs, chunksize=1)
    for counts, *_ in learned:
        officers.update(counts)
    _lexicon.add_officers(officers)
    for _, people, companies, _ in learned:
        for celex, party in people:
            _lexicon.add_person(celex, party)
        for celex, party in companies:
            _lexicon.add_company(celex, party)
    for *_, doubtful in learned:
        for celex, party in doubtful:
            _lexicon.add_doubtful(celex, party)
    progress(f"Juízes e outros membros: {len(_lexicon.officers)}; processos com pessoas como partes: {len(_lexicon.people)}")

    if args.traducoes:
        return _run_translations(args, context)

    names: dict[str, list[str]] = {}
    if args.sem_ner:
        warn("anonimizar-tjue --sem-ner: nos textos em grego podem ficar nomes de partes; o resultado não serve para publicar.")
    else:
        try:
            with context.Pool(args.processos) as pool:
                for found in pool.imap_unordered(_greek_names, jobs):
                    names.update(found)
        except (ImportError, OSError) as exc:
            raise SystemExit(f"Falta o spaCy ou o modelo {GREEK_MODEL}: pip install -e '.[anonimizar]' e python -m spacy download {GREEK_MODEL}") from exc

    documents, kinds = 0, Counter()
    with context.Pool(args.processos) as pool:
        for count, changes in pool.imap_unordered(_clean, [(path, chunk, args.saida, names) for path, chunk in jobs]):
            documents += count
            kinds.update(changes)
    for path in files:
        _join(args.saida, path.stem, "limpo", args.saida / path.name)
    # O registo tem os nomes originais: fica só nesta pasta, nunca no git.
    registry = args.saida / "substituicoes"
    registry.mkdir(exist_ok=True)
    for path in files:
        _join(args.saida, path.stem, "registo", registry / path.name)
    summary = ", ".join(f"{kind}: {count}" for kind, count in kinds.most_common())
    print(f"anonimizar-tjue: {documents} documentos ({summary}); em {args.saida}")
    return 0
