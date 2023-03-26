#### Apêndice 5

A resposta dos ensaios com algas e de outros ensaios de crescimento microbiano — o aumento da biomassa é, por natureza, uma variável contínua ou métrica — terá a forma de uma taxa quando se utilizar a taxa de crescimento ou de um integral em função do tempo se se escolher utilizar a quantidade de biomassa. Ambas as variáveis são referenciadas em função da resposta média dos replicados de controlo, não expostos, que apresentem uma resposta mais elevada às condições vigentes — sendo que a temperatura e a luz são os principais fatores determinantes nos ensaios com algas. O sistema é distribuído ou homogéneo, e a biomassa pode ser vista como um valor contínuo, sem tomar em consideração as células individuais. A distribuição das variâncias do tipo de resposta está, nesses sistemas, exclusivamente relacionada com os fatores experimentais (tipicamente descritos pela curva log normal ou pela distribuição normal dos erros). Esta situação contrasta com as respostas típicas dos bioensaios com dados quantais, nos quais a tolerância (tipicamente distribuída de forma binomial) de cada organismo é frequentemente assumida como a componente dominante da variância. As respostas dos controlos são, nesse caso, nulas ou correspondentes à linha de base.

Numa situação sem complicações, a resposta normalizada ou relativa, *r*, diminui de forma monotónica entre 1 (inibição nula) e 0 (inibição a 100 %). De notar que todas as respostas têm um erro associado, pelo que se podem constatar inibições negativas apenas por efeito dos erros aleatórios.

O objetivo da análise de regressão é a descrição quantitativa da curva de concentração-resposta, sob a forma de uma função matemática de regressão Y = f (C) ou, mais frequentemente, F(Z), onde Z = log C. A utilização da função inversa C = f^–1^(Y) permite o cálculo dos valores de ECx, incluindo a EC50, EC10 e EC20, bem como dos respetivos limites de confiança a 95 %. Podem utilizar-se diversas funções matemáticas simples para uma boa descrição da relação concentração-resposta obtida em ensaios de inibição de crescimento com algas. Essas funções incluem, por exemplo, a equação logística, a equação assimétrica de Weibull e a função de distribuição log normal, todas curvas sigmoides que se aproximam da assíntota 0 quando C → 0 e da assíntota 1 quando C → infinito.

Foi recentemente proposta como alternativa aos modelos assintóticos a utilização de modelos com uma função de limite contínuo, como, por exemplo, o modelo de Kooijman para a inibição do crescimento populacional — Kooijman *et al*., 1996. Esse modelo assume que não há qualquer efeito às concentrações que se encontram abaixo de um determinado limite, EC0+, estimado por extrapolação, a partir da relação concentração-resposta, do ponto de interceção do eixo das concentrações, aplicando uma função contínua simples não diferenciada no ponto inicial.

De notar que a análise em causa pode ser uma simples minimização da soma dos mínimos quadrados (assumindo uma variância constante) ou dos quadrados ponderados, quando for necessário compensar para uma variância heterogénea.

O procedimento pode ser esquematizado do seguinte modo: selecionar uma equação Y = f(C) apropriada e ajustá-la aos dados por regressão não linear. Usar, de preferência, as medições de cada frasco, em vez do valor médio dos replicados, de modo a extrair tanta informação quanto possível dos dados disponíveis. Por outro lado, se a variância for elevada, a experiência sugere que os valores médios dos replicados podem resultar numa estimativa matematicamente mais robusta e menos influenciada por erros sistemáticos que possam afetar dados do que quando se utilizam os valores medidos em cada frasco.

Desenhar a curva ajustada e marcar os pontos medidos, verificando se há um bom ajustamento. A análise dos mínimos quadrados pode ser um instrumento particularmente útil para este fim. Se a função escolhida para o ajustamento da curva de concentração-resposta não descrever a totalidade da curva ou de alguma das suas partes essenciais, como, por exemplo, a resposta a baixas concentrações, selecionar outra opção de ajustamento da curva — por exemplo: uma curva assimétrica, como a equação de Weibull, em vez de uma curva simétrica. A inibição negativa pode (por exemplo, no caso da função de distribuição log-normal) constituir um problema que também poderá tornar necessária a utilização de uma função de regressão alternativa. Não se recomenda a atribuição de um valor zero ou de um valor positivo baixo a esses valores negativos, já que tal procedimento distorceria a distribuição dos erros. Pode ser adequado proceder a diferentes ajustamentos para cada parte da curva (por exemplo, na parte da baixa inibição), para estimar os valores de ECx baixo. Calcular, a partir da equação ajustada [por «estimativa inversa», C = f^–1^(Y)], as estimativas de alguns pontos ECx característicos, comunicando, no mínimo, o valor de EC50 e o valor estimado de um ou de dois ECx baixo. A experiência com ensaios práticos demonstra que a precisão dos ensaios com algas permite em geral uma estimativa razoavelmente correta do nível de 10 % de inibição, se se dispuser de um número suficiente de pontos medidos — exceto nos casos em que haja estimulação a baixas concentrações, o que poderá ser fator de confusão. A precisão das estimativas de EC20 é muitas vezes consideravelmente maior do que para a EC10, porque o ponto EC20 se encontra normalmente na parte central, quase linear, da curva de concentração-resposta. Por vezes, o valor da EC10 pode ser difícil de estimar, devido à promoção do crescimento a baixas concentrações. Assim, embora a EC10 possa normalmente ser obtida com uma precisão suficiente, recomenda-se que seja sempre comunicado também a EC20.

Normalmente, a variância experimental não é constante e, na maior parte dos casos, inclui uma componente proporcional, pelo que há vantagem em realizar, por rotina, uma regressão ponderada. Geralmente, assume-se que os fatores de ponderação utilizados nesse tipo de análise são inversamente proporcionais à variância:

Wi = 1/Var(ri)

Diversos programas de regressão permitem, como opção, uma análise de regressão ponderada com fatores de conversão apresentados sob a forma de listas. O mais conveniente é normalizar os fatores de ponderação, isto é, multiplicá-los por n/Σ wi (em que *n* é o número de pontos experimentais) de modo a que a respetiva soma seja igual a 1.

A normalização em função da resposta média dos controlos suscita problemas de princípio e tem como resultado uma estrutura de variâncias bastante complexa. Ao dividir as respostas pelo valor médio da resposta dos controlos, para obter a inibição percentual, introduz-se um erro adicional decorrente do erro na média dos controlos. Exceto nos casos em que esse erro é negligenciável, os fatores de ponderação da regressão e dos limites de confiança têm de ser corrigidos em relação à covariância com o controlo (Draper e Smith, 1981). Cabe aqui notar que é importante obter estimativas de alta precisão do valor médio da resposta dos controlos, de modo a minimizar a variância global para a resposta relativa. Essa variância pode ser descrita do seguinte modo:

(o *i* em índice faz referência ao nível de concentração *i*, enquanto que o 0 em índice se refere aos controlos)

Yi = Resposta relativa = ri/r0 = 1 — I = f(Ci)

sendo a variância Var(Y i) = Var ( ri/r0) ≅ (∂Yi / ∂ ri)^2^ · Var(ri) + ((∂ Yi/ ∂ r0)^2^ · Var(r0)

e, tendo em conta que: (∂ Yi/ ∂ ri) = 1/r0 e (∂ Y i/ ∂ r0) = ri/r0 ^2^

com uma distribuição normal e replicados mi e m0: Var(ri ) = σ^2^/mi

a variância total da resposta relativa, Yi, passa portanto a ser:

Var(Yi) = σ^2^/(r0 ^2^ ·mi) + ri ^2^ · σ^2^/r0 ^4^ ·m0

O erro da média dos controlos é inversamente proporcional à raiz quadrada do número de replicados do controlo utilizados para o cálculo dessa média, podendo por vezes justificar-se a inclusão de dados históricos para reduzir fortemente o erro. Há um procedimento alternativo que consiste em não normalizar os dados e fazer o ajustamento das respostas absolutas, incluindo os dados de resposta dos controlos, mas introduzindo como parâmetro adicional a ajustar por regressão não linear o valor de resposta dos controlos. No caso das equações de regressão habitualmente utilizadas, com 2 parâmetros, este método exige o ajustamento de 3 parâmetros, pelo que necessita de mais pontos do que a regressão não linear de dados que tenham sido normalizados utilizando uma resposta do controlo pré-definida.

O cálculo de intervalos de confiança da regressão não linear por estimativa inversa é bastante complexo e não constitui normalmente uma opção disponível nos pacotes estatísticos informáticos mais comuns. É possível obter uma aproximação dos limites de confiança utilizando programas normais de regressão não linear com reparametrização (Bruce e Versteeg, 1992), o que implica voltar a escrever a equação matemática com os pontos que se pretende estimar: por exemplo, EC10 e EC50, como os parâmetros a determinar. (Partindo da função I = f (α, β, concentração), utilizar as relações de definição f (α, β, EC10) = 0,1 e f (α, β, EC50 ) = 0,5 para substituir f (α, β, concentração) por uma função equivalente g (EC10, EC50, concentração).

Pode efetuar-se um cálculo mais direto (Andersen *et al*, 1998) mantendo a equação original e utilizando uma expansão de Taylor em redor dos valores médios de ri e de r0..

Recentemente, têm vindo a ganhar popularidade os métodos de «*boot strapping*», que utilizam os dados medidos e uma reamostragem frequente, determinada por um gerador de números aleatórios, para estimar uma distribuição empírica da variância.

Kooijman, S.A.L.M.; Hanstveit, A. O.; Nyholm, N. (1996): No-effect concentrations in algal growth inhibition tests. *Water Research*, 30, 1625-1632.

Draper, N. R. & Smith, H. (1981). Applied Regression Analysis, second edition. Wiley, New York.

Bruce, R. D. & Versteeg, D. J. (1992). A Statistical Procedure for Modelling Continuous Ecotoxicity Data. *Environ. Toxicol. Chem.* 11, 1485-1494.

Andersen, J. S., Holst, H., Spliid, H., Andersen, H., Baun, A. & Nyholm, N. (1998). Continuous ecotoxicological data evaluated relative to a control response. *Journal of Agricultural, Biological and Environmental Statistics*, 3, 405-420.
