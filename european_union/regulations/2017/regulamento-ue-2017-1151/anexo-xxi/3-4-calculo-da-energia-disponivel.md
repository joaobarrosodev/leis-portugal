### 3.4. Cálculo da energia disponível

A energia disponível para cada relação de transmissão possível i e cada valor de velocidade do veículo do traçado do ciclo, vi, rastrear o ciclo, é calculada é calculada pela seguinte equação:

em que:

Prated é a potência nominal, kW;

Pwot é a potência disponível a ni,j em condições de plena carga segundo a curva de potência a plena carga;

SM é um coeficiente de segurança que tem em conta a diferença entre a curva de potência a plena carga em condições estacionárias e a potência disponível durante as condições de transição. Volume ± 10 %;

ASM é um coeficiente de segurança adicional exponencial relativo à potência, que pode ser aplicada, a pedido do fabricante. ASM é plenamente eficaz entre nidle e nstart, e tende para zero exponencialmente a nend, tal como se descreve em seguida:

Se ni,j ≤ nstart, então ASM = ASM0;

Se ni,j > nstart, então:

ASM0, nstart e nend é definida pelo fabricante, devendo, porém, preencher as seguintes condições:

nstart ≥ nidle,

nend > nstart.

Se aj > 0 e i = 1 ou i = 2 e Pavailable_i,i < Prequired,j, aumenta-se ni,j por incrementos de 1 min^–1^ até Pavailable_i,i < Prequired,j, desembraiando-se a embraiagem.
