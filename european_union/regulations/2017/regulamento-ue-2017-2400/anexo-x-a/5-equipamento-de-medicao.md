#### 5. Equipamento de medição

Todos os equipamentos de medição do laboratório de referência utilizados para a calibração e verificação devem ser conformes às normas nacionais (internacionais). O laboratório de calibração deve cumprir os requisitos da série ISO 9000 e da norma ISO/TS 16949 ou da ISO/IEC 17025.

O binário direto em todos os eixos motores deve ser medido através de um dos seguintes sistemas de medição, em conformidade com os requisitos enumerados no quadro 2:

a) Medidor de binário para o cubo;

b) Chaves dinamométricas para as jantes;

c) Medidor de binário do semieixo.

A gama calibrada deve ser de, pelo menos, 10 000 Nm; a gama de medição deve abranger toda a gama do binário que ocorra durante o ensaio de verificação do veículo ensaiado.

A deriva deve ser medida durante o ensaio de verificação descrito no ponto 6, regulando no zero o sistema de medição do binário em conformidade com o ponto 6.1.5 após a fase de pré-condicionamento, mediante a elevação do eixo, e medindo de novo o binário no eixo levantado imediatamente após o ensaio de verificação.

Para um resultado de ensaio válido, deve ser demonstrada a deriva máxima do sistema de medição do binário durante o procedimento de ensaio de verificação de 150 Nm (somatório de ambas as rodas).

A velocidade do veículo deve ser utilizada para eventuais verificações ulteriores da plausibilidade do sinal da velocidade e deve basear-se no sinal CAN.

A velocidade engatada não precisa de ser medida, mas deve ser calculada pela ferramenta de simulação com base na velocidade medida do motor, na velocidade do veículo, nas dimensões dos pneus e relações de transmissão do veículo em conformidade com o ponto 7. A posição da velocidade engatada pode também ser fornecida pelo sinal CAN, para verificar eventuais desvios em relação à posição calculada pela ferramenta de simulação. Em caso de desvios da posição da velocidade engatada durante mais de 5 % do ensaio, as razões devem ser investigadas e comunicadas pelo fabricante do veículo. Os dados de entrada sobre a posição da velocidade engatada devem ser utilizados na ferramenta de simulação para calcular as perdas dependentes na caixa de velocidades. A velocidade do motor deve ser determinada pela ferramenta de simulação, a partir dos dados de cálculo definidos no ponto 5.4.

O sinal resultante da ligação com a unidade de controlo eletrónico do veículo através da interface aberta de diagnóstico a bordo deve ser utilizado para medir a velocidade do motor. São permitidos sistemas de medição alternativos se cumprirem os requisitos estabelecidos no quadro 2.

O sistema de medição da velocidade de rotação das rodas esquerda e direita no eixo motor para avaliar a procura de energia nas rodas enquanto dado de entrada da ferramenta de simulação, para a simulação dos ensaios de verificação, deve cumprir os requisitos estabelecidos no quadro 2.

O sinal CAN da velocidade da ventoinha pode ser utilizado, se disponível. Como alternativa, pode utilizar-se um sensor externo que satisfaça os requisitos estabelecidos no quadro 2.

O combustível consumido é medido a bordo com um dispositivo de medição que indica a quantidade total de combustível consumido em quilogramas. O sistema de medição do combustível deve basear-se num dos seguintes métodos de medição:

a) Medição da massa de combustível. O aparelho de medição do combustível deve preencher os requisitos estabelecidos no quadro 2 para o sistema de medição da massa do combustível.

b) Medição do volume de combustível e correção da expansão térmica do combustível. O aparelho de medição do volume do combustível e temperatura do combustível deve preencher os requisitos estabelecidos no quadro 2 para o sistema de medição do volume do combustível. A massa de combustível consumida deve ser calculada de acordo com as seguintes equações:

| mfuel | = | Massa de combustível calculada [kg] |
| --- | --- | --- |

| n | = | Número total de amostras da medição |
| --- | --- | --- |

| ρ0 | = | Densidade do combustível utilizado para o ensaio de verificação em (kg/m^3^). A densidade deve ser determinada em conformidade com o anexo IX do Regulamento (UE) n.º 582/2011. Se for utilizado gasóleo no ensaio de verificação, também pode ser utilizado o valor médio do intervalo de densidade para os combustíveis de referência B7 em conformidade com o anexo IX do Regulamento (UE) n.º 582/2011. |
| --- | --- | --- |

| t0 | = | Temperatura do combustível que corresponde à densidade ρ0 do combustível de referência, tal como definido no anexo V [°C] |
| --- | --- | --- |

| ρi | = | Densidade do combustível de ensaio na amostra i [kg/m^3^] |
| --- | --- | --- |

| Vfuel, i | = | Volume total de combustível consumido na amostra i [m^3^] |
| --- | --- | --- |

| ti + 1 | = | Temperatura do combustível medida na amostra i + 1 [°C] |
| --- | --- | --- |

| β | = | Fator de correção da temperatura (0,001 K^- 1^). |
| --- | --- | --- |

As seguintes massas do veículo devem ser medidas com equipamentos que cumpram os requisitos estabelecidos no quadro 2:

a) a massa efetiva do veículo;

b) a massa efetiva do veículo com a carga útil.

Todos os dados devem ser registados, pelo menos, na frequência de 2 Hz ou na frequência recomendada pelo fabricante do equipamento utilizado, consoante o valor mais elevado.

Os dados de entrada da ferramenta de simulação podem ser fornecidos por diferentes aparelhos de registo. Devem ser fornecidos os seguintes dados de entrada a partir das medições:

a) binário nas rodas motrizes por roda;

b) velocidade de rotação nas rodas motrizes por roda;

c) velocidade engatada (facultativo);

d) velocidade do motor;

e) velocidade da ventoinha;

f) velocidade do veículo;

g) caudal de combustível.

O binário e a velocidade de rotação nas rodas devem ser registados num sistema de registo de dados. Se forem utilizados diferentes sistemas de registo de dados para os outros sinais, deve registar-se um sinal comum, como a velocidade do veículo, para assegurar um alinhamento temporal correto dos sinais.

Todos os equipamentos de medição devem satisfazer os requisitos de exatidão estabelecidos no quadro 2. Os equipamentos não enumerados no quadro 2 devem satisfazer os requisitos de exatidão estabelecidos no quadro 2 do anexo V.

| Sistema de medição | Exatidão | Tempo de subida [(^1^)](http://publications.europa.eu/resource/cellar/4d5b7210-4434-11ed-92ed-01aa75ed71a1.0022.02/DOC_1#E0057) |
| --- | --- | --- |
| Balança para pesar o veículo | 50 kg ou < 0,5 % da calibragem máxima consoante o que for menor | — |
| Velocidade de rotação das rodas | < 0,5 % da calibragem máxima | ≤ 1 s |
| Caudal mássico do combustível para combustíveis líquidos | < 1,0 % da leitura ou < 0,5 % da calibragem máxima consoante o que for maior | ≤ 2 s |
| Sistema de medição do volume do combustível [(^2^)](http://publications.europa.eu/resource/cellar/4d5b7210-4434-11ed-92ed-01aa75ed71a1.0022.02/DOC_1#E0058) | < 1,0 % da leitura ou < 0,5 % da calibragem máxima consoante o que for maior | ≤ 2 s |
| Temperatura do combustível | ± 1 °C | ≤ 2 s |
| Sensor para medir a velocidade de rotação da ventoinha de arrefecimento | 0,4 % da leitura ou 0,2 % da calibragem máxima da velocidade, consoante o que for maior | ≤ 1 s |
| Velocidade do motor | Como definido no anexo V |  |
| Binário da roda | Para calibração 10 kNm: < 40 Nm de exatidão < 20 Nm de diafonia | ≤ 0,1 s |
| (^1^) O tempo de subida corresponde ao intervalo de tempo decorrido entre 10 % e 90 % de resposta da leitura final do analisador (t 90 –t10). (^2^) A exatidão deve ser respeitada para o caudal integral do combustível durante 100 minutos. |  |  |

Os valores da calibragem máxima devem corresponder, pelo menos, a 1,1 vezes o valor máximo previsto durante todos os ensaios executados para o respetivo sistema de medição. Para o sistema de medição do binário, a calibração máxima pode limitar-se a 10 kNm.

A exatidão deve respeitar a soma de todos os graus de exatidão individuais no caso de ser utilizada mais do que uma escala.
