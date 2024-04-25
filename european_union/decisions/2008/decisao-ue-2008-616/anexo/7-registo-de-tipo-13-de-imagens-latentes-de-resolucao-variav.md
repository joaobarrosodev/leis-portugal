#### 7. Registo de tipo 13 de imagens latentes de resolução variável

O campo etiquetado do registo lógico de tipo-13 deve conter dados de imagens obtidos a partir de imagens latentes. Estas imagens serão enviadas aos serviços que extraem a informação pretendida das imagens quer automaticamente, quer por meio de intervenção e tratamento humanos.

As informações sobre a resolução de varrimento, a dimensão da imagem e outros parâmetros necessários ao tratamento da imagem constam de campos etiquetados no interior do registo.

| Ident | Cond. code | Field Number | Field Name | Char type | Field size per occurrence | Occur count | Max byte count |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| min. | max. | min | max |  |  |  |  |  |  |
| LEN | M | 13.001 | LOGICAL RECORD LENGTH | N | 4 | 8 | 1 | 1 | 15 |
| IDC | M | 13.002 | IMAGE DESIGNATION CHARACTER | N | 2 | 5 | 1 | 1 | 12 |
| IMP | M | 13.003 | IMPRESSION TYPE | A | 2 | 2 | 1 | 1 | 9 |
| SRC | M | 13.004 | SOURCE AGENCY/ORI | AN | 6 | 35 | 1 | 1 | 42 |
| LCD | M | 13.005 | LATENT CAPTURE DATE | N | 9 | 9 | 1 | 1 | 16 |
| HLL | M | 13.006 | HORIZONTAL LINE LENGTH | N | 4 | 5 | 1 | 1 | 12 |
| VLL | M | 13.007 | VERTICAL LINE LENGTH | N | 4 | 5 | 1 | 1 | 12 |
| SLC | M | 13.008 | SCALE UNITS | N | 2 | 2 | 1 | 1 | 9 |
| HPS | M | 13.009 | HORIZONTAL PIXEL SCALE | N | 2 | 5 | 1 | 1 | 12 |
| VPS | M | 13.010 | VERTICAL PIXEL SCALE | N | 2 | 5 | 1 | 1 | 12 |
| CGA | M | 13.011 | COMPRESSION ALGORITHM | A | 5 | 7 | 1 | 1 | 14 |
| BPX | M | 13.012 | BITS PER PIXEL | N | 2 | 3 | 1 | 1 | 10 |
| FGP | M | 13.013 | FINGER POSITION | N | 2 | 3 | 1 | 6 | 25 |
| RSV |  | 13.014 13.019 | RESERVED FOR FUTURE DEFINITION | — | — | — | — | — | — |
| COM | O | 13.020 | COMMENT | A | 2 | 128 | 0 | 1 | 135 |
| RSV |  | 13.021 13.199 | RESERVED FOR FUTURE DEFINITION | — | — | — | — | — | — |
| UDF | O | 13.200 13.998 | USER-DEFINED FIELDS | — | — | — | — | — | — |
| DAT | M | 13.999 | IMAGE DATA | B | 2 | — | 1 | 1 | — |

*Chave do tipo de caracteres:* N = numérico; A = alfabético; AN = alfanumérico; B = binário

Os parágrafos que se seguem descrevem os dados contidos em cada campo do registo lógico de tipo-13

No interior de um registo lógico de tipo-13, as entradas devem constar de campos numerados. Os primeiros dois campos do registo devem ser ordenados e o campo com os dados relativos à imagem deve constituir o último campo físico no registo. Para cada campo do registo de tipo-13, o quadro 7 indica o «código de condição» obrigatório «M» (*mandatory*) ou facultativo «O» (*optional*), o nome do campo, o tipo de caracteres, o tamanho do campo e os limites de ocorrência. O tamanho máximo em bytes do campo é dado na última coluna com um número de até três dígitos. O número de bytes aumenta em função do número de dígitos utilizados para o número de campo. As duas entradas na coluna «tamanho de campo por ocorrência» (*field size per occurrence*) incluem todos os separadores utilizados neste campo. A coluna «número máximo de bytes» (*maximum byte count*) inclui o número do campo, a informação e todos os separadores incluindo o carácter «GS».

Este campo ASCII obrigatório contém o número total de bytes de todo o registo lógico de tipo-13. O campo 13.001 indica o comprimento do registo, incluindo todos os caracteres de todos os campos contidos no registo, bem como os separadores de informação.

Este campo ASCI obrigatório destina-se a identificar os dados da imagem latente contidos no registo. Este IDC deve corresponder ao IDC encontrado no campo conteúdo (CNT) do registo de tipo-1.

Este campo ASCII obrigatório de um ou dois bytes destina-se a descrever a forma como a informação relativa à imagem latente foi obtida. Neste campo deve ser introduzido o código adequado de imagem latente do quadro 4 (impressões digitais) ou do quadro 9 (impressão palmar)

Este campo ASCII obrigatório conterá a identificação da administração ou entidade que captou em primeiro lugar a imagem facial contida no registo. Regra geral, constará deste campo o identificador do serviço originador (ORI) que captou a imagem. Compõe-se de dois elementos de informação com o seguinte formato: *CC/serviço*:

O primeiro elemento de informação contém o código de país da Interpol com dois caracteres alfanuméricos. O segundo elemento, *serviço*, é uma identificação do serviço em texto livre, que comporta até um máximo de 32 caracteres alfanuméricos.

Este campo ASCI obrigatório deve indicar a data de captação da imagem latente contida no registo. A data deve ser indicada com oito algarismos no formato CCAAMMDD. A sequência «CCAA» corresponde ao ano em que a imagem foi captada; os caracteres «MM» representam as casas das décimas e unidades do mês e os caracteres «DD» as casas correspondentes às décimas e unidades do dia do mês. Por exemplo, «20000229» representa 29 de Fevereiro de 2000. A data completa deve ser uma data real.

Este campo ASCI obrigatório indica o número de píxeis numa linha horizontal da imagem transmitida.

Este campo ASCI obrigatório indica o número de linhas horizontais da imagem transmitida.

Este campo ASCII obrigatório indica as unidades utilizadas para descrever a frequência de captação da imagem (densidade de píxeis). O valor «1» neste campo indica o número de píxeis por polegada e o valor «2», o número de píxeis por centímetro. O valor «0» neste campo indica a ausência de escala. Nesse caso, o quociente de HPS/VPS indica o rácio do aspecto do pixel.

Este campo ASCII obrigatório deve conter a densidade total de píxeis na horizontal desde que o campo SLC ostente o valor «1» ou «2». Caso contrário, indica o componente horizontal do rácio do aspecto do pixel.

Este campo ASCII obrigatório deve conter a densidade total de píxeis na vertical desde que o campo SLC ostente o valor «1» ou «2». Caso contrário, indica o componente vertical do rácio do aspecto do pixel

Este campo ASCII obrigatório indica o algoritmo de compressão de imagens em tons de cinzento. Ver os códigos de compressão no Apêndice 7.

Este campo ASCII obrigatório indica o número de bits que representam um píxel. Este campo ostenta o número «8» para valores de tons de cinzento normais de «0» a «255». Um valor superior a «8» neste campo representa um píxel em escala de cinzentos com maior precisão.

Este campo etiquetado obrigatório deve conter uma ou mais posições dactilares ou palmares que possam corresponder à imagem latente. O número de código decimal correspondente às posições dactilares conhecidas ou mais prováveis ou à posição palmar mais conhecida deve ser tirado dos quadros 5 e 10, respectivamente, e introduzido como subcampo com um ou dois caracteres ASCII. As posições dactilares e/ou palmares suplementares podem ser indicadas introduzindo os códigos das outras posições como subcampos, separados pelo carácter de separação «RS». O código «0» para «dedo desconhecido» deve ser utilizado para indicar todas as posições dactilares de 1 a 10. O código «20» para «palma desconhecida» deve ser utilizado para indicar todas as posições de impressões palmares listadas.

Estes campos estão reservados para serem incluídos em futuras revisões desta norma. Nenhum destes campos deve ser utilizado neste nível de revisão. Se qualquer destes campos estiver presente, deve ser ignorado.

Este campo facultativo pode servir para inserir comentários ou outras informações textuais ASCII com os dados de imagens latentes.

Estes campos estão reservados para serem incluídos em futuras revisões desta norma. Nenhum destes campos deve ser utilizado neste nível de revisão. Se qualquer destes campos estiver presente, deve ser ignorado.

Estes campos podem ser definidos pelos utilizadores e destinam-se a requisitos futuros. Os respectivos tamanho e conteúdo serão definidos pelo utilizador e devem ser compatíveis com o serviço receptor. Se estiverem presentes, devem conter informações textuais ASCII.

Este campo incluirá todos dados relativos a uma imagem latente captada. Deve ostentar sempre o número de campo 999 e ser o último campo físico do registo. Por exemplo: ao número «13.999» seguem-se os dados da imagem em formato binário.

Cada píxel de dados não comprimidos em tons de cinzento deve ter até oito bits (256 tons de cinzento) num único byte. O número de bytes necessários para conter um píxel será diferente se o valor de BPX no campo 13.012 for superior ou inferior a «8». Em caso de compressão, os dados do píxel serão comprimidos de acordo com a técnica de compressão indicada no campo GCA.

Por uma questão de coerência, deve ser utilizado um separador «FS» entre o último byte de dados do campo 13.999 e o registo lógico seguinte. Este separador deve ser incluído no campo de comprimento do registo de tipo-13.
