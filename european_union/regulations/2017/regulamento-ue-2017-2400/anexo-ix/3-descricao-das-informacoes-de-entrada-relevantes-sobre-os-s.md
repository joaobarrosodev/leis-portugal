#### 3. Descrição das informações de entrada relevantes sobre os sistemas auxiliares na ferramenta de simulação

As informações sobre a tecnologia da ventoinha de arrefecimento do motor devem ser fornecidas com base nas combinações aplicáveis de tecnologia de acionamento e tecnologia de controlo da ventoinha, conforme descrito no quadro 4.

Se uma nova tecnologia dentro de um grupo de acionamento da ventoinha (por exemplo, montado na cambota) não constar da lista, deve ser fornecida a tecnologia atribuída a «predefinido para grupo de acionamento da ventoinha».

Se não for possível encontrar uma nova tecnologia em qualquer grupo de acionamento da ventoinha, deve ser fornecida a tecnologia atribuída a «global predefinida».

| Grupo de acionamento da ventoinha | Controlo da ventoinha | Camiões médios e pesados | Autocarros pesados |
| --- | --- | --- | --- |
| Montado na cambota | Embraiagem viscosa com controlo eletrónico | X | X |
| Embraiagem viscosa com controlo bimetálico | X (DC) | X |  |
| Embraiagem descontínua | X |  |  |
| Embraiagem descontínua (desligada + 2 fases) |  | X |  |
| Embraiagem descontínua (desligada + 3 fases) |  | X |  |
| Embraiagem ligada/desligada | X | X (DC, DO) |  |
| Movida por correia ou por transmissão | Embraiagem viscosa com controlo eletrónico | X | X |
| Embraiagem viscosa com controlo bimetálico | X (DC) | X |  |
| Embraiagem descontínua | X |  |  |
| Embraiagem descontínua (desligada + 2 fases) |  | X |  |
| Embraiagem descontínua (desligada + 3 fases) |  | X |  |
| Embraiagem ligada/desligada | X | X (DC) |  |
| Hidráulica | Bomba de deslocamento variável | X | X |
| Bomba de deslocamento constante | X (DC, DO) | X (DC) |  |
| Elétrica | Controlo de motor elétrico | X (DC) | X (DC) |
| X: aplicável, DC: predefinido para grupo de acionamento da ventoinha, DO: global predefinido |  |  |  |

A tecnologia do sistema de direção deve ser fornecida em conformidade com o quadro 5 por cada eixo direcional ativo do veículo.

Se uma nova tecnologia dentro de um grupo tecnológico da direção (por exemplo, mecânico) não constar da lista, deve ser fornecida a tecnologia atribuída a «predefinido para grupo tecnológico da direção». Se não for possível encontrar uma nova tecnologia em qualquer grupo tecnológico da direção, deve ser fornecida a tecnologia atribuída a «global predefinido».

| Grupo tecnológico da direção | Tecnologia | Camiões médios e pesados | Autocarros pesados |
| --- | --- | --- | --- |
| Mecânico | Deslocamento fixo | X (DC, DO) | X (DC, DO) |
| Deslocamento fixo com controlo eletrónico | X | X |  |
| Bomba de deslocamento duplo | X | X |  |
| Bomba de deslocamento duplo com controlo eletrónico | X | X |  |
| Deslocamento variável, controlo mecânico | X | X |  |
| Deslocamento variável, controlo eletrónico | X | X |  |
| Elétrico | Bomba elétrica | X (DC) | X (DC) |
| Direção totalmente elétrica | X | X |  |
| X: aplicável, DC: predefinido para grupo de tecnológico da direção, DO: global predefinido |  |  |  |

A tecnologia do sistema elétrico deve ser fornecida em conformidade com o

quadro *6*.

Se a tecnologia utilizada no veículo não constar da lista, deve ser fornecida à ferramenta de simulação «standard technology» (tecnologia normalizada).

| Tecnologia |
| --- |
| Tecnologia normalizada |
| Tecnologia normalizada - Faróis LED |

A tecnologia do sistema elétrico deve ser fornecida em conformidade com o quadro 7.

| Grupo do sistema elétrico | Parâmetro | Parâmetro (ID) | Dados de entrada na ferramenta de simulação | Explicações |
| --- | --- | --- | --- | --- |
| Alternador | Tecnologia do alternador | P294 | Convencional / inteligente / nenhum alternador | «Inteligente» deve ser declarado para os sistemas que satisfaçam as definições constantes do ponto 2, subponto 48; «Nenhum alternador» é aplicável aos VHE que não tenham um alternador no sistema auxiliar elétrico. [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Para VEE ou FCHV, não é necessário introduzir dados**◄** |
| Alternador inteligente – Corrente nominal máxima | P295 | Valor em [A] | Corrente nominal máxima à velocidade nominal, de acordo com a rotulagem ou ficha técnica do fabricante, ou medição de acordo com a norma ISO 8854:2012 Entrada por alternador inteligente |  |
| Alternador inteligente – tensão nominal | P296 | Valor em [V] | Valores admitidos: «12», «24», «48» Entrada por alternador inteligente |  |
| Baterias para sistemas de alternadores inteligentes | Tecnologia | P297 | Bateria de chumbo-ácido — convencional / Bateria de chumbo-ácido — AGM/ Bateria de chumbo-ácido — gel / Bateria de iões de lítio — alta potência / Bateria de iões de lítio — alta energia | Entrada separada por bateria carregada por sistema de alternador inteligente Se uma tecnologia de bateria não constar na lista, deve ser fornecida como entrada a tecnologia «Bateria de chumbo-ácido — convencional». |
| Nominal voltage | P298 | Valor em [V] | Valores admitidos: «12», «24», «48» Entrada separada por bateria carregada por sistema de alternador inteligente Se as baterias estiverem configuradas em série (p. ex., duas unidades de 12 V para um sistema de 24 V), deve ser fornecida a tensão nominal real das unidades de bateria individuais (12 V neste exemplo). |  |
| Capacidade nominal | P299 | Valor em [Ah] | Capacidade em Ah, em conformidade com a rotulagem ou a ficha técnica do fabricante Entrada separada por bateria carregada por sistema de alternador inteligente |  |
| Condensadores para sistemas de alternadores inteligentes | Tecnologia | P300 | Com conversor CC/CC | Entrada separada por bateria carregada por sistema de alternador inteligente |
| Capacidade elétrica nominal | P301 | valor em [F] | Capacidade elétrica em Farad (F), de acordo com a rotulagem ou a ficha técnica do fabricante Entrada separada por bateria carregada por sistema de alternador inteligente |  |
| Tensão nominal | P302 | Valor em [V] | Tensão nominal de funcionamento em conformidade com a rotulagem ou a ficha técnica do fabricante Entrada separada por bateria carregada por sistema de alternador inteligente |  |
| Alimentação elétrica de dispositivos auxiliares | Alimentação de dispositivos auxiliares elétricos possível a partir do SRAEE do VHE | P303 | verdadeiro/falso | Definir como «true» (verdadeiro) se o veículo estiver equipado com uma ligação de potência controlada que permita a transferência de energia elétrica de um sistema de armazenamento de energia de propulsão VHE para a rede de bordo dos consumidores elétricos. A entrada só é necessária para VHE. |
| Iluminação interior | LED de iluminação do interior | P304 | verdadeiro/falso | Os parâmetros só devem ser definidos como verdadeiros se todas as luzes da categoria estiverem em conformidade com as definições do ponto 2, subpontos 42 a 46. |
| Luzes exteriores | LED de luzes de circulação diurna | P305 | verdadeiro/falso |  |
| LED de luzes de posição | P306 | verdadeiro/falso |  |  |
| LED de luzes de travagem | P307 | verdadeiro/falso |  |  |
| LED de faróis | P308 | verdadeiro/falso |  |  |

No caso dos sistemas pneumáticos que funcionam com sobrepressão, a dimensão da alimentação de ar deve ser indicada em conformidade com o quadro 8.

| Dimensão da alimentação de ar | Camiões médios e pesados (parte de P184) | Autocarros pesados (P309) |
| --- | --- | --- |
| Pequeno deslocamento ≤ 250 cm^3^; 1 cilindro / 2 cilindros | X | X |
| Médio 250 cm^3^ < deslocamento ≤ 500 cm^3^; 1 cilindro / 2 cilindros, 1 fase | X | X |
| Médio 250 cm^3^ < deslocamento ≤ 500 cm^3^; 1 cilindro / 2 cilindros, 2 fases | X | X |
| Grande deslocamento > 500 cm^3^; 1 cilindro / 2 cilindros, 1 fase / 2 fases | X, DO |  |
| Grande deslocamento > 500 cm^3^; 1 fase |  | X, DO |
| Grande deslocamento > 500 cm^3^; 2 fases |  | X |

No caso de um compressor de duas fases, o deslocamento da primeira fase deve ser utilizado para descrever a dimensão do sistema de compressão de ar. No caso de compressores que não sejam de pistões, deve ser declarada a tecnologia «global predefinida» (DO).

No caso de autocarros pesados com compressores elétricos, deve ser fornecida a entrada «não aplicável» para a dimensão da alimentação de ar, uma vez que este parâmetro não é tido em conta pela ferramenta de simulação.

As tecnologias economizadoras de combustível devem ser fornecidas em conformidade com as combinações enumeradas no quadro 9 para os camiões médios e pesados e no quadro 10 para os autocarros pesados.

| N.º da combinação | Acionamento do compressor | Embraiagem do compressor | Compressor de ar com sistema de poupança de energia (ESS) | Sistema de gestão do ar com regeneração otimizada (AMS) |
| --- | --- | --- | --- | --- |
| 1 | Mecânico | Não | Não | Não |
| 2 | Mecânico | Não | Sim | Não |
| 3 | Mecânico | Viscosa | Não | Não |
| 4 | Mecânico | Mecânico | Não | Não |
| 5 | Mecânico | Não | Sim | Sim |
| 6 | Mecânico | Viscosa | Não | Sim |
| 7 | Mecânico | Mecânico | Não | Sim |
| 8 | Elétrico | Não | Não | Não |
| 9 | Elétrico | Não | Não | Sim |

| N.º da combinação | Acionamento do compressor (P310) | Embraiagem do compressor(P311) | Sistema de regeneração inteligente (P312) | Sistema de compressão inteligente (P313) |
| --- | --- | --- | --- | --- |
| 1 | Mecânico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Nenhuma**◄** | Não | Não |
| 2 | Mecânico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Nenhuma**◄** | Sim | Não |
| 3 | Mecânico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Nenhuma**◄** | Não | Sim |
| 4 | Mecânico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Nenhuma**◄** | Sim | Sim |
| 5 | Mecânico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Viscosa**◄** | Não | Não |
| 6 | Mecânico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Viscosa**◄** | Sim | Não |
| 7 | Mecânico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Viscosa**◄** | Não | Sim |
| 8 | Mecânico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Viscosa**◄** | Sim | Sim |
| 9 | Mecânico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Mecânica**◄** | Não | Não |
| 10 | Mecânico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Mecânica**◄** | Sim | Não |
| 11 | Mecânico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Mecânica**◄** | Não | Sim |
| 12 | Mecânico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Mecânica**◄** | Sim | Sim |
| 13 | Elétrico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Nenhuma**◄** | Não | Não |
| 14 | Elétrico | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Nenhuma**◄** | Sim | Não |

Para os autocarros pesados, as informações sobre outras características do sistema pneumático devem ser fornecidas em conformidade com o quadro 11.

| Parâmetro | ID do parâmetro | Dados de entrada na ferramenta de simulação | Explicações |
| --- | --- | --- | --- |
| Relação entre compressor e motor | P314 | Valor em [-] | Relação = velocidade do compressor / velocidade do motor. Aplicável apenas no caso de compressor mecânico |
| Altura de entrada em posição não inclinada | P290 | Valor em [mm] | Em conformidade com as definições constantes do anexo III, ponto 2, subponto 10. A documentação relativa a este valor deve ser fornecida pelos desenhos de configuração do veículo utilizados durante a parametrização do controlo da suspensão pneumática do veículo. O valor deve representar a distância normal ao solo do veículo no estado tal como é entregue ao cliente. Este parâmetro só é relevante para os autocarros pesados. |
| Controlo da suspensão pneumática | P315 | mecânico/eletrónico |  |
| Dosagem do reagente pneumático RCS | P316 | verdadeiro/falso | Ver ponto 2, subponto 36 |
| Tecnologia de acionamento das portas | P291 | Pneumática / mista / elétrica |  |

Para os veículos com sistemas pneumáticos a funcionar a vácuo (pressão negativa relativa), deve ser inserido «Bomba de vácuo» ou «Elét. + bomba de vácuo» na ferramenta de simulação (P184). Esta tecnologia só é aplicável no caso de autocarros pesados.

A tecnologia do sistema AVAC deve ser fornecida em conformidade com o quadro 12.

| Tecnologia |
| --- |
| Nenhuma (sem sistema de ar condicionado para o compartimento do condutor) |
| Predefinido |

A configuração do sistema AVAC deve ser indicada em conformidade com as definições constantes do quadro 13. A figura 2 apresenta uma representação gráfica das diferentes configurações.

| Configuração do sistema AVAC | Sistema de conforto térmico para o compartimento de passageiros | Número de bombas de calor para o compartimento de passageiros em conformidade com o ponto 2, subponto 52 | Compartimento do condutor alimentado(s) por bomba(s) de calor para o compartimento de passageiros | Bomba(s) de calor independente(s) para o compartimento do condutor |  |
| --- | --- | --- | --- | --- | --- |
| Rígido | Articu-lado |  |  |  |  |
| 1 | Não | 0 | 0 | Não | Não |
| 2 | Não | 0 | 0 | Não | Sim |
| 3 | Sim | 0 | 0 | Não | Não |
| 4 | Sim | 0 | 0 | Não | Sim |
| 5 | Sim | 1 | 1 ou 2 | Não | Não |
| 6 | Sim | 1 | 1 ou 2 | Sim | Não |
| 7 | Sim | 1 | 1 ou 2 | Não | Sim |
| 8 | Sim | > 1 | > 2 | Não | Não |
| 9 | Sim | > 1 | > 2 | Não | Sim |
| 10 | Sim | > 1 | > 2 | Sim | Não |

Os parâmetros do sistema de AVAC devem ser declarados em conformidade com o quadro 14.

| Parâmetro | ID do parâmetro | Dados de entrada na ferramenta de simulação | Explicações |
| --- | --- | --- | --- |
| Tipo de bomba de calor para arrefecimento do compartimento do condutor | P318 | Nenhum / Não aplicável / R-744 / Não R-744 de 2 fases / Não R-744 de 3 fases / Não R-744 de 4 fases / Não R-744 contínua | «Não aplicável» deve ser declarado para as configurações 6 e 10 do sistema AVAC devido à alimentação a partir da bomba de calor de passageiros [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Para os VEE e os VH-CE, apenas são permitidas entradas dos tipos de bombas de calor contínuas (ou seja, elétricas) (isto é, «R-744» ou «não R-744 contínua»). **◄** |
| Tipo de bomba de calor para aquecimento do compartimento do condutor | P319 | Nenhum / Não aplicável / R-744 / Não R-744 de 2 fases / Não R-744 de 3 fases / Não R-744 de 4 fases / Não R-744 contínua | «Não aplicável» deve ser declarado para as configurações 6 e 10 do sistema AVAC devido à alimentação a partir da bomba de calor de passageiros [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Para os VEE e os VH-CE, apenas são permitidas entradas dos tipos de bombas de calor contínuas (ou seja, elétricas) (isto é, «R-744» ou «não R-744 contínua»). **◄** |
| Tipo de bomba de calor para arrefecimento do compartimento de passageiros | P320 | Nenhum / R-744 / Não R-744 de 2 fases / non R-744 de 3 fases / Não R-744 de 4 fases / Não R-744 contínua | No caso de bombas de calor múltiplas com diferentes tecnologias para arrefecer o compartimento dos passageiros, deve ser declarada a tecnologia dominante (p. ex., de acordo com a potência disponível ou a utilização preferida em funcionamento). [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Para os VEE e os VH-CE, apenas são permitidas entradas dos tipos de bombas de calor contínuas (ou seja, elétricas) (isto é, «R-744» ou «não R-744 contínua»). **◄** |
| Tipo de bomba de calor para aquecimento do compartimento de passageiros | P321 | Nenhum / R-744 / Não R-744 de 2 fases / non R-744 de 3 fases / Não R-744 de 4 fases / Não R-744 contínua | No caso de bombas de calor múltiplas com diferentes tecnologias para aquecer o compartimento dos passageiros, deve ser declarada a tecnologia dominante (p. ex., de acordo com a potência disponível ou a utilização preferida em funcionamento). [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Para os VEE e os VH-CE, apenas são permitidas entradas dos tipos de bombas de calor contínuas (ou seja, elétricas) (isto é, «R-744» ou «não R-744 contínua»). **◄** |
| Potência do aquecedor auxiliar | P322 | Valor em [W] | Potência nominal especificada para o dispositivo; Introduzir «0» se não estiver instalado nenhum aquecedor auxiliar. |
| Vidros duplos | P323 | verdadeiro/falso |  |
| Termóstato ajustável do fluido de arrefecimento | P324 | verdadeiro/falso |  |
| Aquecedor auxiliar ajustável | P325 | verdadeiro/falso |  |
| Permutador de calor de gases residuais do motor | P326 | verdadeiro/falso |  |
| Condutas de distribuição de ar separadas | P327 | verdadeiro/falso |  |
| Aquecedor elétrico de água | P328 | verdadeiro/falso | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Introduzir dados apenas para VHE, FCHV e VEE**◄** |
| Aquecedor elétrico do ar | P329 | verdadeiro/falso | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Introduzir dados apenas para VHE, FCHV e VEE**◄** |
| Outra tecnologia de aquecimento | P330 | verdadeiro/falso | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Introduzir dados apenas para VHE, FCHV e VEE**◄** |

Para os camiões pesados com tomada de força (PTO) e/ou mecanismo de acionamento PTO instalado na transmissão, o consumo de energia deve ser tido em conta utilizando valores genéricos determinados. Estes representam as perdas de energia no modo de funcionamento habitual quando o consumidor ligado a uma tomada de força, por exemplo, uma bomba hidráulica, é desligado/desengatado. Os consumos de energia relacionados com a aplicação no consumidor engatado são adicionados pela ferramenta de simulação e não são descritos a seguir.

| Variantes de conceção em termos de perdas de energia (em comparação com transmissão sem PTO e/ou mecanismo de acionamento PTO) | Perda de energia |  |
| --- | --- | --- |
| Outras partes relevantes para a perda de resistência ao avanço |  |  |
| Veios / rodas dentadas (P247) | Outros elementos (P248) | [W] |
| Apenas uma roda dentada engatada colocada acima do nível de óleo especificado (sem engrenagem adicional) | **—** | 0 |
| Apenas o veio de transmissão da PTO | Embraiagem de dentes (incl. sincronizador) ou roda dentada deslizante | 50 |
| Apenas o veio de transmissão da PTO | Embraiagem multidisco | 350 |
| Apenas o veio de transmissão da PTO | Embraiagem multidisco com bomba própria para a embraiagem da tomada de força | 3 000 |
| Veio de transmissão e/ou até 2 rodas dentadas engatadas | Embraiagem de dentes (incl. sincronizador) ou roda dentada deslizante | 150 |
| Veio de transmissão e/ou até 2 rodas dentadas engatadas | Embraiagem multidisco | 400 |
| Veio de transmissão e/ou até 2 rodas dentadas engatadas | Embraiagem multidisco com bomba própria para a embraiagem da tomada de força | 3 050 |
| Veio de transmissão e/ou mais de 2 rodas dentadas engatadas | Embraiagem de dentes (incl. sincronizador) ou roda dentada deslizante | 200 |
| Veio de transmissão e/ou mais de 2 rodas dentadas engatadas | Embraiagem multidisco | 450 |
| Veio de transmissão e/ou mais de 2 rodas dentadas engatadas | Embraiagem multidisco com bomba própria para a embraiagem da tomada de força | 3 100 |
| Tomada de força que inclui 1 ou mais engrenagens adicionais, sem embraiagem | — | 1 500 |

No caso de várias tomadas de força (PTO) instaladas na transmissão, apenas deve ser declarado o componente com as perdas mais elevadas de acordo com o quadro 15, para a combinação dos critérios «PTOShaftsGearWheels» e «PTOShaftsOtherElements». Para camiões médios e autocarros pesados, não está prevista qualquer declaração de PTO da transmissão.
