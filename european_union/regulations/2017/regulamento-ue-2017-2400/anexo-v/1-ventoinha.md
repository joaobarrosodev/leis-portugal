#### 1. Ventoinha

O binário do motor devem ser medido com o motor em rotação com e sem ventoinha com base no seguinte procedimento:

i. Instalar a ventoinha de acordo com as instruções do produto antes do início do ensaio.

ii. Fase de aquecimento: Aquecer o motor de acordo com a recomendação do fabricante e as boas práticas de engenharia (por exemplo, operando o motor no modo 9 durante 20 minutos, tal como definido no quadro 1 do ponto 7.2.2 do anexo 4 do [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Regulamento n.º 49 da ONU**◄**).

iii. Fase de estabilização: Concluído o aquecimento ou passo de aquecimento facultativo (v), o motor deve ser operado com solicitação mínima do operador (*motoring*), à velocidade do motor npref durante 130 ± 2 segundos, com a ventoinha desligada (nfan_disengage < 0,75 * nengine * rfan). Os primeiros 60 ± 1 segundos deste período são considerados um período de estabilização, durante o qual a velocidade efetiva do motor deve ser mantida dentro de um intervalo de ± 5 min^- 1^ de npref.

iv. Fase de medição: Durante o seguinte período de 60 ± 1 segundos, a velocidade real do motor deve ser mantida a ± 2 min^– 1^ de npref e a temperatura do refrigerante em ± 5 °C, ao passo que o binário de rotação do motor com a ventoinha desligada, a velocidade fan da ventoinha e a velocidade do motor devem ser registadas como valor médio desse período de 60 ± 1 segundos. O período restante de 10 ± 1 segundos será utilizado para pós-tratamento e armazenamento de dados, se necessário.

v. Fase de aquecimento facultativo: Mediante pedido do fabricante e de acordo com as boas práticas de engenharia, o passo ii pode ser repetido (por exemplo, se a temperatura descer mais de 5 °C)

vi. Fase de estabilização: Concluído o aquecimento facultativo, o motor deve ser operado com solicitação mínima do operador («motoring»), em velocidade do motor npref durante 130 ± 2 segundos, com a ventoinha desligada (* nfan_disengage < 0,9 * nengine * rfan). Os 60 ± 1 primeiros segundos deste período são considerados um período de estabilização, durante o qual a velocidade real do motor deve ser mantida a ± 5 min^– 1^ of npref.

vii. Fase de medição: Durante o período seguinte de 60 ± 1 segundos, a velocidade real do motor deve ser mantida a ± 2 min^– 1^ de npref e a temperatura do refrigerante em ± 5 °C, ao passo que o binário de rotação do motor com a ventoinha desligada, a velocidade fan da ventoinha e a velocidade do motor devem ser registadas como valor médio desse período de 60 ± 1 segundos. O período restante de 10 ± 1 segundos será utilizado para pós-tratamento e armazenamento de dados, se necessário.

viii. Os passos iii) a vii) devem ser repetidos a velocidades do motor n95h e nhi em vez de npref, com um aquecimento facultativo entre cada fase de estabilização, se necessário, para manter uma temperatura estável do líquido de arrefecimento (± 5 °C), de acordo com as boas práticas de engenharia.

ix. Se o desvio-padrão de todos os Ci calculados segundo a equação abaixo a três velocidades npref, n95h e nhi for igual ou superior a 3 %, a medição deve ser efetuada para todas as velocidades do motor que definem o quadro do procedimento de mapeamento do combustível (FCMC) de acordo com o ponto 4.3.5.2.1.

A constante efetiva da ventoinha deve ser calculada a partir dos dados de medição, de acordo com a seguinte equação:

em que:

Ci constante da ventoinha a uma determinada velocidade do motor

MDfan_disengage binário do motor medido estando o motor em movimento com a ventoinha desligada (Nm)

MDfan_engage binário do motor medido estando o motor em movimento com a ventoinha ligada (Nm)

nfan_engage velocidade da ventoinha ligada (min^– 1^)

nfan_disengage velocidade da ventoinha desligada (min^– 1^)

rfan razão entre a velocidade da ventoinha do lado do motor e a velocidade da cambota

Se o desvio-padrão de todos os Ci calculados às três velocidades npref, n95h e nhi for inferior a 3 %, deve ser utilizado um valor médio Cavg-fan determinado durante essas três velocidades para a constante da ventoinha.

Se o desvio-padrão de todos os Ci calculados às três velocidades npref, n95h e nhi for igual ou superior a 3 %, devem ser utilizados valores individuais determinados para todas as velocidades do motor de acordo com o ponto ix) para a constante da ventoinha Cind-fan,i. O valor da constante da ventoinha da velocidade real Cind-fan,i deve ser determinado por interpolação linear entre os valores individuais Cind-fan,i da constante da ventoinha.

O binário do motor para acionar a ventoinha deve ser calculado de acordo com a seguinte equação:

*Mfan* = *Cfan* · *nfan* ^2^ · 10^– 6^

em que:

Mfan binário do motor para acionar a ventoinha (Nm)

Cfan constante da ventoinha Cavg-fan ou Cind-fan,i, correspondente a nengine

A energia mecânica absorvida pela ventoinha deve ser calculada a partir do binário do motor para acionar a ventoinha e a velocidade real do motor. A energia mecânica e o binário do motor devem ser tidos em conta em conformidade com o ponto 3.1.2.
