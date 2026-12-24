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
| Tribunal de Justiça | 15.534 | 12.705 | 2.076 | 753 | 0 |
| Tribunal Geral | 10.058 | 4.383 | 1.880 | 2.482 | 1.313 |
| Tribunal da Função Pública | 720 | 243 | 56 | 420 | 1 |
| **Total** | **26.312** | **17.331** | **4.012** | **3.655** | **1.314** |

- Dos 17.331 em português, 1.036 são abreviados: nenhuma das línguas vistas traz a fundamentação.
- Dos 3.655 só noutra língua, 1.702 estão em francês.
- Em 1.142 dos que ficaram noutra língua há um texto oficial português abreviado, guardado em `resumo_pt`.
- Por traduzir: 7.667 acórdãos, 327,5 milhões de caracteres (62,6 milhões do Tribunal de Justiça).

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

Ao todo são 45.212 documentos: 29.447 em português, 13.943 por traduzir (468,2 milhões de caracteres) e 1.822 sem ficheiro no CELLAR.

«Só em inglês» e «só noutra língua» dizem a língua escolhida pela regra acima. Em 298 dos acórdãos que ficaram noutra língua há um ficheiro inglês, mas mais curto do que a regra pede.

- O CELLAR responde HTTP 202 sem dados quando recebe pedidos a mais. O coletor espera e repete, e para ao fim de três listagens recusadas seguidas.

## Dois textos trocados na fonte

No CELLAR, o texto inglês do acórdão 65/69 e o português do 262/87 são os de outros processos. Encontraram-se ao comparar o número do processo na abertura com o do título, em todos os acórdãos e despachos: os outros casos em que os números não batiam são gralhas, processos apensos ou recursos. As conclusões não foram vistas. O coletor salta estes dois ficheiros (`SWAPPED_AT_SOURCE`) e usa a língua seguinte: o 65/69 ficou em francês e o 262/87 em inglês, abreviado.

## A limpeza dos nomes

`leis-portugal anonimizar-tjue` (`src/leis_portugal/services/anonimizacao_tjue.py`) grava uma cópia limpa em `recolhas/tjue-limpo/` e não altera os originais. A limpeza das decisões portuguesas não serve aqui: estes textos vêm em muitas línguas e, até 2018, com os nomes das partes por extenso.

- **Aprende primeiro com a recolha inteira:** quem são os juízes e advogados-gerais (pela composição do tribunal), que partes de cada processo são pessoas e quais são empresas (pelo título e pelo texto).
- **Depois tira de cada texto:** as partes que são pessoas, os advogados e agentes, as testemunhas e funcionários, os nomes de particulares nas citações de outros processos, os contactos, as moradas, a residência e as datas de nascimento. Os nomes ficam pelas iniciais («J... V...»).
- **Ficam:** juízes, advogados-gerais e secretários, empresas e instituições, e os autores de obras citadas.
- **Na dúvida corta.** Por isso desaparecem alguns nomes de empresas, marcas e terras, e também os nomes de particulares por que certos acórdãos são conhecidos. O número do processo e o ECLI ficam sempre.

A pasta `substituicoes/` tem os nomes originais e nunca sai da máquina.

### O que ainda escapa

Leram-se amostras ao acaso, cada uma de documentos que não tinham servido para afinar as regras. Conta-se o documento em que ficou pelo menos um apelido de um particular (advogados e agentes incluídos; autores de obras não). A leitura foi feita pelo Claude, com a ajuda de uma lista das palavras com maiúscula pouco comuns, por isso é um limite inferior.

| Amostra | n | Documentos com um apelido que escapou |
|---|--:|--:|
| 1.ª (semente 777) | 100 | cerca de 21 |
| 2.ª (semente 888) | 100 | cerca de 17 |
| 3.ª (semente 999) | 100 | 12 ou 13 |
| 4.ª (semente 1234), a última que se leu | 100 | 9 |

Depois de cada leitura corrigiram-se as regras e limpou-se tudo de novo, por isso cada número vale só para a versão que se leu. Com n=100, os 9 da última amostra querem dizer entre cerca de 5 % e 16 % (intervalo de confiança de 95 %), e a diferença entre a 3.ª e a 4.ª amostra pode ser só acaso.

Na 4.ª amostra, seis dos nove documentos citam outro processo pelo apelido de uma parte, dois trazem o mesmo agente de um Governo, que tem o apelido de um juiz, e um traz um nome declinado em letão. As regras mudaram depois desta leitura, por causa das traduções, e a recolha limpou-se de novo. Os originais não voltaram a ser medidos com as regras novas: os 9 em 100 valem para a versão anterior.

### As traduções

`leis-portugal anonimizar-tjue --traducoes FICHEIRO...` limpa as traduções, depois de a recolha estar limpa, e grava-as em `<saida>/traducoes/`. Além das regras, tira da tradução os nomes que já tinham saído do original do mesmo processo. A 23/12/2026 limparam-se assim os 2.829 acórdãos do Tribunal de Justiça já traduzidos.

Depois passa uma segunda regra, ao contrário da primeira: corta-se toda a palavra com maiúscula que não se prove ser pública (`services/nomes_publicos_ue.py`). Provam-na ser palavra comum, país, instituição, firma com forma jurídica, juiz ou advogado-geral a aparecer como tal, terra (`config/terras-ue.txt`, da GeoNames) ou nome revisto (`config/nomes-publicos-ue.txt`). Para fazer esta última lista leram-se, com uma frase de contexto, as palavras que ficavam por provar; o que é ou pode ser uma pessoa ficou de fora.

Leram-se quatro amostras ao acaso, sem documentos repetidos nem usados para afinar. Conta-se à parte o documento em que ficou a terra ou a morada de um particular.

| Amostra de traduções | n | Com um apelido que escapou | Com a terra ou a morada |
|---|--:|--:|--:|
| 1.ª (semente 4242) | 100 | 12 | não se contou |
| 2.ª (semente 8181) | 100 | 4 | pelo menos 8 |
| 3.ª (semente 9393), só com a primeira regra | 100 | 5 | 2 |
| 4.ª (semente 2027), com a segunda regra | 100 | 3 | 4 |

Os 3 da última querem dizer entre cerca de 1 % e 9 % (intervalo de confiança de 95 %), e os 4 com terra ou morada entre cerca de 1 % e 10 %. As diferenças entre a 2.ª, a 3.ª e a 4.ª amostras podem ser só acaso, com este n. O efeito da segunda regra vê-se melhor nos mesmos 100 documentos da 4.ª: sem ela ficariam 6 com um apelido e 5 com terra ou morada. Entre a 1.ª e a 2.ª leram-se mais 300 traduções só para afinar.

Na 3.ª amostra, os cinco são um professor que assistia uma parte, o representante de uma empresa, um de vários armadores numa lista e dois processos citados pelo apelido de um funcionário. As duas terras são a morada desse professor e a cidade de uma parte.

Na 4.ª, os três são os arguidos de uma lista (dois têm apelidos que também são palavras noutra língua), um funcionário que anos depois foi juiz do Tribunal, por isso passa por membro, e uns comerciantes citados só pelo apelido, que podem ser firmas. As terras são a casa de dois funcionários, a cidade de um terceiro e um código postal.

O preço da segunda regra é cortar nomes públicos. Na 4.ª amostra cortou 81 palavras em 34 documentos, e a maior parte (cerca de 54) era claramente pública (localidades, firmas, instituições, palavras estrangeiras). Essas juntaram-se à lista, e passou a cortar-se também o apelido que vem depois de duas iniciais. Estas duas mudanças são posteriores à leitura e não foram medidas.

#### As conclusões

As 1.717 conclusões do Tribunal de Justiça traduzidas limparam-se a 23/12/2026 com as mesmas duas regras. Como citam muitos autores, processos e palavras estrangeiras, a segunda regra cortava a mais. Guardaram-se 100 ao acaso (semente 3101) e leram-se, nas outras, as 1.622 palavras cortadas. Juntaram-se à lista revista cerca de 660 nomes públicos, e passou a provar-se público o nome do advogado-geral que vem logo a seguir ao cargo e o verbo na primeira pessoa ou na segunda do plural. O que ainda se corta são sobretudo autores de obras e processos citados pelo nome da parte.

Das 100 guardadas, três já tinham servido para afinar as regras, em inglês, e não contam. Nas outras 97, com a mesma forma de contar, 5 ficaram com um apelido de um particular (intervalo de confiança de 95 %: entre cerca de 2 % e 12 %) e 4 com uma terra que pode ligar-se a uma pessoa (entre cerca de 1 % e 10 %). Sem a segunda regra, seriam 12 com um apelido. Os cinco são três processos citados pelo nome da parte (dois deles estrangeiros ou mal lidos na digitalização), um diretor da Comissão, que se contou por prudência, e um comerciante que pode ser firma.

Depois da leitura, passou a cortar-se também a palavra pouco comum que vem a seguir a «Sr.» ou «Dr.». Tirou mais 15 nomes das conclusões e 7 dos acórdãos, quase todos de pessoas, e fecha um dos cinco casos. Não foi medido numa amostra nova.

#### Acórdãos e conclusões, segunda volta

Ainda a 23/12/2026, o João viu os quatro casos das conclusões com uma terra e entendeu que não identificam ninguém. Uma terra dita de passagem (onde alguém votou, foi ao médico ou estava segurado) deixa de contar como fuga. As moradas e o que vem a seguir a «residente em» continuam a sair.

Apertaram-se depois os apelidos. Sai a palavra pouco comum a seguir a «senhor», «testemunha» ou «grossista», a que dá nome a um processo citado, e o apelido que também é palavra, salvo se estiver na lista revista. A lista cresceu cerca de 370 palavras.

Guardaram-se antes 100 traduções ao acaso (semente 5521; 37 conclusões e 63 acórdãos), entre as que nunca tinham sido lidas por inteiro. Algumas palavras soltas destas podiam já ter sido vistas ao fazer a lista. Em 3 ficou um apelido de um particular (intervalo de confiança de 95 %: entre cerca de 1 % e 9 %): um gerente com o mesmo apelido da firma, uma parte numa lista de nomes e um processo citado pelo nome da parte. A versão anterior deixava 2 nas mesmas 100, porque o apelido da lista voltou a aparecer por ter entrado na lista de palavras revistas. **Nesta amostra as regras novas não baixaram o número.** O que se sabe que fizeram está fora dela: por exemplo, tiraram o comerciante das conclusões e do acórdão 107/82.

Depois da leitura corrigiram-se os dois primeiros casos e uma morada («residente em ..., Luxemburgo-…»). O processo citado continua a passar, porque há uma firma com o mesmo nome. Isto não foi medido numa amostra nova.

Duas execuções seguidas sobre os acórdãos deram textos diferentes em 23 dos 2.829. Nos 12 que se viram, quase todas as diferenças eram firmas e instituições cortadas numa e não na outra. A causa não foi procurada.

#### Leitura à mão do que sobra

Como as regras deixaram de baixar o número, a 23/12/2026 leu-se a lista das palavras com maiúscula que sobravam nas 4.546 traduções (18.614 palavras diferentes) e fez-se uma segunda procura, à parte, por partes de processos, processos citados, iniciais, títulos e nomes completos. Encontraram-se cerca de 50 particulares, quase todos em processos citados pelo apelido, em processos antigos de funcionários ou com o mesmo apelido de um juiz. Cortam-se por uma lista feita à mão (`--particulares`), que tem nomes reais e por isso fica fora do git.

Juntou-se também uma regra: sai a terra a seguir a «nasceu em», «reside em» e «vivia em», e fica o país. Ao todo são mais 404 cortes, em 114 documentos.

| Amostra ao acaso | O que mede | Com nome de um particular | Com terra de nascimento ou de residência |
|---|---|--:|--:|
| 100, semente 7717 | documentos deixados fora da leitura à mão: só as regras | 4 | 1 |
| 100, semente 6613 | documentos nunca lidos por inteiro, depois da leitura à mão e da regra nova | 1 | 1 |

Os intervalos de confiança de 95 % para os nomes são de cerca de 1 % a 10 % na primeira e de 0 % a 5 % na segunda. Sobrepõem-se: a descida é provável, mas não está provada com 100 documentos. Contou-se com rigor: na primeira, dois dos quatro casos são discutíveis (clientes de uma fábrica com nome de pessoa e o título de um deputado europeu), e o único da segunda também (um importador tratado só pelo apelido).

Quem leu foi sempre o Claude, a partir de listas de nomes e não do texto corrido, por isso os números são um limite inferior. Os casos das duas amostras e as terras de residência que se encontraram com uma procura parecida foram cortados depois, sem nova medição.

#### Segunda leitura das traduções e textos que já estavam em português

A 23/12/2026 repetiu-se a leitura nas 4.546 traduções e fez-se a mesma nos 22.439 acórdãos e conclusões do Tribunal de Justiça que já tinham texto em português. Nestes leram-se duas listas de palavras, 8.768 nomes de processos citados, 718 nomes completos, 1.406 nomes com inicial e as linhas das partes. Mudaram 1.722 documentos. Juntou-se uma regra: sai a rua e o número do escritório dos advogados (cerca de 310 moradas nas traduções e 576 nos textos em português).

| Amostra ao acaso | n | Com nome de um particular | Com morada, terra de nascimento ou de residência |
|---|--:|--:|--:|
| Traduções (semente 8101), depois da segunda leitura | 100 | 1 | nenhuma de particulares; 5 ou 6 com a morada ou a terra do escritório de um advogado |
| Já em português (semente 2412), depois das duas primeiras listas | 100 | 5 | 2 |
| Já em português (semente 3307), depois de todas as leituras | 100 | 1 | 0 |

O intervalo de confiança de 95 % de 1 em 100 é de cerca de 0 % a 5 %. Nos textos em português não se mediu antes destes cortes, e a descida de 5 para 1 pode ainda ser em parte acaso. Os casos das três amostras foram cortados depois, sem nova medição. Valem as ressalvas de cima: quem leu foi o Claude, a partir de listas, e os números são um limite inferior.

As amostras cobrem só o texto principal. Os títulos e os 481 documentos com relatório de audiência em anexo ainda tinham nomes já cortados no texto: passaram pelos mesmos cortes no fim, mas não foram medidos nem lidos por inteiro.

Quase tudo o que restava estava em processos citados pelo apelido de uma parte que também é nome de firma, de terra ou de juiz, e que por isso passava por público. Estes cortes dos textos em português fizeram-se com listas de nomes reais, fora do git: `anonimizar-tjue` sozinho não os repete.

#### Leitura dos textos em português do Tribunal Geral, da Função Pública e dos despachos

A 23/12/2026 aplicaram-se as mesmas listas aos 7.008 textos em português que faltavam (4.383 acórdãos do Tribunal Geral, 243 da Função Pública e 2.382 despachos dos três tribunais) e leram-se as que são só deles: 4.124 palavras novas, 1.617 nomes de processos citados, 94 nomes completos, os nomes com inicial e as linhas das partes. Mudaram 737 documentos.

| Amostra ao acaso | n | Com nome de um particular | Com terra de residência ou morada |
|---|--:|--:|--:|
| Semente 4519, depois das leituras | 100 | 3 | 1 |

O intervalo de confiança de 95 % de 3 em 100 é de cerca de 1 % a 9 %. Os casos encontrados foram cortados depois, sem nova medição. Valem as ressalvas de cima, e a amostra cobre só o texto principal.

Dois achados que a leitura por palavras não via:

- **Letras separadas por espaços.** Em 26 textos de 2010 e 2011, quase todos da Função Pública, o próprio ficheiro do tribunal traz as palavras partidas («d ecisão da C omissão»), e os apelidos também. Um dos três casos da amostra era deste tipo. Cortaram-se com uma procura que ignora os espaços. Estes textos continuam partidos: corrigi-los é um trabalho à parte.
- **Listas de sanções.** Transcrevem passaportes, números de identificação, datas de nascimento e moradas de pessoas. Cortaram-se em 15 documentos, três deles do Tribunal de Justiça. As datas de nascimento ditas no meio do texto ficam, porque nalguns processos são a própria questão.

## O que falta

- Baixar o que escapa na limpeza de nomes: pelo critério do projeto só pode ficar um primeiro nome solto, e ainda pode ficar algum apelido. Falta limpar e ler da mesma forma as traduções do Tribunal Geral, da Função Pública e dos despachos, quando estiverem feitas. Nada se publica antes disso e do sim do João.
- A tradução, que o João decidiu a 23/12/2026 avançar já, como passo separado: guarda-se sempre o original, e a tradução fica marcada como automática e não oficial.
