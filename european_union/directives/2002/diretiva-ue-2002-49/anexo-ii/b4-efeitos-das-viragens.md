### B4 EFEITOS DAS VIRAGENS

O restante deste apêndice explica como se calculam as propriedades necessárias dos segmentos traçados entre os pontos de perfil *s*, *z* que definem a trajetória de voo bidimensional no plano vertical acima da rota no solo. Definem-se os segmentos sequencialmente, no sentido do movimento. No final de cada segmento (ou no início da rolagem para descolagem, no caso do primeiro segmento das partidas), no qual se definem os parâmetros operacionais e a próxima ação de pilotagem, é necessário calcular o ângulo de subida e a distância percorrida pela aeronave na sua trajetória até ao ponto em que se atinge(m) a altura e/ou velocidade requerida(s).

Se a trajetória for retilínea, essa distância será coberta por um único segmento de perfil, cuja geometria pode determinar-se diretamente (embora, por vezes, com um certo grau de iteração). Porém, caso se inicie ou termine uma viragem, ou varie o raio ou a direção de viragem, antes de se atingirem as condições finais requeridas, apenas um segmento não será suficiente, porque o arrasto e a sustentação da aeronave variam com o ângulo de pranchamento. A fim de ter em conta os efeitos da viragem na subida, são necessários segmentos de perfil adicionais para traduzir a ação de pilotagem, como se explica a seguir.

O traçado da rota no solo é descrito no **ponto 2.7.13** do texto principal. Faz-se independentemente de qualquer perfil de voo da aeronave, embora tendo o cuidado de não incluir curvas que não pudessem ser percorridas em voo devido aos condicionalismos operacionais normais. Porém, como é afetado pelas viragens, o perfil de voo – altura e velocidade em função da distância percorrida na rota no solo – não pode ser determinado independentemente da rota no solo.

Para manter a velocidade numa curva, é necessário aumentar a sustentação aerodinâmica das asas, a fim de contrabalançar a força centrífuga e o peso da aeronave. Daí resulta um aumento do arrasto e, consequentemente, é necessária maior força propulsora. Os efeitos da viragem exprimem-se nas equações de desempenho sob a forma de funções do ângulo de pranchamento, ε, o qual, no caso de uma aeronave em voo plano que curve a velocidade constante numa trajetória de arco de círculo, é dado por:

|  |  | (B-8) |  |
| --- | --- | --- | --- |
| em que: | V | é a velocidade em relação ao solo (kt); |  |
| r | é o raio de viragem (ft); |  |  |
| e | g | é a aceleração da gravidade (ft/s^2^). |  |

Considera-se que todas as curvas têm raio constante e não se têm em conta os efeitos de segunda ordem associados às trajetórias de voo não-planas. Os ângulos de pranchamento baseiam-se unicamente no raio de viragem, *ε*, da rota no solo.

Para traduzir uma ação de pilotagem, calcula-se primeiro um segmento de perfil provisório, utilizando o ângulo de pranchamento, ε, no ponto inicial – definido pela equação B-8 em função do raio, *ε*, do segmento de rota. Se o comprimento assim calculado do segmento provisório for tal que o segmento não cruza o início ou o final de nenhuma curva, confirma-se o segmento provisório e passa-se à etapa seguinte.

Porém, se o segmento provisório cruzar um ou mais inícios ou finais de curvas (pontos onde ε varia) ([^33^](http://publications.europa.eu/resource/cellar/b24a9f90-0520-11ec-b5d3-01aa75ed71a1.0003.02/DOC_1#E0036)), determinam-se por interpolação os parâmetros de voo no primeiro desses pontos (ver o ponto **2.7.13**) – parâmetros esses que, juntamente com as suas coordenadas, passam a ser considerados valores de ponto final – e trunca-se o segmento. Aplica-se em seguida, a partir desse ponto, a segunda parte da ação de pilotagem, admitindo de novo, a título provisório, que a mesma pode ser completada num único segmento com as mesmas condições finais definidas à partida, mas com o novo ponto inicial e o novo ângulo de pranchamento. Se este segundo segmento cruzar outra variação de direção/raio de viragem, será necessário um terceiro segmento – e assim por diante, até se atingirem as condições finais.
