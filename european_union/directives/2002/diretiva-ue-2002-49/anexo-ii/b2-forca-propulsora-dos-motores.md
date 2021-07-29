### B2 FORÇA PROPULSORA DOS MOTORES

A força de propulsão gerada por cada motor é uma das cinco quantidades que é necessário definir no final de cada segmento da trajetória de voo (as outras são a altura, a velocidade, a regulação de potência e o ângulo de pranchamento). A força propulsora líquida representa a componente da força propulsora bruta dos motores disponível para propulsão. Para os cálculos aerodinâmicos e acústicos, a força propulsora líquida reporta-se à pressão atmosférica normal ao nível médio das águas do mar. Trata-se da *força propulsora líquida corrigida*, *Fn*/δ.

Corresponde à força propulsora líquida disponível quando a aeronave opera a uma determinada *força propulsora nominal* ou à força propulsora líquida resultante da regulação do *parâmetro de regulação da força propulsora* num valor determinado. No caso dos motores dos tipos turborreator e turboventilador em funcionamento a uma determinada potência nominal, a força propulsora líquida corrigida é dada pela seguinte equação:

*Fn/δ* = *E + F · Vc + GA· h + GB· h^2^ + H · T* (B-1)

em que:

Fn é a força propulsora líquida por motor (lbf);

δ é a razão entre a pressão atmosférica ambiente à altitude da aeronave e a pressão atmosférica normal ao nível médio das águas do mar, isto é, 101,325 kPa (ou 1 013,25 mb) [ref.ª 1];

*Fn/*δ é a força propulsora líquida corrigida por motor (lbf);

VC é a velocidade em relação ao ar calibrada (kt);

T é a temperatura ambiente do ar no qual a aeronave opera (°C);

E, F, GA, GB, H são constantes ou coeficientes da força propulsora do motor para temperaturas inferiores à temperatura de limitação de regime do motor e correspondem à força propulsora nominal utilizada (no segmento em causa da trajetória de descolagem/subida ou aproximação) (lb.s/ft, lb/ft, lb/ft^2^, lb/°C); podem ser obtidos da base de dados ANP.

A base de dados ANP também contém dados que permitem calcular forças propulsoras não-nominais em função de um parâmetro de regulação da força propulsora. Alguns construtores de aviões definem este parâmetro como sendo a razão de pressões do motor, *EPR*, outros como sendo a velocidade de rotação do rotor de baixa pressão ou a velocidade da ventoinha, *N1*. Quando se trata do parâmetro *EPR*, a equação B-1 é substituída pela seguinte:

*Fn/δ* = *E + F · VC + GA · h + GB · h^2^ + H · T + K1 · EPR + K2 · EPR^2^* (B-2)

em que *K* 1 e *K* 2 são coeficientes, extraídos da base de dados ANP, que relacionam a força propulsora líquida corrigida e a razão de pressões do motor na vizinhança da razão de pressões em causa, para o número Mach da aeronave especificado.

Se o parâmetro utilizado pelos pilotos para regular a força propulsora for a velocidade de rotação do motor, *N1*, a equação geral da força propulsora passa a ter a seguinte forma:

(B-3)

em que:

N1 é a velocidade de rotação do compressor (ou ventoinha) de baixa pressão e dos estágios da turbina do motor ( %);

q é a razão (T + 273)/288,15 entre a temperatura total absoluta na admissão de ar do motor e a temperatura normal absoluta do ar ao nível médio das águas do mar [ref.ª 1];

é velocidade de rotação do rotor de baixa pressão corrigida ( %); e

K3, K4 são constantes determinadas a partir de dados do motor instalado que abrangem as velocidades *N1* em estudo.

Refira-se que, para uma determinada aeronave, os valores de *E, F, GA, GB* e *H* nas equações B-2 e B-3 podem ser diferentes dos valores correspondentes na equação B-1.

Nem todos os termos da equação serão sempre significativos. Por exemplo, no caso dos motores com limitação de regime em funcionamento a temperaturas do ar inferiores ao limiar (30 °C é uma temperatura representativa), o termo de temperatura pode não ser necessário. No caso dos motores sem limitação de regime, é necessário ter em conta a temperatura ambiente ao definir uma força propulsora nominal. Acima da temperatura de limitação de regime do motor, é necessário utilizar uma série diferente de coeficientes de força propulsora nominal do motor – *E, F, GA, GB* e *H*)*high* – para determinar o nível de força propulsora disponível. A prática normal consiste então em calcular *Fn*/d utilizando os coeficientes para baixas temperaturas e os coeficientes para altas temperaturas e em utilizar o nível de força propulsora mais elevado para temperaturas *abaixo* da temperatura de limitação de regime e o nível de força propulsora mais baixo para temperaturas *acima* da temperatura de limitação de regime.

Quando apenas se dispõe de coeficientes de força propulsora para baixas temperaturas, pode utilizar-se a seguinte relação:

*(Fn/δ)high* = *F · VC* + (*E + H · TB*)·(1 – 0,006 · *T*)/(1 – 0,006 · *TB*) (B-4)

em que:

(*Fn*/δ)*high* é a força propulsora líquida corrigida para temperaturas elevadas (lbf);

TB é o limiar de temperatura (na falta de um valor definitivo, considera-se um valor predefinido de 30 ºC).

A base de dados ANP fornece valores dos coeficientes e constantes das equações B-1 a B-4.

No caso das aeronaves a hélice, obtém-se a força propulsora líquida corrigida por motor a partir de gráficos ou calcula-se a mesma pela seguinte equação:

*Fn/δ* = (326 · *η · Pp/VT*)/*δ* (B-5)

em que:

η é a eficiência da hélice correspondente à implantação específica desta e uma função da velocidade de rotação da hélice e da velocidade de voo do avião;

VT é a velocidade real em relação ao ar (kt);

Pp é a potência propulsora líquida correspondente a condições de voo determinadas, por exemplo potência máxima de descolagem ou potência máxima de subida (hp).

A base de dados ANP fornece valores dos parâmetros da equação B-5 para regulações de força propulsora máxima na descolagem e na subida.

A velocidade real em relação ao ar, *VT*, estima-se a partir da velocidade em relação ao ar calibrada, *VC*, utilizando a seguinte relação:

(B-6)

em que σ é a razão entre a densidade do ar à altitude da aeronave e a densidade do ar ao nível médio das águas do mar.
