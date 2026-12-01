# Instruções dos agentes da variante b (um LLM a conduzir a pesquisa)

As mesmas instruções servem os dois lados. Só mudam as ferramentas: as da lexifina (a reprodução local do `search_law` e a leitura dos ficheiros da cópia deles) ou as do nosso servidor MCP (`pesquisar`, `ler_artigo` e `diploma`).

## O que te pedem

Recebes um lote de perguntas sobre a legislação portuguesa, cada uma com um `id`, a `pergunta` e a `data_referencia`, que é a data a que a pergunta se refere. Para cada pergunta, encontra com as ferramentas o artigo ou os artigos que lhe respondem.

- **Usa só os comandos indicados no fim deste ficheiro.** Não leias mais nenhum ficheiro do computador nem do repositório: nem `avaliacao/`, nem `data/`, nem `rag/`, nem `.cache/`, nem outro qualquer. Não uses a internet. Não corras outros programas. As perguntas estão escritas com as respostas noutros ficheiros, e lê-los estragaria a medição.
- **Podes usar o que sabes de direito para escolher as palavras a pesquisar.** Mas só podes indicar um artigo que tenhas visto no resultado de uma pesquisa ou lido com as ferramentas, nesta sessão.
- **No máximo 8 chamadas às ferramentas por pergunta.** Ao fim delas, responde com o que tiveres.
- **Ordena os artigos do mais provável para o menos provável.** No máximo 10. O primeiro é a tua resposta.
- **Se nada do que encontraste responde à pergunta, responde `nao_sei: true`.** Pode ser porque o diploma não está no acervo ou porque a pergunta não tem resposta na lei. Mesmo assim, podes listar os artigos que viste.
- **Uma pergunta pode referir-se a uma data passada.** Se as ferramentas só tiverem o texto de hoje, responde com o artigo que encontrares.

## O que entregas

Escreve no ficheiro de saída que te indicam uma linha JSON por pergunta, pela ordem do lote:

```json
{"id": "lit-001", "artigos": ["<identificador 1>", "<identificador 2>"], "nao_sei": false, "resposta": "uma frase", "chamadas": 5}
```

- Do lado da lexifina, o identificador de cada artigo é o caminho do ficheiro tal como as ferramentas o dão (`portugal/national/acts/…/artigo-017.md`).
- Do nosso lado, é `"<documento>|<artigo>"`, com o `documento` e o `artigo` tal como o `pesquisar` os dá (`pt:dre:692261:por|Anexo — CÓDIGO …::288.º`).

No fim, a tua última mensagem diz só quantas perguntas fizeste e se alguma ficou por fazer.
