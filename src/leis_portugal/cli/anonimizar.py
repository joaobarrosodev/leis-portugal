"""anonimizar: retira nomes, contactos e identificadores de pessoas das recolhas em JSONL (DGSI e outras)."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from leis_portugal.cli.output import progress, warn
from leis_portugal.services.anonimizacao import PublicNames, anonymize, normalize_name, person_entities


SPACY_MODEL = "pt_core_news_lg"


def register(commands) -> None:
    parser = commands.add_parser(
        "anonimizar",
        help="Retirar nomes, contactos e identificadores de pessoas dos ficheiros JSONL de uma recolha (p. ex. recolhas/dgsi).",
    )
    parser.add_argument("--entrada", type=Path, required=True, help="Pasta com os <base>.jsonl da recolha.")
    parser.add_argument("--saida", type=Path, required=True, help="Pasta dos ficheiros limpos (fora do git, p. ex. recolhas/dgsi-limpo).")
    parser.add_argument(
        "--campos",
        default="sumario,texto",
        help="Campos de texto a limpar, separados por vírgulas (por omissão: sumario,texto). Os outros_campos limpam-se sempre.",
    )
    parser.add_argument(
        "--minimo-processos",
        type=int,
        default=3,
        help="Um nome que aparece em pelo menos N processos diferentes é tratado como público (juiz, autor citado). Por omissão 3.",
    )
    parser.add_argument(
        "--sem-ner",
        action="store_true",
        help="Sem o reconhecimento de nomes (spaCy): só a regra dos papéis e os identificadores. NÃO serve para publicar.",
    )
    parser.set_defaults(handler=run)


def _load_nlp(without_ner: bool):
    if without_ner:
        warn("anonimizar --sem-ner: os nomes fora da regra dos papéis ficam no texto; o resultado não serve para publicar.")
        return None
    try:
        import spacy
    except ImportError as exc:  # pragma: no cover - depende do ambiente
        raise SystemExit(
            f"anonimizar precisa do spaCy e do modelo {SPACY_MODEL}: pip install -e '.[anonimizar]' "
            f"e python -m spacy download {SPACY_MODEL}"
        ) from exc
    nlp = spacy.load(SPACY_MODEL, disable=["parser", "lemmatizer", "tagger", "morphologizer", "attribute_ruler"])
    nlp.max_length = 5_000_000
    return nlp


def _records(path: Path):
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            if line.strip():
                try:
                    yield json.loads(line)
                except json.JSONDecodeError:
                    continue  # linha cortada por uma interrupção da recolha


def _texts(record: dict, fields: list[str]) -> dict[str, str]:
    texts = {name: record.get(name) for name in fields if isinstance(record.get(name), str) and record.get(name)}
    for label, value in (record.get("outros_campos") or {}).items():
        if isinstance(value, str) and value:
            texts[f"outros_campos.{label}"] = value
    return texts


def run(args) -> int:
    fields = [item.strip() for item in args.campos.split(",") if item.strip()]
    nlp = _load_nlp(args.sem_ner)
    files = sorted(args.entrada.glob("*.jsonl"))
    files = [path for path in files if not path.name.endswith(".falhas.jsonl")]
    if not files:
        raise SystemExit(f"Sem ficheiros .jsonl em {args.entrada}")
    cache_dir = args.saida / ".entidades"
    cache_dir.mkdir(parents=True, exist_ok=True)

    # 1.ª passagem: as entidades de cada texto (guardadas, para não correr o spaCy duas vezes) e, para cada
    # nome, os processos em que aparece.
    processes_by_name: dict[str, set[str]] = defaultdict(set)
    rapporteurs: set[str] = set()
    for path in files:
        cache_path = cache_dir / path.name
        cached = {item["id"]: item["entidades"] for item in _records(cache_path)} if cache_path.exists() else {}
        with cache_path.open("a", encoding="utf-8") as cache:
            for count, record in enumerate(_records(path), 1):
                if record.get("relator"):
                    rapporteurs.add(record["relator"])
                entities = cached.get(record["id"])
                if entities is None:
                    texts = _texts(record, fields)
                    entities = {name: person_entities(nlp, text) for name, text in texts.items()} if nlp else {}
                    cache.write(json.dumps({"id": record["id"], "entidades": entities}, ensure_ascii=False) + "\n")
                    cached[record["id"]] = entities
                process = record.get("processo") or record["id"]
                for spans in entities.values():
                    for _, _, raw in spans:
                        processes_by_name[normalize_name(raw)].add(process)
                if count % 1000 == 0:
                    progress(f"{path.name}: {count} lidos (1.ª passagem)")
    public = PublicNames.from_counts(processes_by_name, minimum=args.minimo_processos, extra=rapporteurs)
    progress(f"Nomes públicos (em {args.minimo_processos}+ processos, e os relatores): {len(public.names)}")

    # 2.ª passagem: a limpeza. O registo das substituições tem os nomes originais: fica só na pasta local.
    totals: dict[str, int] = defaultdict(int)
    documents = changed = 0
    with (args.saida / "substituicoes.jsonl").open("w", encoding="utf-8") as log:
        for path in files:
            cache = {item["id"]: item["entidades"] for item in _records(cache_dir / path.name)}
            with (args.saida / path.name).open("w", encoding="utf-8") as out:
                for record in _records(path):
                    documents += 1
                    entities = cache.get(record["id"], {})
                    keep = [record.get("relator")]
                    record_changes = []
                    for name, text in _texts(record, fields).items():
                        clean, replacements = anonymize(text, entities=entities.get(name, ()), public=public, keep=keep)
                        if name.startswith("outros_campos."):
                            record["outros_campos"][name.split(".", 1)[1]] = clean
                        else:
                            record[name] = clean
                        for item in replacements:
                            totals[item.kind] += 1
                            record_changes.append({"campo": name, "tipo": item.kind, "original": item.original, "fica": item.replacement})
                    if record_changes:
                        changed += 1
                        log.write(json.dumps({"id": record["id"], "substituicoes": record_changes}, ensure_ascii=False) + "\n")
                    record["anonimizacao"] = {"ner": nlp is not None, "substituicoes": len(record_changes)}
                    out.write(json.dumps(record, ensure_ascii=False) + "\n")
    summary = ", ".join(f"{kind}: {count}" for kind, count in sorted(totals.items())) or "nenhuma"
    print(f"anonimizar: {documents} documentos, {changed} com substituições ({summary}); em {args.saida}")
    return 0
