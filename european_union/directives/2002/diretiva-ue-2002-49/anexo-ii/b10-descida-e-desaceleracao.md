### B10 DESCIDA E DESACELERAÇÃO

No voo de aproximação, normalmente a aeronave tem de descer e de desacelerar, em preparação para o segmento de aproximação final, no qual é configurada com os *flaps* regulados para a aproximação e o trem de aterragem extraído. A mecânica de voo é idêntica à da partida. A diferença principal é que, normalmente, se conhece o perfil de altura e velocidade, sendo necessário estimar os níveis de força propulsora dos motores para cada segmento. A equação básica de equilíbrio de forças é a seguinte:

(B-20)

Pode utilizar-se a equação B-20 de duas maneiras. Na primeira, podem definir-se a velocidade da aeronave no início e no final do segmento, bem como um ângulo de descida (ou a distância em segmento plano) e as altitudes inicial e final do segmento. Neste caso, pode calcular-se a desaceleração do seguinte modo:

(B-21)

em que Δ*s* é a distância percorrida ao longo da rota no solo e *V* 1 e *V* 2 são as velocidades inicial e final em relação ao solo, calculadas do seguinte modo:

(B-22)

As equações B-20, B-21 e B-22 confirmam que, quando em desaceleração ao longo de uma determinada distância a uma velocidade de descida constante, um vento frontal mais forte exigirá mais força propulsora para manter a mesma desaceleração, ao passo que vento pela cauda necessitará de menos força propulsora para manter a mesma desaceleração.

Na prática, a maior parte, senão todas as desacelerações durante voos de aproximação decorrem com a força propulsora correspondente à potência mínima regulável dos motores (« *idle thrust* »). Portanto, na segunda forma de aplicação da equação B-20, considera-se a força propulsora correspondente à potência mínima regulável dos motores e resolve-se a equação iterativamente, a fim de determinar 1) a desaceleração e 2) a altura no final do segmento de desaceleração – de modo análogo ao utilizado para os segmentos de aceleração da partida. Neste caso, a distância de desaceleração pode ser muito diferente com ventos frontais ou pela retaguarda, sendo por vezes necessário reduzir o ângulo de descida para obter resultados aceitáveis.

Para a maior parte das aeronaves, a força propulsora correspondente à potência mínima regulável dos motores não é zero e, em muitos casos, depende da velocidade de voo. Por conseguinte, determina-se a desaceleração a partir da equação B-20 inserindo um valor de força propulsora correspondente à potência mínima regulável dos motores calculado por meio de uma equação do seguinte tipo:

(*Fn*/*δ*) *idle* = *Eidle + Fidle · VC + GA,idle · h + GB,idle · h^2^ + Hidle · T* (B-23)

em que (*Eidle, Fidle, GA,idle, GB,idle* e *Hidle*) são coeficientes de força propulsora correspondentes à potência mínima regulável do motor disponíveis na base de dados ANP.
