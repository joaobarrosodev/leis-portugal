###### Artigo 383.º — Método avançado

1. As instituições autorizadas a utilizar um modelo interno para risco específico de instrumentos de dívida, nos termos do artigo 363.º, n.º 1, alínea d), calculam, para todas as operações para as quais estejam autorizadas a utilizar o IMM para determinação do valor da posição em risco de crédito da contraparte associada, nos termos do artigo 283.º, os requisitos de fundos próprios para risco de CVA através da modelização do impacto das alterações nos spreads de crédito das contrapartes sobre os CVA de todas as contrapartes dessas operações, tendo em conta as coberturas de CVA elegíveis nos termos do artigo 386.º.

As instituições utilizam o seu modelo interno para determinar os requisitos de fundos próprios para risco específico associado a posições em risco sobre instrumentos de dívida negociados, e aplicam um intervalo de confiança de 99 % e um período de detenção equivalente a 10 dias. O modelo interno é utilizado de modo a simular alterações nos spreads de crédito das contrapartes, mas não modeliza a sensibilidade do CVA a alterações noutros fatores de mercado, incluindo alterações do valor do ativo, da mercadoria, da moeda ou da taxa de juro de referência de um derivado.

Os requisitos de fundos próprios para risco de CVA para cada contraparte são calculados através da seguinte fórmula:

em que:

| ti | = | é o momento da i-ésima reavaliação, começando por t0=0; |
| --- | --- | --- |
| tT | = | é o prazo de vencimento contratual mais longo dos conjuntos de compensação com a contraparte; |
| si | = | é o spread de crédito da contraparte no momento ti, utilizado para calcular o CVA da contraparte. Caso esteja disponível, as instituições utilizam o spread do swap de risco de incumprimento (credit default swap) da contraparte. Se o spread do swap de risco de incumprimento não estiver disponível, as instituições utilizam um proxy spread adequado que considere a notação, a indústria e a região da contraparte. |
| LGDMKT | = | LGD da contraparte, a qual se baseia no spread de um instrumento de mercado da contraparte, se estiver disponível um instrumento da contraparte. Não estando disponível um instrumento da contraparte, baseia-se no proxy spread apropriado, que considere a notação, a indústria e a região da contraparte. |

O primeiro fator da soma representa uma aproximação da probabilidade marginal implícita no mercado, relativamente à ocorrência de um incumprimento entre os momentos ti-1 e ti.

| EEi | = | é a posição em risco esperada sobre a contraparte no momento de reavaliação ti,, sendo as posições em risco em diferentes conjuntos de compensação de contraparte adicionadas e correspondendo o prazo de vencimento mais longo de cada conjunto de compensação ao prazo de vencimento contratual mais longo do conjunto de compensação. A instituição aplica o tratamento previsto no n.º 3 às transações sujeitas a margem, se utilizar a medida EPE a que se refere o artigo 285.º, n.º 1, alíneas a) ou b) para essas transações; |
| --- | --- | --- |
| Di | = | é o fator de desconto sem risco de incumprimento (default risk-free discount factor) no momento ti, em que D0 = 1. |

2. Ao calcular os requisitos de fundos próprios para risco de CVA para uma contraparte, a instituição baseia todos os dados utilizados no seu modelo interno para o risco específico de instrumentos de dívida nas seguintes fórmulas (consoante aplicável):

a) Se o modelo se basear na reavaliação total (full repricing), a fórmula do n.º 1 é utilizada diretamente;

b) Se o modelo se basear nas sensibilidades dos spreads de crédito para prazos específicos, a instituição baseia cada sensibilidade do spread de crédito ("CS01 regulamentar") na seguinte fórmula: Para o intervalo de tempo final (final time bucket) i=T, a fórmula correspondente é:

c) Se o modelo utilizar sensibilidades dos spreads de crédito relativamente a variações paralelas nos spreads de crédito, a instituição utiliza a seguinte fórmula:

d) Se o modelo utilizar sensibilidades de segunda ordem relativamente a variações nos spreads de crédito (spread gamma), os gamas são calculados com base na fórmula constante no n.º 1.

3. A instituição que aplique a medida EPE aos derivados OTC caucionados, a que se refere a alínea a) ou b) do artigo 285.º, n.º 1, ao determinar os requisitos de fundos próprios para risco de CVA, nos termos do n.º 1, efetua as duas operações seguintes:

a) Pressupõe um perfil constante de EE;

b) Iguala EE à posição em risco esperada efetiva, calculada nos termos do artigo 285.º n.º 1, alínea b), para um prazo de vencimento igual ao mais extenso dos seguintes prazos: i) metade do prazo de vencimento mais longo que ocorra no conjunto de compensação, ii) prazo de vencimento médio ponderado pelo nocional de todas as operações incluídas no conjunto de compensação.

i) metade do prazo de vencimento mais longo que ocorra no conjunto de compensação,

ii) prazo de vencimento médio ponderado pelo nocional de todas as operações incluídas no conjunto de compensação.

4. Uma instituição autorizada pela autoridade competente, nos termos do artigo 283.º, a utilizar o IMM para calcular os valores da posição em risco em relação à maioria das suas atividades, mas que utiliza os métodos previstos na Secção 3, na Secção 4 ou na Secção 5 do Título II, no Capítulo 6, para carteiras de menor dimensão, e está autorizada a utilizar o modelo interno para risco de mercado relativamente ao risco específico de instrumentos de dívida, nos termos do artigo 363.º, n.º1, alínea d), pode, sob reserva da autorização das autoridades competentes, calcular os requisitos de fundos próprios para risco de CVA, nos termos do n.º 1, para os conjuntos de compensação extra IMM. As autoridades competentes só concedem esta autorização se a instituição utilizar os métodos previstos na Secção 3, na Secção 4 ou na Secção 5 do Título II, Capítulo 6, em relação a um número limitado de carteiras de menor dimensão.

Para efeitos do cálculo previsto no parágrafo anterior e, no caso de o modelo IMM não produzir um perfil de risco esperado, a instituição efetua as duas operações seguintes:

a) Pressupõe um perfil constante de EE;

b) Iguala EE ao montante da posição em risco, calculado segundo os métodos estabelecidos na Secção 3, na Secção 4 ou na Secção 5 do Título II, Capítulo 6, ou IMM, para um prazo de vencimento igual ao mais extenso dos seguintes prazos: i) metade do prazo de vencimento mais longo que ocorra no conjunto de compensação, ii) prazo de vencimento médio ponderado pelo nocional de todas as operações incluídas no conjunto de compensação.

i) metade do prazo de vencimento mais longo que ocorra no conjunto de compensação,

ii) prazo de vencimento médio ponderado pelo nocional de todas as operações incluídas no conjunto de compensação.

5. As instituições determinam os requisitos de fundos próprios para risco de CVA, nos termos do artigo 364.º, n.º 1, e dos artigos 365.º e 367.º, como a soma do valor em risco com o valor em risco em situação de esforço, os quais são calculados da seguinte forma:

a) No caso do valor em risco são utilizadas as calibrações atuais dos parâmetros para a posição em risco esperada, nos termos do artigo 292.º, n.º 2, primeiro parágrafo;

b) No caso do valor em risco em situação de esforço, são utilizados os futuros perfis EE da contraparte, com a calibração em situação de esforço, estabelecida no artigo 292.º n.º 2, segundo parágrafo. O período de esforço para os parâmetros do spread de crédito corresponde ao período de um ano de maior esforço compreendido num período de esforço de 3 anos, utilizado para os parâmetros da posição em risco.

c) A estes cálculos aplica-se o multiplicador de três, utilizado no cálculo dos requisitos de fundos próprios com base no valor em risco e no valor em risco em situação de esforço, nos termos do artigo 364.º, n.º1. A EBA controla a coerência dos critérios de supervisão utilizados para aplicar um multiplicador superior ao referido multiplicador de três ao valor em risco e ao valor em risco em situação de esforço para o requisito de CVA. As autoridades competentes que apliquem um multiplicador superior a três devem apresentar uma justificação, por escrito, à EBA;

d) O cálculo é efetuado pelo menos mensalmente, calculando-se a EE utilizada com a mesma frequência. Se for utilizada uma frequência menor do que a diária, para efeitos do cálculo especificado no artigo 364.º, n.º 1, alínea a), subalínea ii) e alínea b), subalínea ii), as instituições utilizam a média de três meses.

6. Quanto às posições em risco sobre uma contraparte, para as quais o modelo interno autorizado da instituição para risco específico de instrumentos de dívida, não produz um proxy spread apropriado relativamente aos critérios de notação, indústria e região da contraparte, a instituição utiliza o modelo previsto no artigo 384.º para calcular os requisitos de fundos próprios para risco de CVA.

7. A EBA elabora projetos de normas técnicas de regulamentação para especificar:

a) A forma como deve ser determinado um proxy spread pelo modelo interno autorizado da instituição para risco específico de instrumentos da dívida para efeitos de identificação de si e LGDMKT a que se refere o n.º 1;

b) A quantidade e dimensão das carteiras que satisfazem o critério de um número limitado de carteiras de menor dimensão, a que se refere o n.º 4.

A EBA apresenta esses projetos de normas técnicas de regulamentação à Comissão até 1 de janeiro de 2014.

É delegado na Comissão o poder de adotar as normas técnicas de regulamentação a que se refere o primeiro parágrafo, nos termos dos artigos 10.º a 14.º do Regulamento (UE) n.º 1093/2010.
