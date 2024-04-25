#### 8. Registo de tipo-15 de imagens palmares de resolução variável

O campo etiquetado de registo lógico de tipo-15 deve incluir e ser utilizado para efeitos de intercâmbio de dados de imagens palmares com campos de informação textual pré-estabelecidos e definidos pelo utilizador referentes à imagem digitalizada. As informações sobre a resolução de varrimento, a dimensão da imagem e outros parâmetros ou comentários necessários ao tratamento da imagem constam de campos etiquetados no interior do registo. As imagens palmares transmitidas a outros serviços serão tratadas pelos serviços receptores com vista a extrair a informação pretendida para efeitos de concordância.

Os dados das imagens devem ser colhidos directamente ao vivo (*live scan*) de uma pessoa com um sensor ou de um cartão com a impressão palmar ou outros suportes que contêm as impressões palmares da pessoa.

Qualquer que seja o método utilizado para obter imagens de impressões palmares, deve ser capaz de captar um conjunto de imagens de cada mão, nomeadamente a palma do escriba numa só imagem escaneada e toda a zona da palma desde o pulso até às extremidades dos dedos numa ou em duas imagens escanadas. Se forem utilizadas duas imagens para representar toda a palma, a imagem inferior deve reproduzir a área entre o pulso até ao topo da área interdigital (articulação metacarpo-falângica) e incluir as áreas tenar e hipotenar da palma. A imagem superior deve representar a área interdigital inferior até às extremidades dos dedos. Desde modo, assegura-se uma sobreposição adequada entre as duas imagens, ambas sobre a área interdigital da palma. Ao conferir a estrutura das cristas e minúcias contidas nesta área comum, o responsável pelo controlo pode concluir com elevado grau de certeza que se trata de imagens da mesma palma.

Dado que uma transacção de impressões palmares pode servir para fins diferentes, pode conter uma ou mais áreas para imagens da palma ou da mão. O conjunto completo de impressões palmares de uma pessoa incluirá de um modo geral a palma do escriba e a(s) imagem(ns) de toda a palma de cada mão. Uma vez que um campo etiquetado de registo lógico de imagem apenas pode conter um campo binário, será necessário um registo de tipo-15 para cada palma do escriba e um ou dois registos de tipo-15 para cada palma completa. Por conseguinte, serão necessários quatro a seis registos de tipo-15 para representar as impressões palmares de uma pessoa numa transacção normal.

Os parágrafos que se seguem descrevem os dados contidos em cada campo do registo lógico de tipo-15

No interior de um registo lógico de tipo-15, as entradas devem constar de campos numerados. Os primeiros dois campos do registo devem ser ordenados e o campo com os dados relativos à imagem deve constituir o último campo físico no registo. Para cada campo do registo de tipo-15, o quadro 8 indica o «código de condição» obrigatório «M» (*mandatory*) ou facultativo «O» (*optional*), o nome do campo, o tipo de caracteres, o tamanho do campo e os limites de ocorrência. O tamanho máximo em bytes do campo é dado na última coluna com um número de até três dígitos. O número de bytes aumenta em função do número de dígitos utilizados para o número de campo. As duas entradas na coluna «tamanho de campo por ocorrência» (*field size per occurrence*) incluem todos os separadores utilizados neste campo. A coluna «número máximo de bytes» (*maximum byte count*) inclui o número do campo, a informação e todos os separadores incluindo o carácter «GS».

Este campo ASCII obrigatório contém o número total de bytes de todo o registo lógico de tipo-15. O campo 15.001 indica o comprimento do registo, incluindo todos os caracteres de todos os campos contidos no registo, bem como os separadores de informação.

Este campo ASCI obrigatório destina-se a identificar a impressão palmar contida no registo. Este IDC deve corresponder ao IDC encontrado no campo conteúdo (CNT) do registo de tipo-1.

Este campo ASCII obrigatório de um byte destina-se a descrever a forma como a informação relativa à imagem palmar foi obtida. Deve ser introduzido neste campo o código adequado do quadro 9.

Este campo ASCII obrigatório conterá a identificação da administração ou entidade que captou em primeiro lugar a imagem facial contida no registo. Regra geral, constará deste campo o identificador do serviço originador (ORI) que captou a imagem. Compõe-se de dois elementos de informação com o seguinte formato: *CC/serviço*:

O primeiro elemento de informação contém o código de país da Interpol com dois caracteres alfanuméricos. O segundo elemento, *serviço*, é uma identificação do serviço em texto livre, que comporta até um máximo de 32 caracteres alfanuméricos.

Este campo ASCII obrigatório deve indicar a data de captação da imagem palmar. A data deve ser indicada com oito algarismos no formato CCAAMMDD. A sequência «CCAA» corresponde ao ano em que a imagem foi captada; os caracteres «MM» representam as casas das décimas e unidades do mês e os caracteres «DD» as casas correspondentes às décimas e unidades do dia do mês. Por exemplo, «20000229» representa 29 de Fevereiro de 2000. A data completa deve ser uma data real.

Este campo ASCII obrigatório indica o número de píxeis numa linha horizontal da imagem transmitida.

Este campo ASCII obrigatório indica o número de linhas horizontais da imagem transmitida.

Este campo ASCII obrigatório indica as unidades utilizadas para descrever a frequência de captação da imagem (densidade de píxeis). O valor «1» neste campo indica o número de píxeis por polegada e o valor «2» o número de píxeis por centímetro. O valor «0» neste campo indica a ausência de escala. Nesse caso, o quociente de HPS/VPS indica o rácio do aspecto do píxel.

Este campo ASCII obrigatório deve conter a densidade total de píxeis na horizontal desde que o campo SLC ostente o valor «1» ou «2». Caso contrário, indica o componente horizontal do rácio do aspecto do píxel.

Este campo ASCII obrigatório deve conter a densidade total de píxeis na vertical desde que o campo SLC ostente o valor «1» ou «2». Caso contrário, indica o componente vertical do rácio do aspecto do pixel.

| Ident | Cond. code | Field Number | Field Name | Char type | Field size per occurrence | Occur count | Max byte count |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min. | max. | min | max |  |  |  |  |  |  |
| LEN | M | 15.001 | LOGICAL RECORD LENGTH | N | 4 | 8 | 1 | 1 | 15 |
| IDC | M | 15.002 | IMAGE DESIGNATION CHARACTER | N | 2 | 5 | 1 | 1 | 12 |
| IMP | M | 15.003 | IMPRESSION TYPE | N | 2 | 2 | 1 | 1 | 9 |
| SRC | M | 15.004 | SOURCE AGENCY/ORI | AN | 6 | 35 | 1 | 1 | 42 |
| PCD | M | 15.005 | PALMPRINT CAPTURE DATE | N | 9 | 9 | 1 | 1 | 16 |
| HLL | M | 15.006 | HORIZONTAL LINE LENGTH | N | 4 | 5 | 1 | 1 | 12 |
| VLL | M | 15.007 | VERTICAL LINE LENGTH | N | 4 | 5 | 1 | 1 | 12 |
| SLC | M | 15.008 | SCALE UNITS | N | 2 | 2 | 1 | 1 | 9 |
| HPS | M | 15.009 | HORIZONTAL PIXEL SCALE | N | 2 | 5 | 1 | 1 | 12 |
| VPS | M | 15.010 | VERTICAL PIXEL SCALE | N | 2 | 5 | 1 | 1 | 12 |
| CGA | M | 15.011 | COMPRESSION ALGORITHM | AN | 5 | 7 | 1 | 1 | 14 |
| BPX | M | 15.012 | BITS PER PIXEL | N | 2 | 3 | 1 | 1 | 10 |
| PLP | M | 15.013 | PALMPRINT POSITION | N | 2 | 3 | 1 | 1 | 10 |
| RSV |  | 15.014 15.019 | RESERVED FOR FUTURE INCLUSION | — | — | — | — | — | — |
| COM | O | 15.020 | COMMENT | AN | 2 | 128 | 0 | 1 | 128 |
| RSV |  | 15.021 15.199 | RESERVED FOR FUTURE INCLUSION | — | — | — | — | — | — |
| UDF | O | 15.200 15.998 | USER-DEFINED FIELDS | — | — | — | — | — | — |
| DAT | M | 15.999 | IMAGE DATA | B | 2 | — | 1 | 1 | — |

Description Code

Live-scan palm 10

Nonlive-scan palm 11

Latent palm impression 12

Latent palm tracing 13

Latent palm photo 14

Latent palm lift 15

Este campo ASCII obrigatório indica o algoritmo de compressão de imagens em tons de cinzento. A menção «NONE» (nada) neste campo indica que os dados deste registo não são comprimidos. Para as imagens que devem ser comprimidas, este campo indica o método preferido de compressão de imagens de conjuntos de impressões digitais (*tenprint*). Os códigos de compressão admitidos são definidos no Apêndice 7.

Este campo ASCI obrigatório indica o número de bits que representam um píxel. Este campo ostenta o número «8» para valores de tons de cinzento normais de «0» a «255». Um valor superior ou inferior a «8» neste campo representa um píxel em escala de cinzentos com maior ou menor precisão, respectivamente.

| Palm Position | Palm code | Image area (mm^2^) | Width (mm) | Height (mm) |
| --- | --- | --- | --- | --- |
| Unknown Palm | 20 | 28 387 | 139,7 | 203,2 |
| Right Full Palm | 21 | 28 387 | 139,7 | 203,2 |
| Right Writer s Palm | 22 | 5 645 | 44,5 | 127,0 |
| Left Full Palm | 23 | 28 387 | 139,7 | 203,2 |
| Left Writer s Palm | 24 | 5 645 | 44,5 | 127,0 |
| Right Lower Palm | 25 | 19 516 | 139,7 | 139,7 |
| Right Upper Palm | 26 | 19 516 | 139,7 | 139,7 |
| Left Lower Palm | 27 | 19 516 | 139,7 | 139,7 |
| Left Upper Palm | 28 | 19 516 | 139,7 | 139,7 |
| Right Other | 29 | 28 387 | 139,7 | 203,2 |
| Left Other | 30 | 28 387 | 139,7 | 203,2 |

Este campo etiquetado obrigatório deve indicar a posição palmar que corresponde à imagem palmar. O número de código decimal correspondente às posições palmares conhecidas ou mais prováveis deve ser tirado do quadro 10 e introduzido como subcampo com um ou dois caracteres ASCII. O quadro 10 contém igualmente uma lista de áreas e dimensões máximas das imagens de cada posição palmar possível.

Estes campos estão reservados para ser incluídos em futuras revisões desta norma. Nenhum destes campos deve ser utilizado neste nível de revisão. Se qualquer destes campos estiver presente, deve ser ignorado.

Este campo facultativo pode servir para inserir comentários ou outras informações textuais ASCII com os dados de imagens palmares.

Estes campos estão reservados para ser incluídos em futuras revisões desta norma. Nenhum destes campos deve ser utilizado neste nível de revisão. Se qualquer destes campos estiver presente, deve ser ignorado.

Estes campos podem ser definidos pelos utilizadores e destinam-se a requisitos futuros. Os respectivos tamanho e conteúdo serão definidos pelo utilizador e devem ser compatíveis com o serviço receptor. Se estiverem presentes, devem conter informações textuais ASCII.

Este campo incluirá todos os dados relativos a uma imagem palmar captada. Deve ostentar sempre o número de campo 999 e ser o último campo físico do registo. Por exemplo: ao número «15.999» seguem-se os dados da imagem em formato binário. Cada píxel de dados não comprimidos em tons de cinzento deve ter até oito bits (256 tons de cinzento) num único byte. O número de bytes necessários para conter um píxel será diferente se o valor de BPX no campo 15.012 for superior ou inferior a «8». Em caso de compressão, os dados do píxel serão comprimidos de acordo com a técnica de compressão indicada no campo CGA.

Por uma questão de coerência, deve ser utilizado um separador «FS» entre o último byte de dados do campo 15.999 e o registo lógico seguinte. Este separador deve ser incluído no campo de comprimento do registo de tipo-15.

O ficheiro pode conter registos de tipo-15 suplementares. Por cada imagem palmar suplementar, é necessário um registo lógico de tipo-15 completo juntamente com o separador «FS».

| Type of AFIS Search | TP/TP | LT/TP | LP/PP | TP/UL | LT/UL | PP/ULP | LP/ULP |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Maximum Number of Candidates | 1 | 10 | 5 | 5 | 5 | 5 | 5 |

Tipos de busca:
