![Leis de Portugal: a legislação portuguesa em formato aberto, ligada às fontes oficiais e atualizada todos os dias](.github/social-preview.png)

# Leis de Portugal

**Legislação portuguesa em formato aberto, estruturado e versionado.**

O `leis-portugal` é um projeto open-source que pretende reunir e organizar legislação portuguesa num repositório público, com textos legíveis por pessoas e máquinas, metadados normalizados, ligações às fontes oficiais e um histórico de alterações verificável.

O objetivo é tornar o ordenamento jurídico português mais acessível, pesquisável e reutilizável, criando uma base que possa servir cidadãos, juristas, investigadores, jornalistas, programadores e aplicações de inteligência artificial.

### O que este repositório junta

- **Cobertura histórica:** a 1.ª Série do Diário da República desde 1833, praticamente completa, mais os diplomas regionais dos Açores e da Madeira.
- **Direito da UE ao lado do nacional:** cerca de 143 mil atos, incluindo 96 % dos que estão em vigor, ligados às leis portuguesas que os transpõem.
- **Decisões:** 29 mil acórdãos do Tribunal Constitucional e 122 mil decisões da CNPD, com as declarações de inconstitucionalidade com força obrigatória geral ligadas ao diploma.
- **Relações e versões:**
  - 1,42 milhões de relações (alterações, revogações, retificações, transposições);
  - o histórico de versões de cerca de 10 mil diplomas, com o texto numa data (`version-at`), e o mesmo histórico em git no ramo [`historico`](https://github.com/joaobarrosodev/leis-portugal/tree/historico): um ficheiro por artigo e um commit por versão, para `git blame` dizer que ato escreveu cada parágrafo;
  - mais de 2,6 mil diplomas que o DRE dá como alterados mas não consolida, consolidados aqui e marcados **sem valor oficial**.
- **Atualização diária** por GitHub Actions, a partir do DRE, do EUR-Lex, do TC e da CNPD.
- **Pronto para IA:**
  - um ficheiro Markdown por diploma, com os metadados em YAML e cada artigo num cabeçalho;
  - um índice de pesquisa por artigo (SQLite com FTS5) no [Hugging Face](https://huggingface.co/datasets/joaobarrosodev/leis-portugal-indice);
  - um [servidor MCP](mcp/README.md) para o ligar ao Claude ou ao Cursor;
  - um protótipo de perguntas medido com juízes às cegas ([`rag/README.md`](rag/README.md)).

### Começar em um minuto

**Na linha de comandos** (`grep -R` também serve, mas o [ripgrep](https://github.com/BurntSushi/ripgrep) é muito mais rápido no acervo inteiro):

```bash
rg -l -i "teletrabalho" data/portugal/leis/                                 # diplomas que falam de teletrabalho
rg -A3 "^###### Artigo 351.º" data/portugal/leis/2009/lei-7-2009.md         # um artigo do Código do Trabalho
rg -l -e "^legal_status: repealed" data/portugal/decretos-leis/2024/         # decretos-leis de 2024 já revogados
```

**Em Python**, com os metadados de cada ficheiro (precisa do `PyYAML`):

```python
import pathlib, yaml

for f in pathlib.Path("data/portugal/decretos-leis/2024").glob("*.md"):
    meta = yaml.safe_load(f.read_text(encoding="utf-8").split("---")[1])
    if meta["legal_status"] == "in_force":
        print(meta["id"], meta["title"], meta["publication_date"])
```

**Ligado a um LLM**, pelo servidor MCP: o índice vem do Hugging Face e não é preciso clonar o acervo. Os passos estão em [`mcp/README.md`](mcp/README.md).

```bash
claude mcp add leis-portugal -e RAG_INDICE=$HOME/leis-portugal-indice -- $PWD/.venv/bin/python $PWD/mcp/servidor.py
```

Para o RAG fora do MCP, use o id de cada diploma como identificador e o `legal_status` para não citar leis revogadas. A secção [Para pesquisa e aplicações de IA](#para-pesquisa-e-aplicações-de-ia) tem os pormenores.

> **Estado do projeto:** em desenvolvimento ativo. Os números exatos e atualizados estão sempre em [`reports/COBERTURA.md`](reports/COBERTURA.md) e [`reports/PROGRESSO.md`](reports/PROGRESSO.md), gerados a partir dos próprios dados.

### O que já existe (dezembro de 2026)

| | |
|---|---|
| Registos | ~554 mil: ~379 mil da legislação nacional (1.ª Série desde 1833, praticamente completa, e parte da 2.ª Série), ~32 mil regionais (Açores e Madeira, incluindo o catálogo do Jornal Oficial dos Açores) e ~143 mil atos da UE (incluindo 96 % dos que estão em vigor, e muitos que já não estão) |
| Texto | ~532 mil com texto pesquisável; ~7 mil só com o PDF oficial (sobretudo 1910–1959, digitalizações); ~15 mil só com metadados, porque a fonte não tem texto nem PDF. Cerca de 49 mil textos da 1.ª Série de 1910 a 1959 vêm de OCR automático e podem ter erros |
| Versões | ~10 mil diplomas e atos com o histórico de versões (`.versoes.json`) e consulta do texto numa data (`version-at`) |
| Texto em vigor consolidado pelo leis-portugal | mais de 2,6 mil diplomas que o DRE dá como alterados mas não consolida: alterações aplicadas por regras ou por um LLM e verificadas às cegas por outro modelo; marcados como **sem valor oficial** (ver [`consolidacao/`](consolidacao/README.md)) |
| Relações | ~1,65 milhões de relações registadas (alterações, revogações, retificações, citações, transposições), segundo a contagem em [`reports/COBERTURA.md`](reports/COBERTURA.md) |
| Decisões (fora da legislação) | 122.226 decisões da CNPD, todas as do histórico de 1994 a 2026 (114.331 autorizações anteriores ao RGPD), 99,7 % com texto (36.197 delas por OCR das digitalizações); das 310 sem texto, 308 não têm documento na própria CNPD (a ligação oficial devolve «não foi encontrado»); 29.392 acórdãos do Tribunal Constitucional, todos os de 1983 a 2026 que têm texto no site, e 5.320 decisões sumárias de 1998 a 2026; 8.966 normas julgadas tiradas da decisão dos de 1983 a 2026, com 371 declarações de inconstitucionalidade com força obrigatória geral, ligadas ao diploma (precisão medida às cegas: 90 % em 2016–2026, 78 % antes de 2016) |
| Total | Mais de 618 mil documentos, entre legislação e decisões, ligados por ~1,65 milhões de relações |
| Fontes operacionais | Diário da República Eletrónico (DRE), EUR-Lex/CELLAR, CNPD e Tribunal Constitucional |
| Atualização | Diária, por GitHub Actions |
| Exportação | Índice de relações (JSONL), SQLite e Parquet com os metadados (`leis-portugal export`) |
| Perguntas (protótipo) | Pesquisa por artigo com reranker e resposta só a partir dos artigos encontrados, com "não sei" quando não há base; medição com juízes às cegas em [`rag/README.md`](rag/README.md) |

### O que o protótipo de perguntas consegue hoje

Em palavras simples, medido em mais de mil perguntas em novembro de 2026:

- **Quando responde, acerta em cerca de 19 em cada 20 perguntas** (95%). Quando a pergunta indica a lei ou o artigo, acerta praticamente em todas.
- **Responde a mais de 8 em cada 10 perguntas.** Nas outras diz "não sei", em vez de inventar. Ao todo, cerca de 4 em cada 5 perguntas recebem uma resposta certa.
- **Mostra sempre de onde vem a resposta:** a lei, o artigo e a redação em vigor na data. Se a lei foi revogada, diz qual foi a lei que a revogou.
- **Não responde sobre leis que não existem:** recusou 78 de 80 perguntas deste tipo.

O que ainda não consegue (sem isto, os números enganam):

- **Não substitui um advogado.** As perguntas testadas são do tipo das perguntas frequentes ou sobre artigos concretos. Ainda não se mediu a análise de um caso, a interpretação da lei nem o uso da jurisprudência.
- **Ainda nenhum jurista reviu as respostas.** Foram julgadas às cegas por quatro juízes, mas os quatro são o mesmo modelo de IA.
- **Leis alteradas sem texto atualizado:** responde a menos de metade destas perguntas.
- **Perguntas que precisam de dois artigos** ficam sem resposta em cerca de 1 em cada 4.
- **É um protótipo:** as medições foram feitas com sessões do Claude, não com um serviço em produção.

Os números por tipo de pergunta estão em [Cobertura e progresso](#cobertura-e-progresso) e o pormenor em [`rag/README.md`](rag/README.md). Para divulgar o projeto, há textos prontos e a lista do que não se pode afirmar em [`COMUNICACAO.md`](COMUNICACAO.md).

**Para o experimentar no teu computador:** a aplicação para Mac e Windows, gratuita e com um passo a passo, descarrega-se em [joaobarrosodev.github.io/leis-portugal](https://joaobarrosodev.github.io/leis-portugal/) ([`app/`](app/README.md)). A partir do repositório, com a tua chave da IA (Claude, OpenAI ou Gemini): [`COMO-USAR.md`](COMO-USAR.md), ou a página no browser com `./perguntar --web`.

## Índice

- [Objetivos](#objetivos)
- [Princípios](#princípios)
- [Fontes oficiais](#fontes-oficiais)
- [Âmbito da coleção](#âmbito-da-coleção)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Formato dos documentos](#formato-dos-documentos)
- [Consultar a legislação](#consultar-a-legislação)
- [Usar os dados](#usar-os-dados)
- [Atualização automática](#atualização-automática)
- [Histórico e versões](#histórico-e-versões)
- [Cobertura e progresso](#cobertura-e-progresso)
- [Qualidade e validação](#qualidade-e-validação)
- [Desenvolvimento](#desenvolvimento)
- [Contribuir](#contribuir)
- [Limitações e utilização responsável](#limitações-e-utilização-responsável)
- [Licenciamento e reutilização dos dados](#licenciamento-e-reutilização-dos-dados)
- [Agradecimentos](#agradecimentos)

## Objetivos

O projeto procura construir, de forma incremental, uma coleção organizada de diplomas legais portugueses que seja:

- **Aberta:** acessível gratuitamente através do GitHub.
- **Estruturada:** organizada por tipo de diploma, data, número e outras propriedades relevantes.
- **Legível:** disponível em formatos simples, como Markdown, sem exigir software jurídico proprietário.
- **Rastreável:** cada documento deve identificar a respetiva fonte oficial.
- **Versionada:** o Git permite consultar as alterações registadas no próprio repositório.
- **Automatizável:** recolha, conversão, normalização e validação através de ferramentas reproduzíveis.
- **Auditável:** as lacunas conhecidas, os erros e o estado da cobertura devem ser documentados.
- **Preparada para integração:** os dados devem poder ser utilizados em motores de pesquisa, sistemas de análise documental e aplicações de IA.

A ambição é evoluir para uma base abrangente do ordenamento jurídico português, sem confundir o objetivo de cobertura total com aquilo que já foi efetivamente recolhido e validado.

## Princípios

### A fonte oficial é a referência

Cada documento deve incluir uma ligação para a sua publicação ou página oficial. Quando existam várias versões, devem distinguir-se o diploma original, as alterações posteriores e eventuais textos consolidados.

### Não confundir publicação com consolidação

A publicação oficial de um diploma e uma versão consolidada são representações diferentes.

Uma consolidação pode facilitar a leitura da redação resultante de alterações sucessivas, mas não deve ser apresentada como se fosse o diploma original. Sempre que possível, devem ser preservadas as referências necessárias para consultar ambas as versões.

Quando o DRE não consolida um diploma alterado, o `leis-portugal` pode produzir o texto em vigor. Esses registos têm `version.kind: consolidated` e o rótulo "Versão consolidada pelo leis-portugal, sem valor oficial", cada artigo alterado leva uma nota com o diploma que o alterou, e o `.versoes.json` guarda o original publicado ao lado da versão consolidada. Só entram depois de verificados às cegas por outro modelo; uma consolidação do próprio DRE, quando existir, substitui-os. O método e o que falha estão em [`consolidacao/README.md`](consolidacao/README.md).

### Não inventar cobertura

O repositório deve indicar explicitamente o que foi recolhido, o que está validado, o que falta e quais as limitações conhecidas. A existência de uma categoria na estrutura não significa que a respetiva coleção esteja completa.

### Automatizar com transparência

Os processos automáticos devem ser reproduzíveis, testáveis e respeitar as condições de acesso e reutilização das fontes. Erros de conversão não devem ser ocultados.

## Fontes oficiais

O projeto privilegia fontes primárias e páginas institucionais.

| Fonte | Utilização | Estado |
|---|---|---|
| [Diário da República Eletrónico](https://diariodarepublica.pt/) | Publicação oficial de diplomas, legislação consolidada e histórico de versões, análise jurídica (alterações, retificações) e descritores. | Operacional |
| Jornal Oficial dos Açores (catálogo guardado pelo DRE) | Legislação regional dos Açores, com a publicação no Jornal Oficial da Região. | Operacional, através do DRE |
| [EUR-Lex / CELLAR](https://eur-lex.europa.eu/) | Regulamentos, diretivas e decisões da UE, versões consolidadas, EuroVoc e relações. | Operacional |
| [Assembleia da República](https://www.parlamento.pt/) | Iniciativas legislativas (propostas e projetos de lei), com a tramitação, as votações e a ligação à lei publicada, a partir dos dados abertos (`data/parlamento/`, 13.756 iniciativas, fora do índice de pesquisa). | Recolhida a 1/12/2026; o Diário da Assembleia (debates) ainda não ([`reports/parlamento-e-anacom.md`](reports/parlamento-e-anacom.md)) |
| [Tribunal Constitucional](https://www.tribunalconstitucional.pt/) | Acórdãos de 1983 a 2026, numa coleção separada da legislação (`data/jurisprudencia/`), ligados ao DR quando lá publicados. | Operacional |
| [Supremo Tribunal de Justiça](https://www.stj.pt/) | Jurisprudência, numa coleção separada. | Planeada (por agora só os acórdãos publicados no DR) |
| [Supremo Tribunal Administrativo](https://www.stadministrativo.pt/) | Jurisprudência administrativa e fiscal. | Planeada (por agora só os acórdãos publicados no DR) |
| [Comissão Nacional de Proteção de Dados](https://www.cnpd.pt/) | Pareceres, deliberações, diretrizes, regulamentos, registos e autorizações (1994–2026), numa coleção separada (`data/entidades/`). | Operacional |
| [Comissão de Acesso aos Documentos Administrativos](https://www.cada.pt/) | 11.548 pareceres sobre acesso a documentos (1995–2026), em `data/entidades/cada/`, fora do índice de pesquisa. | Recolhida a 24/12/2026, sem atualização automática |
| [Comissão para a Igualdade no Trabalho e no Emprego](https://cite.gov.pt/) | A parte jurídica de 11.159 pareceres (1981–2026), em `data/entidades/cite/`, fora do índice de pesquisa. | Recolhida a 24/12/2026, sem atualização automática |
| [Conselho Consultivo da Procuradoria-Geral da República](https://www.ministeriopublico.pt/pareceres-pgr) | 4.691 pareceres sem texto integral (1941–2009): 3.576 com as conclusões e 1.115 só com descritores e legislação citada, em `data/entidades/pgr/`, fora do índice de pesquisa. | Recolhida a 24/12/2026, sem atualização automática |

O registo das fontes, com o mecanismo de acesso, o âmbito verificado, os limites e as condições de reutilização de cada uma, está em [`config/sources.yml`](config/sources.yml).

Esta lista identifica fontes de referência e possíveis áreas de integração; não constitui uma declaração de que todas as fontes já estão ligadas aos processos automáticos.

Cada integração deve documentar:

- A entidade responsável pela fonte.
- O endereço e o mecanismo de acesso utilizados.
- Os tipos de documentos disponíveis.
- O período temporal abrangido.
- A data da última recolha bem-sucedida.
- As condições de acesso e reutilização aplicáveis.
- As limitações técnicas ou documentais conhecidas.

O acesso público a uma página não implica, por si só, que todos os seus conteúdos possam ser recolhidos ou redistribuídos sem restrições.

## Âmbito da coleção

A estrutura foi pensada para crescer por etapas.

### 1. Legislação nacional

- Constituição da República Portuguesa.
- Leis constitucionais e leis de revisão constitucional.
- Leis e leis orgânicas.
- Decretos-leis.
- Decretos regulamentares.
- Decretos e outros atos normativos publicados oficialmente.
- Resoluções, portarias, despachos e regulamentos, de acordo com a sua natureza e o âmbito definido.
- Diplomas de aprovação, alteração, suspensão, revogação ou republicação de outros atos.

A classificação deve respeitar a designação oficial e a natureza jurídica de cada instrumento.

### 2. Direito da União Europeia

- Regulamentos.
- Diretivas.
- Decisões.
- Tratados e outros atos relevantes.
- Referências à transposição nacional, quando verificáveis.

Os atos europeus devem manter os seus identificadores próprios, como o número CELEX, quando disponível, e a ligação ao EUR-Lex.

### 3. Legislação regional e local

Estão integrados os diplomas das Regiões Autónomas publicados no Diário da República (decretos legislativos regionais, decretos regulamentares regionais, resoluções das assembleias legislativas…) e o catálogo do Jornal Oficial dos Açores que o DRE guarda (resoluções, portarias, despachos normativos… do Governo Regional), com a referência à publicação no Jornal Oficial da Região. O Jornal Oficial da Madeira e os atos municipais ainda não estão integrados.

Esta coleção exige atenção especial às diferenças entre entidades emissoras, séries de publicação, nomenclaturas e sistemas documentais.

### 4. Regulamentação e atos de entidades públicas

Poderão ser incluídos atos regulamentares de entidades administrativas e reguladoras, desde que identificados separadamente da legislação parlamentar e governamental.

### 5. Jurisprudência e materiais complementares

Decisões judiciais, acórdãos, jurisprudência uniformizada, orientações administrativas, trabalhos preparatórios e documentos explicativos não devem ser confundidos com diplomas legislativos.

Se forem integrados, devem ter diretórios, metadados e regras de validação próprios.

## Estrutura do repositório

```text
leis-portugal/
├── config/
│   ├── sources.yml            # registo das fontes, estado e condições de reutilização
│   └── document_types.yml     # tipos canónicos de diploma, grafias alternativas e pastas
├── schemas/                   # JSON Schema dos registos e das fontes
├── data/
│   ├── portugal/              # legislação nacional (1.ª Série do DR)
│   │   ├── leis/<ano>/lei-29-2026.md
│   │   ├── decretos-leis/<ano>/decreto-lei-140-2009.md
│   │   ├── portarias/ … declaracoes-retificacao/ … (um diretório por tipo)
│   │   └── serie-ii/          # documentos da 2.ª Série, que têm numeração própria
│   ├── regional/
│   │   ├── acores/            # legislação regional publicada no DR e catálogo do Jornal Oficial dos Açores
│   │   └── madeira/
│   └── european_union/        # regulamentos, diretivas e decisões (EUR-Lex), mesma informação que os diplomas portugueses
│       ├── regulations/<ano>/regulamento-ue-2016-679.md
│       ├── directives/<ano>/diretiva-ue-2022-2555.md
│       └── decisions/<ano>/decisao-ue-2019-1234.md
│   ├── entidades/             # decisões de entidades administrativas, separadas da legislação
│   │   ├── cada/<ano>/parecer-391-2016.md           # pareceres da CADA
│   │   ├── cite/<ano>/parecer-12-2020.md            # parte jurídica dos pareceres da CITE
│   │   ├── pgr/pareceres/<ano>/parecer-117-1959-4270.md  # conclusões e descritores dos pareceres da PGR
│   │   └── cnpd/pareceres/<ano>/parecer-72-2025.md   # e deliberacoes/, diretrizes/, regulamentos/, registos/, autorizacoes/
│   └── jurisprudencia/        # acórdãos recolhidos nos sites dos tribunais, separados da legislação
│       └── tribunal-constitucional/<ano>/acordao-tc-500-2024.md
├── consolidacao/              # texto em vigor dos diplomas alterados que o DRE não consolida
├── rag/                       # protótipo de perguntas: índice por artigo, pesquisa, resposta e medição
├── avaliacao/                 # perguntas de avaliação do protótipo (as privadas ficam fora do git)
├── reports/                   # cobertura, progresso e falhas, gerados a partir de data/
├── exports/                   # gerado por `leis-portugal export` (fora do git)
├── scripts/                   # atualização diária
├── src/leis_portugal/         # recolha, conversão, validação, ligações, exportação e relatórios
└── tests/
```

Cada diploma é um ficheiro `data/<âmbito>/<tipo>/<ano de publicação>/<tipo>-<número>.md`. Quando dois diplomas distintos teriam o mesmo nome (por exemplo, numerações repetidas em diplomas antigos), o segundo recebe o id do DRE como sufixo. Os diplomas com histórico de versões têm ao lado um `<diploma>.versoes.json` (e, nos históricos acima de 50 MB, a pasta `<diploma>.versoes/` com os blocos de fragmentos).

## Arquitetura

O código em `src/leis_portugal/` está organizado em camadas, e cada camada só depende das que estão abaixo dela:

```text
cli/             comandos: lê argumentos, chama um serviço, imprime o resultado
services/        casos de uso: recolher (DRE, EUR-Lex, histórico consolidado, em falta, referidos), cobertura pelos sitemaps,
                 ligar e resolver referências, exportar, validar, relatar
sources/         uma pasta por fonte, separando transporte (client.py) e conversão para o modelo (mapper.py)
  dre/           cliente OutSystems, sitemaps, mapeamento (DR e catálogo dos Açores), HTML -> Markdown, consolidados
  eurlex/        cliente CELLAR (SPARQL), mapeamento, XHTML -> Markdown
  cnpd.py        histórico de decisões da CNPD (listagens HTML e PDF), com o texto extraído do PDF (pdftext.py)
  tc.py          listagens anuais e páginas HTML dos acórdãos do Tribunal Constitucional
infrastructure/  HTTP comum (espera e novas tentativas), Markdown/YAML, esquemas, configuração e o repositório `Acervo`
domain/          modelo tipado `LegalRecord`, formato do histórico de versões, identificadores, tipos de diploma,
                 relações e resolução de referências (ELI, numeração); sem rede nem ficheiros
```

- **`LegalRecord`** é o modelo de um registo. `from_dict`/`to_dict` fazem a ida e volta exata do front matter, por isso o formato em disco é estável.
- **`Acervo`** é o único sítio que lê e escreve em `data/`. Trata dos caminhos, do índice id → ficheiro, da validação, das colisões, da precedência entre fontes (consolidado > publicado; DRE > importação), da preservação de datas e dos ficheiros de versões.
- **As fontes** devolvem um `SourceDocument` (registo + texto + bytes oficiais) e não escrevem nada. Os serviços decidem como gravar através de uma `SavePolicy`.
- **Erros:** os erros esperados (`LeisPortugalError`: fonte, armazenamento, registo inválido) são registados por documento e a recolha continua; qualquer outro erro é um bug e interrompe a execução.

## Formato dos documentos

Cada ficheiro é Markdown com metadados YAML, validados por [`schemas/legal_document.schema.json`](schemas/legal_document.schema.json). Exemplo (resumido) de um registo real:

```yaml
---
schema_version: '1.0'
id: pt:dre:494543:por
title: Decreto-Lei n.º 140/2009
summary: Estabelece o regime jurídico dos estudos, projectos, relatórios, obras ou intervenções sobre bens culturais…
jurisdiction: portugal
territory: null
document_type: decreto-lei
document_type_label: Decreto-Lei
issuing_authority: [Ministério da Cultura]
official_number: 140/2009
publication_date: '2009-06-15'
publication:
  gazette: Diário da República
  reference: Diário da República n.º 113/2009, Série I de 2009-06-15
  pages: 3653 - 3659
  pdf_url: https://files.diariodarepublica.pt/1s/2009/06/11300/0365303659.pdf
legal_status: in_force
version: {kind: consolidated, consolidation_date: '2024-11-22'}
identifiers:
  eli: https://data.dre.pt/eli/dec-lei/140/2009/p/cons/20241122/pt/html
  dre: '494543'
  dre_path: /dr/detalhe/decreto-lei/140-2009-494543
source: {id: dre, official_url: https://diariodarepublica.pt/dr/detalhe/decreto-lei/140-2009-494543}
subjects: [Património Cultural, Vistoria]
relationships:
- type: amended_by
  target: pt:dre:897548401:por
  label: Alterados a partir de 23 de novembro de 2024 os artigos 17.º, 18.º, … pelo(a) Decreto-Lei n.º 90/2024 …
  date: '2024-11-22'
- type: cites
  target: pt:dre:629790:por
  source: http://data.dre.pt/eli/lei/107/2001/09/08/p/dre
article_structure: {article_count: 43, section_count: 6}
---

# Decreto-Lei n.º 140/2009

###### Artigo 1.º — Objecto e âmbito de aplicação
```

### Regras para os metadados

- `id`: `pt:dre:<id DRE>:por` para diplomas portugueses e `eu:celex:<CELEX>:por` para atos da UE, ambos estáveis entre versões.
- `document_type`: vocabulário controlado em `config/document_types.yml`; as grafias do DRE, incluindo as antigas (`declaracao-rectificacao`, `…-extracto`, …), são normalizadas.
- `jurisdiction` e `territory`: `regional` com `acores`/`madeira` para legislação das regiões autónomas.
- `publication`: jornal oficial, número, série, suplemento, páginas e PDF oficial.
- `version.kind`: `original` (texto publicado) ou `consolidated` (consolidação do DRE, com `consolidation_date`).
- `relationships`: `amended_by`/`amends`, `repealed_by`/`repeals`, `corrected_by`/`corrects`, `cites`/`cited_by`, `transposes`/`transposed_by` (diretivas da UE transpostas por diplomas portugueses) e `interpreted_by` (acórdãos do TJUE sobre um ato da UE). O alvo pode ser:
  - um id do acervo (`pt:dre:<id>:por`, `eu:celex:<CELEX>:por`);
  - `celex:<CELEX>` para atos da UE (presentes ou não no acervo);
  - uma referência por número (`pt:numero:decreto-lei:40-A/2026`), quando a fonte só descreve a relação em texto;
  - um ELI (`eli:…`) de um documento que o acervo ainda não tem. Os ELI de documentos presentes são resolvidos pelo `leis-portugal link` para o id, com o URL original em `source`.

  O índice de relações (`leis-portugal export`) acrescenta a cada relação o id resolvido (`target_id`).
- `notes`: avisos sobre o registo. "Fonte sem texto: …" indica que a fonte oficial não publica o texto (o registo tem só os metadados, ou mantém o texto que já tinha).
- `source`, `provenance` e `integrity`: a fonte oficial (DRE ou EUR-Lex), quando e como foi obtido, e o SHA-256 dos bytes recebidos (`official_source_content_bytes`). Sem texto na fonte, o SHA-256 identifica a resposta de metadados.

Não se inferem datas, estados de vigência, revogações ou outros efeitos jurídicos apenas a partir do título ou da existência de alterações posteriores.

### Identificação das versões

Quando uma fonte disponibilizar mais do que uma representação do mesmo diploma, estas devem ser distinguidas explicitamente.

Exemplos de categorias documentais:

- `original`: texto do ato publicado originalmente.
- `consolidado`: texto consolidado disponibilizado por uma fonte.
- `alteracao`: ato que modifica outro diploma.
- `historico`: versão associada a um momento temporal específico.

Uma versão consolidada não deve substituir silenciosamente o original. Sempre que possível, devem existir referências cruzadas entre o diploma de origem, os atos modificativos e a versão consolidada.

## Consultar a legislação

### No GitHub

É possível navegar pelos diretórios, abrir ficheiros Markdown e utilizar a pesquisa do GitHub para localizar diplomas por título, número, identificador ou expressões do texto.

A qualidade dos resultados depende da cobertura do acervo e da forma como os documentos foram normalizados.

### Clonar o repositório

```bash
git clone https://github.com/joaobarrosodev/leis-portugal.git
cd leis-portugal
```

Substitua `joaobarrosodev` pelo nome de utilizador ou organização que aloja o projeto.

### Pesquisar localmente

Depois de clonar o repositório, pode pesquisar o conteúdo com ferramentas habituais.

Com `grep`:

```bash
grep -Rli --include="*.md" "proteção de dados" data/portugal/leis/
```

Com `find`:

```bash
find data/portugal/decretos-leis/2024 -type f -name "*.md"
```

## Usar os dados

### Em Markdown

Cada registo é um ficheiro autónomo: os metadados no front matter YAML e o texto em Markdown, com os artigos em cabeçalhos `###### Artigo N.º — Epígrafe`. Para dividir o texto por artigo (por exemplo, para pesquisa semântica), basta cortar nesses cabeçalhos.

### Tabelas e índice de relações

`leis-portugal export` gera em `exports/` o SQLite e o Parquet com os metadados de todos os registos e as relações (ver [Exportação para pesquisa](#exportação-para-pesquisa)). Exemplos:

```bash
sqlite3 exports/leis-portugal.sqlite "SELECT id, title FROM documentos WHERE document_type = 'lei' AND publication_date >= '2026-01-01' AND text_quality = 'texto'"
```

```python
import duckdb

duckdb.sql("""
    SELECT d.title, r.type, r.date
    FROM 'exports/relacoes.parquet' r JOIN 'exports/documentos.parquet' d ON d.id = r.source_id
    WHERE r.target_id = 'eu:celex:32016R0679:por'
""").show()
```

### Para pesquisa e aplicações de IA

Os metadados de cada ficheiro estão no cabeçalho YAML (esquema em [`schemas/`](schemas/)). Os nomes mais pedidos para filtrar numa base vetorial:

| Para | Campo | Notas |
|---|---|---|
| Título | `title` | «Lei n.º 7/2009» |
| Tipo de diploma | `document_type` | `lei`, `decreto-lei`, `portaria`, `regulation`… |
| Número | `official_number` | «7/2009» |
| Data de publicação | `publication_date` | AAAA-MM-DD |
| Entrada em vigor | `entry_into_force.date` | Com a regra (`entry_into_force.rule`) e o artigo de onde foi lida, quando há |
| Estado | `legal_status` | `in_force`, `partially_in_force`, `not_in_force`, `repealed` ou `unknown`. O fundamento está em `legal_status_basis`, e `inferred: true` quando não vem do DRE |
| Ligação oficial | `official_url` (e `publication.pdf_url`) | Diário da República, EUR-Lex |
| ELI | `identifiers.eli` | Só quando o DRE ou o EUR-Lex o atribuem; o CELEX em `identifiers.celex` |
| Versão | `version`, `version_history` | Consolidada, original ou consolidada pelo leis-portugal |

- **O `legal_status` é `unknown` em cerca de 213 mil dos 554 mil registos** (sobretudo diplomas antigos e da 2.ª Série), porque a fonte não diz se estão em vigor. Num RAG, trate `unknown` como «verificar», e não como «em vigor».
- **O ELI existe em cerca de 92 mil dos 406 mil registos portugueses.** O DRE não o atribui aos diplomas antigos.
- **Índice mestre leve:** `leis-portugal export` gera `exports/catalogo.jsonl.gz`, com cerca de 12 MB para o acervo inteiro. Tem uma linha por registo, com o id, o título, o tipo, o número, a data, o estado, a qualidade do texto, o ELI, a ligação oficial e o caminho do ficheiro. Serve para filtrar e descarregar só os ficheiros que interessam, com `git sparse-checkout` ou pelo URL `raw` de cada caminho. O workflow [`exportacao.yml`](.github/workflows/exportacao.yml) publica-o num GitHub Release, junto com o SQLite e o Parquet, quando é corrido à mão.
- Filtre por `text_quality = 'texto'` para indexar só documentos com texto (os restantes têm só o PDF oficial ou só os metadados).
- Use o id (`pt:dre:…`, `eu:celex:…`) como identificador estável e a ligação `official_url` como citação.
- Use `relacoes` para seguir alterações, revogações e transposições a partir de um resultado.
- Para o texto em vigor numa data, use `leis-portugal version-at <id> --date AAAA-MM-DD` nos diplomas com histórico de versões.
- Confirme sempre o texto na fonte oficial antes de o usar num contexto jurídico (ver [Limitações](#limitações-e-utilização-responsável)).

## Atualização automática

A atualização do acervo deve ser assegurada por processos automatizados, com execução controlada e resultados auditáveis.

O fluxo de trabalho previsto é:

1. Consultar as fontes autorizadas e os respetivos índices.
2. Identificar documentos novos ou alterados.
3. Recolher o conteúdo e os metadados disponíveis.
4. Preservar a ligação à origem e, quando permitido, uma referência ao documento original.
5. Converter o conteúdo para o formato definido pelo projeto.
6. Normalizar os metadados e a organização dos ficheiros.
7. Validar a estrutura, os identificadores e a integridade dos documentos.
8. Produzir relatórios de recolha, alterações, falhas e cobertura.
9. Registar as alterações no Git após as verificações aplicáveis.

### GitHub Actions

O workflow [`.github/workflows/atualizacao-diaria.yml`](.github/workflows/atualizacao-diaria.yml) está agendado para as 01:23 UTC de todos os dias (o GitHub arranca as execuções agendadas com horas de atraso) e executa [`scripts/atualizacao_diaria.sh`](scripts/atualizacao_diaria.sh) para o dia anterior (hora de Lisboa):

1. `leis-portugal collect dre` — diplomas da 1.ª Série do Diário da República.
2. `leis-portugal collect eurlex` — regulamentos, diretivas e decisões publicados no Jornal Oficial da UE.
3. `leis-portugal collect tc` e `leis-portugal collect cnpd` — acórdãos do Tribunal Constitucional e decisões da CNPD que ainda não estão no acervo. Estes sites não se pesquisam por data: a listagem do ano anterior e do atual é relida e só o que é novo é descarregado (cerca de 45 s e 30 s). Os PDF digitalizados da CNPD ficam sem texto até haver OCR (`collect cnpd --without-text`, num Mac).
4. `leis-portugal link` — ligações entre os diplomas portugueses e os atos da UE, e referências por ELI resolvidas para ids do acervo.
5. `leis-portugal versoes-futuras` — nos consolidados do DRE com uma versão futura cuja data de entrada em vigor já chegou, o `.md` passa a mostrar essa versão, a partir do histórico, sem nova recolha.
6. `leis-portugal validate` — se a validação falhar, nada é publicado.
7. `leis-portugal reports` — cobertura e progresso.

As listas de falhas do TC e da CNPD (`reports/tc_failures.jsonl`, `reports/cnpd_failures.jsonl`) acumulam entre recolhas: uma recolha de dois anos só substitui as entradas desses anos, e uma página que volta a falhar mantém a nota que lhe foi acrescentada. Uma entrada com `nota` é uma lacuna da fonte já conferida à mão, como uma página do Tribunal sem texto ou uma ficha que o DRE devolve vazia (`reports/dre_missing_failures.jsonl`): a recolha volta a tentar o documento todos os dias, mas a falha já não dá código de saída 1. Uma falha nova fica sem nota, e a execução fica a vermelho até alguém a conferir. As falhas de acesso do TC e da CNPD levam `desde`, o primeiro dia seguido em que a fonte não respondeu.

As alterações são publicadas no `main` num commit "Atualização diária: DRE, EUR-Lex, TC e CNPD de AAAA-MM-DD" feito por `github-actions[bot]`. Se uma das recolhas tiver uma falha a tratar (por exemplo, depois de um deploy do DRE), o que foi recolhido e validado é publicado na mesma e a execução fica marcada como falhada. Não são falhas a tratar as lacunas da fonte já conferidas, nem o site do Tribunal Constitucional a recusar a ligação aos servidores do GitHub (8 das 17 execuções de 13 a 29/11/2026, no máximo 3 dias seguidos): com `collect tc --access-grace 7`, a recusa fica como aviso na execução e só passa a falha ao 8.º dia seguido. A recolha seguinte traz o que ficou por recolher.

Para recuperar dias em falta, execute o workflow manualmente em *Actions → Atualização diária → Run workflow* com as datas `from` e `to`. Localmente:

```bash
scripts/atualizacao_diaria.sh 2026-10-01 2026-10-22
```

Um dia falhado já não fica perdido: por omissão, a recolha vai do dia a seguir ao último recolhido (`reports/atualizacao_ultimo_dia.txt`) até ontem, no máximo 14 dias, e esse registo só avança se o DRE correr sem falhas e a validação passar ([`scripts/atualizacao_intervalo.py`](scripts/atualizacao_intervalo.py)). Nos atos da UE, cada execução relê também a lista dos 30 dias anteriores e recolhe o que falta (`collect eurlex --reread-days 30 --source-grace 7`), porque a fonte lista atos que ainda não entrega e às vezes responde com a lista incompleta. Os que falham ficam em `reports/eurlex_dates_failures.jsonl`, com o primeiro dia (`desde`), e são pedidos todos os dias: nos primeiros 7 dias são um aviso, depois põem a execução a vermelho. A legislação consolidada do DRE tem a sua própria recolha semanal, ao domingo às 03:41 UTC ([`.github/workflows/consolidados-semanais.yml`](.github/workflows/consolidados-semanais.yml), com [`scripts/consolidados_semanais.sh`](scripts/consolidados_semanais.sh)): recolhe os diplomas cuja data no sitemap mudou (`--stale`) e, em rotação, os 300 recolhidos há mais tempo (`--oldest`), com a Constituição e os códigos de [`config/consolidados-prioritarios.txt`](config/consolidados-prioritarios.txt) à frente quando a última recolha tem mais de 7 dias. Limitações que ficam: a rotação semanal leva meses a dar a volta aos 8 mil consolidados. `collect dre --missing` (sitemaps do DRE) cobre os diplomas em falta quando executado.

## Histórico e versões

O Git é utilizado para registar as alterações aos ficheiros e aos processos de recolha.

Este histórico pode ajudar a identificar:

- Quando foi introduzido ou modificado um ficheiro.
- Que alterações textuais foram registadas.
- Quando foi corrigido um erro de conversão.
- Que alterações foram efetuadas aos metadados.
- Que alterações resultaram de uma nova recolha.

O histórico do repositório não deve ser interpretado automaticamente como um registo jurídico completo da vigência de cada diploma. A data de um commit é a data do registo da alteração no Git, não necessariamente a data de publicação, entrada em vigor ou produção de efeitos jurídicos.

Sempre que possível, o projeto deve manter as datas e referências oficiais separadas das datas de recolha e de versionamento.

## Cobertura e progresso

A cobertura é medida a partir dos próprios dados por `leis-portugal reports`, sem estimativas:

- [`reports/COBERTURA.md`](reports/COBERTURA.md): documentos por jurisdição, região, tipo, ano, estado de vigência, versão e qualidade do texto; relações por tipo; cobertura face aos sitemaps do DRE (o que o DRE lista, o que o acervo tem, o que falta); falhas de recolha por motivo; lacunas conhecidas.
- [`reports/PROGRESSO.md`](reports/PROGRESSO.md): estado de cada componente e fonte, e próximos passos.
- `reports/*_failures.jsonl`: um documento por linha que não foi possível recolher, com o motivo (`sem_texto_na_fonte`, `erro_de_acesso`, `metadados_em_falta`…). "A fonte não tem o texto" não é um erro: o documento existe, mas a fonte não publica o texto (em formato eletrónico ou em português).

### Cobertura em percentagem (12 de novembro de 2026, 2h)

**Legislação portuguesa.** Os sitemaps do DRE não listam tudo o que o Diário da República publicou (visto a 23/12/2026), por isso não servem de total. A cobertura mede-se numa amostra: os atos que o próprio Diário lista em dias ao acaso, procurados no acervo.

| O quê | Amostra | Atos na amostra | No acervo |
|---|---|--:|--:|
| 1.ª Série, tipos principais: leis, decretos-leis, portarias, decretos, resoluções… (39 tipos) | 96 dias, de 1911 a 2026 | 623 | 623 |
| 2.ª Série, os mesmos tipos | 121 números, de 1980 a 2026 | 437 | 317 |
| das quais, portarias | | 230 | 175 |
| das quais, declarações de retificação | | 190 | 125 |

Na 1.ª Série não faltava nenhum. São dias inteiros e não atos soltos, e a amostra não cobre os anos antes de 1911: não prova que não falte nada. Na 2.ª Série, as portarias em falta são quase todas de 2015 a 2019 (faltam 47 de 49).

Face aos sitemaps, o acervo tinha 268.444 dos 268.476 documentos listados nos tipos principais (27/10/2026, `collect dre --missing`, em `reports/dre_sitemap_coverage.json`) e 116.876 dos 810.091 listados nos dez tipos sobretudo da 2.ª Série. A segunda conta está muito abaixo do que falta: na amostra, os sitemaps listam cerca de 1 em cada 14 avisos de 2000 a 2019 (ver [`reports/serie-ii-por-recolher.md`](reports/serie-ii-por-recolher.md)). O total da 2.ª Série está a ser contado, número a número. De 2015 a 2021 já está: em 1.827 dias úteis, faltam 5.428 das 5.477 portarias, 7.291 das 7.299 declarações de retificação e cerca de 230 mil avisos e despachos.

Desde 13/11/2026 o acervo tem quase todos os regulamentos, editais, deliberações, declarações e acordos coletivos de trabalho que os sitemaps listam (109.596 de 109.603). Na amostra dos números do Diário estavam os 135 regulamentos, as 42 declarações e os 4 acordos, mas só 200 de 208 editais e 178 de 255 deliberações. Dos despachos e avisos, só há os que um diploma do acervo cita ou altera, e os regulamentos que os municípios de Ourém, Pombal e Vila de Rei publicam como avisos: 107 dos 177 atos destes três municípios encontrados na pesquisa do DR não estavam nos sitemaps.

**Regras gerais na 2.ª Série.** Amostras de 100 documentos ao acaso por tipo, lidas e classificadas à mão (13/11/2026):

| Tipo | No acervo | Regras gerais | Projetos em consulta pública | Atos concretos | Outros |
|---|--:|--:|--:|--:|--:|
| Regulamentos | 18.839 | 90 (15 de organização interna) | 7 | 1 | 2 sem texto |
| Acordos coletivos de trabalho | 2.142 | 86 (29 só em PDF) | 0 | 0 | 14 sem texto |
| Editais | 39.377 | 16 | 10 | 62 | 10 informativos, 2 sem texto |
| Declarações | 25.754 | 6 | 0 | 54 | 34 retificações, 4 informativos, 2 sem texto |
| Deliberações | 23.484 | 3 (2 de organização interna) | 0 | 95 | 2 sem texto |

Regras gerais: regulamentos municipais (taxas, águas, cemitérios, apoios sociais), regulamentos de universidades, ordens profissionais e reguladores, e as normas de trabalho dos acordos coletivos de empregador público. Atos concretos: concursos e pessoal, suspensões de inscrição na Ordem dos Advogados, alterações de autorizações de medicamentos, delegações de competências. Os acordos só em PDF vêm da base de regulamentação do trabalho do DRE, sem sumário nem emissor. Numa amostra de 50 documentos com texto e PDF por tipo, conferidos contra o PDF oficial, não houve texto cortado nem trocado; faltam tabelas que o DRE só dá como imagem ("ver documento original", 0 a 5 em 50 por tipo). Estes cinco tipos ficam fora do índice do RAG por omissão ([`rag/README.md`](rag/README.md), `--com-serie-ii`).

**Texto pesquisável** (export de 12/11/2026):

| | Com texto | Só o PDF oficial | Só metadados |
|---|--:|--:|--:|
| Nacionais | 73 % | 25 % | 2 % |
| Regionais | 37 % | 0 % | 63 % |

Os PDF são sobretudo digitalizações de 1910 a 1959, sem texto que se possa pesquisar. Nos regionais, os metadados vêm quase todos do catálogo do Jornal Oficial dos Açores.

**Texto em vigor dos diplomas alterados.** Dos 25.498 diplomas em vigor alterados que o DRE não consolida, cerca de 18 mil não precisam de consolidação, segundo a triagem: o diploma que os altera não muda o texto, e o original é o texto em vigor. A triagem falha em alguns: numa verificação às cegas, 11 de 80 alteravam mesmo o texto, por isso o RAG mantém o aviso de texto original em todos. Dos cerca de 6.200 com alterações ao texto, **2.739 (cerca de 44 %)** têm o texto em vigor consolidado pelo leis-portugal, sem valor oficial (ver [`consolidacao/`](consolidacao/README.md)). Quando um alterador traz os quadros só em imagem, o texto deles tira-se do PDF do DR pelas coordenadas e é conferido contra a página por um verificador independente. Só se faz em PDFs de 1997 em diante, que têm camada de texto, e até agora entraram assim 26 diplomas. Em 40 % dos registos nacionais (108.806) o DRE não indica se estão em vigor: numa amostra de 25 diplomas da 1.ª Série posteriores a 2000, o campo de vigência do DRE vinha vazio em todos. Metade são anteriores a 1960 e só em PDF; uns 13 mil são declarações de retificação, que seguem o diploma retificado; os outros ficam desconhecidos, porque só uma revogação total provada fixa o estado (342 diplomas, `reports/estrutura.md`). O sistema de perguntas avisa quando a vigência é desconhecida. No sentido contrário, 729 diplomas que o DRE dá em vigor têm uma revogação total lida na norma revogatória de outro diploma do acervo. A leitura confirma agora se a ligação do DRE aponta para o diploma certo (número, data citada, entidade e série) e procura ressalvas noutros artigos. Numa verificação às cegas de 150 casos novos, auditada, o melhor segmento (identidade confirmada, sem sinais contra; 507 provas) acertou em 89 de 95 (93,6 %, intervalo de 87 % a 97 %). Os outros acertaram em 76 % e 61 %. Os erros que ficam: outro diploma com o mesmo número e uma data próxima, ressalvas para situações em curso e revogações diferidas. Abaixo de 98 %, o estado do DRE não se substitui por esta prova. Só os 205 casos verificados ficam revogados, por prova manual (`reports/vigencia-manual.jsonl`, `reports/vigencia-texto-contra-dre.jsonl`).

**Direito da União Europeia, face ao CELLAR.** A lista dos atos em vigor é a do CELLAR de 16/11/2026: regulamentos, diretivas e decisões com CELEX `3AAAA[RLD]NNNN` e `resource_legal_in-force` verdadeiro.

| Atos da UE em vigor | Com versão portuguesa oficial | Em tradução não oficial | Na UE | % no repositório |
|---|--:|--:|--:|--:|
| Regulamentos | 16.242 | 85 | 16.327 | **100 %** |
| Diretivas | 1.284 | 22 | 1.306 | **100 %** |
| Decisões | 15.443 | 1.137 | 16.580 | **100 %** |
| **Total** | **32.969** | **1.244** | **34.213** | **100 %** |

Com versão portuguesa oficial há 32.969 (96,4 %). Os **1.244 que o EUR-Lex não tem em português** estão no repositório numa **tradução não oficial para português europeu** (1.218 a 14/11/2026 e 26 a 16/11/2026), feita a partir do texto em inglês (1.162), em francês (80), em irlandês (1, a Decisão 2015/1890, só publicada nessa língua) ou em italiano (1, o Regulamento 3481/80, cujo texto em inglês no CELLAR é o de outro regulamento). Quase todos (1.239) são anteriores a 1986, o ano da adesão de Portugal, e dirigidos a outros Estados ou a empresas concretas (auxílios de Estado, isenção de direitos para aparelhos científicos, processos de concorrência, estruturas agrícolas de outras regiões). Dos 5 posteriores, 4 são decisões do BCE sobre sistemas de pagamento, só em inglês, e o outro é a Decisão 2006/1004/CE do Conselho, cuja expressão portuguesa no CELLAR não tem ficheiros. O EUR-Lex conta-os em vigor porque nunca foram revogados.

Fora da tabela, há mais 15.305 atos que já não vigoram, ou cuja vigência não se conhece, e que o EUR-Lex não tem em português. Entraram a 29/12/2026 também em tradução não oficial, feita a partir do inglês ou do francês e marcada da mesma forma ([relatório](reports/eurlex-fora-de-vigor.md)).

Cada tradução está marcada no próprio registo: `version.kind: translation`, o rótulo «Tradução não oficial para português europeu do texto em inglês (EUR-Lex); sem valor jurídico», uma nota «Traduzido do texto em inglês publicado no EUR-Lex: <ligação ao ato em inglês>», a ligação ao original autêntico no topo do texto, e quem traduziu e quando. Se o EUR-Lex vier a publicar a versão portuguesa oficial, a recolha normal substitui a tradução (`collect eurlex-sem-pt` prepara os originais; `collect eurlex-traducao` grava as traduções). A tradução foi feita por subagentes do Claude (`claude-sonnet`), por lotes, com regras da terminologia do Jornal Oficial em português (`Considerando que`, `ADOTOU A PRESENTE DECISÃO`, `Estado-Membro`, `Regulamento (CEE) n.º`). Medição às cegas: outro modelo comparou 40 das 1.218 traduções de 14/11, escolhidas ao acaso, com o original, frase a frase. **37 de 40 sem nenhum erro grave**; os 3 erros graves (uma qualificação acrescentada, uma palavra omitida, um número com o separador trocado) foram corrigidos; houve 39 reparos menores de terminologia ou estilo em 40 atos («Decreto Real» por «Decreto Régio», «vidro fundido» por «vidro vazado»). As 26 de 16/11 foram todas verificadas da mesma forma (nos três atos grandes, as partes principais e amostras dos anexos): 2 erros graves em 25 atos (uma referência a «n.º 1, ponto 2» trocada, e «pessoal itinerante» omitido), corrigidos antes de gravar; o 26.º foi traduzido de novo do italiano depois de a verificação mostrar que o texto inglês era de outro ato. Pormenores em [`reports/eurlex_em_vigor_30.md`](reports/eurlex_em_vigor_30.md). Só o texto original faz fé.

Os 4 atos cujo número oficial coincide com o de outro já gravado (decisões do BCE a que o CELLAR dá o ano do CELEX com o número do JO, por exemplo) ficam num caminho com o CELEX no nome, por exemplo `decisions/2014/decisao-ue-2014-541-32014d0034.md`. Contando os que já não estão em vigor, o repositório tem cerca de 143 mil atos da UE.

**Decisões fora da legislação** (CNPD conferida a 30/11/2026; coleções separadas em `data/entidades/` e `data/jurisprudencia/`, que não entram nos números acima):

| CNPD, por tipo | No site | No repositório | Com texto |
|---|--:|--:|--:|
| Pareceres | 1.801 | 1.801 | 1.796 (99,7 %) |
| Deliberações | 883 | 883 | 882 (99,9 %) |
| Registos (anteriores ao RGPD) | 5.202 | 5.202 | 5.195 (99,9 %) |
| Diretrizes e regulamentos | 9 | 9 | 9 |
| Autorizações (anteriores ao RGPD) | 114.331 | 114.331 | 114.034 (99,7 %) |
| **Total** | **122.226** | **122.226** | **121.916 (99,7 %)** |

O texto de 36.197 decisões digitalizadas foi obtido por OCR do macOS (Vision) em 15/11/2026, com a nota «Texto obtido por OCR … pode ter erros de reconhecimento» em cada registo; numa amostra lida à mão o texto sai certo, com os cabeçalhos das páginas pelo meio. Das 310 que continuam sem texto, 308 não têm documento na fonte: a ligação oficial da CNPD devolve a página «não foi encontrado» em vez do PDF, e o registo di-lo («Documento em falta na fonte»). Só a CNPD as pode repor. As outras 2 são PDF em branco ou só com o cabeçalho (o registo 690/2009 e a autorização 204/2008). A autorização 9961/2011 é um documento Word que a CNPD publica com o nome de PDF; o texto vem do `textutil` do macOS (30/11/2026).

O número no site é o que o histórico de decisões anuncia para cada ano e tipo; a recolha falha se a listagem não lhe chegar. Os registos sem texto são digitalizações sem camada de texto (num PDF verificado à mão: 3 páginas de imagem de uma fotocopiadora, nenhuma fonte). Ficam com os metadados, a entidade, o início do assunto e a ligação ao PDF oficial, e com a nota «Fonte sem texto»; `collect cnpd --without-text` volta a extraí-los, com OCR do macOS (Vision) quando corre fora de um sandbox.

| Tribunal Constitucional | Na listagem | No repositório |
|---|--:|--:|
| Acórdãos de 2016 a 2026 | 9.665 | 9.664 |
| Acórdãos de 1983 a 2015 | 19.740 | 19.728 |
| **Total** | **29.405** | **29.392** |

Todos os acórdãos recolhidos têm texto. Os 13 que faltam são lacunas do site (`reports/tc_failures.jsonl`): em 7 a página traz um erro do servidor do Tribunal («401 Unauthorized») em vez do acórdão, em 4 só tem o título e em 2 não tem texto nenhum. Dois deles estão no acervo a partir da 2.ª Série do Diário da República: o 652/2021, em extrato, e o 405/2004. Alguns acórdãos têm texto muito curto porque a página do Tribunal também o tem (p. ex. o 773/2020 só tem o cabeçalho). As páginas anteriores a 2013 têm outra estrutura (`div.Section1`); o texto sai igual. Em 85 acórdãos a data da listagem do site tem uma gralha no ano (`0205-02-18`, `2010-10-10` num acórdão de 2013): ficam com a data da assinatura e uma nota a dizê-lo, ou sem data (2) quando nada a confirma. 167 acórdãos estão ligados ao registo do mesmo acórdão publicado no Diário da República (dos 168 que o acervo tem). As decisões sumárias (secção própria do site, `/tc/decsumarias/`, desde 1998; o site só publica parte delas) recolhem-se com `collect tc --sumarias` e ficam em `data/jurisprudencia/tribunal-constitucional/decisoes-sumarias/`: 5.320 das 5.335 que o site lista de 1998 a 2026 (13/11/2026), todas com texto; as 15 que faltam são páginas vazias no site (`reports/tc_sumarias_failures.jsonl`). São decisões do relator, sobretudo recusas de recurso e casos já decididos, e não entram no aviso de inconstitucionalidade.

**Normas julgadas pelo Tribunal Constitucional** (`python -m rag.jurisprudencia`, gravadas em `data/jurisprudencia/tribunal-constitucional/normas-julgadas.jsonl`, 13/11/2026). De cada acórdão lê-se só a decisão final e tira-se o sentido de cada alínea e as normas julgadas (artigo e diploma), ligadas ao diploma no índice do RAG. Dos 29.392 acórdãos de 1983 a 2026, 5.225 julgam normas; os outros são sobretudo reclamações e recursos de que o Tribunal não conhece. Dão 5.773 alíneas: 371 declarações de inconstitucionalidade com força obrigatória geral (292 anteriores a 2016), 253 não declarações, 2.077 juízos de inconstitucionalidade, 2.881 de não inconstitucionalidade e 191 de fiscalização preventiva. 6.454 normas ficam ligadas a um artigo que existe no índice (6.743 desde 20/11/2026, refeitas sobre o índice da fase 1 e com a leitura corrigida; ver o [`rag/README.md`](rag/README.md)). Os acórdãos de uniformização do STJ e do STA publicados no DR estão em `data/jurisprudencia/uniformizacao/normas-interpretadas.jsonl` (`python -m rag.uniformizacao`): 469 acórdãos de 1976 a 2026, 332 com artigo ligado, 549 ligações; 98 % de precisão medida à mão nos posteriores a 2008, e os anteriores revistos todos. As decisões sumárias não entram (decisões do relator em casos concretos, que nunca declaram nada com força obrigatória geral).

Os acórdãos antigos escrevem a decisão de outra forma, e o extrator foi adaptado: "o Tribunal declara", "declara-se", "não se declara" (só "declarar" era reconhecido), "redacção" com "cç", hífens invisíveis no meio das palavras, "De harmonia com o exposto" e outras aberturas da decisão, o verbo no preâmbulo e só o objeto em cada alínea ("Declara com força obrigatória geral: a) … a inconstitucionalidade dos artigos…"), o parâmetro constitucional entre travessões, e siglas e nomes de leis antigas (LPTA, LOPTC, RAU). Só nos acórdãos de fiscalização abstrata sucessiva anteriores a 2016, os que têm uma alínea de declaração ou não declaração passaram de 271 para 401 dos 557; nos restantes o Tribunal não chegou a conhecer do pedido (ilegitimidade, inutilidade superveniente) ou a decisão está noutra forma. As correções também acrescentaram 15 declarações em 2016–2026 que tinham escapado.

Medição às cegas, 2016–2026 (12/11/2026): outro modelo anotou 80 alíneas ao acaso, 20 delas declarações com força obrigatória geral, só a partir do texto. Numa amostra que o extrator nunca tinha visto: **90 % de precisão e 88 % de cobertura** das normas, sentido certo em 79 das 80 alíneas.

Medição às cegas, 1983–2015 (13/11/2026), com o mesmo método (outro modelo, `claude-sonnet`, anota cada alínea só a partir do texto; a comparação é automática e as diferenças foram revistas uma a uma, contando como iguais o mesmo diploma com outro nome, como o Estatuto do Jornalista e a Lei n.º 62/79 que o aprova). Três amostras de 80 alíneas de acórdãos diferentes, 20 delas declarações com força obrigatória geral: a primeira serviu para corrigir o extrator; a segunda deu 72 % de precisão e 73 % de cobertura e levou a mais correções; a terceira, que o extrator nunca tinha visto, é o número de referência: **78 % de precisão (84 de 108 normas) e 82 % de cobertura (84 de 103)**, sentido certo em 75 das 80 alíneas (uma alínea com "os artigos 5.º a 48.º" ficou fora da conta: o extrator guarda só os extremos). Dos erros, a maior parte vinha de alíneas que não são a decisão (o relatório ou a fundamentação de páginas antigas onde a decisão não foi encontrada), duas delas declarações com força obrigatória geral que dariam um aviso falso. Depois desta medição foi acrescentado um filtro que deixa de fora as alíneas compridas em que o verbo da decisão só aparece longe do início sem "decide-se"/"acordam" antes: nas duas amostras de referência corta 8 alíneas, todas erradas, e nenhuma certa; na terceira, a precisão sem essas alíneas seria de 89 %, mas é uma estimativa, porque o filtro foi desenhado depois de ver os erros. O resto das falhas: listas de artigos que o extrator só apanha em parte ("artigos 43.º da Lei…, 45.º da Lei…"), diplomas no plural ("Decretos-Leis n.os 155/80 e 156/80"), números mal escritos no site ("Decreto- -Lei", "Dereto-Lei", "Decreto-Lei n.º 41 234") e regulamentos e editais antigos que o índice não tem. O Código de Processo Penal de 1929 é ligado ao de 1987 (a regra das datas não o distingue). As normas sem artigo (diplomas de alteração, diplomas inteiros) nunca dão aviso: o aviso procura sempre pelo número do artigo.

**Qualidade das respostas do protótipo de perguntas** (medida com quatro juízes às cegas, que são o mesmo modelo, sem revisão de jurista; pormenor em [`rag/README.md`](rag/README.md)):

| Perguntas | Quando responde, certas | Pelo menos (95% de confiança) | Responde a |
|---|--:|--:|--:|
| Portugal, bem escritas (530 de teste) | 95% | 93% | 83% |
| Portugal, a citar o diploma (407 sintéticas) | 100% | 99% | 99% |
| Portugal, escritas como fala uma pessoa comum (281) | 95% | 92% | 89% |
| Portugal, diplomas alterados (99) | 98% | 88% | 43% |
| União Europeia, a citar o ato (142 com resposta) | 100% | 97% | 100% |

"Responde a" é a parte das perguntas com resposta a que o sistema responde; nas outras diz "não sei". Todas as medições usam a reescrita da pergunta em consulta jurídica (menos a de diplomas alterados) e foram feitas com sessões do Claude, não com a API.

**Leitura.** Para a legislação portuguesa principal, a 1.ª Série está praticamente completa. As lacunas estão no texto (um quarto dos nacionais só em PDF), na 2.ª Série, no texto em vigor de metade dos diplomas alterados sem consolidação oficial e na vigência de muitos diplomas, que o DRE não indica. Na jurisprudência, só há os acórdãos do Tribunal Constitucional (os do STJ e do STA, não). A legislação local resume-se aos regulamentos, editais e deliberações municipais publicados na 2.ª Série do DR; dos que os municípios publicam no seu sítio, há 4.520 documentos de 58 câmaras em `data/municipios/`, à parte: não entram no índice de pesquisa nem nestas contagens, e alguns repetem diplomas do DR.

## Qualidade e validação

A conversão automática pode introduzir erros. Entre os problemas possíveis encontram-se:

- Caracteres incorretos ou ausentes.
- Problemas de codificação.
- Numeração de artigos alterada.
- Tabelas e listas mal convertidas.
- Perda de notas, anexos ou elementos gráficos.
- Quebras de parágrafo inadequadas.
- Confusão entre redações originais e consolidadas.
- Metadados incompletos ou incorretos.

Para reduzir estes riscos, o projeto deve implementar testes automáticos para:

- Validar o esquema dos metadados.
- Confirmar a presença da fonte e dos identificadores disponíveis.
- Detetar ficheiros duplicados.
- Verificar datas e formatos.
- Identificar conteúdos vazios ou suspeitos.
- Confirmar a integridade dos ficheiros.
- Detetar alterações inesperadas durante novas recolhas.
- Verificar a consistência das referências entre diplomas.

Os testes automáticos ajudam a detetar problemas, mas não substituem a revisão do conteúdo nem confirmam, por si só, a validade jurídica de um documento.

## Desenvolvimento

### Requisitos

Python 3.11 ou superior.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### Executar testes

```bash
ruff check src tests
```

```bash
python -m pytest --cov=leis_portugal
```

Os testes não acedem à rede: o DRE e o CELLAR são simulados com respostas gravadas. O workflow [`testes.yml`](.github/workflows/testes.yml) corre o lint e os testes em cada push e pull request, com cobertura mínima de 85%. As dependências de desenvolvimento incluem o `pyarrow`, para testar a exportação em Parquet.

### Executar os processos de recolha

Recolher do Diário da República (1.ª Série) uma data, um intervalo ou um diploma:

```bash
leis-portugal collect dre --date 2026-10-20
```

```bash
leis-portugal collect dre --from 2026-10-01 --to 2026-10-22
```

```bash
leis-portugal collect dre --ref /dr/detalhe/decreto-lei/140-2009-494543
```

Varrer muitos anos de Diário da República e recolher só os diplomas que ainda não estão no acervo (os dias são listados em paralelo; um dia que o DRE não liste fica em `reports/dre_dates_failures.jsonl`, nunca como dia sem diplomas):

```bash
leis-portugal collect dre --from 1976-01-01 --to 2026-10-26 --only-missing --workers 8
```

Recolher de novo os diplomas de uma lista (um caminho DRE por linha, ou JSONL com o campo `dre_path`), por exemplo depois de uma correção ao conversor:

```bash
leis-portugal collect dre --refs reports/epigrafes-divisao-reconverter.jsonl --workers 4
```

Para cada diploma são recolhidos o texto, os metadados, as alterações e retificações registadas na análise jurídica do DRE e os descritores temáticos (`--no-relations` e `--no-subjects` desligam os dois últimos). O DRE não tem API pública: o conector usa os endpoints internos da aplicação web, a 1 pedido por segundo. Se o DRE mudar esses endpoints, a recolha falha com um erro explícito em vez de gravar um dia vazio.

Verificar o acervo contra os sitemaps públicos do DRE, que listam todos os documentos publicados por tipo, e recolher os que faltam:

```bash
leis-portugal collect dre --missing --dry-run
```

```bash
leis-portugal collect dre --missing --workers 6
```

A verificação conta, para cada tipo do vocabulário (`config/document_types.yml`), quantos documentos o DRE lista, quantos estão no acervo e quantos faltam, e grava as contagens em `reports/dre_sitemap_coverage.json` (resumidas em `COBERTURA.md`). Com `--dry-run` só conta. Os tipos sobretudo da 2.ª Série (despachos, avisos, editais, deliberações…, listados em `sitemap_optional`) são contados mas só recolhidos com `--all` ou quando indicados em `--types` (p. ex. `--types lei,decreto-lei`). Os documentos que não foi possível recolher ficam em `reports/dre_missing_failures.jsonl`. Se a recolha for interrompida, basta correr o mesmo comando: só recolhe o que continua em falta.

Os sitemaps deixam de fora muitos atos da 2.ª Série. O índice da 2.ª Série lê o sumário de cada número do Diário (tipo, emissor, sumário e caminho de cada ato) e só depois se pedem os textos, pelas classes que se querem. Escreve em `recolhas/dr-serie2/`, fora do git, porque os sumários e os textos trazem nomes de particulares:

```bash
leis-portugal collect dre-serie2 indice --from 2000-01-01   # retoma onde parou; --fins-de-semana lê os sábados e domingos
leis-portugal collect dre-serie2 contar                      # quantos atos por classe, no acervo e em falta
leis-portugal collect dre-serie2 textos --classes regras     # o texto dos atos em falta dessa classe; --tipos portaria limita aos tipos indicados
```

Recolher os diplomas que outros documentos do acervo referem (por id do DRE, ELI ou número) e que ainda não têm registo — encontrados nos mesmos sitemaps:

```bash
leis-portugal collect dre --referenced --workers 6
```

Com `--dry-run` só conta. Os que não foi possível recolher ficam em `reports/dre_referenced_failures.jsonl`.

Os sitemaps do DRE (~585 ficheiros, ~1 GB) ficam com uma cópia local em `.cache/dre-sitemaps/` (fora do git): em cada execução só se descarrega o índice e os ficheiros cuja data de alteração mudou, por isso só a primeira execução demora. Para descarregar tudo de novo, apague a pasta. Um ficheiro que o DRE recuse (p. ex. HTTP 403) é ignorado com um aviso.

Os sitemaps incluem o catálogo do Jornal Oficial dos Açores que o DRE guarda (resoluções, portarias, despachos normativos… do Governo Regional). Estas entradas ficam em `data/regional/acores/`, com a publicação no Jornal Oficial dos Açores (série, número e páginas), a entidade emitente, o resumo e a vigência. Quando o DRE não tem o texto nem o PDF de um diploma, o registo é gravado só com os metadados e a nota "Fonte sem texto"; um registo que já tenha texto nunca é substituído por um sem texto.

Recolher atos da União Europeia (EUR-Lex/CELLAR), com a mesma informação que os diplomas portugueses (texto do JO ou consolidado, EuroVoc, autores, publicação no JO, vigência e relações nos dois sentidos):

```bash
leis-portugal collect eurlex --date 2026-10-21
```

```bash
leis-portugal collect eurlex --from 2026-01-01 --to 2026-10-22 --workers 4
```

```bash
leis-portugal collect eurlex --referenced --workers 4
```

```bash
leis-portugal collect eurlex --celex 32016R0679
```

`--from`/`--date` descobrem os regulamentos, diretivas e decisões publicados no Jornal Oficial nesse período (`--types RLD` para filtrar). `--referenced` recolhe os regulamentos, diretivas e decisões que documentos do acervo (portugueses ou da UE) citam, transpõem, alteram ou revogam e que ainda não estão no acervo, começando pelos mais referidos (`--min-references N` para só os referidos por pelo menos N documentos). Quando existe versão consolidada, é esse o texto guardado, tal como nos diplomas portugueses consolidados pelo DRE; `--no-consolidated` usa sempre o texto do JO.

Atos da UE em falta, em lote (quase todos já fora de vigor). O primeiro comando lista o que o CELLAR tem e o acervo não, com a vigência e a língua em que há texto: português, ou então inglês e depois as outras. O segundo descarrega os atos da lista em bruto, 50 por consulta de metadados, e retoma onde parou:

```bash
leis-portugal collect eurlex-lista --saida ../ue/lista.jsonl --workers 3
```

```bash
leis-portugal collect eurlex-lote --lista ../ue/lista.jsonl --destino ../ue/bruto --workers 3
```

O destino tem de ficar fora do repositório: os textos podem trazer nomes de pessoas e só entram depois da limpeza. `collect eurlex-lote-gravar --origem ../ue/bruto --celex ../ue/gravar.txt` grava depois no acervo os atos dessa lista, sem rede e sem tocar nos que já existem. Quando o HTML antigo perdeu quadros ou figuras, guarda-se também o texto do PDF. Contagens e ressalvas em [`reports/eurlex-fora-de-vigor.md`](reports/eurlex-fora-de-vigor.md).

#### Histórico de versões

Para cada diploma consolidado guarda-se, ao lado do registo, `<diploma>.versoes.json` com todas as versões por data de entrada em vigor: os atos que produziram cada versão, as modificações (Altera/Adita/Revoga…) e cada versão de cada artigo uma só vez. O registo `.md` fica com o texto em vigor hoje e um resumo em `version_history`.

Os históricos acima de 50 MB são divididos: os fragmentos ficam em blocos de até 20 MB em `<diploma>.versoes/001.json`, `002.json`…, e o `<diploma>.versoes.json` tem `fragment_blocks` (a lista dos blocos) no lugar de `fragments`. O `version-at` junta os blocos sozinho.

Diplomas portugueses (legislação consolidada do DRE; `--stale` só volta a recolher os que o DRE atualizou):

```bash
leis-portugal collect dre-consolidated --workers 4
```

```bash
leis-portugal collect dre-consolidated --stale
```

Em rotação, os recolhidos há mais tempo (o DRE muda textos consolidados sem mudar a data do sitemap), com uma lista que passa à frente e um limite de tempo; é o que faz a recolha semanal:

```bash
leis-portugal collect dre-consolidated --oldest 300 --priority config/consolidados-prioritarios.txt --max-minutes 110
```

Pôr no `.md` a versão do histórico cuja data de entrada em vigor já chegou (sem nova recolha; também corre na atualização diária):

```bash
leis-portugal versoes-futuras
```

Atos da UE (versões consolidadas do EUR-Lex, `0…-AAAAMMDD`, mais o texto original do JO quando a primeira consolidação é posterior):

```bash
leis-portugal collect eurlex-consolidated --workers 4
```

Texto de um diploma ou ato numa data, ou a lista das versões:

```bash
leis-portugal version-at pt:dre:477358:por --date 1990-01-01
```

```bash
leis-portugal version-at eu:celex:32002L0058:por --list
```

Ligar os atos da UE aos diplomas portugueses (escreve `transposed_by` e `cited_by` em cada ato da UE, a partir das referências detetadas no texto português) e resolver as referências por ELI: cada `eli:` que corresponde a um documento do acervo passa a apontar para o seu id (`pt:dre:…` ou `eu:celex:…`, com o URL original em `source`), e as ligações partidas (`eli:h`, `eli:/application/external/tratado`…) são removidas:

```bash
leis-portugal link
```

#### Exportação para pesquisa

Gerar o índice de relações e as tabelas de metadados em `exports/` (pasta gerada, fora do git):

```bash
leis-portugal export
```

- `relationships.jsonl` — uma relação por linha: `source_id`, `type`, `target` (como está no registo), `target_id` (o id do documento no acervo, quando existe: ids `pt:dre:`/`eu:celex:`, `celex:` de atos recolhidos, ELI e referências por número), `date` e `label`.
- `leis-portugal.sqlite` — tabelas `documentos` (metadados de cada registo, com `text_quality`: `texto`, `pdf` ou `metadados`) e `relacoes`, com índices por origem, alvo e tipo. Exemplo — o que altera o Código do Trabalho:

  ```sql
  SELECT source_id, type, date FROM relacoes WHERE target_id = 'pt:dre:602073:por' AND type IN ('amends', 'repeals');
  ```

- `documentos.parquet` e `relacoes.parquet` — as mesmas tabelas em Parquet, para pandas, Polars ou DuckDB. Precisam do `pyarrow`: `pip install -e '.[export]'`.

`--format jsonl|sqlite|parquet` (repetível) gera só os formatos indicados.

#### Importação inicial

O acervo começou com uma importação de texto do DRE já convertido para Markdown, entretanto substituída pela recolha direta (`collect dre --imported`). Um registo ainda com esse texto fica marcado com `integrity.source_sha256_scope: imported_derived_markdown`; a recolha direta substitui-o sempre, e o contrário nunca acontece. Os relatórios mostram quantos registos estão em cada situação ("Origem do texto").

Validar e gerar relatórios:

```bash
leis-portugal validate
```

```bash
leis-portugal reports
```

## Contribuir

O guia completo — preparar o ambiente, convenções do código, testes, como acrescentar uma fonte e o que não fazer nos dados — está em [`CONTRIBUTING.md`](CONTRIBUTING.md). As alterações ao formato dos registos estão em [`CHANGELOG.md`](CHANGELOG.md).

Como se decide no projeto, como se mede uma mudança e o que precisa de quem o mantém está em [`COMO-DECIDIMOS.md`](COMO-DECIDIMOS.md).

Contribuições são bem-vindas, incluindo:

- Integração de novas fontes oficiais.
- Melhoria dos processos de recolha.
- Correção de erros de conversão.
- Normalização de metadados.
- Implementação de testes.
- Documentação de lacunas.
- Melhoria da pesquisa e da organização do acervo.
- Identificação de problemas de qualidade ou de reutilização.

### Processo recomendado

1. Consulte as issues existentes e verifique se o problema já foi identificado.
2. Crie uma branch para a alteração.
3. Implemente a mudança e os testes relevantes.
4. Execute as validações disponíveis.
5. Documente a fonte, os limites e os resultados obtidos.
6. Abra um pull request com uma descrição clara.

### Requisitos para novas fontes

Uma nova integração deve, sempre que possível:

- Utilizar uma fonte oficial ou institucional adequada.
- Documentar o mecanismo de acesso.
- Respeitar as condições de utilização e reutilização.
- Preservar os identificadores e as ligações de origem.
- Evitar duplicações.
- Distinguir dados ausentes de dados não aplicáveis.
- Permitir repetir a recolha sem corromper o acervo.
- Incluir testes e documentação das limitações.

Não introduza credenciais, dados pessoais desnecessários, conteúdo obtido por contorno de restrições de acesso ou ficheiros cuja redistribuição não esteja devidamente avaliada.

## Limitações e utilização responsável

Este repositório tem fins informativos, documentais, educativos e de investigação.

**O conteúdo disponibilizado não constitui aconselhamento jurídico nem substitui a consulta das fontes oficiais.**

Em particular:

- Podem existir documentos em falta.
- A conversão automática pode conter erros.
- Uma versão consolidada pode não refletir todas as alterações ou questões de vigência relevantes para um caso concreto.
- A publicação de um diploma não significa necessariamente que todas as suas disposições estejam atualmente em vigor.
- A ausência de um diploma no repositório não significa que não exista ou que não seja aplicável.
- O histórico Git não certifica a vigência nem a eficácia jurídica dos textos.
- A cobertura e a frequência de atualização variam conforme as fontes integradas.

**Informação jurídica, não consulta jurídica.** Interpretar e aplicar a lei ao caso concreto de alguém, a pedido dessa pessoa, é consulta jurídica. A consulta jurídica é competência de advogados e solicitadores (Lei n.º 10/2024, arts. 4.º e 6.º). O leis-portugal encontra e explica o que a lei diz:
- **A aplicação** não analisa casos concretos.
- **O fluxo de caso do repositório** (`rag/caso.py`, experimental) tem dois modos. O público, por omissão, só explica a lei e indica onde procurar um advogado ou solicitador e a proteção jurídica. O profissional é para quem declara ser advogado ou solicitador inscrito.
- **Avisos:** todas as respostas levam o aviso do seu modo.
- **O servidor MCP** dá o mesmo enquadramento ao LLM de quem o usa.

O pormenor está em [`COMUNICACAO.md`](COMUNICACAO.md#informação-jurídica-não-consulta-jurídica).

Antes de citar ou utilizar um documento num contexto jurídico, confirme o texto, a publicação, as alterações, a entrada em vigor e as disposições transitórias nas fontes oficiais pertinentes.

Para o Diário da República, consulte [diariodarepublica.pt](https://diariodarepublica.pt/). Para o direito da União Europeia, consulte [EUR-Lex](https://eur-lex.europa.eu/).

## Licenciamento e reutilização dos dados

O código, os scripts, os esquemas e a documentação original do projeto são disponibilizados nos termos da licença MIT, no ficheiro [`LICENSE`](LICENSE).

A licença do código não se aplica aos textos e metadados recolhidos das fontes oficiais: esses seguem as condições de cada fonte. Em resumo:

| Fonte | Condições de reutilização | Atribuição |
|---|---|---|
| Diário da República Eletrónico (incluindo o catálogo do Jornal Oficial dos Açores) | Acesso universal e gratuito ao Diário da República ([artigo 3.º do Decreto-Lei n.º 83/2016](http://data.dre.pt/eli/dec-lei/83/2016/p/dr/pt/html)) e regime de dados abertos (Lei n.º 68/2021). A edição eletrónica do DR é a que faz fé. | "Diário da República Eletrónico — Imprensa Nacional-Casa da Moeda" |
| EUR-Lex / CELLAR | Reutilização permitida com condições, nos termos do [aviso jurídico do EUR-Lex](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html): indicar a fonte e não apresentar material editorial como texto oficial. Só o texto publicado no Jornal Oficial faz fé; as versões consolidadas são instrumentos de documentação. | "União Europeia, EUR-Lex / Publicações da União Europeia" |

Cada registo guarda estas condições no bloco `reuse` (estado, atribuição e referência), para que a atribuição acompanhe os dados quando são reutilizados — também em índices de pesquisa e aplicações de IA. O guia [`REUTILIZACAO.md`](REUTILIZACAO.md) explica, em mais detalhe, o que se pode fazer com os dados e como atribuir a fonte.

Este resumo não é aconselhamento jurídico: antes de redistribuir conteúdos recolhidos, confirme as condições em vigor de cada fonte.

### Pedidos de autorização às fontes

Quando as condições de uma fonte não cobrem esta reutilização, pedimos autorização ou confirmação à entidade antes de recolher (ou, no caso do TC e da CNPD, antes de divulgar o projeto). Estado a 18/12/2026:

| Entidade | O que se pediu | Pedido | Resposta | Lembrete |
|---|---|---|---|---|
| Comissão Nacional de Proteção de Dados | Confirmação de que a reprodução das decisões de www.cnpd.pt é aceite, e indicação sobre os registos e autorizações anteriores ao RGPD que identificam o responsável pelo tratamento | 12/11/2026 | Nenhuma | 18/12/2026 |
| Tribunal Constitucional | Autorização para reutilizar os acórdãos do site (texto e dados da listagem), que só autoriza a reprodução para fins privados | 12/11/2026 | Aviso de receção a 13/11/2026 (reencaminhado para o serviço competente) | 18/12/2026 |
| IGFEJ (bases jurídico-documentais, dgsi.pt) | Autorização para recolher os acórdãos do STJ e dos Tribunais da Relação, e que dados se podem guardar e mostrar | 23/11/2026 | Nenhuma | 18/12/2026 |
| Conselho Superior da Magistratura | Condições de reutilização das decisões do portal jurisprudencia.csm.org.pt, e se há exportação em bloco ou API | 23/11/2026 | Nenhuma | 18/12/2026 |
| ANACOM | Autorização para recolher as decisões publicadas no site (sobretudo contraordenações) | 1/12/2026 | A 2/12/2026, que o pedido foi encaminhado para os serviços competentes (ref.ª XEO8448476811) | 18/12/2026 |

Nenhuma entidade autorizou nem recusou até agora. Da ANACOM não se recolhe nada sem resposta, porque os avisos legais do site o excluem. Para os acórdãos do STJ e das Relações (dgsi.pt), decidiu-se a 19/12/2026 não esperar mais pela resposta e recolher ao abrigo do art. 8.º, n.º 1, do Código do Direito de Autor e dos Direitos Conexos e da Lei n.º 26/2016. O coletor (`collect dgsi`) está feito e grava fora do git; até agora não se recolheu nada para o acervo, e o que fica público ainda está por decidir ([`reports/jurisprudencia-dgsi-recolha.md`](reports/jurisprudencia-dgsi-recolha.md)). Os acórdãos do TC e as decisões da CNPD já estão no acervo e serão ajustados ou retirados conforme a resposta de cada entidade.

## Agradecimentos

Este projeto inspira-se em iniciativas de disponibilização aberta de legislação, incluindo o repositório brasileiro [`ctresb/leis`](https://github.com/ctresb/leis), e procura adaptar essa abordagem à realidade jurídica e documental portuguesa.

O objetivo é contribuir para um ecossistema em que a legislação seja mais fácil de consultar, comparar, pesquisar e utilizar no desenvolvimento de ferramentas úteis à sociedade.

---

**Legislação acessível. Fontes rastreáveis. Dados estruturados.**
