### 3.9. [►M1](http://publications.europa.eu/resource/celex/32019R0318) Dados de entrada para a ferramenta de pré-tratamento da resistência aerodinâmica◄

Os quadros seguintes indicam os requisitos para o registo dos dados da medição e o tratamento dos dados preparatórios para a introdução na ferramenta de pré-tratamento da resistência aerodinâmica:

[**►M1**](http://publications.europa.eu/resource/celex/32019R0318) Uma descrição pormenorizada dos formatos dos dados necessários, dos ficheiros de entrada e dos princípios de avaliação figura na documentação técnica da ferramenta de pré-tratamento da resistência aerodinâmica.**◄** O tratamento dos dados deve ser aplicado de acordo com o especificado no ponto 3.8 do presente anexo.

| Dados de entrada | Unit | Observações |
| --- | --- | --- |
| Código do grupo de veículos | [-] | 1 - 17 para camiões |
| Configuração do veículo com reboque | [-] | Se o veículo foi medido sem reboque (introduzir «Não») ou com reboque, ou seja, como camião/reboque ou combinação trator-semirreboque (introduzir «Sim») |
| Massa de ensaio do veículo | [kg] | Massa efetiva durante a medição |
| [▼M1](http://publications.europa.eu/resource/celex/32019R0318) |  |  |
| Massa bruta do veículo | [kg] | Massa bruta do veículo, do camião rígido ou do trator (sem reboque ou semirreboque) |
| [▼B](http://publications.europa.eu/resource/celex/32017R2400) |  |  |
| Relação de transmissão axial | [-] | Relação de transmissão do eixo [(^1^)](http://publications.europa.eu/resource/cellar/6dd4bd95-fcda-11ea-b44f-01aa75ed71a1.0019.02/DOC_1#E0016) [(^2^)](http://publications.europa.eu/resource/cellar/6dd4bd95-fcda-11ea-b44f-01aa75ed71a1.0019.02/DOC_1#E0017) |
| Alta velocidade da relação de transmissão | [-] | relação de transmissão da velocidade utilizada durante o ensaio a alta velocidade [(^1^)](http://publications.europa.eu/resource/cellar/6dd4bd95-fcda-11ea-b44f-01aa75ed71a1.0019.02/DOC_1#E0016) |
| Baixa velocidade da relação de transmissão | [-] | relação de transmissão da velocidade utilizada durante o ensaio a baixa velocidade [(^1^)](http://publications.europa.eu/resource/cellar/6dd4bd95-fcda-11ea-b44f-01aa75ed71a1.0019.02/DOC_1#E0016) |
| Altura do anemómetro | [m] | altura acima do solo do ponto de medição do anemómetro instalado |
| Altura do veículo | [m] | altura máxima do veículo de acordo com o ponto 3.5.3.1, alínea vii. |
| [▼M1](http://publications.europa.eu/resource/celex/32019R0318) |  |  |
| Tipo de caixa de velocidades | [-] | Transmissão manual ou automática: «SMT», «AMT», «DCT», transmissão automática com conversor de binário: «APT» |
| [▼B](http://publications.europa.eu/resource/celex/32017R2400) |  |  |
| Velocidade máxima do veículo | [km/h] | velocidade máxima a que o veículo pode, na prática, funcionar na pista de ensaio [(^3^)](http://publications.europa.eu/resource/cellar/6dd4bd95-fcda-11ea-b44f-01aa75ed71a1.0019.02/DOC_1#E0018) |
| (^1^)especificação das relações de transmissão com, pelo menos, 3 algarismos depois do separador decimal (^2^)se o sinal da velocidade das rodas for introduzido na ferramenta de pré-tratamento da resistência aerodinâmica (opção para veículos com conversores de binário, ver ponto 3.4.3), a relação de transmissão axial deve ser regulada para «1,000» (^3^)dados exigidos apenas se o valor for inferior a 88 km/h |  |  |

| Sinal | Identificador da coluna no ficheiro de entrada | Unit | Taxa de medição | Observações |
| --- | --- | --- | --- | --- |
| Tempo | <t> | [s] desde o início do dia (primeiro dia) | — | — |
| Temperatura ambiente | <t_amb_stat> | [°C] | Pelo menos um valor médio por 6 minutos | Estação meteorológica fixa |
| Pressão ambiente | <p_amb_stat> | [mbar] | Estação meteorológica fixa |  |
| Humidade relativa do ar | <rh_stat> | [%] | Estação meteorológica fixa |  |

| Dados de entrada | Unit | Observações |
| --- | --- | --- |
| Sinal de ativação utilizado | [-] | 1 = sinal de ativação utilizado; 0 = sinal de ativação não utilizado; |
| ID da secção de medição | [-] | número de ID definido pelo utilizador |
| ID do sentido de circulação | [-] | número de ID definido pelo utilizador |
| Rubrica | [°] | Rubrica da secção de medição |
| Comprimento da secção de medição | [m] | — |
| Latitude no ponto de início da secção | graus decimais ou minutos decimais | GPS de série, unidade em graus decimais: mínimo 5 algarismos depois do separador decimal |
| Longitude do ponto de início da secção | GPS de série, unidade em minutos decimais: mínimo 3 algarismos depois do separador decimal |  |
| Latitude do ponto final da secção | DGPS, unidade em graus decimais: mínimo 7 algarismos depois do separador decimal |  |
| Longitude do ponto final da secção | DGPS, unidade em minutos decimais: mínimo 5 algarismos depois do separador decimal |  |
| caminho e/ou nome do ficheiro relativo à altitude | [-] | necessário só no caso dos ensaios a velocidade constante (e não no ensaio do desalinhamento) e se for ativada a correção da altitude. |

| Sinal | Coluna «identifier» no ficheiro de entrada | Unit | Taxa de medição | Observações |
| --- | --- | --- | --- | --- |
| **Tempo** | <t> | [s] desde o início do dia (do primeiro dia) | 100 Hz | taxa fixada em 100 Hz; sinal de tempo utilizado para correlação com os dados meteorológicos e para controlo da frequência |
| **Latitude (D)GPS** | <lat> | graus decimais ou minutos decimais | GPS: ≥ 4 Hz DGPS: ≥ 100 Hz | GPS de série, unidade em graus decimais: mínimo 5 algarismos depois do separador decimal |
| **Longitude (D)GPS** | <long> | GPS de série, unidade em minutos decimais: mínimo 3 algarismos depois do separador decimal DGPS, unidade em graus decimais: mínimo 7 algarismos depois do separador decimal DGPS, unidade em minutos decimais: mínimo 5 algarismos depois do separador decimal |  |  |
| **Rubrica (D)GPS** | <hdg> | [°] | ≥ 4Hz |  |
| **Velocidade DGPS** | <v_veh_GPS> | [km/h] | ≥ 20 Hz |  |
| **Velocidade do veículo** | <v_veh_CAN> | [km/h] | ≥ 20 Hz | sinal bruto do eixo dianteiro CAN-bus |
| **Velocidade do ar** | <v_air> | [m/s] | ≥ 4 Hz | dados brutos (leitura dos instrumentos) |
| **Ângulo de entrada (beta)** | <beta> | [°] | ≥ 4 Hz | dados brutos (leitura dos instrumentos); «180°» refere-se ao fluxo de ar da parte da frente |
| **Velocidade do motor ou velocidade do cardã** | <n_eng> ou <n_card> | [rpm] | ≥ 20 Hz | velocidade do cardã para veículos com conversor de binário não bloqueado durante o ensaio a baixa velocidade |
| **Medidor de binário (roda esquerda)** | <tq_l> | [Nm] | ≥ 20 Hz | — |
| **Medidor de binário (roda direita)** | <tq_r> | [Nm] | ≥ 20 Hz |  |
| **Temperatura ambiente no veículo** | <t_amb_veh> | [°C] | ≥ 1 Hz |  |
| **Sinal de ativação** | <trigger> | [-] | 100 Hz | sinal facultativo; exigido se as secções de medição forem identificadas por obstáculos optoeletrónicos (opção «trigger_used=1») |
| **Temperatura do solo de ensaio** | <t_ground> | [°C] | ≥ 1 Hz |  |
| **Validade** | <valid> | [-] | — | sinal facultativo (1=válido; 0=não válido); |

| Dados de entrada | Unit | Observações |
| --- | --- | --- |
| Latitude | graus decimais ou minutos decimais | unidade graus decimais: mínimo 7 algarismos depois do separador decimal |
| Longitude | unidade minutos decimais: mínimo 5 algarismos depois do separador decimal |  |
| Altitude | [m] | mínimo 2 algarismos depois do separador decimal |
