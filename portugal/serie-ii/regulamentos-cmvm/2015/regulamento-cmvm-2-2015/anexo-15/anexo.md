## Anexo 15 — Composição discriminada da carteira de organismos de investimento imobiliário

Composição discriminada da carteira de organismos de investimento imobiliário

O presente Anexo é preenchido nos termos do Regulamento da CMVM n.º 3/2016.

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "CFI" a enviar à CMVM constam do documento "2020_reporte_CFI_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM.

Opção de reporte com conteúdo

No conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Bloco de informação n.º 1: Informação sobre os imóveis da carteira, com os seguintes campos:

Código de categoria (Campo 1): Campo que identifica o código de categoria do elemento patrimonial, sendo preenchido de acordo com o código de categoria da tabela 1.

País do imóvel (Campo 2): É preenchido com a identificação do país do imóvel.

Código do imóvel (Campo 3): Campo que identifica o código do imóvel que integra a carteira sob gestão, sendo preenchido com:

Imóvel sito em Portugal ou direitos sobre esse imóvel: Caso o campo "país do imóvel" seja preenchido com o código "PT", é preenchido com o código que corresponde à sua identificação matricial, tendo por base a seguinte estrutura: XXXXXX.T.YYYYYY.ZZZZZZZZ.AAA, em que:

'XXXXXX' identifica o código da freguesia;

'T' identifica o tipo de prédio preenchido com as constantes 'U', 'R' ou 'O', consoante se trate de prédio urbano, prédio rústico ou prédio omisso;

'YYYYYY' identifica o número do artigo;

'ZZZZZZZZ' identifica a fração ou secção de cada prédio, não podendo ser identificada mais do que uma fração ou secção mesmo que respeitem ao mesmo artigo matricial; e

'AAA' identifica, exclusivamente para prédios rústicos, a árvore/colónia. É preenchido caso os referidos elementos façam parte da identificação matricial.

Imóvel sito fora de Portugal ou direitos sobre esse imóvel: Caso o campo "país do ativo" seja preenchido com o código diferente de "PT", é preenchido com o código que corresponde ao seu registo no país da sua localização.

Descrição do imóvel (Campo 4): Campo que identifica a designação do imóvel, contendo a respetiva natureza e a denominação de acordo com o disposto no n.º 4 do artigo 78.º do Regulamento da CMVM n.º 2/2015, na sua versão atualizada, atendendo, em particular, ao regime de propriedade horizontal.

Código do conjunto imobiliário (Campo 5): Campo que identifica o código do conjunto dos imóveis que integram a carteira sob gestão, sendo preenchido com:

Conjunto de imóveis sitos em Portugal ou direitos sobre esse imóvel: Caso o campo "país do ativo" seja preenchido com o código "PT", é preenchido com o código que corresponde à sua identificação matricial, tendo por base a seguinte estrutura: XXXXXX.T.YYYYYY, em que:

'XXXXXX' identifica o código da freguesia;

'T' identifica o tipo de prédio preenchido com as constantes 'U', 'R' ou 'O', consoante se trate de prédio urbano, prédio rústico ou prédio omisso;

'YYYYYY' identifica o número do artigo;

Conjunto de imóveis sitos fora de Portugal ou direitos sobre esse imóvel: Caso o campo "país do ativo" seja preenchido com o código diferente de "PT", é preenchido com o código que corresponde ao seu registo no país da sua localização.

Município (Campo 6): Campo que identifica o município onde se localiza o imóvel.

Descrição do conjunto imobiliário (Campo 7): Campo que identifica a designação do conjunto imobiliário ou empreendimento em que o imóvel se encontre integrado.

Utilização (Campo 8): Campo que identifica a utilização dada ao imóvel sendo que deve ser preenchido com os códigos:

"H", habitação;

"C", comércio;

"T", turístico, incluindo hotelaria;

"S", serviços;

"I", industrial;

"L", logística; ou

"O", outros.

No que respeito aos terrenos é preenchido com os códigos:

"A", arrendados;

"N", não arrendados;

"FA", florestais arrendados;

"FN", florestais não arrendados.

No que respeito aos direitos é preenchido com os códigos:

"DA", direitos de arrendamento;

"DC", direitos de concessão;

"DE", direitos de exploração;

"DS", direitos de superfície; e

"OD", outros direitos.

Informação sobre o imóvel (Campo 9): Campo que identifica a informação sobre o imóvel e que deve ser preenchido com os códigos:

"H", hipoteca;

"P", penhora;

"A", arresto;

"S", servidões;

"C", comodato;

"CR", consignação de rendimentos;

"DR", direitos de retenção;

"DU", direitos de usufruto;

"DS", direito de superfície; ou

"O", outros/não aplicável.

Caso o imóvel possua mais que um dos ónus ou encargos referidos, deverão ser todos reportados.

Área (Campo 10): Campo que identifica a área bruta do imóvel, em metros quadrados, relevante para efeitos da respetiva avaliação.

Valor da renda (Campo 11): Campo que identifica a renda bruta mensal contratada, em euros, no caso do imóvel se encontrar arrendado.

Data de aquisição (Campo 12): Campo que identifica a data em que foi adquirido o ativo.

Preço de aquisição (Campo 13): Campo que identifica o preço de aquisição, incluindo os custos decorrentes da aquisição e encargos relativos a obras de beneficiação do imóvel.

Data I (Campo 14): Campo que identifica a data relativa ao valor de avaliação I.

Avaliador I (Campo 15): Campo que identifica o número de registo na CMVM do perito responsável pela avaliação I.

Valor da avaliação I (Campo 16): Campo que identifica o valor em euros da menor das avaliações legalmente exigidas.

Data II (Campo 17): Campo que identifica a data relativa ao valor de avaliação II.

Avaliador II (Campo 18): Campo que identifica o número de registo na CMVM do perito responsável pela avaliação II.

Valor da avaliação II (Campo 19): Campo que identifica o valor em euros da maior das avaliações legalmente exigidas.

Data III (Campo 20): Campo que identifica:

A data relativa ao valor da avaliação III, se aplicável;

"NA", caso não aplicável.

Avaliador III (Campo 21): Campo que identifica:

O número de registo na CMVM do perito avaliador responsável pela avaliação III, se aplicável;

"NA", caso não aplicável.

Valor da avaliação III (Campo 22): Campo que identifica:

O valor da terceira avaliação legalmente exigida, se aplicável;

"NA", caso não aplicável.

Código da moeda (Campo 23): Campo que identifica o código da moeda em que o valor originariamente se encontra expresso, sendo preenchido nos termos da norma ISO 4217.

Montante total (Campo 24): Campo que identifica o valor do imóvel na carteira, em euros.

Montante total na moeda de referência da carteira (Campo 25): Campo que identifica o valor total do imóvel na carteira, na moeda de referência da carteira (apenas no caso de ser diferente do euro).

(ver documento original)

TABELA 1

Códigos de categoria dos ativos em carteira nos OII

(ver documento original)

Bloco de informação n.º 2: Informação sobre participações na carteira, com os seguintes campos:

Código de categoria (Campo 1): Campo que identifica o código de categoria do elemento patrimonial, sendo preenchido de acordo com o código de categoria da tabela 2.

Código do ativo (Campo 2): Campo que identifica o código do ativo que integra a carteira sob gestão, sendo preenchido com:

O International Standard Identification Number (ISIN), nos termos definidos na Norma ISO 6166, sempre que aplicável;

O Classification of Financial Instruments (CFI), nos termos definidos na Norma ISO 10962, sempre que não exista ISIN;

"NA" caso não existam ISIN e CFI.

Código da entidade (Campo 3): Campo que identifica o código LEI, em relação à entidade responsável pela gestão do organismo de investimento coletivo, à sociedade imobiliária, ao emitente ou à contraparte, caso aplicável.

Descrição da entidade (Campo 4): Campo que identifica a denominação da entidade responsável pela gestão do organismo de investimento coletivo, da sociedade imobiliária, do emitente ou o nome ou denominação da contraparte, consoante o caso, e caso aplicável.

País da entidade (Campo 5): Campo que identifica o país da entidade responsável pela gestão do organismo de investimento coletivo, da sociedade imobiliária, do emitente ou da contraparte, caso aplicável.

Grupo (Campo 6): Campo que é preenchido, quando aplicável, com as constantes "S" e "N", consoante o ativo ou passivo seja ou não:

Emitido ou garantido por entidades previstas nas alíneas a) a h) do artigo 147.º do RGOIC;

Emitido por organismo de investimento coletivo gerido pela entidade responsável pela gestão do organismo objeto de reporte ou gerido por entidade que com ela se encontre em relação de grupo para efeitos de consolidação de contas, na aceção referida no n.º 13 do artigo 176.º do RGOIC; ou

Emitido por entidade em relação de grupo para efeitos de consolidação de contas, na aceção referida no n.º 13.º do artigo 176.º do RGOIC, com outro emitente de outro ativo em carteira.

Entidade de grupo (Campo 7): Campo que é preenchido, no caso do campo "Grupo" ser igual a "S", do seguinte modo:

Estando em causa a situação prevista na alínea a) do campo "Grupo", é inserida a abreviatura "SG", "DP" ou "OUT" consoante a entidade que tenha emitido esteja relacionada com a entidade responsável pela gestão, com o depositário ou com outra entidade, respetivamente. No caso de a entidade ser enquadrável em mais do que uma opção deverá ser utilizada a abreviatura "SG" em detrimento de "DP" e "OUT" ou "DP" em detrimento de "OUT".

Estando em causa a situação prevista na alínea b) do campo "Grupo", é inserida a abreviatura "OIC"; ou;

Estando em causa a situação prevista na alínea c) do campo "Grupo", é inserido o código de identificação do ativo, utilizando para o efeito a abreviatura "G" seguida de um número sequencial (com início em "00001" para o primeiro grupo até "nnnnn" para o grupo "n"), que se estabeleça uma relação historicamente inequívoca e constante com o grupo. Esta identificação deverá ser igual para todo os fundos geridos por uma entidade responsável pela gestão.

Percentagem adquirida (Campo 8): Campo que é preenchido com a percentagem do capital social da sociedade imobiliária detido em carteira.

Método de avaliação (Campo 9): Campo que identifica o critério adotado na valorização de participações em sociedades imobiliárias, sendo preenchido com:

"D", fluxos de caixa descontados;

"M", múltiplos;

"T", transações; ou

"C", custo.

Tipo de outros valores (Campo 10): Campo que identifica no caso de organismos de investimento imobiliário sob a forma societária autogerida, sendo preenchido com:

"I", caso respeite a outros valores ativos e passivos relativos à carteira de investimento;

"N", caso respeite a outros valores necessários ao desenvolvimento da atividade do organismo.

Quantidade do ativo (Campo 11): Campo que identifica a quantidade do ativo em carteira.

Preço do ativo (Campo 12): Campo que é preenchido com o valor unitário do ativo em carteira na moeda em que foi adquirido.

Código da moeda (Campo 13): Campo que identifica o código da moeda em que o valor originariamente se encontra expresso, sendo preenchido nos termos da norma ISO 4217.

Montante total (Campo 14): Campo que identifica o valor total do ativo em carteira, em euros.

Montante total na moeda de referência da carteira (Campo 15): Campo que identifica o valor total do ativo na carteira, na moeda de referência da carteira (apenas no caso de ser diferente do euro).

(ver documento original)

TABELA 2

Códigos de categoria de participações em carteira nos OII

(ver documento original)

Bloco de informação n.º 3: Informação sobre outros ativos e passivos na carteira, com os seguintes campos:

Código de categoria (Campo 1): Campo que identifica o código de categoria dos ativos e passivos, sendo preenchido com o código da tabela 3.

Descrição do ativo (Campo 2): Campo que identifica a designação do ativo ou passivo.

País do emitente ou da contraparte (Campo 3): Campo que identifica, se aplicável, o país do emitente ou contraparte.

Código do emitente (Campo 4): Campo que identifica, se aplicável, o código LEI relativo ao emitente ou contraparte.

Descrição do emitente ou da contraparte (Campo 5): Campo que identifica, se aplicável, o nome ou denominação do emitente ou contraparte.

Data de emissão (Campo 6): Campo que identifica a data de emissão ou constituição do ativo ou passivo, se aplicável.

Data de maturidade (Campo 7): Campo que identifica a data na qual o valor ativo ou passivo se vence, se aplicável.

Grupo (Campo 8): Campo que é preenchido com "S" ou "N", consoante o ativo ou o passivo seja ou não:

a) Emitido ou garantido por entidade previstas nas alíneas a) a h) do artigo 147.º do RGOIC;

b) Emitido por organismo de investimento coletivo gerido pela entidade responsável pela gestão do organismo objeto de reporte ou gerido por entidade que com ela se encontre em relação de grupo para efeitos de consolidação de contas, na aceção referida no n.º 13 do artigo 176.º do RGOIC; ou

c) Emitido por entidade em relação de grupo para efeitos de consolidação de contas, na aceção referida no n.º 13 do artigo 176.º do RGOIC, com outro emitente de outro ativo em carteira.

Entidade de grupo (Campo 9): Campo que é preenchido caso o campo "Grupo" ser igual a "S", do seguinte modo:

Estando em causa situação prevista na alínea a) do campo "Grupo", é inserida a abreviatura "SG", "DP" ou "OUT" consoante a entidade que tenha emitido ou garantido o ativo ou passivo esteja relacionada com a entidade responsável pela gestão, com o depositário ou com outra entidade, respetivamente. No caso de a entidade ser enquadrável em mais do que uma opção deverá ser utilizada a abreviatura "SG" em detrimento de "DP" e "OUT" ou "DP" em detrimento de "OUT".

Estando em causa a situação prevista na alínea b) do campo "Grupo", é inserida a abreviatura "OIC", ou

Estando em causa a situação prevista na alínea c) do campo "Grupo", é inserido o código de identificação do ativo, utilizando para o efeito a abreviatura "G" seguida de um número sequencial (com início em "00001" para o primeiro grupo até "nnnnn" para o grupo "n"), que estabeleça uma relação historicamente inequívoca e constante com o grupo. Esta identificação deverá ser igual para todos os fundos geridos por uma entidade responsável pela gestão.

Tipo de outros valores (Campo 10): Campo que identifica no caso de organismos de investimento coletivo em valores mobiliários, de organismos de investimento alternativo em valores mobiliários e de organismo de investimento em ativos não financeiros, sob a forma societária autogerida, sendo preenchido com:

"I", caso respeite a outros valores ativos e passivos relativos à carteira de investimento;

"N", caso respeite a outros valores necessários ao desenvolvimento da atividade do organismo.

Código da moeda (Campo 11): Campo que identifica a moeda em que o ativo ou passivo originariamente se encontra expresso, sendo preenchido nos termos da norma ISO 4217.

Montante total (Campo 12): Campo que identifica o valor total do ativo ou passivo na carteira, em euros.

Montante total na moeda de referência da carteira (Campo 13): Campo que identifica o valor total do ativo ou passivo na carteira, na moeda de referência da carteira (apenas no caso de ser diferente do euro).

(ver documento original)

TABELA 3

Códigos de categoria dos outros ativos e passivos dos OII

(ver documento original)

Bloco de informação n.º 4: Informação adicional sobre a carteira, com os seguintes campos:

Código da moeda de referência da carteira (Campo 1): Campo que identifica a moeda de referência da carteira, sendo preenchido nos termos da norma ISO 4217 (apenas no caso de ser diferente do euro).

Valor líquido global (Campo 2): Campo que identifica o valor líquido global do OII em euros.

N.º Unidades de participação total (Campo 3): Campo que identifica o total de unidades de participação em circulação dos OII.

Valor líquido global na moeda de referência da carteira (Campo 4): Campo que identifica o valor líquido global do OII, na moeda de referência da carteira (apenas no caso de ser diferente do euro).

Ativo sob gestão (Campo 5): Campo que identifica o ativo sob gestão (AUM) para o OII, em euros, sendo calculado nos termos definidos no Regulamento Delegado (EU) n.º 231/2013 da Comissão de 19 de dezembro de 2012.

Ativo sob gestão na moeda de referência da carteira (Campo 6): Campo que identifica o ativo sob gestão (AUM) para os OII, na moeda de referência da carteira (apenas no caso de ser diferente do euro), sendo calculado nos termos definidos no Regulamento Delegado (EU) n.º 231/2013 da Comissão de 19 de dezembro de 2012.

Ativos líquidos (Campo 7): Campo que identifica o valor total de ativos líquidos do OII, em euros.

Ativos líquidos na moeda de referência da carteira (Campo 8): Campo que identifica o valor total de ativos líquidos do OII, na moeda de referência da carteira (apenas no caso de ser diferente do euro).

Valor de posições equivalentes nos ativos subjacentes relativamente a instrumentos financeiros derivados detidos (Campo 9): Campo que identifica o valor das posições equivalentes nos ativos subjacentes a instrumentos financeiros derivados detidos, em euros.

Valor de posições equivalentes nos ativos subjacentes relativamente a instrumentos financeiros derivados detidos na moeda de referência da carteira (Campo 10): Campo que identifica o valor das posições equivalentes nos ativos subjacentes a instrumentos financeiros derivados detidos, na moeda de referência da carteira (apenas no caso de ser diferente do euro).

Valor do investimento noutros OIC geridos pela entidade responsável pela gestão (Campo 11): Campo que identifica o valor do investimento noutros OIC detidos pela entidade responsável pela gestão, em euros.

Valor do investimento noutros OIC geridos pela entidade responsável pela gestão na moeda de referência da carteira (Campo 12): Campo que identifica o valor do investimento noutros OIC detidos pela entidade responsável pela gestão, na moeda de referência da carteira (apenas no caso de ser diferente do euro).

(ver documento original)

Bloco de informação n.º 5: Informação sobre as unidades de participação, com os seguintes campos:

Categoria de unidades de participação (Campo 1): Campo de preenchimento obrigatório que identifica as diferentes categorias de unidades de participação, sendo preenchido com:

"C", seguido de 1 ou 2 carateres, que correspondem à identificação da categoria nos documentos constitutivos;

"NA", sempre que não existam categorias de unidades de participação.

N.º Unidades de participação por categoria (Campo 2): Campo que identifica o n.º de unidades de participação por categoria de unidades de participação existente.

Pré-aviso de resgate (Campo 3): Campo que identifica o pré-aviso de resgate em número dias para cada categoria de unidades de participação existente.

(ver documento original)

Bloco de informação n.º 6: Informação sobre as responsabilidades extrapatrimoniais, com os seguintes campos:

Código de categoria (Campo 1): Campo que identifica o código de categoria do elemento extrapatrimonial, sendo preenchido com o código da tabela 4.

Descrição do ativo (Campo 2): Campo que identifica a designação da responsabilidade extrapatrimonial.

País do emitente ou da contraparte (Campo 3): Campo que identifica o país do emitente ou contraparte.

Código do emitente (Campo 4): Campo que identifica o emitente ou contraparte sendo preenchido com o:

O código LEI, quando aplicável:

"NA", quando não aplicável.

Montante total (Campo 5): Campo que identifica o montante total da responsabilidade extrapatrimonial incluindo juros decorridos, em euros.

Montante total na moeda de referência da carteira (Campo 6): Campo que identifica o valor total da responsabilidade extrapatrimonial, na moeda de referência da carteira (apenas no caso de ser diferente do euro).

(ver documento original)

TABELA 4

Códigos de categoria das responsabilidades extrapatrimoniais do OII

(ver documento original)

> Aditado pelo/a Artigo 3.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
