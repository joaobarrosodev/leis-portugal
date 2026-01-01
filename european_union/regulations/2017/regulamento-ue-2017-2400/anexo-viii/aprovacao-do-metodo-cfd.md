### Aprovação do método CFD

1. Para a determinação das características da resistência aerodinâmica utilizando um método CFD, tal como descrito no ponto 3.0.2, a validade do método CFD deve ser aprovada conforme descrito a seguir.

(a) O método CFD deve ser aplicado em conformidade com o apêndice 1 do anexo VIII do Regulamento (UE) 2018/858.

(b) A validação específica utilizando ensaios físicos deve ser efetuada com base em dois veículos «A» e «B» diferentes, dos quais B é a configuração do veículo com a menor resistência aerodinâmica. A e B devem preencher as condições que se indicam a seguir:

(i) No caso dos camiões médios e pesados, cumprir os critérios previstos no ponto 4.1 do apêndice 5. Devem também ser tidos em conta os casos especiais previstos no ponto 2 do apêndice 5;

(ii) A diferença de resistência aerodinâmica entre os dois veículos deve satisfazer o seguinte critério:

Cd·Acr (0) CST,avg,A Valor médio dos valores da resistência aerodinâmica do veículo A medidos numa série de ensaios a velocidade constante, em conformidade com o disposto no ponto 1, alínea d).

Cd·Acr (0) CST,avg,B Valor médio dos valores da resistência aerodinâmica do veículo B medidos numa série de ensaios a velocidade constante, em conformidade com o disposto no ponto 1, alínea d).

(c) O fabricante deve executar as seguintes etapas para determinar a diferença de resistência aerodinâmica entre A e B utilizando CFD.

(i) As simulações CFD devem satisfazer as seguintes condições:

(1) as geometrias do veículo utilizadas nas simulações CFD devem corresponder à configuração do veículo prescrita no ponto 3.3 para o ensaio a velocidade constante;

(2) A velocidade do ar na simulação deve ser de 90 km/h para os camiões e de 100 km/h para os autocarros.

(3) Só deve ser considerado o ângulo de guinada de 0º.

(4) Todas as rodas (pneus e jantes) devem ser modelizadas como elementos rotativos (condições-limite rotativas ou componentes rotativos reais) com a velocidade de rotação correspondente.

(5) O solo do domínio de simulação deve ser modelizado com uma velocidade tangencial oposta ao sentido de marcha do veículo.

(6) O domínio de simulação deve ser discretizado com um mínimo de 60 milhões de elementos de volume, incluindo os correspondentes refinamentos da malha nas regiões de remoinho e outras zonas aerodinâmicas essenciais.

(7) Caso se utilizem métodos CFD em estado estacionário, a simulação deve ser efetuada durante um mínimo de 2 000 iterações.

(8) Caso se utilizem métodos CFD transitórios, as simulações devem ser efetuadas durante, pelo menos, 10 segundos de tempo de simulação.

(ii) A diferença incremental ΔCd·Acr (0) CFD entre os veículos A e B utilizando o método CFD deve ser calculada do seguinte modo:

— das últimas, pelo menos, 400 iterações no caso dos métodos em estado estacionário

— dos últimos, pelo menos, 5 segundos de tempo de simulação no caso dos métodos transitórios.

(iii) O valor de ΔCd·Acr (0) CFD deve ser apresentado à entidade homologadora antes de se iniciarem os ensaios a velocidade constante previstos na alínea d).

(d) Para os veículos A e B, deve ser determinado um valor de referência para as características da resistência aerodinâmica, respetivamente Cd·Acr (0) CST,avg,A e Cd·Acr (0) CST,avg,B com base numa série de ensaios a velocidade constante. Para este efeito, devem ser considerados os seguintes pontos:

(i) O valor de referência para Cd·Acr (0) CST,avg deve ser calculado como a média aritmética dos valores de Cd·Acr (0) CST de todos os ensaios a velocidade constante disponíveis realizados com um determinado veículo. Só devem ser tidos em conta os resultados válidos em conformidade com o ponto 3.10. Não é permitido excluir da avaliação os resultados disponíveis e válidos dos ensaios a velocidade constante para a configuração do veículo em causa, a menos que tal possa ser justificado à entidade homologadora.

(ii) O intervalo de confiança de 95 % (CI95) da média dos dados do ensaio, Cd·Acr (0) CST,avg, deve situar-se no intervalo Cd·Acr (0) CST,avg ±2,5 %, determinado pela seguinte expressão:


3 4,303

4 3,182

5 2,776

6 2,571

7 2,447

8 2,365

9 2,306

10 2,262

11 2,228

(iii) Devem ser realizados, no mínimo, três ensaios a velocidade constante válidos para cada configuração do veículo, que devem ser tidos em conta no cálculo.

(iv) Se o critério estabelecido na subalínea ii) do presente ponto não for cumprido, devem ser realizados ensaios adicionais a velocidade constante.

(v) Se o critério estabelecido na subalínea ii) do presente ponto não for atingido após a realização de 11 ensaios válidos a velocidade constante, todos os ensaios devem ser considerados nulos para a configuração do veículo em causa, não podendo ser utilizados para efeitos do presente apêndice.

(vi) O valor de referência para a diferença de resistência aerodinâmica entre os dois veículos ΔCd·Acr (0) CST deve ser calculado do seguinte modo:

(e) A conformidade do método CFD deve ser demonstrada mediante o cumprimento do seguinte critério:

2. O pedido de aprovação do método CFD deve ser acompanhado das seguintes informações para cada veículo A e B:

(a) *Software* CFD utilizado, incluindo informações sobre o número da versão

(b) Valores para CD·Acr (0) CFD em m^2^

(c) O valor de dispersão SHA256 do ficheiro de simulação CFD, incluindo dados de geometria, definições de malha e físicas, discretização do domínio, condições-limite e resultados do campo de fluxo. Se o *software* utilizado dividir estas informações em vários ficheiros, estes devem ser armazenados num único ficheiro comprimido (por exemplo, *.zip ou equivalente) e o valor de dispersão SHA256 deve corresponder a este único ficheiro comprimido. O fabricante deve conservar, durante 10 anos, todos os parâmetros estabelecidos na simulação, como a malha ou os parâmetros técnicos necessários para reproduzir a simulação, juntamente com a versão associada da ferramenta CFD, e deve reproduzir a simulação a pedido da entidade homologadora.

(d) Dados brutos da curva de evolução de CD·Acr (0) CFD em relação à iteração (para os métodos em estado estacionário) ou em relação ao tempo (para os métodos transitórios), em formato *.csv.

(e) Imagens pós-tratamento das simulações CFD de acordo com os princípios ilustrados pelas figuras 3 a 6 do anexo V do Regulamento de Execução (UE) 2022/1362

(f) Valores para CD·Acr (0) CST e CD·Acr (0) CST,avg

(g) Ficha de informações da resistência aerodinâmica estabelecida no apêndice 2 do presente anexo, acompanhada dos relatórios de todos os ensaios válidos a velocidade constante

3. O método CFD deve ser aprovado separadamente para aplicação em camiões e em autocarros.

4. Se a conformidade do método CFD for demonstrada em conformidade com os pontos 1 e 2, a entidade homologadora deve emitir uma licença sob a forma do documento constante do apêndice 11.

5. A aprovação do método CFD deve ser renovada em qualquer dos seguintes casos:

a) Quando é introduzida no método CFD uma alteração suscetível de afetar a validade dos resultados;

b) Cinco anos após a aprovação do método CFD;

c) A pedido da entidade homologadora.
