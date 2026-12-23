# Recolha dos tribunais da União Europeia

Decisão do João a 23/12/2026: recolher os acórdãos do Tribunal de Justiça da UE e, para tudo o que for europeu, usar a versão portuguesa quando existe. Quando não existe, recolhe-se a inglesa, que se traduz depois.

O coletor é o `leis-portugal collect tjue` (`src/leis_portugal/sources/tjue.py`). A fonte é o CELLAR, a mesma dos atos da UE, com até 4 sessões em paralelo e 0,3 s entre pedidos. Grava em `recolhas/tjue/`, fora do `data/` e do git, e guarda os ficheiros recebidos em `recolhas/tjue/bruto/`, para se converter de novo sem voltar a pedir.

## O catálogo não diz se o texto português está completo

O catálogo dá uma «expressão» portuguesa a quase todos os documentos, mas isso só garante o título. Em 23/12/2026 comparou-se o tamanho do texto português com o do inglês, numa amostra ao acaso de 120 acórdãos com ficheiro de texto nas duas línguas (20 por época, semente 20261223):

| Ano do processo | n | Português com menos de 60 % do inglês |
|---|--:|--:|
| 1953–1969 | 20 | 16 |
| 1970–1979 | 20 | 13 |
| 1980–1985 | 20 | 0 |
| 1986–1989 | 20 | 0 |
| 1990–1999 | 20 | 0 |
| 2000–2009 | 20 | 1 |

Os textos curtos lidos só têm o objeto e a decisão («É negado provimento ao recurso»), sem a fundamentação. A amostra não cobre os processos posteriores a 2009 nem os acórdãos sem ficheiro português.

## Como se escolhe a língua

1. Português, se o texto tiver 8.000 caracteres ou mais, ou pelo menos 60 % do tamanho do maior texto encontrado.
2. Inglês, com a mesma regra. O resumo oficial português guarda-se em `resumo_pt`.
3. Quando também o inglês falta ou é um resumo, a língua do processo, o francês e depois as outras.

Cada registo diz a língua (`lingua`), se precisa de tradução (`precisa_traducao`) e o estado: `integral`, `abreviado` (nenhuma das línguas vistas traz a fundamentação) ou `sem_texto` (o CELLAR não tem ficheiro). O relatório para audiência e as conclusões do advogado-geral que venham no mesmo ficheiro ficam em `anexos`.

Ressalvas:
- a escolha faz-se pelo tamanho, não pela leitura: um texto português cortado mas com mais de 8.000 caracteres passa por completo;
- os textos ingleses até meados dos anos 80 vêm em maiúsculas, como estão no CELLAR;
- as tabelas ficam com uma célula por linha.

## O que se recolheu

Acórdãos, recolha completa de 23/12/2026 (o catálogo também traz sumários e resumos com o mesmo tipo, que ficam de fora):

| Tribunal | Acórdãos | Em português | Só em inglês | Só noutra língua | Sem ficheiro no CELLAR |
|---|--:|--:|--:|--:|--:|
| Tribunal de Justiça | 15.534 | 12.706 | 2.076 | 752 | 0 |
| Tribunal Geral | 10.058 | 4.383 | 1.880 | 2.482 | 1.313 |
| Tribunal da Função Pública | 720 | 243 | 56 | 420 | 1 |
| **Total** | **26.312** | **17.332** | **4.012** | **3.654** | **1.314** |

- Dos 17.332 em português, 1.036 são abreviados: nenhuma das línguas vistas traz a fundamentação.
- Dos 3.654 só noutra língua, 1.701 estão em francês.
- Em 1.142 dos que ficaram noutra língua há um texto oficial português abreviado, guardado em `resumo_pt`.
- Por traduzir: 7.666 acórdãos, 327,5 milhões de caracteres (62,6 milhões do Tribunal de Justiça).

Despachos e conclusões, recolha completa do mesmo dia:

| | Documentos | Em português | Só em inglês | Só noutra língua | Sem ficheiro no CELLAR |
|---|--:|--:|--:|--:|--:|
| Despachos do Tribunal de Justiça | 3.589 | 1.074 | 932 | 1.572 | 11 |
| Despachos do Tribunal Geral | 3.325 | 1.257 | 538 | 1.035 | 495 |
| Despachos do Tribunal da Função Pública | 533 | 51 | 56 | 426 | 0 |
| Conclusões dos advogados-gerais | 11.453 | 9.734 | 1.693 | 24 | 2 |
| **Total** | **18.900** | **12.116** | **3.219** | **3.057** | **508** |

- Dos 2.382 despachos em português, 553 são abreviados.
- Dos 3.057 só noutra língua, 942 estão em francês.
- Por traduzir: 4.559 despachos (96,8 milhões de caracteres) e 1.717 conclusões (43,9 milhões).

Ao todo são 45.212 documentos: 29.448 em português, 13.942 por traduzir (468,2 milhões de caracteres) e 1.822 sem ficheiro no CELLAR.

«Só em inglês» e «só noutra língua» dizem a língua escolhida pela regra acima. Em 298 dos acórdãos que ficaram noutra língua há um ficheiro inglês, mas mais curto do que a regra pede.

- O CELLAR responde HTTP 202 sem dados quando recebe pedidos a mais. O coletor espera e repete, e para ao fim de três listagens recusadas seguidas.

## O que falta

- A limpeza de nomes, contactos e identificadores (`leis-portugal anonimizar`) e a medição do que escapa. Os acórdãos trazem nomes de pessoas singulares, sobretudo os mais antigos. Nada se publica antes disso e do sim do João.
- A tradução, que o João decidiu a 23/12/2026 não fazer por agora. Quando se fizer, é um passo separado: guarda-se sempre o original, e a tradução fica marcada como automática e não oficial.
