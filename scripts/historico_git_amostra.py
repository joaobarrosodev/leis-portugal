"""Amostra da atribuição: linhas que o git blame dá a um ato português; o texto está no ato publicado?

Uso: python scripts/historico_git_amostra.py historico-git 100 20261201 amostra.jsonl

Para cada commit (ao acaso) cujo autor é um ato do DRE: um artigo ao acaso desse commit, e uma
linha ao acaso das que o blame lhe atribui (40 caracteres ou mais, sem notas nem títulos).
Resultado de cada linha:
- no_ato: o texto (só letras e algarismos) está no registo do ato em data/ (o texto do DRE);
- so_formatacao: não está, mas a linha só mudou na formatação em relação à versão anterior;
- noutro_ato: não está, mas está noutro ato do histórico do mesmo diploma;
- em_nenhum_ato: não está em nenhum ato do histórico;
- ato_sem_registo: o ato não está no acervo.
As linhas atribuídas ao texto original (o autor é o próprio diploma) contam à parte.
"""

import json
import random
import re
import subprocess
import sys
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

from leis_portugal.infrastructure.markdown import read_record_id
from leis_portugal.services.git_history import load_history, normalized


REPO, N, SEED, OUT = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
DATA = Path("data")


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True, check=True).stdout


def record_id(path):
    return read_record_id(path), str(path)


_texts = {}


def act_text(path):
    if path not in _texts:
        _texts[path] = normalized(Path(path).read_text(encoding="utf-8").split("\n---", 1)[-1])
    return _texts[path]


def main():
    with Pool(8) as pool:
        files = list((DATA / "portugal").rglob("*.md")) + list((DATA / "regional").rglob("*.md"))
        index = dict(pool.imap_unordered(record_id, files, chunksize=500))
    log = git("log", "--format=%H%x1f%ae%x1f%an%x1f%(trailers:key=Pasta,valueonly,separator=)%x1f%(trailers:key=Diploma,valueonly,separator=)", "HEAD")
    commits = [line.split("\x1f") for line in log.splitlines() if line.count("\x1f") == 4]
    commits = [c for c in commits if c[1].startswith("pt:dre:") and c[3].startswith(("portugal/", "regional/"))]
    random.seed(SEED)
    random.shuffle(commits)
    results, seen = [], 0
    for sha, email, name, folder, diploma in commits:
        if len(results) >= N:
            break
        seen += 1
        names = [f for f in git("show", "--name-only", "--format=", sha).splitlines() if re.search(r"/(?:artigo|base)-[^/]*\.md$", f)]
        if not names:
            continue
        path = random.choice(names)
        try:
            blame = git("blame", "--line-porcelain", sha, "--", path)
        except subprocess.CalledProcessError:
            continue
        lines, current = [], None
        for line in blame.splitlines():
            if re.match(r"^[0-9a-f]{40} ", line):
                current = line.split()[0]
            elif line.startswith("\t"):
                text = line[1:]
                if current == sha and len(text) >= 40 and not text.startswith((">", "#")):
                    lines.append(text)
        if not lines:
            continue
        line = random.choice(lines)
        target = normalized(line)
        original = email == diploma
        record = index.get(email)
        if record is None:
            verdict = "ato_sem_registo"
        elif target in act_text(record):
            verdict = "no_ato"
        else:
            previous = subprocess.run(["git", "-C", str(REPO), "show", f"{sha}^:{path}"], capture_output=True, text=True).stdout
            if any(normalized(x) == target for x in previous.split("\n") if x.strip()):
                verdict = "so_formatacao"
            else:
                history = load_history(DATA / f"{folder}.versoes.json")
                others = [act for v in history["versions"] for act in v["acts"] if act.get("id") and act["id"] != email]
                found = [act["title"] for act in others if index.get(act["id"]) and target in act_text(index[act["id"]])]
                verdict = "noutro_ato" if found else "em_nenhum_ato"
        results.append({"commit": sha[:10], "autor": name, "original": original, "ficheiro": path, "linha": line[:200], "resultado": verdict})
    summary = {
        "n": len(results),
        "commits_vistos": seen,
        "alteracoes": Counter(r["resultado"] for r in results if not r["original"]),
        "originais": Counter(r["resultado"] for r in results if r["original"]),
    }
    OUT.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in results) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
