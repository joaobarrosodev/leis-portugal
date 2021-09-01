#### INSTRUÇÕES PARA O PREENCHIMENTO DO FORMATO SNOWTAM

a) Ao reportar sobre mais do que uma pista, repetir os Itens B a H (secção de cálculo do desempenho do avião).

b) As letras utilizadas para indicar os itens só são usadas para fins de referência e não devem ser incluídas nas mensagens. As letras M (obrigatório), C (condicional) e O (opcional) assinalam a utilização e a informação e devem ser incluídas como se explica em seguida.

c) São utilizadas as unidades do sistema métrico decimal e a unidade de medida não é reportada.

d) A validade máxima do SNOWTAM é de 8 horas. É emitido um novo SNOWTAM sempre que seja recebido um novo relatório sobre o estado da pista.

e) Um SNOWTAM cancela o anterior SNOWTAM.

f) O cabeçalho abreviado «TTAAiiii CCCC MMYYGGgg (BBB)» é incluído para facilitar o tratamento automático das mensagens SNOWTAM nos bancos de dados informáticos. A explicação destes símbolos é a seguinte:

| TT | = | designador de dados do SNOWTAM = SW; |
| --- | --- | --- |

| AA | = | designador geográfico dos Estados-Membros, por ex., LF = FRANÇA; |
| --- | --- | --- |

| iiii | = | número de série SNOWTAM num grupo de quatro dígitos; |
| --- | --- | --- |

| CCCC | = | indicador de quatro letras do aeródromo ao qual o SNOWTAM se refere; |
| --- | --- | --- |

| MMYYGGgg | = | data/hora da observação/medição, sendo que: |
| --- | --- | --- |

| MM | = | mês, por ex. janeiro = 01, dezembro = 12; |
| --- | --- | --- |

| YY | = | dia do mês; |
| --- | --- | --- |

| GGgg | = | horas (GG) e minutos (gg) UTC; |
| --- | --- | --- |

| (BBB) | = | grupo opcional para: |
| --- | --- | --- |

g) O texto «SNOWTAM» no formato SNOWTAM e o número de série SNOWTAM num grupo de quatro dígitos deve ser separado por um espaço, por ex., SNOWTAM 0124.

h) Para efeitos de facilitação da leitura da mensagem SNOWTAM deve ser incluído um sinal de mudança de linha após o número de série SNOWTAM, após o Item A e após a secção de cálculo do desempenho do avião.

i) Ao reportar sobre mais do que uma pista, repetir as informações na secção relativa ao cálculo do desempenho do avião a partir da data e hora da avaliação para cada pista antes da informação na secção relativa ao conhecimento da situação.

j) Informação obrigatória:

1) INDICADOR DE LOCALIZAÇÃO DO AERÓDROMO;

2) DATA E HORA DA AVALIAÇÃO;

3) NÚMERO DESIGNADOR DA PISTA MAIS BAIXO;

4) CÓDIGO DO ESTADO DA PISTA PARA CADA TERÇO DA PISTA; e

5) DESCRIÇÃO DO ESTADO PARA CADA TERÇO DA PISTA (quando o código de estado da pista (RWYCC) é reportado 1-5).

| Item A | – | Indicador de localização do aeródromo (indicador de localização de quatro letras). |
| --- | --- | --- |

| Item B | – | Data e hora de avaliação (8 dígitos grupo data/hora com hora de observação em mês, dia, hora e minutos em UTC). |
| --- | --- | --- |

| Item C | – | Número designador da pista mais baixo (nn[L] ou nn[C] ou nn[R]). Só deve ser inserido um designador da pista para cada pista e sempre o número mais baixo. |
| --- | --- | --- |

| Item D | – | Código do estado da pista para cada terço da pista. É inserido apenas um dígito (0, 1, 2, 3, 4, 5 ou 6) para cada terço da pista, separado por uma barra oblíqua (n/n/n). |
| --- | --- | --- |

| Item E | – | Cobertura percentual de cada terço de pista. Se disponível, inserir 25, 50, 75 ou 100 para cada terço de pista, separado por uma barra oblíqua ([n] nn/[n] nn/[n] nn). *Esta informação é fornecida apenas quando as condições da pista para cada terço de pista (Item D) foram reportadas enquanto diferentes de 6 e se houver uma descrição do estado para cada terço de pista (Item G) que tenha sido reportado com estado diferente de «SECA».* *Se o estado não tiver sido reportado, tal é comunicado pela inserção de «NR» no terço de pista apropriado.* |
| --- | --- | --- |

| Item F | – | Profundidade do contaminante livre para cada terço de pista. Se disponível, inserir ml para cada terço de pista, separado por uma barra oblíqua ([n] nn/[n] nn/[n] nn). *Estas informações só devem ser fornecidas para os seguintes tipos de contaminação:* — *águas paradas, valores a reportar 04, em seguida valor avaliado. Alterações significativas de 3 mm;* — *neve fundida, valores a reportar 03, em seguida valor avaliado. Alterações significativas de 3 mm;* — *neve molhada, valores a reportar 03, em seguida valor avaliado. Alterações significativas de 5 mm; e* — *neve seca, valores a reportar 03, em seguida valor avaliado. Alterações significativas de 20 mm.* Se o estado não tiver sido reportado, tal é comunicado pela inserção de «NR» no terço de pista apropriado. |
| --- | --- | --- |

| Item G | – | Descrição do estado para cada terço de pista. É inserida qualquer uma das seguintes descrições de estado para cada terço de pista, separada por uma barra oblíqua. NEVE COMPACTADA NEVE SECA NEVE SECA SOBRE NEVE COMPACTADA NEVE SECA POR CIMA DE GELO GEADA GELO MOLHADA ESCORREGADIA NEVE FUNDIDA PISTA DE INVERNO ESPECIALMENTE PREPARADA ÁGUAS PARADAS ÁGUA SOBRE NEVE COMPACTADA MOLHADO GELO MOLHADO NEVE MOLHADA NEVE MOLHADA SOBRE NEVE COMPACTADA NEVE MOLHADA POR CIMA DE GELO SECO (apenas reportado quando não houver contaminante) *Se o estado não tiver sido reportado, tal é comunicado pela inserção de «NR» no terço de pista apropriado.* |
| --- | --- | --- |

| Item H | – | Largura da pista a que se aplicam os códigos de estado da pista. É inserida a largura em metros se inferior à largura de pista publicada. |
| --- | --- | --- |

*Os elementos da secção de conhecimento da situação terminam com um ponto final.*

*Os elementos da secção de conhecimento da situação para os quais não existem informações ou em que as circunstâncias condicionais de publicação não estão preenchidas não devem ser inseridos.*

| Item I | – | Comprimento reduzido da pista. São inseridos o designador da pista aplicável e o comprimento disponível em metros RWY nn [L] *ou* nn [C] *ou* nn [R] REDUCED TO [n]nnn). Esta informação é condicional sempre que um NOTAM foi publicado com um novo conjunto de distâncias declaradas. |
| --- | --- | --- |

| Item J | – | Neve soprada na pista. Sempre que reportada neve soprada na pista, o designador «NEVE SOPRADA» deve ser inserido com um espaço (RWY nn *ou* RWY nn[L] *ou* nn[C] *ou* nn[R] DRIFTING SNOW). |
| --- | --- | --- |

| Item K | – | Areia solta na pista. Sempre que reportada areia solta na pista, o designador da pista mais baixo «AREIA SOLTA» deve ser inserido com um espaço (RWY nn *ou* RWY nn[L] *ou* nn[C] *ou* nn[R] LOOSE SAND). |
| --- | --- | --- |

| Item L | – | Tratamento químico na pista. Sempre que reportado tratamento químico na pista, o designador da pista mais baixo «TRATAMENTO QUÍMICO» deve ser inserido com um espaço (RWY nn *ou* RWY nn[L] *ou* nn[C] *ou* nn[R] CHEMICALLY TREATED). |
| --- | --- | --- |

| Item M | – | Bancos de neve na pista. Sempre que reportados bancos de neve na pista, o designador da pista mais baixo «BANCO DE NEVE» deve ser inserido com um espaço e seguido de espaço à esquerda «L» ou à direita «R», ou de ambos os lados «LR», seguido da distância em metros da linha central separada por um espaço «FM CL» (RWY nn *ou* RWY nn[L] *ou* nn[C] *ou* nn[R] SNOWBANK Lnn *ou* Rnn *ou* LRnn FM CL). |
| --- | --- | --- |

| Item N | – | Bancos de neve num caminho de rolagem. Se existirem bancos de neve num caminho de rolagem, deve(m) ser inserido(s) o(s) designador(es) «BANCOS DE NEVE» com um espaço (TWY [nn]n *ou* TWYS [nn]n/[nn]n/[nn]n… *ou* ALL TWYS SNOWBANKS). |
| --- | --- | --- |

| Item O | – | Bancos de neve adjacentes à pista. Sempre que são reportados bancos de neve que penetrem o perfil de altura constante do plano de neve do aeródromo, são inseridos o designador da pista mais baixo e a menção «BANCOS DE NEVE ADJ» (RWY nn *ou* RWY nn[L] *ou* nn[C] *ou* nn[R] ADJ SNOWBANKS). |
| --- | --- | --- |

| Item P | – | Estado dos caminhos de rolagem. Sempre que as condições dos caminhos de rolagem são reportadas como escorregadias ou más, o designador do caminho de rolagem «MÁS» é inserido seguido de um espaço (TWY [n *ou* nn] POOR *ou* TWYS [n *ou* nn]/[n *ou* nn]/[n *ou* nn] POOR… *ou* ALL TWYS POOR). |
| --- | --- | --- |

| Item R | – | Estado da placa de estacionamento. Sempre que as condições da placa de estacionamento são reportadas como escorregadias ou más, o designador da placa de estacionamento «MÁS» é inserido seguido de um espaço (APRON [nnnn] POOR *ou* APRONS [nnnn]/[nnnn]/[nnnn] POOR *ou* ALL APRONS POOR). |
| --- | --- | --- |

| Item S | – | (NR) Não reportado. |
| --- | --- | --- |

| Item T | – | Observações em linguagem corrente. |
| --- | --- | --- |
