# Comunicação: o que se pode dizer sobre o leis-portugal

Textos prontos para apresentar o projeto (redes sociais, apresentações, candidaturas, imprensa), com números que estão medidos. Para mudar um número, confirma-o primeiro na fonte indicada; se não estiver medido, não entra.

Contagens do acervo conferidas a 23 de dezembro de 2026 com o [`reports/COBERTURA.md`](reports/COBERTURA.md) (o número de diplomas só com PDF mudou a 23/12, com o texto por OCR de 49 mil). Números da qualidade das respostas de 12 de novembro de 2026.

## Numa frase

> A legislação portuguesa em formato aberto: mais de 530 mil diplomas e atos, ligados às fontes oficiais e atualizados todos os dias.

## Ligações

- Site e descarga da aplicação: https://joaobarrosodev.github.io/leis-portugal/
- Repositório: https://github.com/joaobarrosodev/leis-portugal
- Índice de pesquisa: https://huggingface.co/datasets/joaobarrosodev/leis-portugal-indice

## Num parágrafo curto (redes sociais)

> O leis-portugal reúne num repositório público e gratuito a legislação portuguesa desde 1833, o direito da União Europeia em vigor e os acórdãos do Tribunal Constitucional. Cada texto liga à fonte oficial e o histórico de alterações fica registado. Tem também um protótipo de perguntas: responde com a lei e o artigo em vigor e, quando não tem a certeza, diz que não sabe.

## Em três parágrafos (apresentação, candidatura)

> O leis-portugal é um projeto open-source que reúne a legislação portuguesa num repositório público, em texto legível por pessoas e por máquinas. Tem mais de 530 mil registos: a 1.ª Série do Diário da República desde 1833, praticamente completa, legislação regional dos Açores e da Madeira, cerca de 127 mil atos da União Europeia e mais de 29 mil acórdãos do Tribunal Constitucional. Atualiza-se todos os dias a partir das fontes oficiais.
>
> Além do texto publicado, o projeto liga os diplomas entre si (cerca de 1,6 milhões de relações de alteração, revogação e citação) e guarda as versões, para se poder ler a lei como estava numa data. Nos diplomas alterados que o Diário da República não consolida, produz o texto em vigor, verificado às cegas e marcado como sem valor oficial.
>
> Por cima destes dados há um protótipo de perguntas. Quando responde, acerta em cerca de 95% das vezes. Responde a mais de 8 em cada 10 perguntas e, nas restantes, diz que não sabe em vez de inventar. Cita sempre a lei e o artigo, na redação em vigor. É um protótipo e não substitui um advogado. A aplicação para Mac e Windows descarrega-se em joaobarrosodev.github.io/leis-portugal.

## Números que se podem usar

| Frase | Fonte |
|---|---|
| Mais de 530 mil diplomas e atos | [README](README.md#o-que-já-existe-dezembro-de-2026), [`reports/COBERTURA.md`](reports/COBERTURA.md) |
| 1.ª Série do Diário da República desde 1833, praticamente completa | [README](README.md#cobertura-e-progresso) |
| Cerca de 127 mil atos da UE (incluindo 96% dos que estão em vigor) | [README](README.md#cobertura-e-progresso) |
| Mais de 29 mil acórdãos do Tribunal Constitucional (1983–2026) | [README](README.md#cobertura-e-progresso) |
| Cerca de 1,6 milhões de relações entre diplomas | [README](README.md#o-que-já-existe-dezembro-de-2026) |
| Atualização diária, automática | [README](README.md#atualização-automática) |
| Quando responde, acerta em cerca de 95% | [`rag/README.md`](rag/README.md), teste de 530 perguntas e 281 em linguagem comum |
| Responde a mais de 8 em cada 10 perguntas | idem (83% no teste, 89% em linguagem comum) |
| Cerca de 4 em cada 5 perguntas recebem resposta certa | idem (79% e 84%) |
| Recusa perguntas sobre leis que não existem | idem (78 de 80) |
| Com um assistente de IA a conduzir, o artigo certo em 1.º em 87 de 105 perguntas com a nossa pesquisa e em 24 com a da lexifina (61 contando o ato inteiro). Diz-se sempre com as ressalvas: uma corrida a 1/12/2026, perguntas escritas sobre o nosso acervo, reprodução local e não o serviço alojado | [`pages/comparacao/`](pages/comparacao/index.html), [`rag/resultados/lexifina-2026-12-01.md`](rag/resultados/lexifina-2026-12-01.md) |

## O que não se pode dizer

| Não dizer | Porquê | Dizer antes |
|---|---|---|
| "Responde a 95% das perguntas de um advogado" | Os 95% contam só as perguntas a que responde. Não foi testado com perguntas de advogados e nenhum jurista reviu as respostas. | "Quando responde, acerta em cerca de 95%" |
| "Substitui um advogado", "aconselhamento jurídico", "consulta jurídica", "advogado virtual", "analisa o teu caso", "diz-te o que fazer" | Promover atos de advogados sem estar autorizado é contraordenação (Lei n.º 10/2024, art. 12.º); ver a secção abaixo. A aplicação não analisa casos, e o fluxo de caso do repositório é experimental. No modo público, só explica a lei. | "Ajuda a encontrar o que diz a lei, com o artigo e a fonte" |
| "Toda a legislação portuguesa" | Falta legislação local, parte da 2.ª Série e o texto de cerca de 7 mil diplomas antigos que só existem em PDF digitalizado. | "Praticamente toda a 1.ª Série desde 1833" |
| "Texto oficial" ou "versão oficial" | O texto em vigor produzido pelo projeto não tem valor oficial. A fonte oficial é o Diário da República. | "Com ligação à fonte oficial" |
| "Validado por juristas" | As respostas foram julgadas por modelos de IA, às cegas, e não por juristas. | "Medido às cegas" |
| "Sem erros" ou "100%" | Nenhuma medição dá 100% em perguntas novas, e a conversão automática pode ter erros. | O número medido, com a ressalva |

## Informação jurídica, não consulta jurídica

O regime dos atos de advogados e solicitadores está na Lei n.º 10/2024, em vigor desde 1/1/2024, que revogou a Lei n.º 49/2004. Três regras contam para o projeto:
- **A consulta jurídica** é a «atividade de aconselhamento jurídico que consiste na interpretação e aplicação de normas jurídicas mediante solicitação de terceiro» (art. 6.º). É competência de advogados e solicitadores quando feita no interesse de terceiros e em atividade profissional (art. 4.º, n.os 4 e 5).
- **Praticá-la sem habilitação é crime** (art. 11.º, n.º 2).
- **Promover ou publicitar atos próprios** por quem não está autorizado é contraordenação (art. 12.º). As coimas vão de 500 € a 2.500 € para uma pessoa singular e de 1.250 € a 5.000 € para uma pessoa coletiva, e mais em caso de reincidência.

O que o projeto faz para ficar do lado da informação:
- **O que se diz:** o leis-portugal encontra e explica o que a lei diz, com o artigo e a fonte. Não se anuncia como quem diz a alguém o que fazer no seu caso.
- **Quem corre o produto:** cada pessoa corre-o no seu computador, com o seu próprio LLM (pela aplicação ou pelo servidor MCP). Não há um serviço do projeto a responder a casos, e o projeto não recebe nem guarda os casos das pessoas.
- **Dois modos no fluxo de caso** (`rag/caso.py`):
  - o público, por omissão, explica a lei sem a aplicar ao caso e acaba a indicar um advogado ou solicitador e a proteção jurídica;
  - o profissional exige a declaração de que quem usa é advogado ou solicitador inscrito, e diz que não substitui o juízo profissional.

  Cada resposta leva o aviso do seu modo. O servidor MCP dá o mesmo enquadramento ao LLM do cliente.
- **Antes de abrir a análise de caso ao público:** pedir a um advogado um parecer sobre este enquadramento. Não é preciso mostrar-lhe o produto. Não se conhecem decisões dos tribunais sobre ferramentas destas.

Isto é a leitura que o projeto faz da lei, não um parecer.

## Ressalva que acompanha qualquer número de qualidade

> Protótipo. Medido com juízes de IA às cegas, sem revisão de jurista. Não substitui um advogado nem a consulta do Diário da República.

## Textos para listas e diretórios

Para inscrever o projeto em portais de dados abertos e em listas de servidores MCP. Quem submete é quem mantém o projeto: criar contas e falar em nome do projeto com outras entidades não se delega ([`COMO-DECIDIMOS.md`](COMO-DECIDIMOS.md#o-que-precisa-de-quem-mantém-o-projeto)). As contagens seguem a tabela de cima, e o [`tests/test_site.py`](tests/test_site.py) confere-as.

### Portal de dados abertos (dados.gov.pt)

Só a legislação. As decisões do Tribunal Constitucional e da CNPD ficam de fora, porque as condições de reutilização delas são mais apertadas ([`REUTILIZACAO.md`](REUTILIZACAO.md)). Os nomes dos campos são os habituais num portal destes; confirmar no formulário.

| Campo | Texto |
|---|---|
| Título | Leis de Portugal: legislação portuguesa e da União Europeia em formato aberto |
| Sigla | leis-portugal |
| Etiquetas | legislacao, diario-da-republica, direito, uniao-europeia, eur-lex, dados-abertos, markdown |
| Licença | As condições de cada fonte oficial, com a ligação para o [`REUTILIZACAO.md`](REUTILIZACAO.md). O código é MIT, mas a licença MIT não se aplica aos textos. |
| Frequência de atualização | Diária |
| Cobertura temporal | De 1833 até hoje |
| Cobertura espacial | Portugal |
| Página | https://joaobarrosodev.github.io/leis-portugal/dados/ |

Descrição:

> Legislação portuguesa e da União Europeia num repositório público e gratuito, com um ficheiro Markdown por diploma e os metadados em YAML. Tem mais de 530 mil registos: a 1.ª Série do Diário da República desde 1833, praticamente completa, parte da 2.ª Série, legislação regional dos Açores e da Madeira e cerca de 127 mil atos da União Europeia.
>
> Cada registo liga à fonte oficial. Os diplomas estão ligados entre si por cerca de 1,6 milhões de relações (alterações, revogações, citações, transposições), e cerca de 10 mil têm o histórico de versões, para se ler a lei como estava numa data. Atualiza-se todos os dias a partir do Diário da República Eletrónico e do EUR-Lex.
>
> Não é a legislação toda: falta legislação local, parte da 2.ª Série e o texto de cerca de 7 mil diplomas que só existem em PDF digitalizado. Os textos não têm valor oficial: a versão que faz fé é a do Diário da República. Não é aconselhamento jurídico.

Recursos a juntar:

| Recurso | Formato | Endereço |
|---|---|---|
| Repositório com o texto de todos os diplomas | Markdown com YAML | https://github.com/joaobarrosodev/leis-portugal |
| Exportações: catálogo, metadados e relações | JSONL, Parquet, SQLite | https://github.com/joaobarrosodev/leis-portugal/releases |
| Índice de pesquisa por artigo | SQLite com FTS5 | https://huggingface.co/datasets/joaobarrosodev/leis-portugal-indice |

### Lista de servidores MCP (awesome-mcp-servers)

A lista [`punkpeye/awesome-mcp-servers`](https://github.com/punkpeye/awesome-mcp-servers) está em inglês, por isso a entrada também. Vai na secção «Legal», por ordem alfabética. Os símbolos são os da legenda da lista: Python, serviço local, macOS e Linux.

```markdown
- [joaobarrosodev/leis-portugal](https://github.com/joaobarrosodev/leis-portugal) 🐍 🏠 🍎 🐧 - Portuguese and EU legislation from the official sources (Diário da República, EUR-Lex): search articles as in force on a given date, read an article with the dates of each wording, follow amendments and repeals between acts, and count legal deadlines. Runs locally on a downloadable index, with no API key. Legal information, not legal advice.
```

Título do pedido: `Add joaobarrosodev/leis-portugal (Portuguese and EU legislation)`.

Descrição do pedido:

> Adds leis-portugal to the Legal section. It is an MCP server (stdio, Python, in the `mcp/` folder of the repository) over an open collection of Portuguese and EU legislation taken from the official sources. Tools: `pesquisar` (article search as in force on a date), `ler_artigo`, `diploma`, `relacoes` and `contar_prazo`. Setup guide: https://joaobarrosodev.github.io/leis-portugal/mcp/

Antes de abrir o pedido, ler as regras de contribuição da lista. A 30/11/2026 pediam que o pedido trouxesse uma ligação para a ficha do servidor em glama.ai, e conferiam-na antes de aceitar. Isso obriga a inscrever primeiro o servidor nesse diretório, que é uma conta noutro serviço.

### Descrição curta, para outros diretórios

Em português, o servidor MCP:

> Servidor MCP que liga a legislação portuguesa e da União Europeia ao Claude, ao Cursor e a outros clientes: pesquisa por artigo na data pedida, com a ligação à fonte oficial. Corre no computador de quem o usa. Não é aconselhamento jurídico.

Em inglês, o servidor MCP:

> MCP server for Portuguese and EU legislation: article-level search as in force on a given date, with links to the official source. Runs locally, with no API key. Legal information, not legal advice.

Em inglês, os dados:

> Portuguese and EU legislation as open data: one Markdown file per act with YAML metadata, more than 530,000 records (Diário da República, Series I since 1833, nearly complete), links between acts and version history. Updated daily from the official sources. The texts have no official value.

## Imagem de partilha

[`.github/social-preview.png`](.github/social-preview.png) (1280×640) é a imagem que aparece quando se partilha o link do repositório. Põe-se à mão no GitHub, em Settings → General → Social preview. Gera-se com `python .github/social-preview.py`: se os números do README mudarem, atualizam-se no script e gera-se outra vez.
