## Anexo 26 — Informação relativa ao registo e depósito de unidades de participação por conta de outrem

O presente Anexo é preenchido nos termos do Regulamento da CMVM n.º 3/2016.

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "RUP" a enviar à CMVM constam do documento "2020_reporte_RUP_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM."

I - Opção de reporte perante inexistência de informação ("reporte nulo")

Na inexistência de informação a enviar para determinado período de referência, o presente ficheiro é enviado à CMVM com a indicação de "NULO" nos elementos ConteudoReporte do cabeçalho e no elemento identificador de reporte nulo do corpo do ficheiro.

Nesta circunstância todos os restantes elementos do corpo do ficheiro não devem ter conteúdo.

II - Opção de reporte com conteúdo

Existindo conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Código do instrumento financeiro (Campo 1): Campo que identifica o código da unidade de participação, sendo preenchido com:

O International Standard Identification Number (ISIN), nos termos definidos na Norma ISO 6166, sempre que aplicável

Não existindo ISIN, o código LEI do organismo de investimento coletivo, nos termos definidos na Norma ISO 17442.

Tipo de código do instrumento financeiro (Campo 2): Campo que identifica o tipo de código da unidade de participação, sendo preenchido com:

"I", quando o código de instrumento financeiro no campo anterior for preenchido com um código ISIN;

"L", quando o código de instrumento financeiro no campo anterior for preenchido com um código LEI.

Designação do instrumento financeiro (Campo 3): Campo que identifica a designação da unidade de participação.

Mercado de admissão (Campo 4): Campo que identifica o mercado onde a unidade de participação está admitida à negociação, sendo preenchido com:

O Market Identifier Code (MIC), nos termos definidos na Norma ISO 10383, para instrumentos financeiros admitidos em mercado regulamentado, em sistema de negociação multilateral ou em sistema de negociação organizada.

Deve ser preenchido com o MIC Code do primeiro mercado onde o instrumento financeiro foi admitido à negociação. Caso exista mais do que um mercado nestas circunstâncias, deve ser considerado o mercado mais líquido.

"XXXX", para instrumentos financeiros não admitidos à negociação em plataformas de negociação.

Central de valores mobiliários (Campo 5): Campo que identifica o código LEI da central de valores mobiliários onde estão integradas as unidades de participação, sendo preenchido apenas quando aplicável. Caso não seja aplicável, este campo deverá ser preenchido com "NA".

Código do emitente (Campo 6): Campo que identifica o código LEI do emitente, sendo preenchido apenas quando aplicável. Caso não seja aplicável, este campo deverá ser preenchido com "NA".

Descrição do emitente (Campo 7): Campo que identifica a denominação do emitente. Caso não seja aplicável, este campo deverá ser preenchido com "NA".

País do emitente (Campo 8): Campo que identifica o país do emitente. Caso não seja aplicável, este campo deverá ser preenchido com "NA".

Residência do titular (Campo 9): Campo que identifica a residência do primeiro titular da conta da unidade de participação e deve ser preenchido com um dos seguintes códigos:

"R", para titulares residentes;

"N", para titulares não residentes.

Tipo de titular (Campo 10): Campo que identifica o tipo do primeiro titular da conta da unidade de participação, sendo preenchido com um dos seguintes códigos:

"NP", se for investidor não profissional;

"PR", se for investidor profissional;

"CE", se for contraparte elegível.

Quantidade (Campo 11): Campo que identifica a quantidade de instrumentos financeiros, sendo preenchido com o número de unidades de participação.

Montante (Campo 12): Campo que identifica o montante das unidades participação, em euros.

(ver documento original)

> Aditado pelo/a Artigo 3.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
