### 3.1.1. Pré-processamento dos dados

O filtro de Hanning T4235 efetua os seguintes cálculos: O alisador começa com uma mediana móvel de 4, centrada com uma mediana móvel de 2. Em seguida, o filtro alisa novamente estes valores aplicando uma mediana móvel de 5, uma mediana móvel de 3, e o filtro de Hanning (médias móveis ponderadas). Os valores residuais calculam-se subtraindo a série alisada à série original. Repete-se todo este processo com os valores residuais calculados. Por último, calculam-se os valores finais da velocidade alisados somando os valores alisados obtidos na primeira vez no processo aos valores residuais.

O perfil de velocidade corrigido constitui a base para os cálculos e a discretização seguintes, tal como descrito no ponto 8.1.2.
