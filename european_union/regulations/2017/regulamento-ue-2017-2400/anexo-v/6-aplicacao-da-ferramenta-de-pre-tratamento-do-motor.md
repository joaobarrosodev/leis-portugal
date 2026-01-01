#### 6. Aplicação da ferramenta de pré-tratamento do motor

A ferramenta de pré-tratamento do motor será executada para cada motor da mesma família de motores CO2 utilizando os dados de entrada definidos no ponto 6.1.

Os dados de saída da ferramenta de pré-tratamento do motor são o resultado final do procedimento de ensaio do motor e devem ser documentados.

Os seguintes dados de entrada são gerados pelos procedimentos de ensaio especificados no presente anexo e servirão de dados de entrada para a ferramenta de pré-tratamento do motor.

Os dados de entrada correspondem à curva de plena carga do motor precursor CO2 da família de motores CO2, como definido em conformidade com o apêndice 3 do presente anexo, e são registados em conformidade com o ponto 4.3.1.

Sempre que, mediante pedido do fabricante, as disposições definidas no artigo 15.º, n.º 5, do presente regulamento sejam aplicadas, a curva de plena carga desse motor específico, registada em conformidade com o ponto 4.3.1, deve ser utilizada como dado de entrada.

Os dados de entrada devem ser fornecidos sob a forma de valores separados por vírgulas, utilizando como caráter de separação o caráter Unicode «COMMA» (U + 002C) («,»). A primeira linha do ficheiro deve ser usada como cabeçalho e não pode conter quaisquer dados registados. Os dados registados devem começar na segunda linha do ficheiro.

A primeira coluna do ficheiro deve indicar a velocidade do motor em min^– 1^ arredondados para 2 casas decimais, em conformidade com a norma ASTM E 29-06. A segunda coluna deve corresponder ao binário do motor em Nm arredondados para 2 casas decimais, em conformidade com a norma ASTM E 29-06.

Os dados de entrada são a carga do motor de plena carga, registada em conformidade com o ponto 4.3.1.

Os dados de entrada devem ser fornecidos sob a forma de valores separados por vírgulas, utilizando como caráter de separação o caráter Unicode «COMMA» (U + 002C) («,»). A primeira linha do ficheiro deve ser usada como cabeçalho e não pode conter quaisquer dados registados. Os dados registados devem começar na segunda linha do ficheiro.

A primeira coluna do ficheiro deve indicar a velocidade do motor em min^– 1^ arredondada para 2 casas decimais, em conformidade com a norma ASTM E 29-06. A segunda coluna deve corresponder ao binário do motor em Nm arredondados para 2 casas decimais, em conformidade com a norma ASTM E 29-06.

Os dados de entrada correspondem à curva de motorização do motor precursor CO2 da família de motores CO2, como definido em conformidade com o apêndice 3 do presente anexo, e são registados em conformidade com o ponto 4.3.2.

Sempre que, mediante pedido do fabricante, as disposições definidas no artigo 15.º, n.º 5, do presente regulamento sejam aplicadas, a curva de motorização desse motor específico, registada em conformidade com o ponto 4.3.2, deve ser utilizada como dado de entrada.

Os dados de entrada devem ser fornecidos sob a forma de valores separados por vírgulas, utilizando como caráter de separação o caráter Unicode «COMMA» (U + 002C) («,»). A primeira linha do ficheiro deve ser usada como cabeçalho e não pode conter quaisquer dados registados. Os dados registados devem começar na segunda linha do ficheiro.

A primeira coluna do ficheiro deve indicar a velocidade do motor em min^– 1^ arredondada para 2 casas decimais, em conformidade com a norma ASTM E 29-06. A segunda coluna deve corresponder ao binário do motor em Nm, arredondada para 2 casas decimais, em conformidade com a norma ASTM E 29-06.

Os dados de entrada correspondem ao valores determinados para o motor precursor CO2 da família de motores CO2 definida em conformidade com o apêndice 3 do presente anexo e são registados em conformidade com o ponto 4.3.5.

Sempre que, mediante pedido do fabricante, as disposições definidas no artigo 15.º, n.º 5, do presente regulamento sejam aplicadas, os valores determinados para esse motor específico registado em conformidade com o ponto 4.3.5 devem ser utilizados como dados de entrada.

Os dados de entrada devem apenas consistir apenas nos valores médios medidos durante o período de medição de 30 ± 1 segundos, determinado de acordo com o subponto 1 do ponto 4.3.5.5.

Os dados de entrada devem ser fornecidos sob a forma de valores separados por vírgulas, utilizando como caráter de separação o caráter Unicode «COMMA» (U + 002C) («,»). A primeira linha do ficheiro deve ser usada como cabeçalho e não pode conter quaisquer dados registados. Os dados registados devem começar na segunda linha do ficheiro.

O cabeçalho de cada coluna na primeira linha do ficheiro define o conteúdo esperado da respetiva coluna.

A coluna relativa à velocidade do motor deve ter a cadeia «engine speed» como cabeçalho na primeira linha do ficheiro. Os valores dos dados devem começar na segunda linha do ficheiro em min-^1^, sendo arredondados para duas casas decimais, em conformidade com a norma ASTM E 29-06.

A coluna relativa ao binário deve ter a cadeia «torque» como cabeçalho na primeira linha do ficheiro. Os valores dos dados devem começar na segunda linha do ficheiro em Nm, sendo arredondados para duas casas decimais, em conformidade com a norma ASTM E 29-06.

A coluna relativa ao caudal mássico de combustível deve ter a cadeia «massflow fuel 1» como cabeçalho na primeira linha do ficheiro. Os valores dos dados devem começar na segunda linha do ficheiro em g/h, sendo arredondados para duas casas decimais, em conformidade com a norma ASTM E 29-06.

A coluna relativa ao caudal mássico do segundo combustível deve ter a cadeia «massflow fuel 2» como cabeçalho na primeira linha do ficheiro. Os valores dos dados devem começar na segunda linha do ficheiro em g/h, sendo arredondados para duas casas decimais, em conformidade com a norma ASTM E 29-06.

Se o sistema WHR for do tipo «WHR_mech» ou «WHR_elec», os dados de entrada são alargados com os valores para a P_WHR_net mecânica no caso de sistemas WHR_mech ou com os valores para a P_WHR_net elétrica no caso de sistemas WHR_elec registados em conformidade com o ponto 4.3.5.3.1.

A coluna da P_WHR_net mecânica deve ter a cadeia «WHR mechanical power» e a coluna da P_WHR_net elétrica deve ter a cadeia «WHR electrical power» como cabeçalho na primeira linha do ficheiro. Os valores dos dados devem começar na segunda linha do ficheiro em W, sendo arredondados para o número inteiro mais próximo em conformidade com a norma ASTM E 29-06.

Os dados de entrada correspondem aos três valores do consumo específico de combustível obtidos durante os diferentes subciclos WHTC — urbano, rural e em autoestrada — em g/kWh, determinados em conformidade com o ponto 5.3.1.

Os valores devem ser arredondados para a segunda casa decimal em conformidade com a norma ASTM E 29-06.

Os três valores determinados em conformidade com o ponto 6.1.5 correspondentes ao respetivo tipo de combustível utilizado como entrada na coluna «massflow fuel 1» em conformidade com o ponto 6.1.4 são os dados de entrada no separador «Fuel 1» da interface gráfica do utilizador (GUI).

Os três valores determinados em conformidade com o ponto 6.1.5 correspondentes ao respetivo tipo de combustível utilizado como entrada na coluna «massflow fuel 2» em conformidade com o ponto 6.1.4.1 são os dados de entrada no separador «Fuel 2» da GUI.

Os dados de entrada devem corresponder aos dois valores relativos ao consumo específico de combustível durante os ensaios WHTC a quente e a frio, em g/kWh, determinados em conformidade com o ponto 5.3.2.

Os valores devem ser arredondados para a segunda casa decimal em conformidade com a norma ASTM E 29-06.

Os valores determinados em conformidade com o ponto 6.1.6 correspondentes ao respetivo tipo de combustível utilizado como entrada na coluna «massflow fuel 1» em conformidade com o ponto 6.1.4 são os dados de entrada no separador «Fuel 1» da GUI.

Os valores determinados em conformidade com o ponto 6.1.6 correspondentes ao respetivo tipo de combustível utilizado como entrada na coluna «massflow fuel 2» em conformidade com o ponto 6.1.4.1 são os dados de entrada no separador «Fuel 2» da GUI.

Os dados de entrada devem ser o fator de correção CFRegPer determinado em conformidade com o ponto 5.4.

Para motores equipados com sistemas de pós-tratamento dos gases de escape com regeneração contínua, como definido em conformidade com o ponto 6.6.1 do anexo 4 do Regulamento n.º 49, Rev. 06, da UNECE, este fator deve ser fixado em 1, em conformidade com o ponto 5.4.

Os valores devem ser arredondados para a segunda casa decimal em conformidade com a norma ASTM E 29-06.

Os valores determinados em conformidade com o ponto 6.1.7 correspondentes ao respetivo tipo de combustível utilizado como entrada na coluna «massflow fuel 1» em conformidade com o ponto 6.1.4 são os dados de entrada no separador «Fuel 1» da GUI.

Os valores determinados em conformidade com o ponto 6.1.7 correspondentes ao respetivo tipo de combustível utilizado como entrada na coluna «massflow fuel 2» em conformidade com o ponto 6.1.4.1 são os dados de entrada no separador «Fuel 2» da GUI.

Os dados de entrada devem ser o NCV do combustível de ensaio em MJ/kg, determinado em conformidade com o ponto 3.2.

Os valores devem ser arredondados para a segunda casa decimal em conformidade com a norma ASTM E 29-06.

O valor determinado em conformidade com o ponto 6.1.8 correspondente ao respetivo tipo de combustível utilizado como entrada na coluna «massflow fuel 1» em conformidade com o ponto 6.1.4 é o dado de entrada no separador «Fuel 1» da GUI.

O valor determinado em conformidade com o ponto 6.1.8 correspondente ao respetivo tipo de combustível utilizado como entrada na coluna «massflow fuel 2» em conformidade com o ponto 6.1.4.1 é o dado de entrada no separador «Fuel 2» da GUI.

Os dados de entrada devem ser o tipo do combustível de ensaio selecionado em conformidade com o ponto 3.2.

No caso de um motor a gasóleo ensaiado com um tipo de combustível de referência B100 em conformidade com o ponto 3.2, é indicado «Diesel B100 CI» nos dados de entrada da ferramenta de pré-tratamento do motor.

O tipo de combustível de ensaio correspondente ao respetivo tipo de combustível utilizado como entrada na coluna «massflow fuel 1» em conformidade com o ponto 6.1.4 é o dado de entrada no separador «Fuel 1» da GUI.

O tipo de combustível de ensaio correspondente ao respetivo tipo de combustível utilizado como entrada na coluna «massflow fuel 2» em conformidade com o ponto 6.1.4.1 é o dado de entrada no separador «Fuel 2» da GUI.

Os dados de entrada devem corresponder à velocidade em marcha lenta sem carga, nidle, em min^– 1^, do motor precursor CO2 da família de motores CO2, como definido de acordo com o apêndice 3 do presente anexo, e conforme declarado pelo fabricante no pedido de certificação, na ficha de informação fornecida em conformidade com o modelo constante do apêndice 2.

Sempre que, mediante pedido do fabricante, as disposições definidas no artigo 15.º, n.º 5, do presente regulamento sejam aplicadas, a velocidade em marcha lenta sem carga desse motor específico deve ser utilizada como dado de entrada.

Os valores devem ser arredondados para o número inteiro mais próximo em conformidade com a norma ASTM E 29-06.

Os dados de entrada devem corresponder à velocidade em marcha lenta sem carga do motor, nidle, em min^– 1^, tal como declarado pelo fabricante no pedido de certificação, na ficha de informação fornecida em conformidade com o modelo constante do apêndice 2 do presente anexo.

Os valores devem ser arredondados para o número inteiro mais próximo em conformidade com a norma ASTM E 29-06.

Os dados de entrada devem corresponder à cilindrada em ccm do motor, tal como declarado pelo fabricante no pedido de certificação, na ficha de informação fornecida em conformidade com o modelo constante do apêndice 2 do presente anexo.

Os valores devem ser arredondados para o número inteiro mais próximo em conformidade com a norma ASTM E 29-06.

Os dados de entrada devem corresponder à velocidade nominal do motor em min^– 1^, conforme declarado pelo fabricante no pedido de certificação, no ponto 3.2.1.8. do documento de informação fornecido em conformidade com o apêndice 2 do presente anexo.

Os valores devem ser arredondados para o número inteiro mais próximo em conformidade com a norma ASTM E 29-06.

Os dados de entrada devem corresponder à potência nominal do motor em kW, conforme declarado pelo fabricante no pedido de certificação, no ponto 3.2.1.8. do documento de informação fornecido em conformidade com o apêndice 2 do presente anexo.

Os valores devem ser arredondados para o número inteiro mais próximo em conformidade com a norma ASTM E 29-06.

Os dados de entrada devem corresponder ao nome do fabricante do motor sob a forma de sequência de carateres em codificação ISO 8859-1.

Os dados de entrada devem corresponder ao modelo do motor sob a forma de sequência de carateres em codificação ISO 8859-1.

Os dados de entrada devem corresponder ao número de certificação do motor sob a forma de sequência de carateres em codificação ISO 8859-1.

No caso de um motor com duplo combustível, a caixa de verificação «Dual-fuel» da GUI deve ser ativada.

No caso de um motor com um sistema WHR_no_ext, a caixa de verificação «MechanicalOutputICE» da GUI deve ser ativada.

No caso de um motor com um sistema WHR_mech, a caixa de verificação «MechanicalOutputDrivetrain» da GUI deve ser ativada.

No caso de um motor com um sistema WHR_elec, a caixa de verificação «ElectricalOutput» da GUI deve ser ativada.

No caso de um motor com um sistema WHR_mech, os dados de entrada são os três valores da E_WHR_net específica em kJ/kWh, determinados durante os diferentes subciclos do WHTC — urbano, rural e em autoestrada — em conformidade com o ponto 5.5.2.1.

Os valores devem ser arredondados para duas casas decimais, em conformidade com a norma ASTM E 29-06, e devem ser introduzidos nos respetivos campos do separador «WHR Mechanical» da GUI.

No caso de um motor com um sistema WHR_mech, os dados de entrada são os dois valores da E_WHR_net específica durante o arranque a quente e o arranque a frio WHTC em kJ/kWh, determinados em conformidade com o ponto 5.5.2.2.

Os valores devem ser arredondados para duas casas decimais, em conformidade com a norma ASTM E 29-06, e devem ser introduzidos nos respetivos campos do separador «WHR Mechanical» da GUI.

No caso de um motor com um sistema WHR_elec, os dados de entrada são os três valores da E_WHR_net específica em kJ/kWh, determinados durante os diferentes subciclos do WHTC — urbano, rural e em autoestrada — em conformidade com o ponto 5.5.2.1.

Os valores devem ser arredondados para duas casas decimais, em conformidade com a norma ASTM E 29-06, e devem ser introduzidos nos respetivos campos do separador «WHR Electrical» da GUI.

No caso de um motor com um sistema WHR_elec, os dados de entrada são os dois valores da E_WHR_net específica durante o arranque a quente e o arranque a frio WHTC em kJ/kWh, determinados em conformidade com o ponto 5.5.2.2.

Os valores devem ser arredondados para duas casas decimais, em conformidade com a norma ASTM E 29-06, e devem ser introduzidos nos respetivos campos do separador «WHR Electrical» da GUI.

Os dados de entrada devem ser o fator de correção determinado em conformidade com o ponto 5.5.3.

O valor deve ser arredondado para duas casas decimais, em conformidade com a norma ASTM E 29-06, e deve ser introduzido no respetivo campo do separador «WHR Electrical» para um motor com um sistema WHR_elec e do separador «WHR Mechanical» para um motor com um sistema WHR_mech na GUI.
