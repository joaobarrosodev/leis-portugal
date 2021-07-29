### B8 SUBIDA EM ACELERAÇÃO E RECOLHA DOS FLAPS

Esta fase segue-se normalmente à subida inicial. Tal como para todos os segmentos de voo, a altitude, *h1*, a velocidade real em relação ao ar, *VT* 1, e a força propulsora, (*Fn*/δ)1, do ponto inicial são as correspondentes ao final do segmento anterior. A velocidade em relação ao ar calibrada no ponto final, *VC* 2, e a velocidade ascensional, *ROC*, média são parâmetros a determinar pelo utilizador (o ângulo de pranchamento, ε, é função da velocidade e do raio de viragem). Dado que são interdependentes, a altitude final, *h* 2, a velocidade real em relação ao ar final, *VT* 2, a força propulsora final, *(Fn*/δ*)2*, e o comprimento de rota no solo correspondente ao segmento, Δ*s*, têm de ser calculados por iteração. A altitude final, *h* 2, é estimada inicialmente e, em seguida, é recalculada repetidamente, por meio das equações B-16 e B-17, até a diferença entre estimativas sucessivas ser inferior a uma tolerância especificada, por exemplo um pé (1 ft). Uma estimativa inicial prática é *h* 2 = *h* 1 + 250 ft.

Estima-se o comprimento de rota no solo correspondente ao segmento (distância percorrida na horizontal) do seguinte modo:

(B-17)

em que:

0,95 é um fator que dá conta do efeito do vento frontal de 8 kt numa subida à velocidade de 160 kt;

k é uma constante de conversão de nós (kt) em ft/s (1,688 ft/s por kt);

*VT* 2 é a velocidade real em relação ao ar no final do segmento (kt): em que σ2 é a razão de densidades do ar à altitude final *h* 2;

amax é a aceleração máxima em voo plano (ft/s^2^) =

G é o gradiente de subida, em que *ROC* é a velocidade ascensional (ft/min).

Utilizando a estimativa assim obtida de Δ*s*, volta a estimar-se a altitude final, *h* 2′ do seguinte modo:

*h2′* = *h* 1 + *s · G*/0,95 (B-18)

Enquanto o erro for superior à tolerância admitida, repetem-se as etapas B-17 e B-18 utilizando os valores de altitude, *h* 2, velocidade real em relação ao ar, *VT* 2, e força propulsora líquida corrigida por motor, (*Fn*/δ)2, correspondentes ao final do segmento obtidos na última iteração. Quando o erro for inferior à tolerância admitida, dá-se por concluído o ciclo iterativo e define-se o segmento de aceleração por meio dos valores finais correspondentes ao fim do segmento.

*Nota:* Se, durante o processo iterativo, (*amax – G · g*) < 0,02g, a aceleração pode ser demasiado fraca para se atingir a velocidade *VC* 2 pretendida numa distância razoável. Nessa eventualidade, pode limitar-se o gradiente de subida a *G = amax/*g – 0,02, na realidade reduzindo a velocidade ascensional pretendida de modo a manter uma aceleração aceitável. Se *G* < 0,01, deve concluir-se pela inexistência de força propulsora suficiente para obter a aceleração e a velocidade ascensional especificadas. Nesse caso, dão-se os cálculos por terminados e há que rever as etapas do processo ([^35^](http://publications.europa.eu/resource/cellar/b24a9f90-0520-11ec-b5d3-01aa75ed71a1.0003.02/DOC_1#E0038)).

Corrige-se o comprimento do segmento de aceleração em função da velocidade do vento frontal, *w*, do seguinte modo:

(B-19)
