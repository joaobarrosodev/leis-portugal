# A pesquisa da lexifina nas nossas perguntas públicas

Compara a pesquisa do `lexifina/portugal-law` com a nossa, nas 790 perguntas públicas. O relatório está em [`rag/resultados/lexifina-2026-12-01.md`](../../rag/resultados/lexifina-2026-12-01.md).

**É uma reprodução local, não o serviço alojado.** O João decidiu a 1/12/2026 não aceitar os termos de uso da lexifina, por isso não se faz nenhum pedido à API nem ao MCP deles. Os repositórios públicos copiam-se como dados, e não se corre código deles.

## Ficheiros

| Ficheiro | O que faz |
|---|---|
| `pesquisa.py` | Indexa a cópia (SQLite FTS5) e reproduz o `search_law` em dois modos, `local` (o código CC0 sem índice) e `alojado` (o que a documentação diz do servidor alojado). Também é a ferramenta dos agentes: `procurar` e `ler`. |
| `corresponder.py` | Faz corresponder um caminho da lexifina ao nosso diploma e artigo. |
| `nossa.py` | As ferramentas do nosso MCP para os agentes, servidas por uma fila de ficheiros para não recarregar o modelo. |
| `medir.py` | Corre a variante a, escreve os lotes da variante b e junta tudo em `rag/resultados/lexifina-2026-12-01.json`. |
| `AGENTE.md` | As instruções dos agentes da variante b, iguais para os dois lados. |
| `saidas/` | Os lotes, as saídas dos agentes (`b-lexifina/`, `b-nossa/`) e os resultados pergunta a pergunta (`variante-a-*.jsonl`, `variante-b.jsonl`). |

## Refazer

A cópia vai para `.cache/lexifina/` (fora do git). Uns 20 GB, com o índice.

```bash
mkdir -p .cache/lexifina/portugal/azores .cache/lexifina/portugal/madeira .cache/lexifina/portugal/national
git clone --depth 1 https://github.com/lexifina/portugal-azores-law .cache/lexifina/portugal/azores/acts
git clone --depth 1 https://github.com/lexifina/portugal-madeira-law .cache/lexifina/portugal/madeira/acts
git clone --depth 1 https://github.com/lexifina/portugal-law .cache/lexifina/portugal/national/acts
```

Dentro do sandbox, o `.git` não se pode escrever na worktree: clona-se com `--template= --separate-git-dir=$TMPDIR/…` e apaga-se o ficheiro `.git` no fim. Os commits medidos a 1/12 estão no relatório. Depois:

```bash
python3 avaliacao/lexifina/pesquisa.py indexar
python3 avaliacao/lexifina/medir.py a 0/3
python3 avaliacao/lexifina/medir.py resumo
```

Corre-se uma vez por cada parte de `a 0/3`, `1/3` e `2/3`, em paralelo. O nosso lado da variante a é o `rag.avaliar` com a configuração da 0.1.2, nas perguntas de `.cache/lexifina/nossa-amostra.jsonl` e `nossa-s2-resto.jsonl` (escritas a partir de `medir.amostra()`):

```bash
PYTHONPATH=src python -m rag.avaliar --nome lexifina-nossa-amostra --reranker cruzado --estavel --reranker-com-perguntas --limiar 3.5 --sem-llm --perguntas .cache/lexifina/nossa-amostra.jsonl
```
