# Servidor MCP do leis-portugal

Liga a legislação portuguesa e da UE do acervo a um cliente MCP (Claude Code, Claude Desktop, Cursor e outros). O servidor corre no teu computador, sobre o índice de pesquisa (SQLite com FTS5, um pedaço por artigo) que a aplicação também usa. Não precisas de clonar os gigabytes do acervo nem de uma chave de IA, porque o LLM é o do teu cliente.

## Instalar

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/joaobarrosodev/leis-portugal.git
cd leis-portugal
git sparse-checkout set rag mcp avaliacao src
python3 -m venv .venv && .venv/bin/pip install -e '.[mcp]'
.venv/bin/python -m rag.dados descarregar --pasta ~/leis-portugal-indice
```

- O clone esparso traz só o código, sem `data/`: são cerca de 120 MB.
- O índice vem do Hugging Face ([`joaobarrosodev/leis-portugal-indice`](https://huggingface.co/datasets/joaobarrosodev/leis-portugal-indice)). São cerca de 2 GB comprimidos, que ficam em cerca de 6 GB.
- Para o atualizar mais tarde, corre o mesmo comando: descarrega só os deltas desde a tua versão.

## Ligar ao cliente

**Claude Code:**

```bash
claude mcp add leis-portugal -e RAG_INDICE=$HOME/leis-portugal-indice -- $PWD/.venv/bin/python $PWD/mcp/servidor.py
```

**Claude Desktop** (`claude_desktop_config.json`) e **Cursor** (`.cursor/mcp.json`):

```json
{
  "mcpServers": {
    "leis-portugal": {
      "command": "/caminho/para/leis-portugal/.venv/bin/python",
      "args": ["/caminho/para/leis-portugal/mcp/servidor.py"],
      "env": {"RAG_INDICE": "/caminho/para/leis-portugal-indice"}
    }
  }
}
```

## Ferramentas

| Ferramenta | O que faz |
|---|---|
| `pesquisar` | Os artigos mais próximos de uma pergunta, numa data, com os avisos de vigência (revogado, redação antiga, texto original). |
| `ler_artigo` | O texto de um artigo, com as notas e as datas de cada redação. |
| `diploma` | Os metadados de um diploma pelo número ou nome («Lei n.º 7/2009», «Código do Trabalho»). |
| `relacoes` | O que um diploma altera, revoga ou transpõe, e o que o altera. |
| `contar_prazo` | O fim de um prazo com as regras da lei: CC 279.º e 296.º, CPC 138.º e 142.º, CPA 87.º, feriados do CT 234.º e férias judiciais ([`rag/prazos.py`](../rag/prazos.py)). |
| `caso_pesquisar` | Fluxo de caso, 1.º passo: recebe as consultas em que o LLM partiu o caso e devolve os 16 artigos juntos, com os avisos de vigência, as regras para os ler e os passos seguintes. |
| `caso_completar` | Fluxo de caso, 2.º passo: os artigos que o LLM disse que lhe faltavam (até 8) e, no modo profissional, as contas dos prazos feitas pelo sistema. |

- **Reranker:** `pesquisar` usa o BM25 do índice e, se o extra `rag` estiver instalado (`pip install -e '.[rag]'`), também o reranker cruzado da aplicação, que é mais lento e mais preciso. Para desligar o reranker, usa `RAG_RERANKER=0`.
- **Qualidade medida:** está em [`rag/README.md`](../rag/README.md), com a pesquisa e o reranker como na aplicação. Com o BM25 sozinho, a pesquisa é pior.

## Fluxo de caso

Quando alguém descreve uma situação ou um caso, uma pesquisa só encontra o código certo mas não o artigo. O fluxo de caso de [`rag/caso.py`](../rag/caso.py) parte o caso em consultas, junta os artigos, pede os que faltam, faz as contas dos prazos e analisa outra vez. No servidor MCP não há LLM do nosso lado: o LLM do cliente faz os passos de LLM, e o servidor faz os outros e entrega as regras de cada passo, tal como estão nos ficheiros.

| Passo | Quem faz | Com que regras |
|---|---|---|
| Partir o caso em 3 a 6 consultas e listar os artigos prováveis | o LLM do cliente | [`rag/CASO-PARTIR.md`](../rag/CASO-PARTIR.md), que vai na descrição de `caso_pesquisar` |
| Uma pesquisa por consulta e por artigo provável, intercaladas; os 16 primeiros | `caso_pesquisar` | `rag.caso.pesquisar` |
| 1.ª análise, para si: o que falta e que prazos contam | o LLM do cliente | as regras que `caso_pesquisar` devolve |
| Os artigos em falta (até 8) e as contas dos prazos | `caso_completar` | `rag.caso.completar` e [`rag/prazos.py`](../rag/prazos.py) |
| 2.ª análise, a que a pessoa lê | o LLM do cliente | as mesmas regras |

- **Dois modos.** Por omissão, o público: as regras são as de [`rag/CASO-INFORMACAO.md`](../rag/CASO-INFORMACAO.md), que explicam a lei sem a aplicar ao caso, não se fazem contas de prazos e a resposta acaba a indicar um advogado ou solicitador e a proteção jurídica. O profissional (`profissional: true`) usa as regras de [`rag/CASO-ANALISE.md`](../rag/CASO-ANALISE.md) e é só para quem disser que é advogado ou solicitador inscrito. O servidor não confirma a declaração: só aceita `true` ou `false`, e é o LLM do cliente que a passa.
- **Prompts.** Para os clientes que mostram os `prompts` do MCP (o Claude Desktop, o Claude Code): `caso`, do modo público, e `caso_profissional`. Quem escolhe o `caso_profissional` declara que é advogado ou solicitador inscrito, como o `--profissional` do `rag.caso`. Os dois levam as regras de partir o caso e mandam seguir as ferramentas.
- **Sem estado.** O servidor não guarda nada entre chamadas. `caso_pesquisar` devolve `artigos_dados`, os números dos artigos, e o LLM passa-os a `caso_completar`.
- **Tamanho.** A resposta de `caso_pesquisar` leva as regras e 16 artigos (até 6.000 caracteres cada): nos casos de `avaliacao/casos/` fica entre 13 mil e 75 mil caracteres com os artigos em falta. Um cliente com um limite baixo para o resultado de uma ferramenta pode cortá-la.

### Medir o fluxo pelo MCP

[`avaliacao/casos/pelo_mcp.py`](../avaliacao/casos/pelo_mcp.py) mede o fluxo como um cliente MCP o vê: um agente só fala com este servidor (instruções, ferramentas e prompts), com as regras de [`INSTRUCOES-pelo-mcp.md`](../avaliacao/casos/INSTRUCOES-pelo-mcp.md), e `juntar` passa as respostas à forma dos juízes de `avaliacao/casos/` e conta os artigos essenciais que chegaram ao contexto antes e depois de `caso_completar`. Ainda não há resultados desta medição.

## Limites

- **Não é aconselhamento jurídico.** O texto é o do acervo, sem valor oficial. Confirma-o sempre na fonte oficial: o Diário da República e o EUR-Lex.
- **Informação, não consulta jurídica.** As instruções do servidor pedem ao LLM do cliente duas coisas. A quem não é advogado, explica o que a lei diz e de que depende, e indica um advogado ou solicitador e a proteção jurídica. Só aplica a lei ao caso concreto como apoio a quem diz ser advogado ou solicitador (Lei n.º 10/2024). O LLM é do cliente, e o servidor não o pode obrigar: ver [`COMUNICACAO.md`](../COMUNICACAO.md#informação-jurídica-não-consulta-jurídica).
- **O índice tem a data da versão publicada.** O que saiu no Diário da República depois disso só aparece na versão seguinte.
- **`contar_prazo` não conta feriados municipais nem tolerâncias de ponto.**
- **Protocolo:** transporte stdio, uma mensagem JSON-RPC 2.0 por linha, versão `2025-06-18`. O servidor não usa o SDK do MCP, por isso só precisa da biblioteca normal do Python e do radical Snowball.
