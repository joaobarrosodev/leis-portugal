# O acervo em páginas estáticas: usar sem instalar e sem servidor nosso (protótipo de 07/12/2026)

**Não está publicado nem ligado a partir do site.** Ligar é decisão do João (`PENDENTE.md`).

## A pergunta

Como pode uma pessoa usar o acervo com o seu assistente (Claude, ChatGPT, Gemini) sem instalar nada e **sem que o projeto receba as perguntas**? Um servidor MCP ou uma API alojados recebem sempre a consulta que o assistente lhes manda, e essa consulta pode trazer o nome ou os factos do caso de um cliente (`reports/usar-sem-instalar.md`). O João não quer tratar dados de clientes.

A resposta deste protótipo: **não ter servidor.** O acervo fica em páginas estáticas ligadas entre si, e o assistente da pessoa lê-as como lê qualquer site: abre a entrada e segue as ligações até ao artigo. A pergunta fica na conversa da pessoa. O alojamento das páginas só vê que páginas se abrem, como em qualquer site, e o projeto não recebe nada.

## O que o `construir.py` escreve

A partir do índice da pesquisa (o mesmo texto da aplicação, com as redações anteriores e as notas de revogação):

- `index.md`: a entrada, com o aviso, o modo de procurar e os tipos de diploma;
- `codigos.md`: 123 códigos e leis gerais em vigor, pelo nome, com a ligação ao diploma que os aprova;
- `t/<tipo>/index.md` e `t/<tipo>/<ano>.md`: os diplomas de cada tipo e ano, pelo número, com a data, o estado e o sumário. Os anos com muitos diplomas partem-se em várias páginas, e a lista dos anos diz que números estão em cada uma;
- `d/<diploma>.md`: o diploma. Se o texto couber numa página (até 40.000 caracteres), está lá inteiro. Se não, a página tem o índice dos artigos e o texto está em `d/<diploma>/<n>.md`, com os artigos seguidos. Quando o próprio índice é grande demais (os códigos), a página diz que artigos tem cada página, e os nomes dos artigos (as epígrafes) ficam em páginas de índice à parte, para procurar pelo tema;
- `manifesto.tsv`: cada âncora de artigo com o documento e a chave do índice, só para medir.

Cada artigo traz o texto em vigor e, por baixo, as redações anteriores com as datas, e as notas («Revogado pelo…»). Cada página tem o aviso de que é informação jurídica e não consulta jurídica.

**Tamanho, construído a 07/12/2026 sobre o índice em uso:** 357.410 diplomas (356.705 com texto), 15.953 deles partidos em várias páginas, **413.341 ficheiros e 4,0 GB**. Leva cerca de 3 minutos.

## Onde alojar (por decidir)

4,0 GB e 413 mil ficheiros não cabem no GitHub Pages, que tem um limite de 1 GB por site. Ficam por ver, com as condições lidas na página de cada um antes de decidir:
- um armazenamento de objetos com acesso público (por exemplo, o R2 da Cloudflare). Pede uma conta, e a conta é do João;
- reduzir o tamanho: sem as redações anteriores, ou só com os diplomas em vigor, ou com a 2.ª série à parte. Cada corte tira respostas, e mede-se antes.

Em qualquer alojamento, quem regista os acessos é o alojamento, como em qualquer site. As páginas não levam a pergunta: só o endereço da página.

## Medir

`avaliacao/estatico/`: as mesmas 120 perguntas e as mesmas regras da variante b da medição da lexifina, com agentes Claude Opus 5.5 (`claude-opus-5-5`), com o esforço alto, a fazer de assistente. Só podem abrir a entrada e as ligações que viram (`abrir.py`), no máximo 8 páginas por pergunta. Não se mede com o Sonnet (decisão do João, 7/12): o número vale para o Opus.

```bash
python3 rag/navegador/estatico/construir.py --indice rag/indice/indice.sqlite --catalogo exports/catalogo.jsonl.gz
python3 avaliacao/estatico/medir.py resumo
```

O resultado está em `rag/resultados/estatico-2026-12-07.json` e na secção do `rag/README.md`.
