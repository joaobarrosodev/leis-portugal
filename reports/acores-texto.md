# Jornal Oficial dos Açores: porque falta o texto e o que se consegue obter (22/12/2026)

## Resumo

- **A causa é a fonte.** Os 23.980 registos vêm do catálogo que o DRE guarda. Em 20.150 (84 %) esse catálogo não tinha texto nem PDF em outubro.
- **O DRE pôs entretanto texto em 364 deles**, quase todos de 2019. Com esses, a cobertura passa de 16,0 % para 17,5 %.
- **O resto está no site oficial, em números completos do jornal.** A página inicial e os PDF por ato de <https://jo.azores.gov.pt/> respondem com uma verificação anti-robô, que não se contornou. Mas os PDF de `/pdf/jornais/` abrem sem verificação nenhuma, e o `robots.txt` não proíbe nada.
- **Recolheram-se todos, desde 1977:** 17.364 dos 20.095 atos em falta estão cortados, e 12.351 não têm particulares à vista. A 23/12 puseram-se nos registos 12.045 destes textos e os 273 do DRE (ver o fim).
- **De 2002 em diante os PDF têm texto; de 1977 a 2001 são imagem** e precisam de OCR (um número por ano, 1977 a 2020).

## O que falta, por década de publicação

| Década | Sem texto nem PDF (outubro) | Com algum texto (outubro) |
|---|--:|--:|
| 1970 | 918 | 0 |
| 1980 | 5.834 | 2 |
| 1990 | 6.596 | 0 |
| 2000 | 3.707 | 173 |
| 2010 | 2.935 | 778 |
| 2020 | 158 | 2.877 |

A estes juntam-se dois registos com a data 1914 (Resoluções n.os 101/2014 e 103/2014): o erro é do catálogo do DRE, que dá `1914-05-30` a atos assinados em maio de 2014.

São sobretudo resoluções (8.485), despachos normativos (6.617) e portarias (3.798). Nem tudo o que conta como «com algum texto» é o ato completo: 724 registos sem PDF têm um corpo com menos de 400 caracteres, muitas vezes só o sumário.

## O texto novo no DRE

Pediu-se de novo a ficha dos 1.209 registos vazios publicados de 2015 em diante, com um processo e o ritmo do coletor.

| Ano | Vazios | Já com texto e PDF |
|---|--:|--:|
| 2015 a 2017 | 367 | 0 |
| 2018 | 342 | 23 |
| 2019 | 342 | 285 |
| 2020 | 102 | 43 |
| 2021 | 45 | 12 |
| 2022 | 1 | 1 |
| 2023 a 2025 | 10 | 0 |

- 7 dos 1.209 vieram com a página vazia (4 de 2019, 2 de 2020 e 1 de 2024, contados como sem texto).
- **Até 2014 só se viu uma amostra:** 137 registos, nenhum com texto. Isto não exclui que haja alguns: com 0 em 137, até cerca de 2 % ainda é compatível com a amostra.
- 187 dos 364 textos remetem para anexos em PDF («Aceder ao PDF»), que o texto do DRE não traz.

## Nomes de pessoas

Passou-se a limpeza comum (`leis-portugal anonimizar`, com o spaCy) nos 364:

- **273 sem nenhum corte.** Podem entrar com o texto oficial tal e qual. Lista: [`acores-texto-novo-sem-cortes.jsonl`](acores-texto-novo-sem-cortes.jsonl).
- **91 por rever.** 77 com cortes, 3 com cortes e texto com muitas palavras desconhecidas, 11 só com muitas palavras desconhecidas. Lista: [`acores-texto-novo-por-rever.jsonl`](acores-texto-novo-por-rever.jsonl).

Procuraram-se depois, nos primeiros 337 textos já limpos, sequências de nomes que começassem por um nome próprio da lista. Ficaram governantes e dirigentes que assinam, dois nomeados para cargos públicos e o autor de uma embarcação tradicional. É uma procura por padrão, não uma leitura integral: um nome fora da lista de nomes próprios escapa-lhe.

A limpeza também corta o que não devia: «Madalena» (o concelho do Pico) foi cortada 16 vezes, e um cargo saiu em iniciais. Num ato legal isso estraga o texto, por isso os 91 não devem entrar com os cortes automáticos.

## Como se aplicou

No checkout principal, a 23/12:

```
leis-portugal collect dre --refs reports/acores-texto-novo-sem-cortes.jsonl
```

Os 273 foram recolhidos de novo, sem falhas, e nenhum ficou sem texto. Falta medir antes de o índice mudar.

## Os números completos no site oficial

O endereço é `https://jo.azores.gov.pt/pdf/jornais/<série>-<ano>-<número>-S<suplemento>.pdf`, por exemplo [`I-2005-003-S0.pdf`](https://jo.azores.gov.pt/pdf/jornais/I-2005-003-S0.pdf). `S0` é o número principal e `S1` o primeiro suplemento.

Pediu-se um número da I Série por ano, de 1976 a 2020, sorteado entre os que têm atos sem texto, a 2 segundos por pedido:

- **44 dos 45 abriram.** Só falhou o de 1976 (404).
- **2002 a 2020: os 19 têm texto.** 1977 a 2001: os 25 são imagem, com 15 páginas em média.
- Também abriram os 4 suplementos e os 2 números da II Série (1985 e 1999) que se experimentaram.

**Os atos que faltam estão lá?** Procurou-se o número de cada ato em falta no texto do jornal (padrão `n.º NN/AA`, sem ver o tipo nem ler o ato):

| | Atos em falta nesses números | Encontrados |
|---|--:|--:|
| 2002 a 2020, texto do PDF | 81 | 73 |
| 7 números de 1977 a 2001, OCR do Tesseract | 61 | 44 |

Muitos dos não encontrados estão nos suplementos (por exemplo, as Resoluções n.os 195-A/98 e 49-A/2001), que a procura não abriu. O OCR lê bem o corpo, mas falha palavras nos sumários; não se mediu a taxa de erro.

**O que falta, em volume:**

| Época | Atos | Números do jornal (sem contar suplementos à parte) |
|---|--:|--:|
| 2002 em diante | 5.592 | 2.052 |
| 1976 a 2001 | 14.192 | 1.233 |
| Data errada (1914) | 2 | 1 |

## A recolha dos números completos (22/12, decidida pelo João: «Tudo, desde 1977»)

O coletor é o `leis-portugal collect joacores` (2 segundos por pedido, só `/pdf/jornais/`, para se aparecer a verificação). Descarregaram-se **3.884 dos 3.899** números e suplementos precisos; os outros 15 dão 404. Os digitalizados passaram pelo Tesseract (português, 200 dpi) e, onde faltava algum ato, por uma segunda leitura coluna a coluna.

Os PDF e a recolha completa ficam em `recolhas/acores/`, fora do git, porque **há textos com nomes de particulares**. Para o `data/` foram só os 12.045 prontos (abaixo).

### O corte em atos

`scripts/joacores_atos.py` corta cada número do título de um ato ao título seguinte. Na dúvida não corta.

| Época | Atos em falta | Cortados | % |
|---|--:|--:|--:|
| 1977 a 1987, OCR | 5.658 | 4.117 | 73 |
| 1988 a 2001, OCR | 8.509 | 7.598 | 89 |
| 2002 a 2025, quase tudo texto do PDF | 5.928 | 5.649 | 95 |
| **Total** | **20.095** | **17.364** | **86** |

Ficam de fora mais 22 atos dos números que não se descarregaram. Os 2.731 por cortar: título não encontrado (1.022), pode ter outro ato colado (678), digitalizado sem assinatura no fim (649), texto que não fala do sumário do catálogo (215), fim duvidoso (86), corpo curto (66) e título duvidoso ou repetido (15).

**O que se conferiu:**

- **Contra o texto do DRE** (342 atos de 2018 a 2021, o conjunto com que o corte se afinou): 336 têm pelo menos 95 % das palavras do DRE pela mesma ordem. Por ter servido para afinar, não confirma o corte nos outros anos.
- **Amostras ao acaso, lidos o princípio e o fim:** em 40 atos de 1990 a 2003, 2 estavam mal; noutros 40, de 1988 a 2025, 1 estava mal (da II Série, com extratos de pessoal colados). Corrigiram-se as três causas. Depois das correções não se repetiu uma amostra nova de 1988 a 2025: viram-se só 30 atos da II Série, sem outro ato colado.
- **1977 a 1987, 30 atos curtos lidos por inteiro:** cerca de 8 tinham linhas fora de ordem, linhas de outro ato ou o fim em falta, quase todos até 1981 ou da segunda leitura. Foi por isso que se puseram de parte os que não têm assinatura. Os que têm linhas trocadas mas assinatura continuam lá.
- **O OCR não foi corrigido** e a taxa de erro não se mediu. Os quadros de números saem muitas vezes ilegíveis. Uma página (a 23 do `I-1986-044-S0`) está danificada no PDF e ficou em branco.

### Os nomes

`scripts/joacores_nomes.py` não corta nada: separa os atos em que aparece alguma coisa de um particular (nome, morada, documento) ou que o OCR leu mal. Quem exerce um cargo público, as ruas, as escolas e as empresas com nome de pessoa não contam.

| Época | Sem particulares à vista | Por rever |
|---|--:|--:|
| 1977 a 1987 | 2.585 | 1.532 |
| 1988 a 2001 | 5.112 | 2.486 |
| 2002 a 2025 | 4.654 | 995 |
| **Total** | **12.351** | **5.013** |

**Fugas.** Em amostras anteriores escaparam donos de prédios, nomes partidos na mudança de linha, representantes de sindicatos, um bilhete de identidade e casas atribuídas a pessoas. As regras passaram a apanhá-los. Na última amostra, de 3.000 atos ao acaso entre os prontos (1.000 por época), procuraram-se nomes por outro caminho e leram-se os que apareceram: **1 fuga em 3.000**, uma casa atribuída a uma pessoa, também já apanhada. Com 1 em 3.000, até cerca de 0,19 % ainda é compatível com a amostra (uns 20 atos nos 12.351).

Ressalvas: a procura parte de uma lista de nomes próprios, por isso não vê um nome que não esteja na lista ou que o OCR tenha estragado. Não foi uma leitura integral. Ficam nos prontos os nomes de quem exerce ou é nomeado para um cargo público, e os de quem dá nome a uma empresa.

## O que falta decidir

1. **Publicar os prontos:** decidido a 23/12, todos, com aviso de OCR nos digitalizados. Aplicados no mesmo dia (abaixo).
2. **Os 5.013 por rever:** 2.329 estão limpos (no fim). Desses, 575 estão publicados desde 23/12 e 1.746 ficam guardados, por decisão do João. Os outros ficam só com os metadados.
3. **Os 273 textos do DRE** foram aplicados a 23/12 (acima). Onde houver os dois, vale o do DRE. Os outros 91 continuam por rever.
4. **As condições do site:** leu-se o `robots.txt`; os termos não, porque a página está atrás da verificação. O artigo 16.º do Decreto Legislativo Regional n.º 25/2003/A diz que a edição é «um serviço público, de acesso universal e gratuito», e os textos legais não são protegidos pelo direito de autor (artigo 8.º, n.º 1, do CDADC). O João decidiu a 22/12 não pedir uma cópia ao Jornal Oficial.

## Pôr o texto nos registos (23/12)

`scripts/joacores_preparar.py` faz a lista e `leis-portugal collect joacores --aplicar FICHEIRO` grava-a. Dos 12.351 prontos saem 290 para que o DRE já tem texto (234 a aplicar, 56 por rever) e 13 em que uma segunda procura encontrou particulares ou dados deles. Dos 12.048 que ficaram saíram mais três, já depois de aplicados, por terem a morada de uma casa ligada a uma pessoa. Ficam 12.045: 7.682 de OCR e 4.363 com o texto do próprio PDF.

Experimentado numa cópia dos registos dos Açores: 12.048 gravados, validação sem erros, e uma segunda execução não muda nada. **Aplicado no `data/` a 23/12, depois dos 273 do DRE: 12.048 gravados, nenhum sem registo nem com id diferente**, e o acervo passou na validação sem erros. Três voltaram logo a seguir a ter só os metadados (acima): ficam 12.045. O índice e o Hugging Face ainda não mudaram.

- **Formato:** as linhas do jornal juntam-se em parágrafos, e os artigos ficam em cabeçalhos, como nos registos do DRE. Os artigos de outro diploma citados numa alteração ficam como texto.
- **Artigos:** 1.884 atos têm cabeçalhos de artigo. Em 109 a numeração não segue a ordem, por citações sem aspas ou números mal lidos pelo OCR. Não foram corrigidos à mão.
- **Nomes:** a procura de particulares foi repetida no texto final, porque juntar as linhas pode juntar um nome partido. A regra marcou 43 atos, vistos um a um: num deles o nome era de um particular e nos outros de titulares de cargos ou de empresas. Viram-se também os nomes desculpados por caberem no de um titular conhecido, quando não estavam junto de um cargo: saíram mais 12 atos (um dono de prédio, um vizinho, firmas em nome próprio e dois com a residência de um titular). Os 13 continuam só com os metadados. É uma regra com listas de nomes, não uma leitura integral.
- **Leitura:** vistos 16 atos já formatados. Os quadros ficam uma linha por célula ou por linha do jornal, e o OCR deixa algum lixo no fim de atos de 1977 a 1981.

Antes, em todos: «O DRE não tem o texto deste diploma nem o PDF; este registo tem só os metadados.» Depois, no Despacho Normativo n.º 55/2011:

> Texto tirado do PDF do número completo do Jornal Oficial: os quadros podem estar desformatados. Faz fé o documento original. [Ver o número do jornal](https://jo.azores.gov.pt/pdf/jornais/I-2011-106-S0.pdf)
>
> Os preços dos combustíveis têm incidência no custo de vida das populações, razão pela qual o Governo Regional tem procurado que sejam os mais baixos possíveis.

## Limpar os atos por rever (23/12)

`scripts/joacores_limpar.py` troca os nomes de particulares por iniciais e os números e moradas por reticências, até uma leitura nova não encontrar ninguém. Ficam os titulares de cargos públicos que assinam ou que já se conhecem dos atos prontos. Os textos passaram depois por mais cortes e leituras.

**O que se publicou (23/12).** Em cada uma das duas últimas amostras (200 atos cada, sem repetição) ainda havia 1 ato com dados que apontavam para uma pessoa. Os dois eram dos 1.746 atos que falam de particulares; dos 94 que calharam nos outros 583, nenhum tinha. O João decidiu publicar só os 583. Leram-se por inteiro:

| | Atos |
|---|--:|
| Publicados (commit d7a5983020b) | 575 |
| Já tinham o texto do DRE, que vale | 3 |
| De lado, na dúvida | 5 |
| Guardados, por falarem de particulares | 1.746 |
| **Total** | **2.329** |

Foi uma só leitura, feita pelo Claude, e as frases repetidas entre atos leram-se uma vez. Os números abaixo são os da limpeza antes destes passos.

| | Atos |
|---|--:|
| Limpos | 2.329 (577 de 1977-1987, 963 de 1988-2001, 789 de 2002-2025) |
| Retidos: OCR ilegível, onde um nome estragado não se reconhece | 2.451 |
| Retidos: currículos, mapas de proprietários, moradas de emigrantes, nomes que sobram | 233 |
| **Total** | **5.013** |

**Fugas.** Cada versão da regra foi medida em atos tirados ao acaso, com outra semente, a ver todas as palavras com maiúscula que uma lista de nomes e apelidos reconhece. Cada fuga encontrada deu uma correção: apelidos com o nome próprio mal lido pelo OCR, letras espaçadas nos mapas de expropriação, moradas nos Estados Unidos e no Canadá, apelidos em maiúsculas. Na última amostra (400 atos, 200 de PDF e 200 de OCR) havia 1 fuga, o nome de um vizinho com um apelido em minúscula. Foi corrigida e tem teste, mas a versão final não foi medida outra vez.

Ressalvas:
- A procura vê só palavras das listas: um nome que o OCR estragou por completo pode ter passado. Não foi uma leitura integral.
- Ficam os nomes de empresas, mesmo os que são o nome de alguém («… & Filhos, Lda.»), e a rua ou a matriz de prédios sem dono à vista.
- **A regra corta a mais:** lugares, festas, plantas e escolas com nome de pessoa também passam a iniciais, e num calendário venatório ou de touradas isso estraga o texto.
- O sumário destes atos vem do DRE e já está publicado; não foi tratado aqui.

As regras novas foram também passadas aos 12.048 textos já escolhidos: saíram os três com a morada de uma casa ligada a uma pessoa (acima).

## Sumários com dados de particulares (23/12)

Os sumários vêm do DRE e já eram públicos antes de haver texto. Muitos dizem a quem foi dada uma casa, um empréstimo ou uma licença, e alguns dizem onde fica a casa.

- **Procura:** nos 28.353 registos dos Açores com sumário, 994 tinham um nome por reconhecer ou uma casa. Uma segunda procura, mais larga, juntou 368. Leu-se o trecho à volta de cada nome (Claude, uma só leitura); nas 368, só depois de tirar os casos que uma regra dava por lugares ou cargos.
- **Cortados:** 289. São 31 de casas, 75 de apoios, terrenos e heranças, 56 de contratos com pessoas em nome próprio, 125 de pessoal sem cargo de chefia e 2 com um número de identificação.
- **Ficam:** membros do Governo, diretores, delegados, chefes de gabinete, representantes e administradores nomeados, empresas com forma jurídica (Lda., S.A.), escolas, ruas e prédios classificados com nome de pessoa. Na dúvida cortou-se.
- **No texto:** 82 dos 289 têm texto com os mesmos dados, que saem também, mesmo quando o texto traz o nome por inteiro. Quem assina fica.
- **Ensaio numa cópia dos 289 registos:** 289 mudados, nenhum dos nomes cortados do sumário ficou no texto, e a segunda corrida não muda nada. **Aplicado no `data/` a 23/12**, com o mesmo resultado: 289 mudados.
- **Já publicado:** os 289 estão na exportação de 27/11 do GitHub. No índice do Hugging Face estão 84, segundo a cópia local da versão de 18/12, que é a última publicada; o alojamento não foi consultado.
- **Não visto:** os sumários do resto do acervo. A 2.ª Série nacional tem atos do mesmo género.
- **Limite:** a lista cobre os casos encontrados. Um nome que nenhuma das duas procuras reconheceu continua lá.
