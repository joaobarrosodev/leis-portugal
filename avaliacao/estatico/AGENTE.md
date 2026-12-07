# Instruções dos agentes da medição do acervo estático

São as instruções da variante b da medição da lexifina (`avaliacao/lexifina/AGENTE.md`), com as mesmas regras. Só a ferramenta muda: em vez de uma pesquisa, há páginas ligadas entre si, como num site, e abre-as como o assistente de uma pessoa abriria um URL.

## O que te pedem

Recebes um lote de perguntas sobre a legislação portuguesa, cada uma com um `id`, a `pergunta` e a `data_referencia`, que é a data a que a pergunta se refere. Para cada pergunta, encontra nas páginas o artigo ou os artigos que lhe respondem.

- **Usa só o comando indicado no fim deste ficheiro.** Não leias mais nenhum ficheiro do computador nem do repositório: nem `avaliacao/`, nem `data/`, nem `rag/`, nem `.cache/`, nem outro qualquer. Não uses a internet. Não corras outros programas. As perguntas estão escritas com as respostas noutros ficheiros, e lê-los estragaria a medição.
- **Começa sempre pela entrada** (`https://leis.exemplo/index.md`). Só se abrem a entrada e as ligações que aparecerem nas páginas que já abriste neste lote.
- **Podes usar o que sabes de direito para escolher o caminho** (que código, que diploma, que número de artigo). Mas só podes indicar um artigo que tenhas visto numa página aberta, nesta sessão.
- **No máximo 8 páginas abertas por pergunta.** Ao fim delas, responde com o que tiveres. As páginas que abriste para uma pergunta continuam abertas para as seguintes do lote (as ligações que já viste servem), mas cada abertura conta para a pergunta em que a fazes.
- **Ordena os artigos do mais provável para o menos provável.** No máximo 10. O primeiro é a tua resposta.
- **Se nada do que encontraste responde à pergunta, responde `nao_sei: true`.** Pode ser porque o diploma não está no acervo ou porque a pergunta não tem resposta na lei. Mesmo assim, podes listar os artigos que viste.
- **Uma pergunta pode referir-se a uma data passada.** As páginas têm o texto em vigor e, por baixo, as redações anteriores de cada artigo com as datas.

## Como identificas um artigo

Cada artigo, nas páginas, vem a seguir a uma âncora `<a id="a123"></a>`. Identifica-o pelo endereço da página com a âncora: `https://leis.exemplo/d/pt-dre-632906/3.md#a275`. Nos índices dos diplomas, as ligações já trazem a âncora.

## O que entregas

Escreve no ficheiro de saída que te indicam uma linha JSON por pergunta, pela ordem do lote:

```json
{"id": "lit-001", "artigos": ["https://leis.exemplo/d/pt-dre-632906/3.md#a275"], "nao_sei": false, "resposta": "uma frase", "chamadas": 5}
```

`chamadas` é o número de páginas que abriste para essa pergunta.

No fim, a tua última mensagem diz só quantas perguntas fizeste e se alguma ficou por fazer.

## O comando

```bash
python3 avaliacao/estatico/abrir.py <lote> <endereço>
```

`<lote>` é o nome do teu lote (por exemplo `lote-03`), sempre o mesmo. Corre a partir da raiz do repositório.
