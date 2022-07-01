#### 7. Ensaio de avaliação

O consumo de combustível simulado deve ser comparado com o consumo de combustível medido utilizando a ferramenta de simulação.

Os dados de entrada e as informações utilizadas pelo instrumento de simulação para o ensaio de verificação são os seguintes:

a) As emissões de CO2 certificadas e as propriedades relativas ao consumo de combustível dos seguintes componentes, unidades técnicas ou sistemas:

i) motores;

ii) transmissões;

iii) conversores de binário;

iv) outros componentes de transferência do binário;

v) componentes adicionais da transmissão;

vi) eixos.

b) Os dados de entrada indicados no quadro 4.

A potência calculada pela ferramenta de simulação através das equações da dinâmica longitudinal relativamente à velocidade do veículo e ao rumo de inclinação da estrada pode ser utilizada para efeitos de verificações de plausibilidade, para testar se o trabalho total do ciclo simulado é semelhante ao valor medido.

A ferramenta de simulação deve calcular as velocidades engatadas durante o ensaio de verificação através do cálculo das velocidades do motor por velocidade engatada à velocidade real do veículo e da velocidade engatada que fornece a velocidade do motor mais próxima da velocidade medida do motor.

A potência de roda medida deve substituir, no modo de ensaio de verificação da ferramenta de simulação, o consumo de energia simulado nas rodas. A velocidade do motor medida e a velocidade engatada definida nos dados de entrada do ensaio de verificação devem substituir a correspondente parte de simulação. A potência normalizada da ventoinha na ferramenta de simulação deve ser substituída pela potência da ventoinha calculada a partir da velocidade da ventoinha medida no instrumento de simulação, do seguinte modo:

em que:

| Pfan | = | potência da ventoinha a utilizar ma simulação para o ensaio de verificação [kW] |
| --- | --- | --- |

| RPMfan | = | velocidade de rotação da ventoinha medida [1/s] |
| --- | --- | --- |

| Dfan | = | diâmetro da ventoinha [m] |
| --- | --- | --- |

| C1, C2, C3 | = | parâmetros de entrada genéricos na ferramenta de simulação: |
| --- | --- | --- |

| C1 | = | 7 320 W |
| --- | --- | --- |

| C2 | = | 1 200 rpm |
| --- | --- | --- |

| C3 | = | 810 mm |
| --- | --- | --- |

Devem ser atribuídos valores normalizados à bomba de direção, ao compressor e ao gerador, nos termos do anexo IX.

Todas as outras fases da simulação e manuseamento dos dados relativos ao eixo, à transmissão e à eficiência do motor devem ser idênticas à aplicação da ferramenta de simulação para determinar e declarar as emissões de CO2 e o consumo de combustível dos veículos novos.

O valor simulado do consumo de combustível deve ser o caudal total de combustível durante a distância de ensaio relevante para a verificação, desde o final da regulação no zero após a fase de aquecimento até ao final do ensaio. A distância total de ensaio relevante para a verificação deve ser calculada a partir do sinal de velocidade do veículo.

Os resultados da ferramenta de simulação para o ensaio de verificação devem ser calculados do seguinte modo:

em que:

| VT work | = | trabalho durante o ensaio de verificação calculado pela ferramenta de simulação para toda a fase de medição do consumo de combustível [kWh] |
| --- | --- | --- |

| FCsim | = | consumo de combustível simulado pela ferramenta de simulação para toda a fase de medição do consumo de combustível [g/kWh] |
| --- | --- | --- |

| fs | = | Taxa de simulação [Hz] |
| --- | --- | --- |

| FCsim(t) | = | consumo de combustível instantâneo simulado pela ferramenta de simulação durante o ensaio [g/s] |
| --- | --- | --- |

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

O veículo é aprovado no ensaio de verificação se a razão entre o consumo de combustível medido e o consumo de combustível simulado for inferior às tolerâncias estabelecidas no quadro 5.

No caso de uma fase de rodagem inferior a 15 000 km, a influência na eficiência do combustível do veículo pode ser corrigida através do seguinte coeficiente de evolução:

em que:

| FCm-c | = | consumo do combustível medido e corrigido de uma fase de rodagem inferior |
| --- | --- | --- |

| Quilometragem | = | distância de rodagem |
| --- | --- | --- |

| ef | = | Coeficiente de evolução de 0,98 |
| --- | --- | --- |

No caso de leitura do conta-quilómetros acima de 15 000 km, não é aplicada qualquer correção.

A razão do consumo de combustível medido e simulado para todo o trajeto relevante do ensaio de verificação deve ser calculado enquanto razão do ensaio de verificação de acordo com a seguinte equação:

em que:

| CVTP | = | razão do consumo de combustível medido e simulado no procedimento do ensaio de verificação |
| --- | --- | --- |

Para uma comparação com as emissões de CO2 declaradas do veículo em conformidade com o artigo 9.º, as emissões de CO2 verificadas do veículo devem ser determinadas do seguinte modo:

em que:

| CO2verified | = | emissões de CO2 verificadas do veículo em [g/t-km] |
| --- | --- | --- |

| CO2declared | = | emissões de CO2 declaradas do veículo em [g/t-km] |
| --- | --- | --- |

Se um primeiro veículo não cumprir as tolerâncias estabelecidas para CVTP, podem ser realizados mais dois ensaios com o mesmo veículo ou dois outros veículos similares, mediante pedido do fabricante do veículo. Para a avaliação do critério de sucesso estabelecido no quadro 5, devem ser utilizadas as médias da razão do procedimento de ensaio de verificação, a partir do máximo de três ensaios. Se o critério de reprovação não for atingido, o veículo não superou com êxito o ensaio de verificação.

CVPT

Critérios de aprovação do ensaio de verificação < 1,075
