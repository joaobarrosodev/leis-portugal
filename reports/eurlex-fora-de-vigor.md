# Atos da UE em falta no acervo (23/12/2026)

Regulamentos, diretivas e decisões (CELEX `3AAAA[RLD]NNNN`) que o CELLAR tem e o acervo não. Lista feita com `leis-portugal collect eurlex-lista`. A lista é anterior à gravação: a 23/12 entraram depois no `data/` 71.880 atos em português, em duas vezes (ver «Nomes de pessoas» e «Os atos que estavam retidos»). A 29/12 entraram mais 15.305, traduzidos (ver «Os atos traduzidos»). Os outros textos estão fora do repositório.

## Quantos e em que língua

Faltam **131.853**: 114.878 regulamentos, 16.754 decisões e 221 diretivas. Conta-se a língua só quando há ficheiro com texto ou PDF, e não a simples ficha no catálogo.

| Ano do CELEX | Em falta | Português | Inglês, sem português | Só noutra língua | Sem ficheiro |
|---|--:|--:|--:|--:|--:|
| até 1957 | 21 | 4 | 0 | 17 | 0 |
| 1958 a 1972 | 16.519 | 131 | 1.141 | 15.196 | 51 |
| 1973 a 1985 | 44.887 | 1.518 | 43.338 | 0 | 31 |
| 1986 a 1999 | 45.807 | 45.805 | 1 | 1 | 0 |
| 2000 a 2009 | 17.535 | 17.534 | 1 | 0 | 0 |
| 2010 a 2026 | 7.084 | 7.084 | 0 | 0 | 0 |
| **Total** | **131.853** | **72.076** | **44.481** | **15.214** | **82** |

- Os 15.214 sem português nem inglês estão em francês, menos um, que só tem alemão. São quase todos anteriores à entrada do Reino Unido e da Irlanda (1973).
- Em português, 37.289 têm HTML e 34.787 só têm PDF. Em inglês, 9.591 e 34.890. Em francês, 81 e 15.132.

- **Conferência do total:** com os 55.483 que o acervo já tinha, dá 187.336. A contagem feita por outra consulta, a 22/12, dera 187.310. Os formatos e as línguas vêm quase todos de uma só passagem, e o CELLAR às vezes responde incompleto: o coletor volta a perguntar em que línguas há ficheiro antes de descarregar cada ato.

## O português traz o texto integral?

Amostras ao acaso dos atos em falta, a 23/12/2026:

- **65 em português, até 6 por década e formato** (35 com HTML e 30 só com PDF, de 1953 a 2001): todos os ficheiros se descarregaram e nenhum trazia só o título. Os 30 PDF trazem texto pesquisável, também os digitalizados, com o reconhecimento de texto feito pela fonte (pelo menos 1.219 caracteres por página). Viu-se o tamanho, o início e o fim de cada um; não se comparou com a página.
- **200 descarregados com o coletor** (100 em português e 100 nas outras línguas): nenhuma falha e nenhum PDF sem texto.
- **O HTML antigo perdeu quadros.** Em 11 dos 56 com HTML em português, no lugar do quadro ou da figura está só uma marca (`>POSIÇÃO NUMA TABELA>`, `>PIC FILE=`). Nesses o coletor guarda também o texto do PDF.
- **O reconhecimento de texto tem erros** («n?» por «n.º», espaços a mais nos números), e as páginas do PDF trazem às vezes o fim do ato anterior ou o início do seguinte. O coletor corta o ato pelo título e passa-o a artigos (ver «O que se descarregou»).

## Vigência

| O que o CELLAR diz | Atos |
|---|--:|
| Já não está em vigor | 50.050 |
| Não indica, mas marca o ato como `EPH` | 75.958 |
| Não indica nada | 5.822 |
| Em vigor (de 2026, a cargo da atualização diária) | 23 |

- `EPH` é uma marca interna da fonte (`resource_legal_comment_internal`), que se lê como «efémero»: preços, direitos niveladores e restituições de poucos dias. Esta leitura é nossa, porque não se encontrou documentação da marca. Dos 9.109 atos com a marca e com a vigência indicada, 9.108 já não vigoram. O 9.109.º é a Decisão 73/109 (`31973D0109`).
- Por isso, um ato com a marca e sem vigência indicada fica como `not_in_force`, com uma nota que diz de onde vem o estado.
- Os 5.822 sem nenhuma indicação ficam como `unknown`, e a pesquisa já avisa quando a vigência é desconhecida. Não se dá como revogado o que a fonte não diz.

## O que se descarregou (23/12/2026)

Descarregaram-se os **131.748** atos com ficheiro e já fora de vigor ou sem vigência indicada (os 131.853 menos 82 sem ficheiro e 23 em vigor), sem nenhuma falha por resolver. Releram-se todos pelo mesmo caminho da recolha normal:

| | Atos |
|---|--:|
| Em português | 72.053 |
| Em inglês | 44.481 |
| Em francês | 15.213 |
| Em alemão | 1 |
| Com texto | 131.627 |
| … dos quais com o texto tirado do PDF | 84.684 |
| Só com a ligação ao PDF (não tem texto, ou não se encontrou nele o título do ato) | 121 |
| Com texto, mas sem as imagens do original | 41 |

- **O texto dos PDF tem erros de leitura**, que se avisam em cada registo e não se corrigem. O corte pelo título não se comparou com a página, ato a ato: viram-se amostras.
- **Tempo:** cerca de 7 h 30 min, das 04:29 às 12:00 UTC, com a fonte em baixo duas vezes. Correram no máximo quatro sessões, com as consultas de metadados feitas uma a uma: com várias em paralelo, o CELLAR respondia HTTP 202, sem dados, ou demorava mais de um minuto.
- **Espaço:** 512 MB comprimidos. Dos PDF guardam-se as linhas de texto com a posição, o endereço e o SHA-256.
- **Por traduzir:** 59.695 atos, 44.359 deles com a marca `EPH`.

## Nomes de pessoas

Os textos com marcas de pessoas ficam fora do repositório até se tratarem os nomes. Procuraram-se em todos os textos:

| Marca | Atos |
|---|--:|
| Data de nascimento, documento de identificação, forma de tratamento com nome, nomeação, correio eletrónico ou telefone | 2.676 |
| Um de 141 nomes próprios comuns, seguido de apelido e fora das assinaturas | 2.196 |
| **Pelo menos uma das duas** | **4.325** |
| Nenhuma | 127.423 |

- O caso mais grave são as listas de sanções, com datas de nascimento e números de passaporte (18 atos com documentos). Os mais comuns são contactos de concursos de ajuda alimentar e nomeações para comités.
- Muitas marcas são falsas: vitelos «born on», a ilha de Jan Mayen, variedades de maçã, vinhas e empresas com nome de pessoa.
- **Correção (23/12):** esta primeira procura não chega. Deixou passar nomeações em que o nome vem sem «Senhor» antes, e nomes de particulares, como o de um queixoso. Uma amostra de 300 atos não o mostrou.
- **Segunda procura, só nos 68.513 em português com texto e sem marcas:** iniciais com apelido, nome seguido de apelido em maiúsculas, títulos de nomeação e de sanções, pares de palavras com maiúscula raros no conjunto e processos em tribunal citados. Saíram mais 3.579 atos, muitos por falso alarme (terras, empresas, variedades). Gravaram-se os 64.926 que ficaram, e ficaram retidos 7.904 no total, tratados depois (ver «Os atos que estavam retidos»).
- **O que escapa agora:** em 1.000 atos ao acaso, antes de tirar os que citam processos, viu-se um particular, num acórdão citado pelo apelido. Os 63 atos desse tipo saíram depois. Com um caso em 1.000, a verdadeira proporção podia ir até cerca de 0,6 % (95 % de confiança). O resto dos nomes vistos era de políticos e de quem assina.
- **Conferência com o detetor comum do projeto** (`atos_com_pessoas`, 23/12): em 3.000 atos do lote gravado, tirados ao acaso, o que assinalou era de lugares, empresas, produtos e titulares de cargos. Leram-se as linhas à vista, sem ler cada ato. O detetor de NIF, documentos e moradas (`identificadores`) não encontrou nada em 21.500 leituras ao acaso.
- **Por fazer:** nos atos sem português, a procura larga só se fez nos que já estão traduzidos (ver «Os atos traduzidos»). Nos restantes, a ausência de marcas não chega para publicar.

## Os atos que estavam retidos (23/12/2026)

Dos 7.904 retidos, 7.056 têm versão em português. Os outros 848 (728 em inglês e 120 em francês) seguem com a tradução. Nos 7.056 cortaram-se só os dados de particulares, e o resto do ato ficou como a fonte o dá:

| | Atos |
|---|--:|
| Gravados | 6.954 |
| … com pelo menos um corte | 3.540 |
| … sem nada a cortar (falso alarme da procura) | 3.414 |
| Continuam fora do repositório | 102 |

- **Marcas:** `[nome]`, `[data]`, `[número]` e `[contacto]`, num total de cerca de 19.590 cortes. Cada ato cortado di-lo em `notes`.
- **O que se corta:** todos os nomeados em atos de nomeação, também os políticos, e as pessoas de contacto, os comerciantes em nome próprio, os queixosos e quem representa empresas.
- **O que fica:** assinaturas de quem representa instituições, ministros e embaixadores no exercício do cargo, juízes, advogados-gerais e nomes de processos, empresas, navios, ruas, variedades e autores de obras citadas.
- **Os 102 de fora:** listas longas de pessoas, listas de sanções, moradas ou datas de nascimento e textos estragados.
- **Como se conferiu:** numa amostra ao acaso de 1.000 atos escapava um nome, que se cortou. Depois procurou-se nos 6.954, sem amostra: formas de tratamento, iniciais com apelido, nomes próprios abreviados e todos os nomes já cortados noutro ato. Apareceram mais 50 ocorrências em 28 atos, que saíram. Uma última amostra de 1.000 atos mostrou um apelido, numa lista de contactos de importadores, e a leitura dessa lista mostrou outro. Os dois saíram.
- **Ressalva:** leram-se as sequências com aspeto de nome, e não cada ato de uma ponta à outra. As amostras saíram do lote que se corrigiu, e a contagem não garante que não reste nenhum nome.
- Em dois atos os cortes tiraram mais de 20 % do texto (2007/144 e 2010/98).

## Os atos traduzidos (29/12)

Dos 59.695 atos sem versão portuguesa, traduziram-se 15.315 que não são de gestão corrente: 14.665 do inglês e 650 do francês. A tradução é automática (`claude-opus-5-6`), não é oficial e não tem valor jurídico. Cada registo di-lo em `version.kind: translation`, nas notas e no início do texto, com a ligação ao original.

| | Atos |
|---|--:|
| Traduzidos | 15.315 |
| De fora: o texto que a fonte serve é de outro ato | 10 |
| Gravados | 15.305 |
| Gravados com nomes ou contactos cortados | 371 |

- **O que se cortou:** todas as pessoas nomeadas ou substituídas nos 296 atos de nomeação, e, em 75 outros atos, pessoas de contacto, comerciantes em nome individual, notários e representantes de empresas. Ficam as marcas `[nome]` e `[contacto]`. O que fica à vista segue as regras dos atos que estavam retidos.
- **Como se conferiu:** em 1.000 atos ao acaso (semente 60129) não se viu nenhum particular; a verdadeira proporção pode ir até cerca de 0,4 % (95 % de confiança). Leu-se uma lista filtrada de nomes de cada ato, e não o texto de uma ponta à outra. Depois da amostra ainda se acharam e cortaram restos em 7 atos, quase todos de nomeações, por isso pode ter escapado algum nome.
- **Qualidade da tradução:** a conferência foi por trechos de amostras pequenas, e não ato a ato. Só o texto original é autêntico. Em 6.098 atos o texto vem do PDF, com o reconhecimento feito pela fonte, e pode ter erros de leitura.
