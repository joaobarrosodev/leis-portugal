# Atos da UE em falta no acervo (23/12/2026)

Regulamentos, diretivas e decisões (CELEX `3AAAA[RLD]NNNN`) que o CELLAR tem e o acervo não. Lista feita com `leis-portugal collect eurlex-lista`. Nada foi ainda recolhido para o `data/`.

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
- **O reconhecimento de texto tem erros** («n?» por «n.º», espaços a mais nos números), e as páginas do PDF trazem às vezes o fim do ato anterior ou o início do seguinte. Falta o passo que corta o ato e o passa a artigos.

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

## A descarga

- **Tempo:** 0,65 s por ato e por sessão (n = 200, duas sessões em paralelo). Para tudo, cerca de 24 horas de uma sessão, 12 com duas.
- **Limite da fonte:** com três ou quatro consultas de lista em paralelo, o CELLAR respondeu duas vezes HTTP 202, sem dados. Com uma, nunca. O coletor espera e repete, e a descarga deve correr com duas sessões no máximo.
- **Espaço:** cerca de 0,7 GB guardados (7,8 KB por ato em português e 2,9 KB nos outros, comprimidos). Passam pela rede uns 25 GB de PDF e HTML; dos PDF guarda-se o texto, o endereço e o SHA-256.
- **Por traduzir:** 59.695 atos, com uma média de 5.768 caracteres (n = 100; erro-padrão 1.141; mediana 3.600). São cerca de 340 milhões de caracteres, entre 210 e 480 milhões. Destes atos, 44.359 (74 %) têm a marca `EPH`.

## Antes de entrar no repositório

Há atos com nomes de pessoas (sanções, nomeações). Os textos ficam fora do repositório até passarem pela limpeza e se medir o que escapa. Não se contou ainda quantos são.
