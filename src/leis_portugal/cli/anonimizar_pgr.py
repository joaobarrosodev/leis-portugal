"""anonimizar-pgr: corta os particulares dos pareceres da PGR (`collect pgr`) e deixa os magistrados e os autores citados."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from leis_portugal.cli.anonimizar import _load_nlp, _records
from leis_portugal.cli.output import progress
from leis_portugal.services.anonimizacao import load_first_names, load_surnames, person_entities
from leis_portugal.services.anonimizacao_pgr import Vocabulary, apply_corrections, cited_names, clean, mentions, officials_of, public_across


CONFIG = Path(__file__).resolve().parents[3] / "config"
FIELDS = ("sumario", "texto")
# Os outros campos que se publicam só levam cortes à mão.
CORRECTED_FIELDS = (*FIELDS, "descritores", "legislacao", "jurisprudencia", "referencias_complementares", "entidade", "iniciativa")


def register(commands) -> None:
    parser = commands.add_parser("anonimizar-pgr", help="Cortar os nomes de particulares dos pareceres da PGR recolhidos com `collect pgr`.")
    parser.add_argument("--entrada", type=Path, required=True, help="O pareceres.jsonl da recolha (p. ex. recolhas/pgr/pareceres.jsonl).")
    parser.add_argument("--saida", type=Path, required=True, help="Pasta do ficheiro limpo (fora do git, p. ex. recolhas/pgr-limpo).")
    parser.add_argument("--sem-ner", action="store_true", help="Sem o reconhecimento de nomes (spaCy). NÃO serve para publicar.")
    parser.add_argument("--correcoes", type=Path, help="JSONL local com cortes à mão (id, campo, trecho e, se for preciso, antes), feitos no fim.")
    parser.set_defaults(handler=run)


def _load_corrections(path: Path) -> dict[str, list[dict]]:
    if not path.is_file():
        raise SystemExit(f"Não existe {path}")
    corrections: dict[str, list[dict]] = {}
    for item in _records(path):
        if item.get("campo") not in CORRECTED_FIELDS or not item.get("id") or not item.get("trecho"):
            raise SystemExit(f"{path}: cada correção precisa de id, trecho e campo ({' ou '.join(CORRECTED_FIELDS)})")
        corrections.setdefault(item["id"], []).append(item)
    return corrections


def run(args) -> int:
    if not args.entrada.is_file():
        raise SystemExit(f"Não existe {args.entrada}")
    target = args.saida / args.entrada.name
    if target.resolve() == args.entrada.resolve():
        raise SystemExit("A --saida não pode ser a pasta da recolha: o original ficava por cima do limpo.")
    corrections = _load_corrections(args.correcoes) if args.correcoes else {}
    nlp = _load_nlp(args.sem_ner)
    load_first_names(CONFIG / "nomes-proprios.txt")
    load_surnames(CONFIG / "apelidos.txt")
    vocabulary = Vocabulary.load(CONFIG / "palavras-comuns.txt", CONFIG / "palavras-institucionais.txt", CONFIG / "lugares-compostos.txt")
    args.saida.mkdir(parents=True, exist_ok=True)

    # 1.ª passagem: quem é público (magistrados e nomes citados em mais do que um parecer). As entidades guardam-se,
    # para não correr o spaCy outra vez quando a regra muda.
    cache_path = args.saida / ".entidades.jsonl"
    cache = {item["id"]: item["entidades"] for item in _records(cache_path)} if cache_path.exists() and nlp else {}
    officials: set[str] = set()
    documents = []
    with cache_path.open("a", encoding="utf-8") as handle:
        for count, record in enumerate(_records(args.entrada), 1):
            officials |= officials_of(record)
            texts = {name: record[name] for name in FIELDS if record.get(name)}
            if nlp and record["id"] not in cache:
                cache[record["id"]] = {name: person_entities(nlp, text) for name, text in texts.items()}
                handle.write(json.dumps({"id": record["id"], "entidades": cache[record["id"]]}, ensure_ascii=False) + "\n")
            public, private = set(), set()
            for name, text in texts.items():
                found = cited_names(text, mentions(text, vocabulary, cache.get(record["id"], {}).get(name, ())))
                public |= found[0]
                private |= found[1]
            documents.append((public, private))
            if count % 500 == 0:
                progress(f"{count} lidos (1.ª passagem)")
    public = public_across(documents, officials)
    progress(f"Nomes públicos (magistrados e citados em 2 ou mais pareceres): {len(public)}")

    # 2.ª passagem: a limpeza. `substituicoes.jsonl` tem os nomes originais: só local, nunca no git.
    totals: Counter[str] = Counter()
    total = changed = 0
    with target.open("w", encoding="utf-8") as out, (args.saida / "substituicoes.jsonl").open("w", encoding="utf-8") as log:
        for record in _records(args.entrada):
            total += 1
            changes = []
            signers = officials_of(record)
            for name in FIELDS:
                record[name], cuts = clean(
                    record.get(name),
                    vocabulary=vocabulary,
                    public=public,
                    officials=officials,
                    entities=cache.get(record["id"], {}).get(name, ()),
                    signers=signers,
                )
                changes += [{"campo": name, "tipo": kind, "original": original} for kind, original in cuts]
            try:
                changes += apply_corrections(record, corrections.pop(record["id"], ()))
            except ValueError as error:
                raise SystemExit(str(error)) from error
            if changes:
                changed += 1
                totals.update(change["tipo"] for change in changes)
                log.write(json.dumps({"id": record["id"], "substituicoes": changes}, ensure_ascii=False) + "\n")
            record["anonimizacao"] = {"ner": nlp is not None, "substituicoes": len(changes)}
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
    if corrections:
        raise SystemExit(f"Correções de pareceres que não estão na entrada: {', '.join(sorted(corrections))}")
    summary = ", ".join(f"{kind}: {count}" for kind, count in sorted(totals.items())) or "nenhum"
    print(f"anonimizar-pgr: {total} pareceres, {changed} com cortes ({summary}); em {target}")
    return 0
