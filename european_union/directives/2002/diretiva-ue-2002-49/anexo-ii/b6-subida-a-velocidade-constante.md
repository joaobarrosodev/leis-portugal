### B6 SUBIDA A VELOCIDADE CONSTANTE

Define-se este tipo de segmento através da velocidade da aeronave em relação ao ar calibrada, da regulação dos *flaps* e da altura e do ângulo de pranchamento no final do segmento, juntamente com a velocidade do vento frontal (predefinida em 8 nós). Como para qualquer segmento, consideram-se os parâmetros iniciais do segmento, incluindo a força propulsora líquida corrigida, iguais aos parâmetros finais do segmento anterior, sem descontinuidades (exceto de ângulo dos *flaps* e de ângulo de pranchamento, que, nestes cálculos, se permite que variem gradualmente). Começa-se por calcular as forças propulsoras líquidas no final de cada segmento, recorrendo à equação adequada da série B-1 a B-5. O ângulo médio de subida, g (ver a **figura B-1**), é então dado pela seguinte equação:

(B-12)

na qual as barras sobrepostas indicam os valores a meio do segmento (média dos valores correspondentes aos pontos inicial e final, geralmente correspondente aos valores a meio do segmento) e

K é uma constante dependente da velocidade, igual a 1,01 quando *VC* ≤ 200 kt e a 0,95 nos outros casos. Esta constante dá conta dos efeitos, no gradiente de subida, da subida contra vento frontal de 8 nós, assim como da aceleração inerente às subidas com velocidade em relação ao ar calibrada constante (a velocidade real aumenta à medida que a densidade do ar diminui com a altura);

R é a razão entre o coeficiente de arrasto da aeronave e o coeficiente de sustentação desta adequado à regulação dos *flaps* em causa. Considera-se que o trem de aterragem está recolhido;

ε é o ângulo de pranchamento (radianos).

Corrige-se o ângulo de subida em função da velocidade do vento frontal, *w*, do seguinte modo:

(B-13)

em que γ*w* é o ângulo de subida médio corrigido em função da velocidade do vento frontal.

A distância, Δ*s*, que a aeronave percorre ao longo da rota no solo ao subir, com o ângulo γ*w*, de uma altitude inicial *h* 1 até uma altitude final *h* 2 é dada por:

(B-14)

Regra geral, há duas fases distintas num perfil de partida nas quais a subida decorre a velocidade em relação ao ar constante. A primeira, por vezes designada por *segmento de subida inicial*, ocorre imediatamente após a descolagem e durante a mesma os requisitos de segurança exigem que a velocidade da aeronave em relação ao ar seja, no mínimo, a velocidade de descolagem de segurança. Esta velocidade está regulamentada e, em operação normal, deve ser alcançada, no máximo, 35 pés acima da pista. Todavia, é prática corrente manter uma velocidade de subida inicial ligeiramente acima da velocidade de descolagem de segurança, normalmente mais 10 a 20 nós, pois este procedimento tende a melhorar o gradiente de subida inicial. A segunda fase ocorre depois da recolha dos *flaps* e da aceleração inicial e é designada por *continuação da subida*.

Durante a subida inicial, a velocidade da aeronave em relação ao ar depende da regulação dos *flaps* na descolagem e do peso total do aparelho. Para calcular a velocidade de subida inicial calibrada, *VCTO*, utiliza-se a seguinte aproximação de primeira ordem:

(B-15)

na qual *C* é um coeficiente adequado à regulação dos *flaps*, obtido da base de dados ANP (kt/Ölbf).

Para a continuação da subida depois da aceleração, a velocidade em relação ao ar calibrada é um parâmetro a determinar pelo utilizador.
