### 4.3.5.2.1 Definição dos valores-alvo de regulação da velocidade do motor

Os 10 valores-alvo de regulação da velocidade do motor são definidos por 4 valores-alvo de regulação básicos da velocidade de referência do motor e 6 valores-alvo adicionais.

As velocidades do motor nidle, nlo, npref, n95h and nhi devem ser determinadas a partir da curva do motor de plena carga, do motor precursor CO2 da família de motores CO2, como definido no apêndice 3 do presente anexo, e registadas em conformidade com o ponto 4.3.1, aplicando as definições das velocidades características do motor em conformidade com o ponto 7.4.6 do anexo 4 do Regulamento n.º 49, rev. 06, da UNECE.

A velocidade do motor n57 deve ser determinada de acordo com a seguinte equação:

n57 = 0,565 × (0,45 × nlo + 0,45 × npref + 0,1 × nhi – nidle) × 2,0327 + nidle

Os 4 valores-alvo de regulação básicos da velocidade de referência do motor devem ser definidos do seguinte modo:

(1) Velocidade do motor básica 1: nidle

(2) Velocidade do motor básica 2: nA = n57 – 0,05 × (n95h – nidle)

(3) Velocidade do motor básica 3: nB = n57 + 0,08 × (n95h – nidle)

(4) Velocidade do motor básica 4: n95h

As distâncias potenciais entre os valores-alvo de regulação da velocidade devem ser determinadas de acordo com as seguintes equações:

(1) dnidleA_44 = (nA – nidle) / 4

(2) dnB95h_44 = (n95h – nB) / 4

(3) dnidleA_35 = (nA – nidle) / 3

(4) dnB95h_35 = (n95h – nB) / 5

(5) dnidleA_53 = (nA – nidle) / 5

(6) dnB95h_53 = (n95h – nB) / 3

Os valores absolutos dos desvios potenciais entre as duas secções devem ser determinados de acordo com as seguintes equações:

(1) dn44 = ABS(dnidleA_44 – dnB95h_44)

(2) dn35 = ABS(dnidleA_35 – dnB95h_35)

(3) dn53 = ABS(dnidleA_53 – dnB95h_53)

Os 6 valores-alvo adicionais de regulação da velocidade de referência do motor devem ser determinados em conformidade com as seguintes disposições:

(1) Se dn44 for inferior ou igual a (dn35 + 5) e também inferior ou igual a (dn53 + 5), as 6 velocidades adicionais de referência do motor devem ser determinadas dividindo cada um dos dois intervalos, um de nidle a nA e o outro de nB a n95h, em 4 secções equidistantes.

(2) Se (dn35 + 5) for inferior a dn44 e se dn35 for inferior a dn53, as 6 velocidades adicionais de referência do motor devem ser determinadas dividindo o intervalo de nidle a nA em 3 secções equidistantes e o intervalo de nB a n95h em 5 secções equidistantes.

(3) Se (dn53 + 5) for inferior a dn44 e se dn53 for inferior a dn35, as 6 velocidades adicionais de referência do motor devem ser determinadas dividindo o intervalo de nidle a nA em 5 secções equidistantes e o intervalo de nB a n95h em 3 secções equidistantes.

A figura 1 ilustra claramente a definição dos valores-alvo de regulação da velocidade de referência do motor de acordo com o subponto 1 acima.
