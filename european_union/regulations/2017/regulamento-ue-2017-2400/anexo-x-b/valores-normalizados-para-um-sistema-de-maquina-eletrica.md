### Valores normalizados para um sistema de máquina elétrica

Devem ser executados os seguintes passos para gerar os dados de entrada para o sistema de máquina elétrica com base em valores normalizados:

— Passo 1: Salvo indicação em contrário, deve aplicar-se o Regulamento n.º 85 da ONU ao presente apêndice.

— Passo 2: Os valores do binário máximo em função da velocidade de rotação devem ser determinados a partir dos dados gerados em conformidade com o ponto 5.3.1.4 do Regulamento n.º 85 da ONU. Os dados devem ser alargados de acordo com o ponto 4.3.2 do presente anexo.

— Passo 3: Os valores do binário mínimo em função da velocidade de rotação devem ser determinados multiplicando os valores do binário do passo 2 anterior por menos um.

— Passo 4: O binário máximo contínuo de 30 minutos e a velocidade de rotação correspondente devem ser determinados com base nos dados gerados em conformidade com o ponto 5.3.2.3 do Regulamento n.º 85 da ONU como valores médios durante o período de 30 minutos. Se não for possível determinar nenhum valor para o binário máximo contínuo de 30 minutos em conformidade com o Regulamento n.º 85 ou se o valor determinado for 0 Nm, os dados de entrada aplicáveis devem ser regulados para 0 Nm e a velocidade de rotação correspondente deve ser regulada para a velocidade nominal determinada a partir dos dados gerados em conformidade com o passo 2 *supra*.

— Passo 5: As características de sobrecarga devem ser determinadas a partir dos dados gerados em conformidade com o passo 2. O binário de sobrecarga e a velocidade de rotação correspondente são calculados como valores médios na gama de velocidades em que a potência é igual ou superior a 90 % da potência máxima. Caso o binário de sobrecarga resultante seja inferior ao binário contínuo, o binário de sobrecarga deve ser definido como o binário contínuo de 30 minutos resultante do passo 4. A duração da sobrecarga t0_maxP é definida pela duração total do ensaio realizado em conformidade com o passo 2 multiplicada por um fator de 0,25.

— Passo 6: O mapa do consumo de energia elétrica deve ser determinado de acordo com as seguintes disposições:

(a) Calcula-se um mapa de perdas de potência normalizadas em função dos valores normalizados da velocidade e do binário de acordo com a seguinte equação:

| Ploss,norm | = | potência de perda normalizada [-] |
| --- | --- | --- |

| Tnorm,i | = | binário normalizado para todos os pontos do quadro definidos em conformidade com a alínea b), subalínea ii), *infra* [-] |
| --- | --- | --- |

| ωnorm,j | = | velocidade normalizada para todos os pontos do quadro definidos em conformidade com a alínea b), subalínea i), *infra* [-] |
| --- | --- | --- |

| k | = | coeficiente de perda [-] |
| --- | --- | --- |

| m | = | índice relativo às perdas dependentes do binário, de 0 a 3 [-] |
| --- | --- | --- |

| n | = | índice relativo às perdas dependentes da velocidade, de 0 to 3 [-] |
| --- | --- | --- |

(b) Os valores normalizados da velocidade e do binário a utilizar para a equação na alínea a) *supra*, que define os pontos do quadro do mapa das perdas normalizadas, são os seguintes:

(i) velocidade normalizada: 0,02; 0,20; 0,40; 0,60; 0,80; 1,00; 1,20; 1,40; 1,60; 1,80; 2,00; 2,20; 2,40; 2,60; 2,80; 3,00; 3,20; 3,40; 3,60; 3,80; 4,00 Se a velocidade de rotação mais elevada determinada a partir dos dados gerados em conformidade com o passo 2 acima se situar acima de um valor de velocidade normalizada de 4,00, devem ser acrescentados à lista existente valores adicionais de velocidade normalizada com um incremento de 0,2, a fim de abranger a gama de velocidades requerida.

(ii) binário normalizado: – 1,00; -0,95; – 0,90; – 0,85; – 0,80; – 0,75; – 0,70; –0,65; – 0,60; – 0,55; – 0,50; – 0,45; – 0,40; –0,35; – 0,30; – 0,25; – 0,20; – 0,15; – 0,10; –0,05; – 0,01; 0,01; 0,05; 0,10; 0,15; 0,20; 0,25; 0,30; 0,35; 0,40; 0,45; 0,50; 0,55; 0,60; 0,65; 0,70; 0,75; 0,80; 0,85; 0,90; 0,95; 1,00

(c) O coeficiente de perda k a utilizar para a equação da alínea a) *supra* deve ser definido em função dos índices m e n de acordo com os quadros seguintes:

(i) No caso de uma máquina elétrica do tipo PSM:

|  | ***n*** |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **0** | **1** | **2** | **3** |  |  |
| **m** | **3** | 0 | 0 | 0 | 0 |
| **2** | 0,018 | 0,001 | 0,03 | 0 |  |
| **1** | 0,0067 | 0 | 0 | 0 |  |
| **0** | 0 | 0,005 | 0,0025 | 0,003 |  |

(ii) No caso de uma máquina elétrica de todos os outros tipos, exceto PSM:

|  | ***n*** |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| **0** | **1** | **2** | **3** |  |  |
| **m** | **3** | 0 | 0 | 0 | 0 |
| **2** | 0,1 | 0,03 | 0,03 | 0 |  |
| **1** | 0,01 | 0 | 0,001 | 0 |  |
| **0** | 0,003 | 0 | 0,001 | 0,001 |  |

(d) A partir do mapa de perda de potência normalizadas determinado de acordo com as alíneas a) a c) *supra*, a eficiência deve ser calculada de acordo com as seguintes disposições:

(i) Os pontos do quadro para a velocidade normalizada devem ser os seguintes: 0,02; 0,20; 0,40; 0,60; 0,80; 1,00; 1,20; 1,40; 1,60; 1,80; 2,00; 2,20; 2,40; 2,60; 2,80; 3,00; 3,20; 3,40; 3,60; 3,80; 4,00

(ii) Os pontos do quadro para o binário normalizado devem ser os seguintes: – 1,00; – 0,95; – 0,90; – 0,85; – 0,80; – 0,75; – 0,70; – 0,65; – 0,60; – 0,55; – 0,50; – 0,45; – 0,40; – 0,35; – 0,30; – 0,25; – 0,20; – 0,15; – 0,10; – 0,05; – 0,01; 0,01; 0,05; 0,10; 0,15; 0,20; 0,25; 0,30; 0,35; 0,40; 0,45; 0,50; 0,55; 0,60; 0,65; 0,70; 0,75; 0,80; 0,85; 0,90; 0,95; 1,00

(iii) Para cada ponto do quadro definido em conformidade com a alínea d), subalíneas i) e ii), acima, a eficiência η deve ser calculada de acordo com as seguintes equações:

— Se o valor real do ponto do quadro para o binário normalizado for inferior a zero:

— Se o valor real do ponto do quadro para o binário normalizado for superior a zero:

| η | = | eficiência [-] |
| --- | --- | --- |

| Tnorm,i | = | binário normalizado para todos os pontos do quadro definidos em conformidade com a alínea d), subalínea ii), *supra* [-] |
| --- | --- | --- |

| ωnorm,j | = | velocidade normalizada para todos os pontos do quadro definidos em conformidade com a alínea d), subalínea i), *supra* [-] |
| --- | --- | --- |

| Ploss,norm | = | potência de perda normalizada, determinada em conformidade com as alíneas a) a c) *supra* [-] |
| --- | --- | --- |

(e) A partir do mapa da eficiência determinado em conformidade com a alínea d) acima, calcula-se o mapa de perdas de potência reais do sistema de máquina elétrica em conformidade com as seguintes disposições:

(i) Para cada ponto do quadro da velocidade normalizada definido em conformidade com a alínea d), subalínea i), acima, os valores reais da velocidade nj devem ser calculados de acordo com a seguinte equação:

| nj | = | velocidade real [1/min] |
| --- | --- | --- |

| ωnorm,j | = | velocidade normalizada para todos os pontos do quadro definidos em conformidade com a alínea d), subalínea i), *supra* [-] |
| --- | --- | --- |

| nrated | = | velocidade nominal do sistema de máquina elétrica determinada a partir dos dados gerados em conformidade com o passo 2 *supra* [1/min] |
| --- | --- | --- |

(ii) Para cada ponto do quadro do binário normalizado definido em conformidade com a alínea d), subalínea ii), acima, os valores reais do binário Ti devem ser calculados de acordo com a seguinte equação:

| Ti | = | binário real [Nm] |
| --- | --- | --- |

| Tnorm,i | = | binário normalizado para todos os pontos do quadro definidos em conformidade com a alínea d), subalínea ii), *supra* [-] |
| --- | --- | --- |

| Tmax | = | binário máximo global do sistema de máquina elétrica determinada a partir dos dados gerados em conformidade com o passo 2 *supra* [Nm] |
| --- | --- | --- |

(iii) Para cada ponto do quadro definido em conformidade com a alínea e), subalíneas i) e ii), acima, a perda real de potência deve ser calculada de acordo com a seguinte equação:

| Ploss | = | potência de perda real [W] |
| --- | --- | --- |

| Ti | = | binário real [Nm] |
| --- | --- | --- |

| nj | = | velocidade real [1/min] |
| --- | --- | --- |

| η | = | eficiência dependente da velocidade e do binário normalizados, determinados em conformidade com a alínea d) *supra* [-] |
| --- | --- | --- |

| Tmax | = | binário máximo global do sistema de máquina elétrica determinada a partir dos dados gerados em conformidade com o passo 2 *supra* [Nm] |
| --- | --- | --- |

| nrated | = | velocidade nominal do sistema de máquina elétrica determinada a partir dos dados gerados em conformidade com o passo 2 *supra* [1/min] |
| --- | --- | --- |

(iv) Para cada ponto do quadro definido em conformidade com a alínea e), subalíneas i) e ii), acima, a potência real do inversor elétrico deve ser calculada de acordo com a seguinte equação:

| Pel | = | potência real do inversor elétrico [W] |
| --- | --- | --- |

| Ploss | = | potência de perda real [W] |
| --- | --- | --- |

| Ti | = | binário real [Nm] |
| --- | --- | --- |

| nj | = | velocidade real [1/min] |
| --- | --- | --- |

(f) Os dados do mapa da potência elétrica real determinados de acordo com a alínea e) *supra* devem ser alargados em conformidade com o ponto 4.3.4, subpontos 1, 2, 4 e 5, do presente anexo.

— Passo 7: A curva da resistência deve ser calculada com base no mapa de perdas de potência reais determinado em conformidade com a alínea e) *supra*, em conformidade com as seguintes disposições:

(a)

| Tdrag | = | binário resistente real [Nm] |
| --- | --- | --- |

| Ti | = | binário real [Nm] |
| --- | --- | --- |

| Tmax | = | binário máximo global do sistema de máquina elétrica determinada a partir dos dados gerados em conformidade com o passo 2 *supra* [Nm] |
| --- | --- | --- |

| nj | = | velocidade real [1/min] |
| --- | --- | --- |

| nrated | = | velocidade nominal do sistema de máquina elétrica determinada a partir dos dados gerados em conformidade com o passo 2 *supra* [1/min] |
| --- | --- | --- |

| Ploss | = | potência de perda real [W] |
| --- | --- | --- |

(b) A partir dos dois valores do binário resistente determinados em conformidade com a alínea a) *supra*, calcula-se um terceiro valor do binário resistente à velocidade de rotação zero por extrapolação linear.

(c) A partir dos dois valores do binário resistente determinados em conformidade com a alínea a) *supra*, calcula-se um quarto valor do binário resistente ao valor máximo da velocidade normalizada definido em conformidade com a alínea b), subalínea i), do passo 6 *supra*, por extrapolação linear.

— Passo 8: A inércia de rotação deve ser determinada por uma das seguintes opções:

(a) Opção 1: Com base na inércia de rotação real definida pela forma geométrica e pela densidade dos respetivos materiais do rotor da máquina elétrica. Podem ser utilizados dados e métodos a partir de uma ferramenta de *software* CAD para obter a inércia de rotação real do rotor da máquina elétrica. O método pormenorizado para determinar a inércia de rotação deve ser acordado com a entidade homologadora.

(b) Opção 2: Com base nas dimensões exteriores do rotor da máquina elétrica. Define-se um cilindro oco para corresponder às dimensões do rotor da máquina elétrica de modo que:

(i) o diâmetro exterior do cilindro corresponda ao ponto do rotor com a maior distância em relação aos eixos de rotação do rotor, avaliada ao longo de uma linha reta ortogonal aos eixos de rotação do rotor.

(ii) o diâmetro interior do cilindro corresponda ao ponto do rotor com a menor distância em relação aos eixos de rotação do rotor, avaliada ao longo de uma linha reta ortogonal aos eixos de rotação do rotor.

(iii) o comprimento do cilindro corresponda à distância entre os dois pontos mais afastados, avaliada ao longo de uma linha reta paralela aos eixos de rotação do rotor.
