# Artigos revogados dados como em vigor: causa, medição e correção (30/11/2026)

Pedido: descobrir porque é que há artigos revogados que o acervo e o índice dão como em vigor, medir quantos são e corrigir na camada certa. O caso conhecido era o art. 9.º-B da Lei n.º 24/96 (`PENDENTE.md`, «Defeitos de dados vistos nos casos de advogado»).

## Resumo

- **O art. 9.º-B não estava errado no acervo nem no índice.**
  - O ficheiro do DRE tem o texto antigo e a nota «Revogado pelo/a Artigo 54.º do/a Decreto-Lei n.º 84/2021».
  - O índice guarda a nota e a pesquisa marca o artigo como revogado.
  - Quem dizia `revogado: False` era a ferramenta dos casos, `avaliacao/casos/artigo.py`, que só olha para o texto. A correção dessa ferramenta é da sessão dos casos e ficou-lhe entregue (ver «O que fica por fazer»).
- **Ao medir o acervo inteiro, a leitura do «revogado» no `rag/` tinha quatro falhas, e o leitor de artigos uma quinta.** Todas ficaram corrigidas no código, com testes. Nos 8.685 consolidados portugueses (220.997 artigos):
  - **passam a revogados 170 artigos:**
    - 126 com a marca «[Revogado]»;
    - 7 revogados número a número;
    - 37 que o DRE dá como alterados depois da revogação, mas que continuam revogados, lidos por dois leitores às cegas;
  - **deixam de estar revogados 190 artigos:**
    - 111 dos nossos consolidados que só tinham um número revogado;
    - 79 que herdavam a nota de revogação do título da secção seguinte.
- **Para o índice publicado e a aplicação,** as regras de leitura valem já sobre o índice de 27/11, sem reconstrução: lido com o código novo, 376 pedaços em vigor passam a revogados e 115 deixam de o ser. A correção do leitor de artigos só entra na próxima reconstrução.
- **62 perguntas de leigo de 18 artigos revogados saíram de `rag/perguntas_artigo/`.** Entre esses artigos estão os arts. 236.º a 239.º, 241.º e 242.º do Código Penal.

## 1. O art. 9.º-B da Lei n.º 24/96, passo a passo

| Passo | O que lá está | Revogado? |
|---|---|---|
| `data/portugal/leis/1996/lei-24-96.md` (consolidado do DRE, 5/7/2023) | O texto inteiro dos 9 números e duas notas: «Revogado pelo/a Artigo 54.º do/a Decreto-Lei n.º 84/2021 …, em vigor a partir de 2022-01-01» e «Aditado pelo/a Artigo 3.º do/a Lei n.º 47/2014 …». O histórico (`version_history`) também diz «Revoga Artigo 9.º-B». | Sim, pela nota. O DRE guarda muitas vezes o texto antigo do artigo revogado (33.793 artigos do DRE estão assim). |
| `consolidacao/` | Nada: a Lei n.º 24/96 é um consolidado do DRE, e a consolidação do projeto não lhe toca. | — |
| `rag/indice.py` → `pedacos` (índice de 27/11, id 963176) | O texto e as duas notas, como no ficheiro; `desde` 2021-11-01, `ate` vazio. O índice não guarda um campo «revogado»: a pesquisa lê-o das notas quando responde. | — |
| `rag/fontes.revogado(texto, notas)` | `True`: a nota de revogação (2021) é a mais recente. | **Sim** |
| `rag/pesquisa.py` (`_avisos`, ordem) | Avisa «Artigo revogado (Revogado pelo/a Artigo 54.º do/a Decreto-Lei n.º 84/2021 …)» e põe o artigo atrás dos que vigoram. | **Sim** |
| `avaliacao/casos/artigo.py ler … 9.º-B` | `revogado: False`. A função `revogado(artigo)` só procura «(Revogado)» no início do texto e não lê as notas. | **Não: é aqui que se perde** |

A revogação perde-se na ferramenta dos casos e não nos dados nem no índice.
- **O que a ferramenta não vê:** nos consolidados, 34.776 artigos do DRE e 114 dos nossos estão revogados pela nota e não pelo texto, e ela não vê nenhum.
- **O que isso afeta nos casos:** das 1.418 referências a artigos nos quatro ficheiros de casos, só a do `caso2-cons-03` (art. 9.º-B, como «útil» e «lei pensada») cita um artigo que a nota dá como revogado.

## 2. Medição no acervo inteiro

**Universo:** os registos consolidados portugueses do `data/` deste `main`.
- São 5.714 do DRE e 2.971 do projeto, com 220.997 artigos lidos pelo leitor do índice (`rag.fontes.ler_artigos`).
- Ficam de fora os 6.110 consolidados da UE, que não têm notas de revogação do DRE, e 20 extratos de alvarás da 2.ª Série, que não têm artigos.

**Sinal de revogação:** uma nota «Revogado…», um texto que começa pela marca, ou todos os números só com a marca. Havia 40.823 artigos com sinal, e a leitura antiga não marcava 315 deles:

| Porquê | n | Onde (os maiores) |
|---|---|---|
| A marca é «[Revogado].», «[Revogado.]» ou «[Revogado]» e só se lia «(Revogado.)» | 126 (124 DRE, 2 nossos) | Anexos de republicação: DL 172-A/2014 (27), DL 108/2026 (27), DL 136/2014 (14), DL 109-H/2021 (14), DL 165/2013 (9), DL 71/2019 (7) |
| Todos os números são «N - (Revogado.)» | 7 (3 DRE, 4 nossos) | DL 252-A/82, DL 335/98, Lei 110/2009 (CRCSPSS, art. 276.º), … |
| A nota de revogação é seguida de uma nota «Alterado/Aditado» mais recente (a regra lê isso como reposição) | 182 (DRE) | Código Civil (55), Estatuto dos Benefícios Fiscais (12), DL 160/2007 (9), CPT (8), Código Penal (7) |

**Ao contrário (marcados como revogados e não estão):**

| Porquê | n |
|---|---|
| Consolidados do projeto: a consolidação deixa a nota «Revogado pelo/a …, publicado em …» também quando revoga só um número ou uma alínea (`consolidacao/aplicar.py`, `_revogar`; `consolidacao/revogacoes.py`). A regra lia a nota como revogação do artigo inteiro. Exemplo: DL 710/73, art. 1.º, de que o DL 498-E/74 só revoga a frase final do n.º 5. | 111 |
| O leitor de artigos (`avaliacao/comum.py`) juntava ao artigo anterior as notas que o DRE põe nos títulos de secção, subsecção ou capítulo. Uma secção revogada «revogava» o último artigo da secção anterior. Nos 79, o primeiro artigo da secção revogada tem a sua própria marca de revogado: nada se perde ao tirar a nota ao vizinho. O mesmo erro escondia 11 revogações, porque a nota «Alterado» do título passava por reposição: CC 137.º, CPT 43.º, 96.º e 200.º, entre outros. | 79 a menos, 11 a mais |

## 3. Conferência às cegas

**Como:** cada item foi lido por dois leitores (Opus), às cegas um do outro e da classificação. Cada leitor teve só o artigo, as notas e o acervo, e respondeu `revogado`, `em_vigor`, `parcial` ou `nao_sei`, com a prova no texto do diploma que revoga ou altera.
- **Amostra estratificada (54 itens):** 15 dos 126 com «[Revogado]», os 7 revogados número a número e 32 dos 182 «revogado e depois alterado», ao acaso, com a semente 20261130.
- **Leitura completa:** a seguir, os outros 150 dos 182 «revogado e depois alterado», também por dois leitores.

| Grupo | n lido | Revogado (os dois) | Em vigor | Parcial | Desacordo | Falsos positivos da regra nova |
|---|---|---|---|---|---|---|
| «[Revogado]» | 15 (de 126) | 15 | 0 | 0 | 0 | 0/15 |
| Todos os números revogados | 7 (de 7) | 7 | 0 | 0 | 0 | 0/7 |
| Revogado e depois alterado | 182 (de 182) | **37** | 123 | 19 | 3 | — (não há regra: lista por prova) |

**Os 182 «revogado e depois alterado» por classe, conforme o texto atual é igual ou não ao de antes da revogação no histórico do DRE:**
- **texto igual ao de antes da revogação:** 31 revogados em 36;
- **texto mudou:** 5 em 120;
- **sem versão anterior:** 1 em 26.

A regra da nota mais recente acerta, portanto, em 123 + 19 dos 182: esses artigos foram repostos ou reescritos.
- **Quando falha:** o diploma posterior só mudou a sistemática à volta do artigo, ou o republicou como «(Revogado.)», e o DRE pôs-lhe uma nota «Alterado».
- **Exemplos:**
  - Lei n.º 59/2007, art. 3.º, no Código Penal (arts. 236.º a 239.º, 241.º e 242.º, revogados pela Lei n.º 31/2004);
  - Lei n.º 107/2019, art. 4.º, no CPT;
  - Lei n.º 49/2018, art. 22.º, no CC 137.º.
- **Desacordos (3):** EBF 20.º e 60.º («em vigor» contra «não sei»/«parcial») e o art. 35.º-O do DL 10-A/2020, que caducou a 31/12/2022 sem ser revogado. Nenhum entra na lista.

**111 dos nossos que deixam de ser revogados:** conferidos à mão por mim, não às cegas.
- **Amostra ao acaso:** em 15 dos 106 com números revogados no texto, os 15 têm números em vigor ao lado do número «(Revogado.)».
- **Os outros 5, todos lidos:** revogação e alteração pelo mesmo diploma, ou uma revogação parcial registada em `consolidacao/auditoria/revogacoes-aplicadas.jsonl` (DL 710/73).

**Ressalvas:**
- Os leitores são modelos, não juristas. A lista só tem os 37 em que os dois disseram «revogado».
- Nos 126 com «[Revogado]», só 15 foram lidos (0 falsos positivos; com n = 15, o intervalo de 95 % para a taxa de falsos positivos vai até ≈ 20 %). A marca é inequívoca, mas a medição é essa.
- A data de efeitos de cada linha da lista é a que os leitores deram, a mais tardia quando divergiram, ou, sem ela, a da nota do DRE.

## 4. O que mudou (commit desta sessão no `main`)

- **`rag/fontes.py`:**
  - **Marca:** `_REVOGADO` lê as marcas com parênteses retos, asteriscos e travessões, mas não «> Revogado…» no início de um texto, que é a nota de outra unidade num pedaço de texto corrido (26 pedaços no índice);
  - **`texto_revogado`:** conta como revogado o artigo em que todos os números, alíneas ou parágrafos são só a marca, até 3.000 caracteres. Com `inteiro=False`, quando só se tem o começo do texto, lê apenas a marca do início;
  - **notas do projeto:** em `revogado`, a nota «Revogado pelo/a …, publicado em …» da consolidação do projeto já não chega, e decide o texto. As notas de revogação do DRE nunca dizem «publicado em» (0 nos 5.714 consolidados do DRE);
  - **lista por prova:** `revogados_por_prova` e `revogado_por_prova` leem `consolidacao/auditoria/revogados-por-prova.jsonl` (37 artigos, com `revogado_por`, `efeitos` e as duas provas), da pasta do índice ou do repositório, como a `vigencia-revista.jsonl`.
- **`rag/pesquisa.py`:**
  - a ordem e os avisos contam também a lista («Artigo revogado (revogado pelo/a … ; a nota posterior do DRE não o repõe, segundo a leitura do leis-portugal)»), só na redação atual;
  - `_info` lê o texto inteiro dos pedaços até 3.000 caracteres.
- **`rag/perguntas_por_artigo.py`:** `revogado_agora` usa `texto_revogado`, e o âmbito das perguntas deixa de fora a lista.
- **`avaliacao/comum.py`:** as notas logo a seguir a um título de divisão ficam com o título e já não vão para o artigo anterior.
- **`rag/perguntas_artigo/`:** tiradas as 62 perguntas dos 18 artigos revogados que as tinham (os 17 da lista com perguntas e o CRCSPSS 276.º).
- **`scripts/inventario_camada_1.py` e `scripts/diagnostico_passagens.py`:** passam o texto certo à regra nova.
- **Testes:** `tests/test_revogados.py` (11). `pytest` passa todo e `ruff check src tests rag scripts` passa.

## 5. O que entra onde

| Mudança | Índice atual (27/11) | Próxima reconstrução | Aplicação instalada |
|---|---|---|---|
| Marcas «[Revogado]», todos os números, notas do projeto | Já vale com o código novo: +376 / −115 pedaços em vigor e +287 redações antigas passam a revogados | Igual | Só com uma versão nova da aplicação (o código vai com ela) |
| Lista por prova (37) | Vale com o código novo se `revogados-por-prova.jsonl` estiver na pasta do índice. No repositório lê-se de `consolidacao/auditoria/` | Igual | É preciso **copiar `revogados-por-prova.jsonl` para a pasta do índice ao publicar no HF**, como a `vigencia-revista.jsonl` |
| Leitor: notas de títulos (`avaliacao/comum.py`) | Não: as notas estão gravadas nos pedaços | **Entra na reconstrução** (−79 / +11 nos consolidados; os 11 já estão na lista) | Com o índice novo |
| Perguntas tiradas (62) | Não: o índice de 27/11 não tem perguntas juntas | Entra com `--com-perguntas` | Com o índice com perguntas |

**Medição da pesquisa:** não corri o `python -m rag.avaliar` nas 1.298 perguntas, porque demora horas com o reranker e havia outras sessões a usar a máquina.
- **O que verifiquei:** no detalhe da última medição guardada (`app011-passo4`, 1.298 perguntas), nenhum primeiro resultado está entre os pedaços que mudam. Só uma pergunta tem o artigo certo entre eles, e esse artigo deixa de estar marcado como revogado, o que só o pode subir.
- **O que isto não cobre:** um artigo que deixe de estar revogado e passe à frente do certo fora do primeiro lugar.
- **Antes de publicar:** a medição a seguir à próxima reconstrução, obrigatória antes de publicar, tem de incluir esta mudança.

## 6. O que fica por fazer

- **`avaliacao/casos/artigo.py` (sessão dos casos):** trocar a função `revogado(artigo)` por `rag.fontes.revogado(artigo.texto, "\n".join(artigo.notas))`. Avisei a sessão «casos4» a 30/11. Com isso, o `verificar` passa a dar erro no `caso2-cons-03` (Lei n.º 24/96, art. 9.º-B).
- **Reconstrução do índice** (sessão coordenadora, no Terminal): leva o leitor corrigido. Depois:
  - medir com `rag.avaliar` contra a última medição;
  - copiar `revogados-por-prova.jsonl` para a pasta do índice ao publicar.
- **Os 19 «parciais» e os 3 desacordos dos 182** ficam como estão: a regra dá-os como em vigor, o que é certo para um artigo com números em vigor.
- **Fora do âmbito, visto de passagem:**
  - o MCP (`mcp/servidor.py`, `ler_artigo`) devolve as notas sem um campo `revogado`, e o LLM tem de as ler. Juntar esse campo é uma mudança pequena na sessão da aplicação;
  - nos nossos consolidados, uma revogação com efeitos futuros já tem o texto «(Revogado.)», por isso conta como revogada antes da data. Isto já acontecia antes desta mudança.

**Decisões do João:** nenhuma é precisa para o que está feito. Publicar o índice e lançar uma versão nova da aplicação continuam a ser dele, como sempre.

## Ficheiros de trabalho

- **Fora do repositório:** as entradas e respostas dos leitores ficaram em `$TMPDIR/revogacoes-lote-01` a `-12`. Os scripts da medição ficaram em `$TMPDIR/revogacoes/` (`varrer.py`, `historico.py`, `delta_total.py`, `juntar.py`).
- **No repositório:** a lista que entra no código está em `consolidacao/auditoria/revogados-por-prova.jsonl`.
