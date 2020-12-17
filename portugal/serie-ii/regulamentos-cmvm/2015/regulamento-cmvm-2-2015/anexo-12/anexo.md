## Anexo 12 — Composição discriminada da carteira de organismos de investimento coletivo em valores mobiliários de organismos de investimento alternativo em valores mobiliários e de organismos de investimento em ativos não financeiros

O presente Anexo é preenchido nos termos do Regulamento da CMVM n.º 3/2016.

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "CFM" a enviar à CMVM constam do documento "2020_reporte_CFM_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM.

Opção de reporte com conteúdo

No conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Bloco de informação n.º 1: Informação sobre instrumentos financeiros admitidos, em processo de admissão ou não admitidos à negociação em plataformas de negociação, com os seguintes campos:

Código de categoria (Campo 1): Campo que identifica o código de categoria do instrumento financeiro, sendo preenchido com o código da tabela 1.

Código do instrumento financeiro 1 (Campo 2): Campo que identifica o código do instrumento financeiro que integra a carteira sob gestão, sendo preenchido com:

O International Standard Identification Number (ISIN), nos termos definidos na Norma ISO 6166, sempre que aplicável, e

"NA" caso não exista ISIN.

Código do instrumento financeiro 2 (Campo 3): Campo que identifica código adicional do instrumento financeiro que integra a carteira sob gestão, sendo preenchido com o Classification of Financial Instruments (CFI), nos termos definidos na Norma ISO 10962.

Descrição do instrumento financeiro (Campo 4): Campo que identifica a designação do instrumento financeiro.

Código do mercado (Campo 5): Campo que identifica a plataforma de negociação onde o instrumento financeiro se encontra admitido à negociação ou no qual será admitido para os instrumentos financeiros em processo de admissão, sendo preenchido com:

O respetivo Market Identifier Code (MIC), nos termos definidos na Norma ISO 10383, para os instrumentos financeiros admitidos, ou em processo de admissão, à negociação em mercado regulamentado, em sistema de negociação multilateral ou em sistema de negociação organizada.

Caso o instrumento se encontre admitido em mais do que uma plataforma de negociação, o campo deve ser preenchido com o MIC Code do mercado onde o mesmo é normalmente transacionado pela entidade responsável pela gestão.

"XXXX", para os instrumentos financeiros não admitidos à negociação.

Tipo de OIC (Campo 6): Campo que é preenchido com:

"S", tratando-se de OICVM estabelecidos ou não em território nacional;

"N", tratando-se de OIC, que não sejam OICVM estabelecidos ou não em território nacional;

"NA", quando não aplicável (para os códigos de categoria (campo 1) que não sejam CC05, CC18 e CC31).

País do emitente (Campo 7): Campo que identifica o país do emitente do instrumento financeiro.

Código do emitente (Campo 8): Campo que identifica o código LEI relativo ao emitente do instrumento financeiro. Caso não seja aplicável, este campo deverá ser preenchido com "NA".

Descrição do emitente (Campo 9): Campo que identifica o nome ou denominação do emitente do instrumento financeiro.

Descrição do ativo subjacente (Campo 10): Campo que identifica a designação do(s) ativo(s) subjacente(s) (qualquer que seja o instrumento financeiro derivado).

Notação de risco da emissão ou do emitente (Campo 11): Campo que é preenchido com:

A notação de risco da emissão do título de dívida, ou na sua inexistência, notação do risco do emitente à data da carteira, atribuído por agências internacionalmente reconhecidas. No caso da existência de duas ou mais notações, corresponde à notação mais baixa.

"NA", no caso de inexistência de notação de risco da emissão ou do emitente.

Tipo de notação de risco (Campo 12): Campo que é preenchido com:

"O", se o campo anterior tiver sido preenchido com notação de risco da emissão;

"E", se o campo anterior tiver sido preenchido com notação de risco do emitente;

"NA", se o campo anterior tiver sido preenchido com "NA".

Grupo (Campo 13): Campo que é preenchido com "S" ou "N", consoante o instrumento financeiro seja ou não:

a) Emitido ou garantido por entidade previstas nas alíneas a) a h) do artigo 147.º do RGOIC;

b) Emitido por organismo de investimento coletivo gerido pela entidade responsável pela gestão do organismo objeto de reporte ou gerido por entidade que com ela se encontre em relação de grupo para efeitos de consolidação de contas, na aceção referida no n.º 13 do artigo 176.º do RGOIC; ou

c) Emitido por entidade em relação de grupo para efeitos de consolidação de contas, na aceção referida no n.º 13 do artigo 176.º do RGOIC, com outro emitente de outro ativo em carteira.

Entidade de grupo (Campo 14): Campo que é preenchido caso o campo "Grupo" ser igual a "S", do seguinte modo:

Estando em causa situação prevista na alínea a) do campo "Grupo", é inserida a abreviatura "SG", "DP" ou "OUT" consoante a entidade que tenha emitido ou garantido o ativo ou passivo esteja relacionada com a entidade responsável pela gestão, com o depositário ou com outra entidade, respetivamente. No caso de a entidade ser enquadrável em mais do que uma opção deverá ser utilizada a abreviatura "SG" em detrimento de "DP" e "OUT" ou "DP" em detrimento de "OUT".

Estando em causa a situação prevista na alínea b) do campo "Grupo", é inserida a abreviatura "OIC".

Estando em causa a situação prevista na alínea c) do campo "Grupo", é inserido o código de identificação do ativo, utilizando para o efeito a abreviatura "G" seguida de um número sequencial (com início em "00001" para o primeiro grupo até "nnnnn" para o grupo "n"), que estabeleça uma relação historicamente inequívoca e constante com o grupo. Esta identificação deverá ser igual para todos os fundos geridos por uma entidade responsável pela gestão.

Código da moeda (Campo 15): Campo que identifica a moeda em que o preço do instrumento financeiro originariamente se encontra expresso, sendo preenchido nos termos da norma ISO 4217.

Quantidade do instrumento financeiro (Campo 16): Campo que identifica a quantidade ou valor nominal do instrumento financeiro em carteira.

Preço do instrumento financeiro (Campo 17): Campo que é preenchido com o valor unitário do ativo em carteira na moeda em que foi adquirido ou em percentagem quando se trate de instrumento representativo de dívida.

Indicação do preço do instrumento financeiro (Campo 18): Campo preenchido com "V", caso o campo anterior tenha sido preenchido com valor, "P", caso tenha sido preenchido em percentagem.

Tipo de preço do instrumento financeiro (Campo 19): Campo que identifica o tipo de preço do instrumento financeiro sendo preenchido com:

"N", caso o preço tenha por base, o preço praticado no mercado em que o instrumento financeiro se encontre admitido à negociação;

"B", caso o preço tenha por base o valor médio das ofertas de compra e venda firmes;

"O", caso o preço tenha por base o valor médio das ofertas de compra e venda definidas através de entidades especializadas;

"V", caso o preço tenha por base o valor médio das ofertas de compra difundidas através de entidades especializadas;

"A", caso o preço tenha por base os modelos de avaliação utilizados e reconhecidos universalmente nos mercados financeiros;

"U", caso o preço tenha por base o último valor da unidade de participação divulgado ao mercado pela respetiva entidade responsável pela gestão.

Data do preço do instrumento financeiro (Campo 20): Campo que identifica a data do preço do instrumento financeiro.

Montante total (Campo 21): Campo que identifica o montante total do instrumento financeiro na carteira, incluindo juros corridos se aplicável, em euros.

Montante total na moeda de referência da carteira (Campo 22): Campo que identifica o montante total do instrumento financeiro na carteira, incluindo juros corridos se aplicável, na moeda de referência da carteira (apenas no caso de ser diferente do euro).

(ver documento original)

TABELA 1

Códigos de categoria dos ativos em carteira nos OICVM, OIAVM e OIAnF

(ver documento original)

Bloco de informação n.º 2: Informação sobre ativos não financeiros da carteira, com os seguintes campos:

Código de categoria (Campo 1): Campo que identifica o código de categoria do ativo, sendo preenchido com o código da tabela 2.

Descrição do ativo (Campo 2): Campo que identifica a designação do ativo.

Grupo (Campo 3): Campo que é preenchido com "S" ou "N", consoante o ativo seja ou não:

a) Emitido ou garantido por entidades previstas nas alíneas a) a h) do artigo 147.º do RGOIC;

b) Emitido por organismo de investimento coletivo gerido pela entidade responsável pela gestão do organismo objeto de reporte ou gerido por entidade que com ela se encontre em relação de grupo para efeitos de consolidação de contas, na aceção referida no n.º 13 do artigo 176.º do RGOIC; ou

c) Emitido por entidade em relação de grupo para efeitos de consolidação de contas, na aceção referida no n.º 13 do artigo 176.º do RGOIC, com outro emitente de outro ativo em carteira.

Entidade de grupo (Campo 4): Campo que é preenchido caso o campo "Grupo" ser igual a "S", do seguinte modo:

Estando em causa situação prevista na alínea a) do campo "Grupo", é inserida a abreviatura "SG", "DP" ou "OUT" consoante a entidade que tenha emitido ou garantido o ativo ou passivo esteja relacionada com a entidade responsável pela gestão, com o depositário ou com outra entidade, respetivamente. No caso de a entidade ser enquadrável em mais do que uma opção deverá ser utilizada a abreviatura "SG" em detrimento de "DP" ou "OUT".

Estando em causa a situação prevista na alínea b) do campo "Grupo", é inserida a abreviatura "OIC", ou

Estando em causa a situação prevista na alínea c) do campo "Grupo", é inserido o código de identificação do ativo, utilizando para o efeito a abreviatura "G" seguida de um número sequencial (com início em "00001" para o primeiro grupo até "nnnnn" para o grupo "n"), que estabeleça uma relação historicamente inequívoca e constante com o grupo. Esta identificação deverá ser igual para todos os fundos geridos por uma entidade responsável pela gestão.

Código da moeda (Campo 5): Campo que identifica a moeda em que o preço do ativo originariamente se encontra expresso, sendo preenchido nos termos da norma ISO 4217.

Quantidade do ativo (Campo 6): Campo que identifica a quantidade do ativo em carteira.

Montante total (Campo 7): Campo que identifica o montante total do ativo na carteira, em euros.

Montante total na moeda de referência da carteira (Campo 8): Campo que identifica o montante total do ativo na carteira, na moeda de referência da carteira (apenas no caso de ser diferente do euro).

(ver documento original)

TABELA 2

Códigos de categoria dos ativos em carteira nos OICVM, OIAVM, OIAnF

(ver documento original)

Bloco de informação n.º 3: Informação sobre outros ativos e passivos da carteira, com os seguintes campos:

Código de categoria (Campo 1): Campo que identifica o código de categoria dos outros ativos e passivos, sendo preenchido com o código da tabela 3.

Descrição do ativo ou passivo (Campo 2): Campo que identifica a designação do ativo ou passivo.

Código da entidade relevante (Campo 3): Campo que identifica a entidade junto da qual a entidade responsável pela gestão contratou os ativos e passivos, sendo preenchido com:

O código LEI, quando aplicável;

"NA", quando não aplicável.

Descrição da entidade relevante (Campo 4): Campo que identifica o nome ou denominação da entidade junto da qual a entidade responsável pela gestão contratou os ativos e passivos, sendo preenchido com:

O nome ou denominação da entidade, quando aplicável;

"NA", quando não aplicável.

Data de emissão (Campo 5): Campo que identifica a data de contratação do ativo ou passivo, se aplicável.

Data de maturidade (Campo 6): Campo que identifica a data na qual o valor ativo ou passivo se vence, se aplicável.

Grupo (Campo 7): Campo que é preenchido com "S" ou "N", consoante o ativo ou o passivo seja ou não:

a) Emitido ou garantido por entidade previstas nas alíneas a) a h) do artigo 147.º do RGOIC;

b) Emitido por entidade em relação de grupo para efeitos de consolidação de contas, na aceção referida no n.º 13 do artigo 176.º do RGOIC, com outro emitente de outro ativo em carteira.

Entidade de grupo (Campo 8): Campo que é preenchido caso o campo "Grupo" ser igual a "S", do seguinte modo:

Estando em causa situação prevista na alínea a) do campo "Grupo", é inserida a abreviatura "SG", "DP" ou "OUT" consoante a entidade que tenha emitido ou garantido o ativo ou passivo esteja relacionada com a entidade responsável pela gestão, com o depositário ou com outra entidade, respetivamente. No caso de a entidade ser enquadrável em mais do que uma opção deverá ser utilizada a abreviatura "SG" em detrimento de "DP" e "OUT" ou "DP" em detrimento de "OUT".

Estando em causa a situação prevista na alínea b) do campo "Grupo", é inserida a abreviatura "OIC", ou

Estando em causa a situação prevista na alínea c) do campo "Grupo", é inserido o código de identificação do ativo, utilizando para o efeito a abreviatura "G" seguida de um número sequencial (com início em "00001" para o primeiro grupo até "nnnnn" para o grupo "n"), que estabeleça uma relação historicamente inequívoca e constante com o grupo. Esta identificação deverá ser igual para todos os fundos geridos por uma entidade responsável pela gestão.

Tipo de outros valores (Campo 9): Campo que identifica no caso de organismos de investimento coletivo em valores mobiliários, de organismos de investimento alternativo em valores mobiliários e de organismo de investimento em ativos não financeiros, sob a forma societária autogerida, sendo preenchido com:

"I", caso respeite a outros valores ativos e passivos relativos à carteira de investimento;

"N", caso respeite a outros valores necessários ao desenvolvimento da atividade do organismo;

Código da moeda (Campo 10): Campo que identifica a moeda em que o ativo ou passivo originariamente se encontra expresso, sendo preenchido nos termos da norma ISO 4217.

Montante total (Campo 11): Campo que identifica o montante total do valor do ativo ou

Montante total na moeda de referência da carteira (Campo 12): Campo que identifica o montante total do ativo ou passivo na carteira, na moeda de referência da carteira (apenas no caso de ser diferente do euro).

(ver documento original)

TABELA 3

Códigos de categoria dos outros ativos e passivos dos OICVM, OIAVM e OIAnF

(ver documento original)

Bloco de informação n.º 4: Informação adicional sobre a carteira, com os seguintes campos:

Código da moeda de referência da carteira (Campo 1): Campo que identifica a moeda de referência da carteira, sendo preenchido nos termos da norma ISO 4217 (apenas no caso de ser diferente do euro).

Valor líquido global (Campo 2): Campo que identifica o valor líquido global, em euros.

N.º Unidades de participação total (Campo 3): Campo que identifica o total de unidades de participação em circulação.

Valor líquido global na moeda de referência da carteira (Campo 4): Campo que identifica o valor líquido global na moeda de referência da carteira (apenas no caso de ser diferente do euro).

Ativo sob gestão (Campo 5): Campo que identifica o ativo sob gestão (AUM), em euros, sendo calculado nos termos definidos no Regulamento Delegado (EU) n.º 231/2013 da Comissão de 19 de dezembro de 2012.

Ativo sob gestão na moeda de referência da carteira (Campo 6): Campo que identifica o ativo sob gestão (AUM), na moeda de referência da carteira (apenas no caso de ser diferente do euro), sendo calculado nos termos definidos no Regulamento Delegado (EU) n.º 231/2013 da Comissão de 19 de dezembro de 2012.

Ativos líquidos (Campo 7): Campo que identifica o valor total de ativos líquidos, em euros; por ativos líquidos entendem-se os previstos no n.º 1 do artigo 416.º do Regulamento (EU) n.º 575/2013, excluindo a condição prevista na alínea d) do n.º 3 do referido artigo e as disponibilidades e aplicações em outras instituições de crédito com prazo residual inferior a 30 dias ou mobilizáveis sem penalização num prazo máximo de 30 dias.

Ativos líquidos na moeda de referência da carteira (Campo 8): Campo que identifica o valor total de ativos líquidos, na moeda de referência da carteira (apenas no caso de ser diferente do euro), por ativos líquidos entendem-se os previstos no n.º 1 do artigo 416.º do Regulamento (EU) n.º 575/2013, excluindo a condição prevista na alínea d) do n.º 3 do referido artigo e as disponibilidades e aplicações em outras instituições de crédito com prazo residual inferior a 30 dias ou mobilizáveis sem penalização num prazo máximo de 30 dias.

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

Código de categoria (Campo 1): Campo que identifica o código de categoria das responsabilidades extrapatrimoniais, sendo preenchido com o código da tabela 4.

Código do instrumento financeiro 1 (Campo 2): Campo que identifica o código do instrumento financeiro que integra a carteira sob gestão, sendo preenchido com:

O International Standard Identification Number (ISIN), nos termos definidos na Norma ISO 6166, sempre que aplicável;

"NA" caso não exista ISIN.

Código do instrumento financeiro 2 (Campo 3): Campo que identifica adicionalmente o código do instrumento financeiro que integra a carteira sob gestão, sendo preenchido com o Classification of Financial Instruments (CFI), nos termos definidos na Norma ISO 10962.

Descrição do instrumento financeiro (Campo 4): Campo que identifica a designação do instrumento financeiro.

Mercado (Campo 5): Campo que identifica a plataforma de negociação onde o instrumento financeiro se encontra admitido à negociação ou no qual será admitido para os instrumentos financeiros em processo de admissão, sendo preenchido com:

O respetivo Market Identifier Code (MIC), nos termos definidos na Norma ISO 10383, para os instrumentos financeiros admitidos à negociação em mercado regulamentado, em sistema de negociação multilateral ou em sistema de negociação organizada.

"XXXX", para os instrumentos financeiros não admitidos à negociação.

Descrição do ativo subjacente (Campo 6): Campo que identifica a designação do(s) ativo(s) subjacente(s).

Data de maturidade (Campo 7): Campo que identifica a data na qual o instrumento financeiro se vence, se aplicável.

Código da moeda (Campo 8): Campo que identifica a moeda em que o instrumento originariamente se encontra expresso, sendo preenchido nos termos da norma ISO 4217.

Quantidade do instrumento financeiro (Campo 9): Campo que identifica a quantidade do instrumento financeiro em carteira. As posições vendedoras deverão ser precedidas de sinal negativo no campo de valor total (com exceção dos derivados cambiais em que o subjacente é a moeda de referência do fundo, nos quais as posições compradoras deverão ser precedidas de sinal negativo no campo de valor total).

Preço do instrumento financeiro (Campo 10): Campo que é preenchido com a valorização do instrumento financeiro.

Tipo de preço do instrumento financeiro (Campo 11): Campo que identifica o tipo de preço sendo preenchido com:

"N", caso o preço tenha por base, o preço praticado no mercado em que o ativo se encontre admitido à negociação;

"B", caso o preço tenha por base o valor médio das ofertas de compra e venda firmes;

"O", caso o preço tenha por base o valor médio das ofertas de compra e venda definidas através de entidades especializadas;

"V", caso o preço tenha por base o valor médio das ofertas de compra difundidas através de entidades especializadas;

"A", caso o preço tenha por base os modelos de avaliação utilizados e reconhecidos universalmente nos mercados financeiros.

Data do preço (Campo 12): Campo que identifica a data do preço utilizado.

Exposição (Campo 13): Campo que identifica a exposição inerente aos instrumentos financeiros derivados, expresso em euros. As posições vendedoras deverão ser precedidas de sinal negativo (com exceção dos derivados cambiais em que o subjacente é a moeda de referência do fundo, nos quais as posições compradoras deverão ser precedidas de sinal negativo no campo de valor total).

Objetivo do derivado (Campo 14): Campo que identifica o objetivo que o instrumento financeiro derivado em carteira pretenda concretizar sendo preenchido com:

''C", caso se destina a cobertura de riscos;

"O", outros.

Montante total (Campo 15): Campo que identifica o montante total da responsabilidade extrapatrimonial incluindo juros decorridos, em euros.

Montante total na moeda de referência da carteira (Campo 16): Campo que identifica o montante total do valor integrante da carteira, na moeda de referência da carteira (apenas no caso de ser diferente do euro).

(ver documento original)

TABELA 4

Códigos de categoria de informação sobre as responsabilidades extrapatrimoniais dos OICVM, OIAVM e OIAnF

(ver documento original)

> Alterado pelo/a Artigo 3.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
