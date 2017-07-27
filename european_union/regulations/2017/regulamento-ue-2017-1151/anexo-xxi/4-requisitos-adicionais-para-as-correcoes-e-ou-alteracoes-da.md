### 4. Requisitos adicionais para as correções e/ou alterações da utilização das velocidades

A primeira velocidade deve ser verificada e alterada, de modo a evitar mudanças de velocidade demasiado frequentes e facilitar a condução e execução do ciclo.

Uma fase de aceleração é um período superior a 3 segundos com uma velocidade do veículo ≥ 1 km/h e com aumento monótono da velocidade do veículo. Uma fase de desaceleração é um período superior a 3 segundos com uma velocidade do veículo ≥ 1 km/h e com uma diminuição monótona da velocidade do veículo.

As correções e/ou modificações são efetuadas em conformidade com os seguintes requisitos:

a) Se for necessária uma velocidade mais baixa a uma velocidade do veículo mais elevada durante uma fase de aceleração, as velocidades mais elevadas utilizadas anteriormente devem ser reduzidas para a velocidade mais baixa.

b) As velocidades utilizadas durante as acelerações devem ser aplicadas durante um período de pelo menos 2 segundos (por exemplo, uma sequência 1, 2, 3, 3, 3, 3, 3 é substituída por 1, 1, 2, 2, 3, 3, 3). Nas fases de aceleração não é permitido saltar velocidades.

c) Na fase de desaceleração, as velocidades para as quais ngear > 2 devem ser usadas enquanto a velocidade do motor não cair abaixo de nmin_drive.

d) A segunda velocidade deve ser usada durante uma fase de desaceleração no âmbito de uma viagem curta do ciclo, desde que a velocidade do motor não caia abaixo de (0,9 × nidle).

e) Se a fase de desaceleração for a última parte de uma viagem curta antes de uma fase de imobilização, caso em que a segunda velocidade só seria utilizada por um período até dois segundos, pode-se desembraiar o motor ou deixar a alavanca das velocidades em ponto morto com o motor embraiado.

f) Se a velocidade i for utilizada para uma sequência temporal de 1 a 5 segundos e a velocidade anterior a este período for inferior e a velocidade posterior a este período for igual ou inferior à velocidade que o precedeu, a velocidade para este período deve ser substituída pela velocidade anterior.

i) Sequência i – 1, i, i – 1 deve ser substituída por i – 1, i – 1, i – 1;

ii) Sequência i – 1, i, i, i – 1 deve ser substituída por i – 1, i – 1, i – 1, i – 1;

iii) Sequência i – 1, i, i,i, i – 1 deve ser substituída por i – 1, i – 1, i – 1, i – 1, i – 1;

iv) Sequência i – 1, i, i, i, i, i – 1 deve ser substituída por i – 1, i – 1, i – 1, i – 1, i – 1, i – 1;

v) Sequência i – 1, i, i, i, i, i, i – 1 deve ser substituída por i – 1, i – 1, i – 1, i – 1, i – 1, i – 1, i – 1.

Em todos os casos i) a v), é necessário preencher a condição i – 1 ≥ imin;

5. O ponto 4, alíneas a) a f), deve ser aplicado sequencialmente, com leitura do traçado do ciclo completo em cada caso. Visto que as alterações ao ponto 4, alíneas a) a f), do presente subanexo podem criar novas sequências de utilização das velocidades, estas novas sequências devem ser verificadas três vezes e modificadas se necessário. A fim de permitir a avaliação da exatidão do cálculo, a velocidade média para v ≥ 1 km/h, arredondada à quarta casa decimal, deve ser calculada e incluída em todos os relatórios de ensaio pertinentes.
