### Valores normalizados para IEPC

A fim de permitir a utilização das disposições definidas no presente apêndice para gerar dados de entrada para IEPC com base total ou parcialmente em valores normalizados, devem ser preenchidas as condições abaixo expostas.

Quando mais do que um sistema de máquina elétrica fizer parte do IEPC, todas as máquinas elétricas devem ter exatamente as mesmas especificações. Se mais do que uma máquina elétrica fizer parte do IEPC, todas as máquinas elétricas devem ser ligadas ao caminho do binário da IEPC na mesma posição de referência (isto é, ou a montante ou a jusante da caixa de velocidades), na qual devem funcionar à mesma velocidade de rotação e o respetivo binário individual (potência) deve ser adicionado por qualquer tipo de caixa de soma.

(1) Deve ser utilizada uma das seguintes opções para gerar os dados de cálculo para IEPC, com base total ou parcialmente em valores normalizados:

— Opção 1: apenas valores normalizados para todas os elementos do IEPC

(a) Os valores normalizados para o sistema de máquina elétrica como elemento da IEPC devem ser determinados em conformidade com o apêndice 8. Se várias máquinas elétricas fizerem parte do IEPC, os valores normalizados em conformidade com o apêndice 8 devem ser determinados para uma única máquina elétrica e todos os valores relativos ao binário e à potência (mecânicos e elétricos) devem ser multiplicados pelo número total de máquinas elétricas que fazem parte do IEPC. Os valores resultantes desta multiplicação devem ser utilizados para todos os passos seguintes do presente apêndice.

(b) Se o IEPC incluir uma caixa de velocidades, os valores normalizados para o IEPC devem ser determinados separadamente para cada velocidade de marcha avante no mapa do consumo de energia elétrica, e apenas para a velocidade com a relação de transmissão mais próxima de 1 no caso de todos os outros dados de entrada, de acordo com o seguinte procedimento:

(i) Os valores normalizados para as perdas na caixa de velocidades são determinados em conformidade com o ponto 2 do presente apêndice.

(ii) Para o disposto na subalínea i) acima, os pontos da velocidade de rotação e do binário definidos no veio do sistema da máquina elétrica, determinados em conformidade com a alínea a) *supra*, devem ser utilizados como valores da velocidade de rotação e do binário no veio de entrada da caixa de velocidades.

(iii) A fim de gerar os dados de entrada necessários para IEPC em conformidade com o apêndice 15 em relação ao veio de saída da caixa de velocidades, todos os valores do binário relativos ao veio de saída da máquina elétrica, determinados em conformidade com a alínea a) *supra*, devem ser convertidos para o veio de saída da caixa de velocidades pela seguinte equação:

| Ti,GBX | = | binário no veio de saída da caixa de velocidades |
| --- | --- | --- |

| Ti,EM | = | binário no veio de saída do sistema de máquina elétrica |
| --- | --- | --- |

| Ti,l,in | = | perda de binário de cada velocidade engrenável de marcha avante relacionada com o veio de entrada das partes da caixa de velocidades do IEPC, determinada em conformidade com a alínea b), subalínea i), *supra* |
| --- | --- | --- |

| nj,EM | = | velocidade no veio de saída do sistema de máquina elétrica a que foi medido o Ti,EM [rpm] |
| --- | --- | --- |

| igear | = | relação de transmissão de uma determinada velocidade [-] |
| --- | --- | --- |

(iv) A fim de gerar os dados de entrada necessários para IEPC em conformidade com o apêndice 15 em relação ao veio de saída da caixa de velocidades, todos os valores de velocidade relativos ao veio de saída da máquina elétrica, determinados em conformidade com a alínea a) *supra*, devem ser convertidos para o veio de saída da caixa de velocidades pela seguinte equação:

| nj,EM | = | velocidade no veio de saída da máquina elétrica [rpm] |
| --- | --- | --- |

| igear | = | relação de transmissão de uma determinada velocidade [-] |
| --- | --- | --- |

(c) Se o IEPC incluir um diferencial, os valores normalizados para o diferencial devem ser determinados separadamente para cada velocidade de marcha avante no mapa do consumo de energia elétrica, e apenas para a velocidade com a relação de transmissão mais próxima de 1 no caso de todos os outros dados de entrada, de acordo com as seguintes etapas:

(i) Os valores normalizados para as perdas no diferencial são determinados em conformidade com o ponto 3 do presente apêndice.

(ii) Os pontos de binário definidos no veio de saída da caixa de velocidades que faz parte do IEPC, determinados em conformidade com a alínea b) *supra*, devem ser utilizados como valores do binário à entrada do diferencial. Se o IEPC não incluir caixa de velocidades, os pontos de binário definidos no veio de saída do sistema de máquina elétrica, determinados em conformidade com a alínea a) *supra*, devem ser utilizados como valores do binário à entrada do diferencial para a etapa i) acima.

(iii) A fim de gerar os dados de entrada necessários para o IEPC em conformidade com o apêndice 15 no que diz respeito à saída do diferencial, todos os valores do binário relativos ao veio de saída da caixa de velocidades (se o IEPC incluir uma caixa de velocidades), determinados de acordo com a etapa iii) da alínea b) *supra*, ou do sistema de máquina elétrica (se o IEPC não incluir uma caixa de velocidades), determinados de acordo com a alínea a) acima, devem ser convertidos para a saída do diferencial através da seguinte equação:

| Ti,diff,out | = | binário à saída do diferencial |
| --- | --- | --- |

| Ti,diff,in | = | binário à entrada do diferencial |
| --- | --- | --- |

| Ti,diff,l,in | = | perda de binário relacionada com a entrada do diferencial dependente do binário de entrada determinado em conformidade com a alínea c), subalínea i), *supra* |
| --- | --- | --- |

| idiff | = | relação de transmissão do diferencial [-] |
| --- | --- | --- |

(iv) A fim de gerar os dados de entrada necessários para o IEPC em conformidade com o apêndice 15 no que diz respeito à saída do diferencial, todos os valores de velocidade relativos ao veio de saída da caixa de velocidades (se o IEPC incluir uma caixa de velocidades), determinados de acordo com a etapa iv) da alínea b) *supra*, ou do sistema de máquina elétrica (se o IEPC não incluir uma caixa de velocidades), determinados de acordo com a alínea a) acima, devem ser convertidos para a saída do diferencial através da seguinte equação:

| nj,diff,in | = | velocidade à entrada do diferencial [rpm] |
| --- | --- | --- |

| idiff | = | relação de transmissão do diferencial [-] |
| --- | --- | --- |

— Opção 2: medição do sistema de máquina elétrica como parte do IEPC e valores normalizados para outros componentes do IEPC

(a) Os dados de componentes medidos para o sistema de máquina elétrica como elemento da IEPC devem ser determinados em conformidade com o ponto 4 do presente anexo. Se várias máquinas elétricas fizerem parte do IEPC, os dados dos componentes devem ser determinados para uma única máquina elétrica e todos os valores relativos ao binário e à potência (mecânicos e elétricos) devem ser multiplicados pelo número total de máquinas elétricas que fazem parte do IEPC. Os valores resultantes desta multiplicação devem ser utilizados para todos os passos seguintes do presente apêndice.

(b) Se o IEPC incluir uma caixa de velocidades, os valores normalizados para o IEPC devem ser determinados separadamente para cada velocidade de marcha avante no mapa do consumo de energia elétrica, e apenas para a velocidade com a relação de transmissão mais próxima de 1 no caso de todos os outros dados de entrada, de acordo com o disposto na opção 1, alínea b), *supra*. Neste contexto, todas as referências efetuadas na opção 1, alínea b), à alínea a) devem ser entendidas como referências à alínea a) da opção 2.

(c) Se o IEPC incluir um diferencial, os valores normalizados para o diferencial devem ser determinados separadamente para cada velocidade de marcha avante no mapa do consumo de energia elétrica, e apenas para a velocidade com a relação de transmissão mais próxima de 1 no caso de todos os outros dados de entrada, de acordo com o disposto na opção 1, alínea c), *supra*. Neste contexto, todas as referências efetuadas na opção 1, alínea c), à alínea b) devem ser entendidas como referências à alínea b) da opção 2.

(2) Caixa de velocidades como componente interno do IEPC

(a) [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Tgbx,l,in (nin, Tin, gear) = Td0 + Td1000 × nin / 1000 rpm + fT,gear × |Tin|**◄**

| Tgbx,l,in | = | Perda de binário relativa ao veio de entrada [Nm] |
| --- | --- | --- |

| Tdx | = | Binário resistente a x rpm [Nm] |
| --- | --- | --- |

| fT,gear | = | Velocidade no veio de entrada [rpm] |
| --- | --- | --- |

| fT,gear | = | Coeficiente da perda de binário dependente da velocidade engrenada [-]; determinado em conformidade com as alíneas b) a f) *infra* |
| --- | --- | --- |

| Tin | = | Binário no veio de entrada [Nm] |
| --- | --- | --- |

| gear | = | 1, …, número da velocidade mais elevada [-] |
| --- | --- | --- |

(b) Os valores da equação devem ser determinados para todas as engrenagens de transmissão localizadas a jusante do veio de saída da máquina elétrica.

(c) Se o IEPC incluir um diferencial, os valores da equação devem ser determinados para todas as engrenagens de transmissão localizadas a jusante do veio de saída da ME e a montante da engrenagem de entrada do diferencial, excluindo esta. A engrenagem de entrada do diferencial pode ser uma engrenagem exterior-exterior (cónica ou cilíndrica) ou uma única engrenagem planetária.

(d) No caso dos motores de cubo de roda, os valores da equação devem ser determinados para todas as engrenagens de transmissão localizadas a jusante do veio de saída EM e a montante do cubo da roda.

(e) O valor de fT é determinado em conformidade com o anexo VI, ponto 3.1.1.

(f) O valor de fT deve ser 0,007 para uma velocidade direta.

(g) Para caixas de velocidades com mais de 2 embraiagens de mudanças de atrito, os valores de Td0 e Td1000 devem ser 0,0075 × Tmax,in.

(h) Para todas as outras caixas de velocidades, os valores de Td0 e Td1000 devem ser 0,0025 × Tmax,in

(i) Tmax,in é o valor máximo global de todo o binário de entrada máximo permitido de cada velocidade de marcha avante da caixa de velocidades em [Nm].

(3) Diferencial como componente interno do IEPC

(a) [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Tdiff,l,in (Tin) = ηdiff × Tdiff,d0 / idiff + (1 - ηdiff) × |Tin|**◄**

| Tdiff,l,in | = | Perda de binário relacionada com a entrada do diferencial [Nm] |
| --- | --- | --- |

| Tdiff,d0 | = | Binário resistente [Nm] determinado em conformidade com as alíneas e) a f) *infra* |
| --- | --- | --- |

| ηdiff | = | Eficiência dependente do binário [-]; Determinada em conformidade com as alíneas b) a d) *infra* |
| --- | --- | --- |

| Tin | = | Binário à entrada do diferencial [Nm] |
| --- | --- | --- |

| idiff | = | relação de transmissão do diferencial [-] |
| --- | --- | --- |

(b) Os valores da equação devem ser determinados para todas as engrenagens do diferencial, incluindo a engrenagem de entrada do diferencial.

(c) O valor de ηdiff é determinado em conformidade com o anexo VI, ponto 3.1.1, em que, nas respetivas equações ηm, deve ser fixado em 0,98 no caso de uma engrenagem cónica.

(d) As perdas nas relações de transmissão internas do diferencial devem ser ignoradas para os cálculos efetuados em conformidade com as alíneas b) a c) *supra*.

(e) No caso de um diferencial que inclua uma engrenagem cónica na engrenagem em coroa do diferencial, o valor de Tdiff,d0 deve ser determinado com base na seguinte equação: Tdiff,d0 = 25 Nm + 15 Nm × idiff

(f) No caso de um diferencial que inclua uma engrenagem cilíndrica ou uma engrenagem planetária única na engrenagem de entrada do diferencial, o valor de Tdiff,d0 deve ser determinado com base na seguinte equação: Tdiff,d0 = 25 Nm + 5 Nm × idiff
