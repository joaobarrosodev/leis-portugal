#### Apêndice 2

Este modelo utiliza, no mínimo, 5 machos e 5 fêmeas para cada concentração, totalizando, no mínimo, 40 animais (20 machos e 20 fêmeas, além dos controlos positivos pertinentes).

O modelo, que constitui uma das conceções multifatoriais mais simples, equivale a uma análise de variância bidirecional, em que o sexo e a concentração são os principais efeitos. Os dados podem ser analisadas por vários pacotes normalizados de *software* estatístico, como SPSS, SAS, STATA e Genstat, bem como por recurso ao parâmetro R.

A análise discrimina, no conjunto de dados, a variabilidade entre os sexos, a variabilidade entre as concentrações e a variabilidade ligada à interação entre os sexos e as concentrações. Cada um dos termos é testado em função da variabilidade entre os animais replicados nos grupos do mesmo sexo, para a mesma concentração. Estão disponíveis em muitos manuais de estatística (ver referências), bem como na função «ajuda» dos pacotes estatísticos, dados pormenorizados relativos à metodologia em causa.

A análise consiste em confrontar o termo da interação sexo-concentração no quadro ANOVA ([^15^](http://publications.europa.eu/resource/cellar/a8ec786a-0110-11f1-825d-01aa75ed71a1.0017.02/DOC_1#E0046)). Na ausência de um termo de interação significativo, os valores combinados entre os sexos ou as concentrações proporcionam provas estatísticas válidas entre as concentrações, com base nas que são agrupadas no termo de variabilidade dos grupos ANOVA.

A análise prossegue repartindo a estimativa da variabilidade entre as concentrações por contrastes, o que proporciona uma melhor abordagem dos contrastes lineares e quadráticos das respostas às concentrações. Quando existe uma interação significativa sexo-concentração, este termo pode igualmente ser cindido no contraste de interação linear em função do sexo e no contraste de interação quadrática em função do sexo. Ambos os termos em causa permitem determinar se as respostas às concentrações são paralelas para ambos os sexos ou se há resposta diferencial entre estes.

A estimativa do agrupamento no contexto da variabilidade do grupo pode ser utilizada como teste par-a-par da diferença entre as médias. As comparações podem ser feitas entre as médias para ambos os sexos e as médias para a concentração diferente, bem como entre as concentrações do controlo negativo. Caso haja uma interação significativa, podem fazer-se comparações entre as médias de várias concentrações, com um só sexo, ou entre as médias dos sexos para a mesma concentração.

Muitos manuais de estatística abordam a teoria, a conceção, a metodologia, a análise e a interpretação de abordagens fatoriais, que vão desde a forma mais simples (bifatorial) às formas mais complexas utilizadas na metodologia de ensaio. Apresenta-se a seguir uma lista não exaustiva. Algumas publicações dão exemplos concretos de abordagens comparáveis, incluindo, por vezes, o código para efetuar as análises por recurso a vários pacotes de *software*.

1) Box, G.E.P, Hunter, W.G. and Hunter, J.S. (1978). Statistics for Experimenters. An Introduction to Design, Data Analysis, and Model Building. New York: John Wiley & Sons.

2) Box G.E.P. & Draper, N.R. Empirical model-building and response surfaces. John Wiley & Sons Inc.

3) Doncaster, C.P. & Davey, A.J.H. Analysis of Variance and Covariance: How to Choose and Construct Models for the Life Sciences. Cambridge University Press.

4) Mead, R. (1990) The Design of Experiments. Statistical principles for practical application. Cambridge University Press.

5) Montgomery D.C. (1997) Design and Analysis of Experiments. John Wiley & Sons Inc.

6) Winer, B.J. Statistical Principles in Experimental Design. McGraw Hill.

7) Wu, C.F.J & Hamada, M.S. (2009). Planning, Analysis and Optimization. John Wiley & Sons Inc.
