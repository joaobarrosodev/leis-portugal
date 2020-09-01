### 7.2. Cálculo do consumo de combustível medido

O caudal de combustível medido deve ser integrado para o mesmo intervalo de tempo que o consumo do combustível simulado. O consumo de combustível medido para o ensaio total deve ser calculado do seguinte modo:

em que:

| FCm | = | consumo de combustível medido integrando o caudal mássico do combustível durante toda a fase de medição do consumo de combustível [g/kWh] |
| --- | --- | --- |

| FCm (t) | = | caudal mássico instantâneo do combustível medido durante a fase de medição do consumo de combustível [g/s] |
| --- | --- | --- |

| fs | = | Taxa de amostragem [Hz] |
| --- | --- | --- |

| VT workm | = | trabalho do ensaio de verificação na roda calculado a partir do binário da roda medido e das velocidades de rotação da roda durante toda a fase de medição do consumo de combustível [kWh] |
| --- | --- | --- |

| Pwheel-i-measured,t | = | potência positiva na roda esquerda (i = l) e direita (i = 2) calculada a partir do binário da roda medido e das velocidades de rotação da roda na fase temporal t, em que apenas são considerados valores de potência superiores a zero |
| --- | --- | --- |

| Torquei | = | binário instantâneo medido na roda «i» no intervalo de tempo «t» [Nm] |
| --- | --- | --- |

| rpmi | = | velocidade de rotação instantânea medido na roda «i» no intervalo de tempo «t» [min^-1^] |
| --- | --- | --- |

Os valores medidos do consumo de combustível devem ser corrigidos em função do poder calorífico líquido (NVC), tal como estabelecido no ponto 3 do anexo V, para calcular os resultados do ensaio de verificação.

em que:

| NCVmeas | = | NCV do combustível utilizado no ensaio de verificação determinado em conformidade com o ponto 3.2 do anexo V [MJ/kg] |
| --- | --- | --- |

| NCVstd | = | NCV normalizado em conformidade com o quadro 4 do anexo V [MJ/kg] |
| --- | --- | --- |

| FCm,corr | = | consumo de combustível medido integrando a massa do combustível durante toda a fase de medição do consumo de combustível, corrigido com base no NCV do combustível de ensaio [g/kWh] |
| --- | --- | --- |
