#### NOTA TÉCNICA SOBRE O «PICO DE DESEMPENHO AJUSTADO» («PDA»)

O «PDA» é uma velocidade de pico ajustada a que os «computadores digitais» efetuam somas e multiplicações em vírgula flutuante de 64 bits ou mais.

O «PDA» é expresso em TeraFLOPS ponderados (TP), em unidades de 10^12^ operações ajustadas de vírgula flutuante por segundo.

n número de processadores existentes no «computador digital»

i número do processador (i,...n)

ti tempo de ciclo do processador (ti = 1/Fi)

Fi frequência do processador

Ri pico da velocidade de cálculo em vírgula flutuante

Wi fator de ajustamento da arquitetura

1. Para cada processador i, determinar o número de pico das operações de vírgula flutuante, OVFi, de 64 bits ou mais, efetuadas por ciclo para cada processador existente no «computador digital».

*Nota:* *Ao determinar as OVF, incluir apenas as somas ou multiplicações de vírgula flutuante de 64 bits ou mais. Todas as operações de vírgula flutuante devem ser expressas em operações por ciclo de processador; as operações que requeiram ciclos múltiplos podem ser expressas em resultados fracionados por ciclo. Para os processadores incapazes de efetuar cálculos sobre operandos de vírgula flutuante de 64 bits ou mais, a velocidade de cálculo R efetiva é igual a zero.*

2. Calcular a velocidade R em vírgula flutuante para cada processador Ri = OVFi/ti.

3. Calcular o «PDA» como «PDA» = W1 × R1 + W2 × R2 + … + Wn × Rn.

4. Para os «processadores vetoriais», Wi = 0,9. Para os «processadores não vetoriais», Wi = 0,3.

*Nota 1:* *Para os processadores que executam operações compostas num ciclo, tais como somas e multiplicações, conta-se cada operação.*

*Nota 2:* *Para um processador com tecnologia de condutas, a velocidade de cálculo R efetiva é a mais rápida da velocidade na conduta, uma vez a conduta cheia, ou a velocidade fora da conduta.*

*Nota 3:* *A velocidade de cálculo R de cada processador contribuinte deve ser calculada no seu valor máximo teoricamente possível antes de derivar o «PDA» da combinação. Parte-se do princípio de que existem operações simultâneas quando o fabricante do computador afirme no manual ou nas instruções do computador que este é capaz de efetuar operações concorrentes, paralelas ou simultâneas.*

*Nota 4:* *Ao calcular o «PDA», não incluir os processadores que apenas têm funções de entrada/saída e periféricas (p. ex., leitura/escrita em discos, comunicação e exibição de vídeo).*

*Nota 5:* *Os valores «PDA» não devem ser calculados para combinações de processadores (inter)ligados por «redes locais», redes de área ampla, conexões/aparelhos partilhados I/O, controladores I/O e quaisquer interconexões de comunicação implementadas por*«software».

*Nota 6:* *Os valores «PDA» devem ser calculados para combinações de processadores que contenham processadores especialmente concebidos para melhorar o desempenho por agregação, operando em simultâneo e partilhando a memória;*

*1.* *Agregar todos os processadores e aceleradores que funcionam em simultâneo e localizados na mesma pastilha.*

*2.* *As combinações de processadores partilham a memória quando qualquer um dos processadores é capaz de aceder a qualquer local da memória no sistema através da transmissão por hardware de linhas da cache ou palavras da memória, sem o envolvimento de qualquer mecanismo de software, o que pode ser conseguido através de «conjuntos eletrónicos» especificados em 4A003.c.*

*Nota 7:* *Um «processador vetorial» é definido como um processador com instruções integradas que efetua em simultâneo múltiplos cálculos sobre vetores de vírgula flutuante (matrizes unidimensionais de 64 bits ou mais), com pelo menos duas unidades funcionais vetoriais e, no mínimo, oito registos vetoriais de, pelo menos, 64 elementos cada.*
