### 3. Método de cálculo

A metodologia para o cálculo da eficiência energética de uma ventoinha específica baseia-se no rácio entre a potência pneumática e a potência eléctrica de entrada do motor, em que a potência pneumática da ventoinha é o produto do débito volumétrico de gás com a diferença de pressão através da ventoinha. A pressão pode ser estática ou total, sendo esta a soma da pressão estática com a pressão dinâmica consoante a categoria de medição e de eficiência.

3.1. Quando a ventoinha é fornecida como um «conjunto final», medir a potência pneumática e a potência eléctrica de entrada da ventoinha no seu ponto de eficiência energética óptima:

a) Se a ventoinha não incluir um variador de velocidade, calcular a eficiência global utilizando a seguinte equação:

ηe é a eficiência global;

Pu(s) é a potência pneumática da ventoinha, determinada de acordo com o ponto 3.3, quando esta se encontra em funcionamento no seu ponto de eficiência energética óptima;

Pe é a potência medida nos terminais de entrada da alimentação eléctrica do motor da ventoinha quando esta se encontra em funcionamento no seu ponto de eficiência energética óptima.

b) Se a ventoinha incluir um variador de velocidade, calcular a eficiência global utilizando a seguinte equação:

ηe é a eficiência global;

Pu(s) é a potência pneumática da ventoinha, determinada de acordo com o ponto 3.3, quando esta se encontra em funcionamento no seu ponto de eficiência energética óptima;

Ped é a potência medida nos terminais de entrada da alimentação eléctrica do variador de velocidade quando a ventoinha se encontra em funcionamento no seu ponto de eficiência energética óptima;

Cc é um factor de compensação parcial da carga como se descreve em seguida:

— para um motor com um variador de velocidade e Ped ≥ 5 kW, Cc = 1,04

— para um motor com um variador de velocidade e Ped < 5 kW, Cc = – 0,03 ln(Ped) + 1,088.

3.2. Quando a ventoinha é fornecida como um «conjunto não final», a eficiência global da ventoinha é calculada no ponto de eficiência energética óptima do rotor, utilizando a seguinte equação:

ηe é a eficiência global;

ηr é a eficiência do rotor dada por Pu(s) / Pa

em que:

Pu(s) é a potência pneumática da ventoinha determinada no ponto de eficiência energética óptima do rotor e de acordo com o ponto 3.3, *infra*;

Pa é a potência do veio da ventoinha no ponto de eficiência energética óptima do rotor;

ηm é a eficiência nominal do motor em conformidade com o Regulamento (CE) n.º 640/2009, quando aplicável. Caso o motor não esteja abrangido pelo referido regulamento ou caso não seja fornecido um motor, é calculada uma ηm por omissão para o motor, usando os seguintes valores:

— se a potência eléctrica de entrada recomendada «Pe» for ≥ 0,75 kW,

— ηm = 0,000278*(x^3^) – 0,019247*(x^2^) + 0,104395*x + 0,809761

— em que x = Lg (Pe)

— e Pe corresponde à definição apresentada em 3.1, alínea a);

— se a potência de entrada do motor recomendada «Pe» for < 0,75 kW,

— ηm = 0,1462*ln(Pe) + 0,8381

— e Pe corresponde à definição apresentada em 3.1, alínea a), em que a potência eléctrica de entrada Pe recomendada pelo fabricante da ventoinha deve ser suficiente para esta atingir o seu ponto de eficiência energética óptima, tendo em conta as perdas dos sistemas de transmissão, se for o caso;

ηT é a eficiência do sistema de transmissão, para a qual devem ser utilizados os seguintes valores por omissão:

— para transmissão directa ηT = 1,0;

— se for uma transmissão de baixa eficiência, tal como definido na secção 1, alínea 9, e

— Pa ≥ 5 kW, ηT = 0,96 ou

— 1 kW < Pa < 5 kW, ηT = 0,0175 * Pa + 0,8725 ou

— Pa < 1 kW, ηT = 0,89

— se for uma transmissão de alta eficiência, tal como definido no secção 1, alínea 10, e

— Pa ≥ 5 kW, ηT = 0,98 ou

— 1 kW < Pa < 5 kW, ηT = 0,01 * Pa + 0,93 ou

— Pa < 1 kW, ηT = 0,94

Cm é o factor de compensação a ter em conta na correspondência de componentes = 0,9;

Cc é o factor de compensação parcial da carga:

— para um motor sem variador de velocidade Cc = 1,0

— para um motor com um variador de velocidade e Ped ≥ 5 kW, Cc = 1,04

— para um motor com um variador de velocidade e Ped < 5 kW, Cc = – 0,03 ln(Ped) + 1,088.

3.3. A potência pneumática da ventoinha, Pu(s) (kW), é calculada de acordo com o método de ensaio da categoria de medição seleccionada pelo fornecedor da ventoinha:

a) Se o regime de medição da ventoinha tiver sido o de categoria A, é utilizada a potência pneumática estática da ventoinha Pus dada pela equação Pus = q · psf · kps;

b) Se o regime de medição da ventoinha tiver sido o de categoria B, é utilizada a potência pneumática da ventoinha Pu dada pela equação Pu = q · pf · kp;

c) Se o regime de medição da ventoinha tiver sido o de categoria C, é utilizada a potência pneumática estática da ventoinha Pus dada pela equação Pus = q · psf · kps;

d) Se o regime de medição da ventoinha tiver sido o de categoria D, é utilizada a potência pneumática da ventoinha Pu dada pela equação Pu = q · pf · kp.
