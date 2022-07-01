#### 1. Leitura de ficheiros de entrada e verificação automática dos dados de entrada

1.1 Verificação dos requisitos em matéria de dados de entrada, em conformidade com as definições do ponto 6.1 do presente anexo

1.2 Verificação dos requisitos dos dados FCMC registados de acordo com as definições do ponto 4.3.5.2 e subponto 1 do ponto 4.3.5.5 do presente anexo

2. Cálculo das velocidades características do motor a partir da curva de plena carga do motor precursor e do motor efetivo para certificação, em conformidade com as definições do ponto 4.3.5.2.1 do presente anexo

3. Tratamento do mapa do consumo de combustível (FC) 3.1 Os valores FC nidle são copiados para a velocidade do motor (nidle – 100 min^– 1^) no mapa 3.2 Os valores FC n95h são copiados para a velocidade do motor (n95h + 500 min^– 1^) no mapa 3.3 A extrapolação dos valores FC em todos os pontos de regulação da velocidade do motor para um valor de binário de (1,1 vezes Tmax_overall), através de regressão linear dos mínimos quadrados, com base nos 3 pontos FC medidos com os mais elevados valores de binário em cada ponto de regulação da velocidade do motor no mapa. [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Os valores FC extrapolados inferiores ao valor medido em plena carga à respetiva velocidade do motor são regulados para o valor medido em plena carga.**◄** 3.4 Adição de FC = 0 para os valores interpolados do binário motor em todos os pontos de regulação da velocidade do motor no mapa 3.5 Adição de FC = 0 para o mínimo dos valores interpolados do binário motor do subponto (3.4) menos 100 Nm a todos os pontos de regulação da velocidade do motor no mapa [▼M3](http://publications.europa.eu/resource/celex/32022R1379) 3.6 Adição de potência WHR = 0 em todos os pontos referidos no 3.4 e 3.5. [▼B](http://publications.europa.eu/resource/celex/32017R2400)

3.1 Os valores FC nidle são copiados para a velocidade do motor (nidle – 100 min^– 1^) no mapa

3.2 Os valores FC n95h são copiados para a velocidade do motor (n95h + 500 min^– 1^) no mapa

3.3 A extrapolação dos valores FC em todos os pontos de regulação da velocidade do motor para um valor de binário de (1,1 vezes Tmax_overall), através de regressão linear dos mínimos quadrados, com base nos 3 pontos FC medidos com os mais elevados valores de binário em cada ponto de regulação da velocidade do motor no mapa. [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Os valores FC extrapolados inferiores ao valor medido em plena carga à respetiva velocidade do motor são regulados para o valor medido em plena carga.**◄**

3.4 Adição de FC = 0 para os valores interpolados do binário motor em todos os pontos de regulação da velocidade do motor no mapa

3.5 Adição de FC = 0 para o mínimo dos valores interpolados do binário motor do subponto (3.4) menos 100 Nm a todos os pontos de regulação da velocidade do motor no mapa

3.6 Adição de potência WHR = 0 em todos os pontos referidos no 3.4 e 3.5.

4. Simulação de FC e do trabalho do ciclo durante o WHTC e respetivas subpartes para certificação do motor efetivo 4.1 Os pontos de referência WHTC são desnormalizados, utilizando os dados de entrada da curva de plena carga na resolução inicialmente registada 4.2 Calcula-se o FC correspondente aos valores de referência desnormalizados WHTC da velocidade e do binário do motor do subponto 4.1 4.3 Calcula-se o FC com a inércia do motor a 0 4.4 Calcula-se o FC com a função normalizada PT1 (como na simulação do veículo principal) para a resposta ativa do binário do motor) 4.5 O FC correspondente a todos os pontos de rotação sem alimentação é ajustado no 0, 4.6 Para todos os pontos de não-rotação sem alimentação, o FC é calculado a partir do mapa FC segundo o método de interpolação Delaunay (como na simulação do veículo principal) 4.7 O trabalho do ciclo e o FC são calculados conforme as equações definidas nos pontos 5.1 e 5.2 do presente anexo 4.8 Os valores específicos simulados de FC são calculados de forma análoga aos das equações definidas nos pontos 5.3.1 e 5.3.2 do presente anexo relativamente aos valores medidos

4.1 Os pontos de referência WHTC são desnormalizados, utilizando os dados de entrada da curva de plena carga na resolução inicialmente registada

4.2 Calcula-se o FC correspondente aos valores de referência desnormalizados WHTC da velocidade e do binário do motor do subponto 4.1

4.3 Calcula-se o FC com a inércia do motor a 0

4.4 Calcula-se o FC com a função normalizada PT1 (como na simulação do veículo principal) para a resposta ativa do binário do motor)

4.5 O FC correspondente a todos os pontos de rotação sem alimentação é ajustado no 0,

4.6 Para todos os pontos de não-rotação sem alimentação, o FC é calculado a partir do mapa FC segundo o método de interpolação Delaunay (como na simulação do veículo principal)

4.7 O trabalho do ciclo e o FC são calculados conforme as equações definidas nos pontos 5.1 e 5.2 do presente anexo

4.8 Os valores específicos simulados de FC são calculados de forma análoga aos das equações definidas nos pontos 5.3.1 e 5.3.2 do presente anexo relativamente aos valores medidos

5. Cálculo dos fatores de correção WHTC 5.1 Os valores medidos dos dados de entrada para a ferramenta de pré-tratamento e os valores simulados do ponto 4 deve ser utilizados em conformidade com as equações dos pontos 5.2 a 5.4 5.2 CFUrban = SFCmeas,Urban / SFCsimu,Urban 5.3 CFRural = SFCmeas,Rural / SFCsimu,Rural 5.4 CFMW = SFCmeas,MW / SFCsimu,MW 5.5 Nos casos em que o valor calculado para um fator de correção for inferior a 1, o fator de correção respetivo é fixado em 1 [▼M3](http://publications.europa.eu/resource/celex/32022R1379) 5.6 No caso de motores com duplo combustível, o valor calculado para um fator de correção para um tipo de combustível específico pode ser inferior a 1. 5.7 Sem prejuízo do disposto no ponto 5.6, se, no caso de motores com duplo combustível, a relação entre os valores totais de energia do combustível específico medidos e os valores totais de energia do combustível específico simulados de ambos os combustíveis for inferior a 1, os valores de consumo do combustível específico são correspondentemente adaptados pela ferramenta de pré-tratamento do motor de modo a que a relação acima referida resulte num valor de 1. [▼B](http://publications.europa.eu/resource/celex/32017R2400)

5.1 Os valores medidos dos dados de entrada para a ferramenta de pré-tratamento e os valores simulados do ponto 4 deve ser utilizados em conformidade com as equações dos pontos 5.2 a 5.4

5.2 CFUrban = SFCmeas,Urban / SFCsimu,Urban

5.3 CFRural = SFCmeas,Rural / SFCsimu,Rural

5.4 CFMW = SFCmeas,MW / SFCsimu,MW

5.5 Nos casos em que o valor calculado para um fator de correção for inferior a 1, o fator de correção respetivo é fixado em 1

5.6 No caso de motores com duplo combustível, o valor calculado para um fator de correção para um tipo de combustível específico pode ser inferior a 1.

5.7 Sem prejuízo do disposto no ponto 5.6, se, no caso de motores com duplo combustível, a relação entre os valores totais de energia do combustível específico medidos e os valores totais de energia do combustível específico simulados de ambos os combustíveis for inferior a 1, os valores de consumo do combustível específico são correspondentemente adaptados pela ferramenta de pré-tratamento do motor de modo a que a relação acima referida resulte num valor de 1.

6. Cálculo do fator de compensação das emissões a quente e a frio 6.1 Este fator é calculado de acordo com a equação apresentada no ponto 6.2 6.2 BFcold-hot = 1 + 0,1 × (SFCmeas,cold – SFCmeas,hot) / SFCmeas,hot 6.3 Nos casos em que o valor calculado para este fator for inferior a 1, o fator é fixado em 1

6.1 Este fator é calculado de acordo com a equação apresentada no ponto 6.2

6.2 BFcold-hot = 1 + 0,1 × (SFCmeas,cold – SFCmeas,hot) / SFCmeas,hot

6.3 Nos casos em que o valor calculado para este fator for inferior a 1, o fator é fixado em 1

7. Correção dos valores FC no mapa FC mapa para o NCV padrão 7.1 Esta correção é calculada de acordo com a equação apresentada no ponto 7.2 7.2 FCcorrected = FCmeasured,map × NCVmeas / NVCstd 7.3 FCmeasured,map é o valor FC no mapa dos dados de entrada FC tratados em conformidade com o ponto 3 7.4 NCVmeas e NVCstd devem ser definidos em conformidade com o ponto 5.3.3.1 do presente anexo 7.5 Nos casos em que seja utilizado o combustível de referência de tipo B7 (Diesel/CI) em conformidade com o ponto 3.2 do presente anexo durante o ensaio, a correção em conformidade com os pontos 7.1 a 7.4 não deve ser efetuada.

7.1 Esta correção é calculada de acordo com a equação apresentada no ponto 7.2

7.2 FCcorrected = FCmeasured,map × NCVmeas / NVCstd

7.3 FCmeasured,map é o valor FC no mapa dos dados de entrada FC tratados em conformidade com o ponto 3

7.4 NCVmeas e NVCstd devem ser definidos em conformidade com o ponto 5.3.3.1 do presente anexo

7.5 Nos casos em que seja utilizado o combustível de referência de tipo B7 (Diesel/CI) em conformidade com o ponto 3.2 do presente anexo durante o ensaio, a correção em conformidade com os pontos 7.1 a 7.4 não deve ser efetuada.

8. Conversão dos valores de plena carga e do binário motor do motor efetivo para certificação numa frequência de registo da velocidade do motor de 8 min^– 1^ [▼M1](http://publications.europa.eu/resource/celex/32019R0318) 8.1 Se a média da frequência de registo da velocidade do motor da curva de plena carga registada originalmente for inferior a 6, a conversão é realizada pela média aritmética, em intervalos de ± 4 min^- 1^, do ponto de regulação definido para os dados de saída baseados nos dados de entrada da curva de plena carga na resolução inicialmente registada. Se a média da frequência de registo da velocidade do motor da curva de plena carga registada originalmente for superior ou igual a 6, a conversão é realizada por interpolação linear, com base nos dados de entrada da curva de plena carga na resolução inicialmente registada. [▼B](http://publications.europa.eu/resource/celex/32017R2400)

8.1 Se a média da frequência de registo da velocidade do motor da curva de plena carga registada originalmente for inferior a 6, a conversão é realizada pela média aritmética, em intervalos de ± 4 min^- 1^, do ponto de regulação definido para os dados de saída baseados nos dados de entrada da curva de plena carga na resolução inicialmente registada. Se a média da frequência de registo da velocidade do motor da curva de plena carga registada originalmente for superior ou igual a 6, a conversão é realizada por interpolação linear, com base nos dados de entrada da curva de plena carga na resolução inicialmente registada.
