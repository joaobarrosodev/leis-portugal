#### 5. Equipamento de medição

As instalações do laboratório de calibração devem cumprir os requisitos da norma IATF 16949, da série ISO 9000 ou da norma ISO/CEI 17025. Todo o equipamento de medição de referência dos laboratórios usado para calibração e verificação tem de respeitar as normas nacionais ou internacionais.

O binário direto em todos os eixos motores deve ser medido através de um dos seguintes sistemas de medição, em conformidade com os requisitos enumerados no quadro 2:

a) Medidor de binário para o cubo;

b) Medidor de binário para as jantes;

c) Medidor de binário do semieixo.

A deriva deve ser medida durante o ensaio de verificação através da colocação a zero do sistema de medição do binário em conformidade com o ponto 6.1.5.4 depois de o veículo aquecer em conformidade com o ponto 6.1.5.3, levantando o eixo e medindo novamente o binário no eixo levantado imediatamente após o ensaio de verificação, em conformidade com o ponto 6.1.5.6.

Para um resultado de ensaio válido, deve provar-se a deriva máxima (soma dos valores absolutos de ambas as rodas) do sistema de medição do binário durante o procedimento de ensaio de verificação de 1,5 % da gama calibrada de um único medidor de binário.

A velocidade registada do veículo deve basear-se no sinal CAN.

Para os veículos com transmissões SMT e AMT, a velocidade engatada é calculada pela ferramenta de simulação com base na velocidade medida do motor, na velocidade do veículo, nas dimensões dos pneus e relações de transmissão do veículo em conformidade com o apêndice 1. A velocidade do motor é determinada pela ferramenta de simulação com base nos dados de entrada definidos no ponto 5.4.

Para os veículos com transmissão APT, a velocidade engatada e o estado do conversor de binário (ativo ou não ativo) devem ser fornecidos a partir dos sinais CAN.

A velocidade de rotação do motor é registada a partir do CAN, do OBD ou de sistemas de medição alternativos que cumpram os requisitos estabelecidos no quadro 2.

A velocidade de rotação da roda esquerda e direita do eixo motor deve ser registada a partir do CAN, ou de sistemas de medição alternativos que cumpram os requisitos estabelecidos no quadro 2.

No caso das ventoinhas de arrefecimento do motor não elétricas, a velocidade de rotação da ventoinha deve ser registada. Para o efeito, é utilizado o sinal CAN ou, em alternativa, um sensor externo que cumpra os requisitos estabelecidos no quadro 2.

No caso das ventoinhas de arrefecimento do motor elétricas, devem ser registadas a corrente e a tensão da entrada de corrente contínua no terminal do motor elétrico ou do inversor. A partir destes dois sinais, a potência elétrica no terminal é calculada por multiplicação e deve estar disponível na forma de sinal com resolução temporal como dado de entrada na ferramenta de simulação. No caso de várias ventoinhas de arrefecimento do motor elétricas, deve ser disponibilizada a soma da potência elétrica nos terminais.

Para autocarros pesados, deve ser registado o estado do compressor do sistema pneumático. As fases em que o ar comprimido é fornecido ao reservatório devem ser assinaladas nos dados de medição de acordo com as disposições do quadro 4 do presente anexo. O estado do compressor deve ser monitorizado através do registo da pressão do sistema ou através dos sinais CAN disponíveis.

O combustível consumido deve ser medido a bordo com um dispositivo de medição baseado num dos seguintes métodos de medição:

— Medição da massa de combustível. O aparelho de medição do combustível deve preencher os requisitos de exatidão estabelecidos no quadro 2 para o sistema de medição da massa do combustível.

— Medição do volume de combustível e correção da expansão térmica do combustível. O aparelho de medição do volume do combustível e temperatura do combustível deve preencher os requisitos de exatidão estabelecidos no quadro 2 para o sistema de medição do volume do combustível. Os valores medidos do caudal volúmico do combustível devem ser convertidos em caudal mássico do combustível de acordo com as seguintes equações:

m *fuel,i* = V*fuel,i*·*ρi*

em que:

| mfuel, i | = | Caudal mássico do combustível na amostra i [g/h] |
| --- | --- | --- |

| ρ0 | = | Densidade do combustível utilizado para o ensaio de verificação em (g/dm^3^). A densidade deve ser determinada em conformidade com o anexo IX do Regulamento (UE) n.º 582/2011. Se for utilizado gasóleo no ensaio de verificação, também pode ser utilizado o valor médio do intervalo de densidade para os combustíveis de referência B7 em conformidade com o anexo IX do Regulamento (UE) n.º 582/2011. |
| --- | --- | --- |

| t0 | = | Temperatura do combustível que corresponde à densidade ρ0 para o combustível de referência [°C] |
| --- | --- | --- |

| ρi | = | Densidade do combustível de ensaio na amostra i [g/dm^3^] |
| --- | --- | --- |

| Vfuel, i | = | Caudal volúmico do combustível na amostra i [dm^3^/h] |
| --- | --- | --- |

| ti | = | Temperatura do combustível medida na amostra i [°C] |
| --- | --- | --- |

| β | = | 0,001 [K^–1^] (Fator de correção da temperatura) |
| --- | --- | --- |

Para veículos com duplo combustível, o caudal de combustível deve ser medido separadamente para cada um dos dois combustíveis.

As seguintes massas do veículo devem ser medidas com equipamentos que cumpram os requisitos estabelecidos no quadro 2:

(a) A massa efetiva do veículo para VTP;

(b) A massa efetiva do veículo para VTP com carga útil.

Os dados de entrada conforme estabelecidos no ponto 6.1.6, quadro 4, devem ser fornecidos com base nas medições. Todos os dados devem ser registados, pelo menos, na frequência de 2 Hz ou na frequência recomendada pelo fabricante do equipamento utilizado, consoante o valor mais elevado.

Os dados de entrada da ferramenta de simulação podem ser fornecidos por diferentes aparelhos de registo. O binário e a velocidade de rotação nas rodas devem ser registados num sistema de registo de dados. Se forem utilizados diferentes sistemas de registo de dados para os outros sinais, deve registar-se um sinal comum, como a velocidade do veículo, para assegurar um alinhamento temporal correto dos sinais. O alinhamento temporal dos sinais deve resultar no coeficiente de correlação mais elevado do sinal comum registado com os diferentes registadores de dados.

Todos os equipamentos de medição utilizados devem satisfazer os requisitos de exatidão estabelecidos no quadro 2. Os equipamentos não enumerados no quadro 2 devem satisfazer os requisitos de exatidão estabelecidos no quadro 2 do anexo V.

| Sistema de medição | Exatidão | Tempo de subida [(^1^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0063) |
| --- | --- | --- |
| Balança para pesar o veículo | 50 kg ou < 0,5 % da calibração máxima consoante o que for menor | — |
| Velocidade de rotação das rodas | < 0,5 % da leitura a 80 km/h | ≤ 1 s |
| Caudal mássico de combustíveis líquidos [(^2^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0064) | < 1,0 % da leitura ou < 0,2 % da calibração máxima consoante o que for maior | — |
| Caudal mássico de combustíveis gasosos [(^2^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0064) | < 1,0 % da leitura ou < 0,5 % da calibração máxima consoante o que for maior | — |
| Sistema de medição do volume do combustível [(^2^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0064) | < 1,0 % da leitura ou < 0,5 % da calibração máxima consoante o que for maior | — |
| Temperatura do combustível | ± 1 °C | ≤ 2 s |
| Sensor para medir a velocidade de rotação da ventoinha de arrefecimento | < 0,4 % da leitura ou < 0,2 % da calibração máxima da velocidade, consoante o que for maior | ≤ 1 s |
| Tensão | < 2 % da leitura ou < 1 % da calibração máxima da velocidade, consoante o que for maior | ≤ 1 s |
| Corrente | < 2 % da leitura ou < 1 % da calibração máxima da velocidade, consoante o que for maior | ≤ 1 s |
| Velocidade do motor | Como definida no anexo V. No caso de veículos com função «para/arranca» do motor, deve verificar-se se a velocidade do motor também é registada corretamente para velocidades inferiores ao *ralenti*. |  |
| [▼M4](http://publications.europa.eu/resource/celex/32025R0258) |  |  |
| Binário das rodas | Para uma calibração de 10 kNm (para toda a gama de calibração): i. não linearidade [(^3^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0065): < ±40 Nm para camiões pesados e autocarros pesados < ±30 Nm para camiões médios ii. repetibilidade [(^4^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0066): < ±20 Nm para camiões pesados e autocarros pesados < ±15 Nm para camiões médios iii. diafonia: < ±20 Nm para camiões pesados e autocarros pesados < ±15 Nm para camiões médios (aplicável apenas aos medidores de binário das jantes); iv. frequência de medição: ≥ 20 Hz | < 0,1 s |
| [▼M3](http://publications.europa.eu/resource/celex/32022R1379) |  |  |
| (^1^) O tempo de subida corresponde ao intervalo de tempo decorrido entre a exibição de 10 % e 90 % da leitura final do analisador (t90 – t10). (^2^) A exatidão deve ser respeitada para o caudal integral do combustível durante 100 minutos. (^3^) «Não linearidade» é o desvio máximo entre as características ideais e reais do sinal de saída em relação ao valor medido numa determinada gama de medição. (^4^) «Repetibilidade» é a proximidade da concordância entre os resultados de medições sucessivas do mesmo valor medido realizadas nas mesmas condições de medição. |  |  |

Os valores máximos de calibração devem ser os valores máximos previstos para todos os ensaios do respetivo sistema de medição, multiplicados por um fator arbitrário superior a 1 e inferior ou igual a 2. Para o sistema de medição do binário, a calibração máxima pode ser limitada a 10 kNm.

No caso de motores com duplo combustível, o valor máximo de calibração do sistema de medição do caudal mássico do combustível ou do volume de combustível deve ser determinado de acordo com os requisitos estabelecidos no anexo V, ponto 3.5. Para o volume de combustível, o valor máximo de calibração deve ser determinado dividindo os valores máximos de calibração do caudal mássico do combustível pelo valor da densidade ρ0 definido em conformidade com o ponto 5.7.

A exatidão deve respeitar a soma de todos os graus de exatidão individuais no caso de ser utilizada mais do que uma escala.

O binário do motor deve ser registado durante o procedimento de ensaio de verificação para efeitos de avaliação das emissões poluentes. O sinal deve cumprir as disposições especificadas para o sinal do binário do motor no quadro 1 constante do anexo II, apêndice 1, ponto 2.2, do Regulamento (UE) n.º 582/2011.

Para a medição das emissões de poluentes, devem ser utilizados os instrumentos e procedimentos estabelecidos no anexo II, apêndices 1 a 4, do Regulamento (UE) n.º 582/2011. A avaliação dos dados deve fornecer caudais mássicos instantâneos de emissões, conforme estabelecido no quadro 4 do ponto 6.1.6, como dados de entrada para a ferramenta de simulação.

Com base nestes sinais de entrada, a ferramenta de simulação calcula automaticamente as emissões poluentes específicas da travagem medidas no ensaio de verificação (BSEM), conforme estabelecido no apêndice 1, parte B, do presente anexo. Estes resultados são então automaticamente inseridos na saída da ferramenta de simulação, em conformidade com o ponto 8.13.14. Não são aplicáveis os requisitos adicionais estabelecidos no Regulamento (UE) n.º 582/2011 em matéria de avaliação de dados (por exemplo, janelas de cálculo baseadas no trabalho, janelas de cálculo de médias móveis), início do ensaio e percurso.

No procedimento de ensaio de verificação, não são aplicáveis os critérios de aprovação/rejeição no que respeita às emissões poluentes.

Se o veículo estiver equipado com um dispositivo a bordo para a monitorização e registo do consumo de combustível e/ou de energia e da quilometragem dos veículos a motor, em conformidade com os requisitos referidos no artigo 5.º-C, alínea b), do Regulamento (CE) n.º 595/2009, a quilometragem deve ser registada a partir do dispositivo.

Se o veículo estiver equipado com um dispositivo a bordo para a monitorização e registo do consumo de combustível e/ou de energia e da quilometragem dos veículos a motor, em conformidade com os requisitos referidos no artigo 5.º-C, alínea b), do Regulamento (CE) n.º 595/2009, o valor instantâneo do caudal do combustível do motor, bem como o combustível total consumido no início e no fim do ensaio, devem ser registados a partir do dispositivo.

Se o veículo estiver equipado com um dispositivo a bordo para a monitorização da massa com vista a determinar e registar as cargas úteis ou o peso total dos veículos, em conformidade com os requisitos referidos no artigo 5.º-C, alínea b), do Regulamento (CE) n.º 595/2009, o valor instantâneo da massa total do veículo deve ser registado a partir do dispositivo.
