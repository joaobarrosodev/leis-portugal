#### 5. Pós-tratamento dos dados de medição

Todos os cálculos definidos no presente número devem ser efetuados especificamente para cada motor da mesma família de motores CO2.

O trabalho total do motor durante um ciclo ou um período definido deve ser determinado a partir dos valores da potência do motor registados em conformidade com o ponto 3.1.2 do presente anexo e os pontos 6.3.5 e 7.4.8 do anexo 4 do [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Regulamento n.º 49 da ONU**◄**.

O trabalho do motor durante um ciclo completo ou cada subciclo WHTC será determinado integrando os valores registados de potência do motor de acordo com a seguinte fórmula:

em que:

| Wact, i | = | trabalho total do motor durante o período de t0 a t1 |
| --- | --- | --- |

| t0 | = | hora no início do período |
| --- | --- | --- |

| t1 | = | hora no final do período |
| --- | --- | --- |

| n | = | número de valores registados durante o período de t0 to t1 |
| --- | --- | --- |

| Pk [0 … n] | = | valores da potência do motor registados ao longo do período de t0 to t1 por ordem cronológica, em que k vai de 0 em t0 a n em t1 |
| --- | --- | --- |

| h | = | amplitude do intervalo entre dois valores adjacentes registados, definida por |
| --- | --- | --- |

Os valores negativos registados para o consumo de combustível devem ser utilizados diretamente e não devem ser reduzidos a zero para os cálculos do valor integrado.

A massa total de combustível consumido pelo motor durante um ciclo completo ou cada subciclo WHTC será determinada integrando os valores registados do caudal mássico de combustível de acordo com a seguinte fórmula:

em que:

| Σ FCmeas, i | = | massa total de combustível consumido pelo motor durante o período de t0 a t1 |
| --- | --- | --- |

| t0 | = | hora no início do período |
| --- | --- | --- |

| t1 | = | hora no final do período |
| --- | --- | --- |

| n | = | número de valores registados durante o período de t0 to t1 |
| --- | --- | --- |

| mffuel,k [0 … n] | = | valores do caudal mássico de combustível registados durante o período de t0 a t1 por ordem cronológica, em que k vai de 0 em t0 a n em t1 |
| --- | --- | --- |

| h | = | amplitude do intervalo entre dois valores adjacentes registados, definida por |
| --- | --- | --- |

Os fatores de correção e compensação, que têm de ser fornecidos como dados de entrada para a ferramenta de simulação, são calculados pela ferramenta de pré-tratamento do motor, com base os valores medidos do consumo específico de combustível do motor, determinados em conformidade com os pontos 5.3.1 e 5.3.2.

O consumo específico de combustível para o fator de correção WHTC deve ser calculado a partir dos valores reais medidos durante os ensaios WHTC com arranque a quente, registados em conformidade com o ponto 4.3.3, do seguinte modo:

em que:

| SFCmeas, i | = | Consumo específico de combustível durante o subciclo WHTC i [g/kWh] |
| --- | --- | --- |

| Σ FCmeas, i | = | Massa total de combustível consumido pelo motor durante o subciclo WHTC i [g], determinada em conformidade com o ponto 5.2. |
| --- | --- | --- |

| Wact, i | = | Trabalho total do motor durante o subciclo WHTC i [kWh] determinado em conformidade com o ponto 5.1. |
| --- | --- | --- |

Os 3 diferentes subciclos do WHTC — urbano, rural e em autoestrada — são definidos do seguinte modo:

(1) urbano: do início do ciclo até ≤ 900 segundos depois do início do ciclo

(2) rural: desde > 900 segundos do início do ciclo até ≤ 1 380 segundos depois do início do ciclo

(3) autoestrada (MW): desde > 1 380 segundos do início do ciclo até ao final do ciclo

Para os motores com duplo combustível, os valores do consumo específico de combustível para o fator de correção WHTC em conformidade com o ponto 5.3.1 devem ser calculados separadamente para cada um dos dois combustíveis.

Os valores do consumo específico de combustível necessários para o fator de compensação das emissões a frio e a quente devem ser calculados a partir dos valores reais medidos tanto para o ensaio com arranque a quente WHTC como com arranque a frio, e ser registados em conformidade com o ponto 4.3.3. O cálculo deve ser efetuado para ambos os ensaios WHTC, separadamente, do seguinte modo:

em que:

| SFCmeas, j | = | Consumo específico de combustível [g/kWh] |
| --- | --- | --- |

| Σ FCmeas, j | = | Consumo total de combustível durante o WHTC [g] determinado em conformidade com o ponto 5.2 do presente anexo |
| --- | --- | --- |

| Wact, j | = | Trabalho total do motor durante o WHTC [kWh] determinado em conformidade com o ponto 5.1. deste anexo |
| --- | --- | --- |

Para os motores com duplo combustível, os valores do consumo específico de combustível para o fator de compensação das emissões a frio e a quente em conformidade com o ponto 5.3.2 devem ser calculados separadamente para cada um dos dois combustíveis.

O consumo específico de combustível durante o WHSC será calculado a partir dos valores reais medidos para o WHSC, registados em conformidade com o ponto 4.3.4, do seguinte modo:

SFCWHSC = (Σ FCWHSC) / (WWHSC + Σ E_WHRWHSC)

em que:

| SFCWHSC | = | Consumo específico de combustível durante o WHSC [g/kWh] |
| --- | --- | --- |

| Σ FCWHSC | = | Consumo total de combustível durante o WHSC [g] determinado de acordo com o ponto 5.2 do presente anexo |
| --- | --- | --- |

| WWHSC | = | Trabalho total do motor durante o WHSC [kWh] determinado de acordo com o ponto 5.1 do presente anexo |
| --- | --- | --- |

Para os motores com mais de um sistema WHR instalado, o E_WHRWHSC deve ser separadamente calculado para cada sistema WHR diferente. Para os motores sem sistema WHR instalados, o E_WHRWHSC deve ser fixado em zero.

*E_WHRWHSC* = E_WHR_net total integrada durante o WHSC [kWh]

Determinada de acordo com o ponto 5.3;

Σ E_WHRWHSC = Soma da E_WHRWHSC individual de todos os diferentes sistemas WHR instalados [kWh].

O consumo específico de combustível calculado durante o WHSC, SFCWHSC, determinado em conformidade com o ponto 5.3.3, deve ser ajustado para um valor corrigido, SFCWHSC,corr, a fim de ter em conta a diferença entre o NCV do combustível utilizado durante o ensaio e o NCV para a respetiva tecnologia do motor em matéria de combustível de acordo com a seguinte equação:

em que:

| SFCWHSC,corr | = | Consumo específico de combustível corrigido durante o WHSC [g/kWh] |
| --- | --- | --- |

| SFCWHSC | = | Consumo específico de combustível durante o WHSC [g/kWh] |
| --- | --- | --- |

| NCVmeas | = | NCV do combustível utilizado durante os ensaios determinado em conformidade com o ponto 3.2 [MJ/kg] |
| --- | --- | --- |

| NCVstd | = | NCV padrão em conformidade com o quadro 4 [MJ/kg] |
| --- | --- | --- |

| Tipo de combustível/tipo de motor | Tipo de combustível de referência | Norma NCV [MJ/kg] |
| --- | --- | --- |
| Gasóleo/Ignição por compressão | B7 | 42.7 |
| Etanol/Ignição por compressão | ED95 | 25.7 |
| Gasolina/Ignição comandada | E10 | 41.5 |
| Etanol/Ignição Comandada | E85 | 29.1 |
| GPL/Ignição Comandada | GPL — Combustível B | 46.0 |
| [▼M1](http://publications.europa.eu/resource/celex/32019R0318) |  |  |
| [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Gás natural/Ignição comandada ou Gás natural/Ignição por compressão**◄** | G25 ou GR | 45.1 |
| [▼M4](http://publications.europa.eu/resource/celex/32025R0258) |  |  |
| Hidrogénio/Ignição comandada ou Hidrogénio/Ignição por compressão | Hidrogénio | 120,0 |
| Gasóleo/Ignição por compressão | B100 | 37,2 |
| [▼B](http://publications.europa.eu/resource/celex/32017R2400) |  |  |

Nos casos em que seja utilizado o combustível de referência de tipo B7 (Gasóleo/Ignição por Compressão) em conformidade com o ponto 3.2 durante o ensaio, a correção de normalização em conformidade com o ponto 5.3.3.1 não deve ser efetuada e o valor corrigido, SFCWHSC,corr, deve ser fixado de acordo com o valor não corrigido SFCWHSC.

Para os motores com duplo combustível, os valores corrigidos do consumo específico de combustível durante o WHSC em conformidade com o ponto 5.3.3.1 devem ser calculados para cada um dos dois combustíveis separadamente dos respetivos valores de consumo específico de combustível durante o WHSC determinados separadamente para cada um dos dois combustíveis, em conformidade com o ponto 5.3.3.

No que se refere aos motores equipados com sistemas de pós-tratamento dos gases de escape, que são regenerados numa base periódica, como definido em conformidade com o ponto 6.6 do anexo 4 do [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Regulamento n.º 49 da ONU**◄**, o consumo de combustível deve ser ajustado através de um fator de correção para ter em conta os eventos de regeneração.

Esse fator de correção, CFRegPer, deve ser determinado em conformidade com o ponto 6.6.2 do anexo 4 do [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Regulamento n.º 49 da ONU**◄**.

Para os motores equipados com sistemas de pós-tratamento dos gases de escape com regeneração contínua, como definido em conformidade com o ponto 6.6 do anexo 4 do [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Regulamento n.º 49 da ONU**◄**, nenhum fator de correção deve ser determinado e o valor do fator CFRegPer deve ser fixado em 1.

A curva do motor de plena carga registada em conformidade com o ponto 4.3.1 deve ser utilizada para a desnormalização do ciclo de referência WHTC e todos os cálculos de valores de referência efetuados em conformidade com os pontos 7.4.6, 7.4.7 e 7.4.8 do anexo 4 do [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Regulamento n.º 49 da ONU**◄**.

Para além das disposições definidas no anexo 4 do [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Regulamento n.º 49 da ONU**◄**, o caudal mássico efetivo do combustível consumido pelo motor em conformidade com o ponto 3.4 deve ser registado para cada ensaio WHTC com arranque a quente, efetuado em conformidade com o ponto 6.6.2 do anexo 4 do [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Regulamento n.º 49 da ONU**◄**.

O consumo específico de combustível para cada ensaio WHTC com arranque a quente deve ser calculado através da seguinte equação:

*SFCmeas, m = (Σ FCmeas, m) / (Wact, m)*

em que:

| SFCmeas, m | = | Consumo específico de combustível [g/kWh] |
| --- | --- | --- |

| Σ FCmeas,m | = | Consumo total de combustível durante o WHTC [g] determinado em conformidade com o ponto 5.2 do presente anexo |
| --- | --- | --- |

| Wact, m | = | Trabalho total do motor durante o WHTC [kWh] determinado em conformidade com o ponto 5.1. deste anexo |
| --- | --- | --- |

| m | = | Índice que define cada ensaio WHTC com arranque a quente |
| --- | --- | --- |

Os valores do consumo específico de combustível de cada ensaio WHTC são ponderados através da seguinte equação:

em que:

| n | = | o número de ensaios WHTC com arranque a quente sem regeneração |
| --- | --- | --- |

| nr | = | o número de ensaios WHTC com arranque a quente com regeneração (o número mínimo é um ensaio) |
| --- | --- | --- |

| SFCavg | = | o consumo específico médio de combustível de todos os ensaios WHTC com arranque a quente sem regeneração [g/kWh] |
| --- | --- | --- |

| SFCavg,r | = | o consumo específico médio de combustível de todos os ensaios WHTC com arranque a quente com regeneração [g/kWh] |
| --- | --- | --- |

O fator de correção, CFRegPer, deve ser calculado através da seguinte equação:

Para os motores com duplo combustível, o fator de correção para os motores equipados com sistemas de pós-tratamento dos gases de escape que são regenerados periodicamente em conformidade com o ponto 5.4 deve ser calculado separadamente para cada um dos dois combustíveis.

Os valores indicados nos pontos 5.5.1, 5.5.2 e 5.5.3 só devem ser calculados se estiver presente um sistema WHR_mech ou WHR_elec na configuração de ensaio. Os respetivos valores devem ser calculados separadamente para as potências úteis mecânica e elétrica.

O presente ponto aplica-se apenas aos motores com sistemas WHR.

Os valores negativos registados para o P_WHR_net mecânico e elétrico devem ser utilizados diretamente e não podem ser reduzidos a zero para os cálculos do valor integrado.

A E_WHR_net total integrada durante um ciclo completo ou cada subciclo WHTC será determinada integrando os valores registados da P_WHR_net mecânica ou elétrica de acordo com a seguinte fórmula:

em que:

| E_WHRmeas, i | = | E_WHR_net total integrada no período de t0 a t1 |
| --- | --- | --- |

| t0 | = | hora no início do período |
| --- | --- | --- |

| t1 | = | hora no final do período |
| --- | --- | --- |

| n | = | número de valores registados ao longo do período de t0 a t1 |
| --- | --- | --- |

| P_WHRmeas,k [0 … n] | = | valor P_WHR_net mecânica ou elétrica registada, no momento t0 + k × h, durante o período de t0 a t1, por ordem cronológica, em que k vai de 0 em t0 a n em t1 |
| --- | --- | --- |

|  | = | amplitude do intervalo entre dois valores adjacentes registados |
| --- | --- | --- |

Os fatores de correção e compensação, que têm de ser fornecidos como dados de entrada para a ferramenta de simulação, são calculados pela ferramenta de pré-tratamento do motor, com base nos valores medidos da E_WHR_net específica, determinados em conformidade com os pontos 5.5.2.1 e 5.5.2.2.

Os valores da E_WHR_net necessários para o fator de correção WHTC devem ser calculados a partir dos valores reais medidos durante os ensaios WHTC com arranque a quente, registados em conformidade com o ponto 4.3.3, do seguinte modo:

*S_E_WHRmeas, Urban = E_WHRmeas, WHTC-Urban / Wact, WHTC-Urban*

*S_E_WHRmeas, Rural = E_WHRmeas, WHTC- Rural / Wact, WHTC- Rural*

*S_E_WHRmeas, MW = E_WHRmeas, WHTC-MW / Wact, WHTC-MW*

em que:

| *S_E_WHR* meas, i | = | E_WHR_net específica durante o subciclo WHTC i [kJ/kWh] |
| --- | --- | --- |

| *E_WHR* meas, i | = | E_WHR_net total integrada durante o subciclo WHTC i [kJ] determinado em conformidade com o ponto 5.5.1 |
| --- | --- | --- |

| Wact, i | = | Trabalho total do motor durante o subciclo WHTC i [kWh] determinado de acordo com o ponto 5.1 |
| --- | --- | --- |

Os três diferentes subciclos do WHTC (urbano, rural e em autoestrada) conforme definidos no ponto 5.3.1.

Os valores da E_WHR_net específica necessários para o fator de compensação das emissões a frio e a quente devem ser calculados a partir dos valores reais medidos tanto para o ensaio com arranque a quente WHTC como com arranque a frio, e ser registados em conformidade com o ponto 4.3.3. O cálculo deve ser efetuado para ambos os ensaios WHTC, separadamente, do seguinte modo:

*S_E_WHRmeas, hot = E_WHRmeas, hot / Wact, hot*

*S_E_WHRmeas, cold = E_WHRmeas, cold / Wact, cold*

em que:

| *S_E_WHR* meas, j | = | E_WHR_net específica durante o WHTC [kJ/kWh] |
| --- | --- | --- |

| *E_WHR* meas, j | = | E_WHR_net total integrada durante o WHTC [kJ] determinada de acordo com o ponto 5.5.1 |
| --- | --- | --- |

| Wact, j | = | Trabalho total do motor durante o WHTC [kWh] determinado de acordo com o ponto 5.1 |
| --- | --- | --- |

This correction factor shall be set to 1.
