### Medições e cálculos

1. O consumo de energia específico (SEC) é calculado de acordo com a seguinte equação:

— *SEC* representa o consumo de energia específico para ventilar um m^2^ de superfície de solo aquecida numa habitação ou num edifício [kWh/(m^2^.a)];

— *ta* representa as horas de funcionamento anuais [h/a];

— *pef* é o fator de energia primária para a geração e a distribuição de energia elétrica [-];

— *qnet* é a procura líquida de ventilação por m^2^ de superfície de solo aquecida [m^3^/h.m^2^];

— *MISC* é um fator agregado de tipologia geral que incorpora fatores correspondentes à eficácia de ventilação, às fugas nas condutas e às infiltrações extra [-];

— *CTRL* é o fator de controlo de ventilação [-];

— *x* é um expoente que tem em conta a falta de linearidade entre a energia térmica e a poupança de eletricidade, em função das características do motor e do sistema de transmissão [-];

— *SPI* é a potência de entrada específica [kW/(m^3^/h)];

— *th* é o total de horas durante o período de aquecimento [h];

— *ΔΤh* é a diferença média entre a temperatura interior (19 °C) e a temperatura exterior durante o período de aquecimento, subtraindo uma correção de 3K para os ganhos solares e interiores [K];

— *ηh* representa a eficiência média de aquecimento dos espaços [-];

— *cair* representa a capacidade calorífica específica do ar a uma pressão e densidade constantes [kWh/(m^3^ K)];

— *qref* corresponde à taxa de ventilação natural de referência por m^2^ de superfície de solo aquecida [m^3^/h.m^2^];

— *ηt* é a eficiência térmica da recuperação de calor [-];

— *Qdefr* é a energia de aquecimento anual por m^2^ de superfície habitável aquecida [kWh/m^2^.a] para descongelamento, com base num aquecimento de resistência elétrica variável.

— *tdefr* é a duração do período de descongelamento, ou seja, quando a temperatura exterior é inferior a – 4 °C [h/a], e

— *ΔΤdefr* é a diferença média em K entre a temperatura exterior e – 4 °C durante o período de descongelamento.

2. O consumo anual de eletricidade por 100 m^2^ de superfície de solo (AEC) (em kWh/.a elétricos anuais); e a poupança anual de aquecimento (AHS), que significa a poupança anual em consumo de energia para aquecimento (em kWh combustível de valor calorífico bruto por ano), são calculados como referido de seguida, utilizando as definições no ponto 1, e os valores por defeito indicados no quadro 1, para cada tipo de clima (temperado, quente e frio):

| ***Tipologia geral*** | **MISC** |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
| Unidades de ventilação com condutas | **1,1** |  |  |  |  |
| Unidades de ventilação sem condutas | **1,21** |  |  |  |  |
| *Controlo da ventilação* | **CTRL** |  |  |  |  |
| Controlo manual (no DCV) | **1** |  |  |  |  |
| Temporizador (no DCV) | **0,95** |  |  |  |  |
| Controlo da procura central | **0,85** |  |  |  |  |
| Controlo da procura local | **0,65** |  |  |  |  |
| *Motor e transmissão* | **Valor x** |  |  |  |  |
| Ligado/desligado e uma única velocidade | **1** |  |  |  |  |
| Duas velocidades | **1,2** |  |  |  |  |
| Três veloci,ades | **1,5** |  |  |  |  |
| Velocidade variável | **2** |  |  |  |  |
| *Clima* | ***th*** em h | ***ΔΤh*** em K | *tdefr* em h | *ΔΤdefr* em K | ***Qdefr*** [(^*1^)](http://publications.europa.eu/resource/cellar/39f61d08-d0e5-11ea-adf7-01aa75ed71a1.0019.02/DOC_1#E0004) em kWh/a.m^2^ |
| Frio | **6 552** | **14,5** | 1 003 | 5,2 | **5,82** |
| Temperado | **5 112** | **9,5** | 168 | 2,4 | **0,45** |
| Quente | **4 392** | **5** | — | — | **—** |
| *Valores por defeito* | **Valor** |  |  |  |  |
| Capacidade calorífica específica do ar, *cair* em kWh/(m^3^K) | **0, 000344** |  |  |  |  |
| Procura de ventilação líquida por m^2^ de superfície de solo aquecida, *qnet* em m^3^/h.m^2^ | **1,3** |  |  |  |  |
| Taxa de ventilação natural de referência por m^2^ de superfície de solo aquecida, qnet em m^3^/h.m^2^ | **2,2** |  |  |  |  |
| Horas de funcionamento anuais, *ta* em h | **8 760** |  |  |  |  |
| Fator de energia primária para a geração e a distribuição de eletricidade, *pef* | **2,5** |  |  |  |  |
| Eficiência de aquecimento dos espaços, *ηh* | **75 %** |  |  |  |  |
| (^*1^)A descongelação aplica-se apenas a unidades bidirecionais com recuperadores de calor e é calculada com a fórmula *Qdefr* = *tdefr* * *Δtdefr* * *cair* * *qnet* * *pef*. Às unidades unidirecionais ou unidades com permutador de calor regenerador; aplica-se *Qdefr* = 0. |  |  |  |  |  |
