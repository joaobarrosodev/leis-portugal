### PARTE A: Determinação do fator CVTP

Para determinar o fator CVTPdescrito no ponto 7.2.2, aplicam-se os seguintes procedimentos de cálculo:

1. Cálculo da potência de roda

| i | = | índice para a roda direita e esquerda do eixo motor |
| --- | --- | --- |

| Tcorr | = | sinal do binário corrigido com a deriva [Nm] |
| --- | --- | --- |

| T | = | sinal do binário antes da correção com a deriva [Nm] |
| --- | --- | --- |

| Tdrift | = | deriva do medidor de binário registada durante a verificação da deriva no final do ensaio de verificação [Nm] |
| --- | --- | --- |

| t | = | nó temporal [s] |
| --- | --- | --- |

| tstart | = | primeira marca temporal nos dados de medição tratados em conformidade com o quadro 4 [s] |
| --- | --- | --- |

| tend | = | última marca temporal nos dados de medição tratados em conformidade com o quadro 4 [s] |
| --- | --- | --- |

| i | = | índice para a roda direita e esquerda do eixo motor |
| --- | --- | --- |

| t | = | nó temporal [s] |
| --- | --- | --- |

| Pwheel | = | potência de roda [kW] |
| --- | --- | --- |

| nwheel | = | velocidade de rotação da roda [rpm] |
| --- | --- | --- |

| Tcorr | = | sinal do binário corrigido com a deriva [Nm] |
| --- | --- | --- |

2. Determinação do consumo de combustível medido específico da travagem (FCm-c)

| BSFCm | = | valor bruto do consumo de combustível medido específico da travagem no ensaio de verificação [g/kWh] |
| --- | --- | --- |

| FCm (t) | = | caudal mássico instantâneo do combustível medido durante o ensaio de verificação [g/s] |
| --- | --- | --- |

| Δt | = | duração do incremento de tempo = 0,5 [s] |
| --- | --- | --- |

| Wwheel,pos,m | = | trabalho positivo das rodas medido no ensaio de verificação [kWh] |
| --- | --- | --- |

| BSFCm,corr | = | valor do consumo de combustível específico da travagem medido no ensaio de verificação e corrigido em função da influência do NCV [g/kWh] |
| --- | --- | --- |

| NCVmeas | = | NCV do combustível utilizado no ensaio de verificação, determinado em conformidade com o anexo V, ponto 3.2, [MJ/kg] |
| --- | --- | --- |

| NCVstd | = | NCV normalizado em conformidade com o quadro 5 do anexo V, ponto 5.4.3.1, [MJ/kg] |
| --- | --- | --- |

| BSFCm-c | = | consumo do combustível específico da travagem, medido e corrigido em função de uma fase de rodagem |
| --- | --- | --- |

| ef | = | coeficiente de evolução de 0,98 |
| --- | --- | --- |

| mileage | = | distância de rodagem [km] |
| --- | --- | --- |

3. Determinação do consumo de combustível específico da travagem simulado pela ferramenta de simulação (BSFCsim)

| Pfan | = | consumo de energia da ventoinha de arrefecimento do motor [kW] |
| --- | --- | --- |

| t | = | nó temporal [s] |
| --- | --- | --- |

| nfan | = | velocidade de rotação medida da ventoinha [rpm] |
| --- | --- | --- |

| Dfan | = | diâmetro da ventoinha [mm] |
| --- | --- | --- |

| C1 | = | 7,32 kW |
| --- | --- | --- |

| C2 | = | 1 200 rpm |
| --- | --- | --- |

| C3 | = | 810 mm |
| --- | --- | --- |

| C4 | = | para autocarros pesados, o fator indicado no quadro 6, para as outras categorias de veículos é igual a 1 |
| --- | --- | --- |

| Grupo de acionamento da ventoinha | Controlo da ventoinha | C4 |
| --- | --- | --- |
| Montado na cambota | Embraiagem viscosa com controlo eletrónico | 1,05 |
| Embraiagem viscosa com controlo bimetálico | 1,05 |  |
| Engate de embraiagem descontínua, 2 fases (0 % / fase 1 / fase 2) | 1,05 |  |
| Engate de embraiagem descontínua, 3 fases (0 % / fase 1 / fase 2 / fase 3) | 1,05 |  |
| Embraiagem ligada/desligada | 1,05 |  |
| Movido por correia ou por transmissão | Embraiagem viscosa com controlo eletrónico | 1,11 |
| Embraiagem viscosa com controlo bimetálico | 1,11 |  |
| Engate de embraiagem descontínua, 2 fases (0 % / fase 1 / fase 2) | 1,11 |  |
| Engate de embraiagem descontínua, 3 fases (0 % / fase 1 / fase 2 / fase 3) | 1,11 |  |
| Embraiagem ligada/desligada | 1,11 |  |
| Hidráulico | Bomba de deslocamento variável | 1,75 |
| Bomba de deslocamento constante | 2,25 |  |

| Pfan | = | consumo de energia da ventoinha de arrefecimento do motor [kW] |
| --- | --- | --- |
| t | = | nó temporal [s] |
| Pel | = | potência elétrica nos terminais da(s) ventoinha(s) de arrefecimento do motor, medida em conformidade com o ponto 5.6.1. |

— interpolação a partir do mapa de combustível do motor utilizando a velocidade medida do motor e o binário do motor resultante do cálculo retrospetivo, incluindo inércia de rotação do motor calculada a partir da velocidade medida do motor,

— a solicitação de binário do motor, tal como acima determinada, limita-se às capacidades certificadas de plena carga do motor. Para esses intervalos, a potência de roda na simulação retrospetiva é reduzida em conformidade. No cálculo do BSFCsim, tal como apresentado abaixo, toma-se em consideração este perfil simulado de potência de roda (Pwheel,sim(t)),

— aplicação de um fator de correção WHTC correspondente à atribuição de circulação em zonas urbana, rural e em autoestrada com base nas definições dadas no ponto 2, subpontos 8 a 10, e na velocidade medida do veículo.

| BSFCsim | = | consumo de combustível específico da travagem determinado pela ferramenta de simulação para o ensaio de verificação [g/kWh] |
| --- | --- | --- |
| t | = | nó temporal [s] |
| FCsim | = | consumo instantâneo de combustível dos motores [g/s] |
| Δt | = | duração do incremento de tempo = 0,5 [s] |
| FCESS,corr | = | correção do consumo de combustível no que diz respeito ao consumo de energia dos dispositivos auxiliares resultante da função «para/arranca» do motor (ESS — *engine stop start*), tal como aplicada no modo de declaração da ferramenta de simulação [g] |
| Wwheel,pos,sim | = | trabalho positivo das rodas determinado pela ferramenta de simulação para o ensaio de verificação [kWh] |

| fs | = | frequência de simulação = 2 [Hz] |
| --- | --- | --- |
| Pwheel,sim | = | potência da roda simulada para o ensaio de verificação [kW] |
