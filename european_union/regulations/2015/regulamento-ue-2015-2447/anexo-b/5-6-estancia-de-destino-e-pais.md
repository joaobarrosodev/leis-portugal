### 5/6. Estância de destino (e país)

Os códigos a utilizar (an8) respeitam a seguinte estrutura:

— os dois primeiros caracteres (a2) servem para identificar o país, utilizando os códigos de países especificados para N.º de identificação do exportador,

— os seis caracteres seguintes (an6) representam a estância em causa nesse país. Nesse contexto, sugere-se que se adote a seguinte estrutura:

Os três primeiros caracteres (an3) representam a designação da localização UN/LOCODE ([^34^](http://publications.europa.eu/resource/cellar/a31154e8-3954-11eb-b27b-01aa75ed71a1.0019.02/DOC_1#E0042)) e os últimos três uma subcasa alfanumérica nacional (an3). No caso de esta subcasa não ser preenchida, é conveniente inserir «000».

Exemplo: BEBRU000: BE = ISO 3166 para a Bélgica, BRU = designação da localização UN/LOCODE para a cidade de Bruxelas, 000 para indicar o não preenchimento da subcasa.
