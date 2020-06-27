### Definições de sensibilidades

1.

As instituições calculam as sensibilidades ao risco delta de taxa de juro geral (GIRR) do seguinte modo:

a) As sensibilidades aos fatores de risco que consistem em taxas isentas de risco são calculadas do seguinte modo:

|  | = | sensibilidades aos fatores de risco que consistem em taxas isentas de risco; |
| --- | --- | --- |

| rkt | = | taxa de uma curva isenta de risco k com prazo de vencimento t; |
| --- | --- | --- |

| Vi (.) | = | função de fixação de preços do instrumento i; e |
| --- | --- | --- |

| x, y | = | fatores de risco distintos de rkt na função de fixação de preços Vi; |
| --- | --- | --- |

b) As sensibilidades aos fatores de risco que consistem no risco de inflação e na base cambial são calculadas do seguinte modo:

|  | = | sensibilidades aos fatores de risco que consistem no risco de inflação e na base cambial; |
| --- | --- | --- |

|  | = | vetor de m componentes que representa a curva de inflação implícita ou a curva baseada na base cambial para uma determinada moeda j, sendo m igual ao número de variáveis relacionadas com a inflação ou com a base cambial utilizada no modelo de fixação de preços do instrumento i; |
| --- | --- | --- |

|  | = | matriz unitária de dimensão (1 x m); |
| --- | --- | --- |

| Vi (.) | = | função de fixação de preços do instrumento i; e |
| --- | --- | --- |

| y, z | = | outras variáveis no modelo de fixação de preços. |
| --- | --- | --- |

2.

As instituições calculam as sensibilidades ao risco delta de *spread* de crédito para todas as posições de titularização e não titularizadas do seguinte modo:

em que:

|  | = | sensibilidades ao risco delta de *spread* de crédito para todas as posições de titularização e não titularizadas; |
| --- | --- | --- |

| cskt | = | valor da taxa da *spread* de crédito de um emitente j no prazo de vencimento t; |
| --- | --- | --- |

| Vi (.) | = | função de fixação de preços do instrumento i; e |
| --- | --- | --- |

| x, y | = | fatores de risco distintos de cskt na função de fixação de preços Vi. |
| --- | --- | --- |

3.

As instituições calculam as sensibilidades ao risco delta de capital próprio do seguinte modo:

a) As sensibilidades aos fatores de risco k que consistem nos preços à vista dos títulos de capital são calculadas do seguinte modo:

| sk | = | sensibilidades aos fatores de risco k que consistem nos preços à vista dos títulos de capital; |
| --- | --- | --- |

| k | = | título específico de capital; |
| --- | --- | --- |

| EQk | = | valor do preço à vista desse título de capital; |
| --- | --- | --- |

| Vi (.) | = | função de fixação de preços do instrumento i; e |
| --- | --- | --- |

| x, y | = | fatores de risco distintos de EQk na função de fixação de preçosVi; |
| --- | --- | --- |

b) As sensibilidades aos fatores de risco que consistem em taxas de acordos de recompra de títulos de capital são calculadas do seguinte modo:

|  | = | sensibilidades aos fatores de risco que consistem em taxas de acordos de recompra de títulos de capital; |
| --- | --- | --- |

| k | = | índice que designa o título de capital; |
| --- | --- | --- |

|  | = | vetor de m componentes que representa a estrutura os prazos do acordo de recompra para um título de capital específico k, sendo m igual ao número de taxas dos acordos de recompra que correspondem aos diferentes prazos de vencimento utilizados no modelo de fixação de preços do instrumento i; |
| --- | --- | --- |

|  | = | matriz unitária de dimensão (1 · m); |
| --- | --- | --- |

| Vi (.) | = | função de fixação de preços do instrumento i; e |
| --- | --- | --- |

| y,z | = | fatores de risco distintos de na função de fixação de preços Vi. |
| --- | --- | --- |

4.

As instituições calculam as sensibilidades ao risco delta de mercadorias para cada fator de risco k do seguinte modo:

em que:

| sk | = | sensibilidades ao risco delta de mercadorias; |
| --- | --- | --- |

| k | = | um determinado fator de risco de mercadorias; |
| --- | --- | --- |

| CTYk | = | valor do fator de risco k; |
| --- | --- | --- |

| Vi (.) | = | função de fixação de preços do instrumento i; e |
| --- | --- | --- |

| y, z | = | fatores de risco distintos de CTYk no modelo de fixação de preços do instrumento i. |
| --- | --- | --- |

5.

As instituições calculam as sensibilidades ao risco delta cambial para cada fator de risco cambial k do seguinte modo:

em que:

| sk | = | sensibilidades ao risco delta cambial; |
| --- | --- | --- |

| k | = | um determinado fator de risco cambial; |
| --- | --- | --- |

| FXk | = | valor do fator de risco; |
| --- | --- | --- |

| Vi (.) | = | função de fixação de preços do instrumento i; e |
| --- | --- | --- |

| y, z | = | fatores de risco distintos de FXk no modelo de fixação de preços do instrumento i. |
| --- | --- | --- |

1.

As instituições calculam a sensibilidade ao risco vega de uma opção para um determinado fator de risco k do seguinte modo:

em que:

| sk | = | sensibilidade ao risco vega de uma opção; |
| --- | --- | --- |

| k | = | fator de risco vega específico, que consiste numa volatilidade implícita; |
| --- | --- | --- |

| volk | = | valor desse fator de risco, que deverá ser expresso em percentagem; e |
| --- | --- | --- |

| x, y | = | fatores de risco distintos de volk na função de fixação de preços Vi. |
| --- | --- | --- |

2. No caso das categorias de risco em que os fatores de risco vega têm uma dimensão de prazo de vencimento, mas em que não sejam aplicáveis as regras de afetação dos fatores de risco porque as opções não têm um prazo de vencimento, as instituições afetam esses fatores de risco ao prazo de vencimento prescrito mais longo. Essas opções estão sujeitas ao acréscimo dos riscos residuais.

3. No caso das opções que não tenham um preço de exercício ou barreira e das opções que tenham vários preços de exercício ou barreiras, as instituições aplicam a afetação aos preços de exercício e aos prazos de vencimento utilizados internamente pela instituição para avaliar a opção. Essas opções estão também sujeitas ao acréscimo dos riscos residuais.

4. As instituições não podem calcular o risco vega para as tranches de titularização incluídas na ACTP a que se refere o artigo 325.º, n.ºs 6, 7 e 8 que não tenham uma volatilidade implícita. Para essas tranches de titularização, calculam-se os requisitos de fundos próprios para risco delta e de curvatura.

1. As instituições inferem as sensibilidades a partir dos modelos de fixação de preços da instituição que servem de base para o reporte de lucros e perdas à direção de topo, utilizando as fórmulas definidas na presente subsecção.

Em derrogação do primeiro parágrafo, as autoridades competentes podem exigir que as instituições às quais tenha sido concedida autorização para utilizarem o método alternativo dos modelos internos definido no capítulo 1-B utilizem as funções de fixação de preços do sistema de medição dos riscos do respetivo método dos modelos internos no cálculo das sensibilidades nos termos do presente capítulo para efetuarem o cálculo e reporte dos requisitos de fundos próprios para risco de mercado nos termos do artigo 430.º-B, n.º 3.

2. Ao calcularem as sensibilidades ao risco delta dos instrumentos com opcionalidade a que se refere o artigo 325.º-E, n.º 2, alínea a), as instituições podem partir do pressuposto de que os fatores de risco de volatilidade implícita permanecem constantes.

3.

No cálculo das sensibilidades ao risco vega dos instrumentos com opcionalidade a que se refere o artigo 325.º-E, n.º 2, alínea b), aplicam-se os seguintes requisitos:

a) Para risco de taxa de juro geral e risco de *spread* de crédito, as instituições pressupõem, para cada moeda, que o subjacente dos fatores de risco de volatilidade para o qual se calcula o risco vega segue uma distribuição lognormal ou normal nos modelos de fixação de preços utilizados para esses instrumentos;

b) Para risco de títulos de capital, risco de mercadorias e risco cambial, as instituições partem do pressuposto de que o subjacente dos fatores de risco de volatilidade para o qual se calcula o risco vega segue uma distribuição lognormal nos modelos de fixação de preços utilizados para esses instrumentos.

4. As instituições calculam todas as sensibilidades com exceção das sensibilidades aos ajustamentos da avaliação de crédito.

5.

Em derrogação do n.º 1, sujeito à autorização das autoridades competentes, as instituições podem usar definições alternativas das sensibilidades ao risco delta no cálculo dos requisitos de fundos próprios de uma posição da carteira de negociação nos termos do presente capítulo, desde que a instituição reúna cumulativamente as seguintes condições:

a) Essas definições alternativas são utilizadas para efeitos de gestão interna do risco e para o reporte dos lucros e perdas à direção de topo por parte de uma unidade independente de controlo dos riscos dentro da instituição;

b) A instituição demonstra que essas definições alternativas são mais adequadas para captar as sensibilidades da posição do que as fórmulas definidas na presente subsecção e que as sensibilidades daí resultantes não diferem substancialmente dessas fórmulas.

6.

Em derrogação do n.º 1, sujeito à autorização das autoridades competentes, as instituições podem calcular as sensibilidades vega com base numa transformação linear das definições alternativas das sensibilidades no cálculo dos requisitos de fundos próprios de uma posição da carteira de negociação nos termos do presente capítulo, desde que a instituição reúna cumulativamente as seguintes condições:

a) Essas definições alternativas são utilizadas para efeitos de gestão interna do risco e para o reporte dos lucros e perdas à direção de topo por parte de uma unidade independente de controlo dos riscos dentro da instituição;

b) A instituição demonstra que essas definições alternativas são mais adequadas para captar as sensibilidades da posição do que as fórmulas definidas na presente subsecção e que a transformação linear a que se refere o primeiro parágrafo reflete uma sensibilidade ao risco vega.
