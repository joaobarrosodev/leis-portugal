## Anexo 13 — Informação sobre a atividade de organismos de investimento coletivo

I - Especificidades relativas à atividade dos OICVM, OIAVM e OIAnF

O presente Anexo é preenchido nos termos do Regulamento da CMVM n.º 3/2016.

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "AFM" a enviar à CMVM constam do documento "2020_reporte_AFM_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM.

Opção de reporte com conteúdo

No conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Bloco de informação n.º 1: Informação sobre o número de participantes e unidades de participação, com os seguintes campos:

Tipo de participantes (Campo 1): Campo que identifica o código do tipo de participante:

"NP", se for investidor não profissional;

"PR", se for investidor profissional;

"CE", se for contraparte elegível.

Categoria de unidades de participação (Campo 2): Campo de preenchimento obrigatório que identifica as diferentes categorias de unidades de participação, sendo preenchido com:

"C", seguido de 1 ou 2 carateres, que correspondem à identificação da categoria nos documentos constitutivos;

"NA", sempre que não existam categorias de unidades de participação.

Número de participantes (Campo 3): Campo que identifica o número de participantes para cada registo.

Quantidade de unidades de participação (Campo 4): Campo que identifica o número de unidades de participação detidas.

(ver documento original)

Bloco de informação n.º 2: Informação sobre a comercialização de unidades de participação, com os seguintes campos:

Tipo de operação (Campo 1): Campo que identifica o código de operação:

"S", subscrição de OIC aberto;

"R", resgate de OIC aberto;

"SI", subscrição inicial OIC fechado;

"A", aumento de capital OIC fechado;

"RC", redução de capital OIC fechado;

"RF", reembolso total ou parcial de capital OIC fechado.

Tipo de participante (Campo 2): Campo que identifica o código do tipo de participante:

"NP", se for investidor não profissional;

"PR", se for investidor profissional;

"CE", se for contraparte elegível.

Categoria de unidades de participação (Campo 3): Campo de preenchimento obrigatório que identifica as diferentes categorias de unidades de participação, sendo preenchido com:

"C", seguido de 1 ou 2 carateres, que correspondem à identificação da categoria nos documentos constitutivos;

"NA", sempre que não existam categorias de unidades de participação.

Valor da operação (Campo 4): Campo que identifica o valor de cada operação, em euros, excluindo os encargos de transação.

Número de participantes (Campo 5): Campo que identifica o número de participantes associado a cada tipo de operação.

Quantidade de unidades de participação (Campo 6): Campo que identifica o número de unidades de participação associado a cada tipo de operação.

(ver documento original)

Bloco de informação n.º 3: Informação sobre as transações de ativos, com os seguintes campos:

Local de Execução (Campo 1): Campo que identifica o local onde foi efetuada a transação, sendo preenchido com:

O respetivo Market Identifier Code (MIC), nos termos definidos na Norma ISO 10383, para as transações executadas em mercado regulamentado, em sistema de negociação multilateral ou em sistema de negociação organizada;

"XXXX", para as transações executadas fora de plataformas de negociação.

Código do ativo (Campo 2): Campo que identifica o código do ativo:

"AC", Ações;

"CD", Contracts for Diference;

"CF", Contratos de futuro;

"CO", Contratos de opções;

"CS", Credit Default Swaps;

"DP", Dívida pública;

"DR", Direitos;

"FP", Fundos públicos e equiparados;

"FW", Forwards;

"OD", Obrigações diversas;

"SW", Swaps;

"TP", Títulos de participação;

"UH", Unidades de participação de organismos de investimento coletivo em valores mobiliários;

"UN", Unidades de participação de organismos de investimento alternativo excluindo os organismos de investimento imobiliário;

"WA", Warrants autónomos;

"PC", Papel comercial

"EF", Exchange Traded Fund;

"ON", para outros instrumentos financeiros;

"AnF", Ativos Não Financeiros;

"Imo", Imóveis;

"POII", Participações em organismos de investimento imobiliário;

"ASI", Ações emitidas por sociedades imobiliárias;

"OT", para outros ativos.

Tipo de operação (Campo 3): Campo que identifica o tipo de operação, sendo preenchido com um dos seguintes códigos:

"C", para aquisições, incluindo subscrições de OIC;

"V", para alienações, incluindo resgates de OIC.

Valor da transação (Campo 4): Campo que identifica o valor da transação em euros excluindo os custos associados à mesma.

Encargos da transação (Campo 5): Campo que identifica o valor dos encargos da transação em euros.

(ver documento original)

II - Especificidades relativas à atividade dos organismos de investimento imobiliário

O presente Anexo é preenchido nos termos do Regulamento da CMVM n.º 3/2016.

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "AFI" a enviar à CMVM constam do documento "2020_reporte_AFI_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM.

Opção de reporte com conteúdo

No conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Bloco de informação n.º 1: Informação sobre o número de participantes e unidades de participação, com os seguintes campos:

Tipo de participante (Campo 1): Campo que identifica o código do tipo de participante, sendo preenchido com:

"NP", se for investidor não profissional;

"PR", se for investidor profissional;

"CE", se for contraparte elegível.

Categoria de unidades de participação (Campo 2): Campo de preenchimento obrigatório que identifica as diferentes categorias de unidades de participação, sendo preenchido com:

"C", seguido de 1 ou 2 carateres, que correspondem à identificação da categoria nos documentos constitutivos;

"NA", sempre que não existam categorias de unidades de participação.

Número de participantes (Campo 3): Campo que identifica o número de participantes relativo a cada tipo de participante.

Quantidade de unidades de participação (Campo 4): Campo que identifica o número de unidades de participação detidas.

(ver documento original)

Bloco de informação n.º 2: Informação sobre a comercialização de unidades de participação, com os seguintes campos:

Tipo de operação (Campo 1): Campo que identifica o código do tipo de operação, sendo preenchido com:

"S", Subscrições de OII Abertos;

"R", Resgates de OII Abertos;

"SI", Subscrição Inicial de OII Fechado;

"A", Aumento de Capital de OII Fechado;

"RC", Redução de Capital de OII Fechado;

"RF", Reembolso Total ou Parcial de OII Fechado.

Tipo de participante (Campo 2): Campo que identifica o código do tipo de participante:

"NP", se for investidor não profissional;

"PR", se for investidor profissional;

"CE", se for contraparte elegível.

Categoria de unidades de participação (Campo 3): Campo de preenchimento obrigatório que identifica as diferentes categorias de unidades de participação, sendo preenchido com:

"C", seguido de 1 ou 2 carateres, que correspondem à identificação da categoria nos documentos constitutivos;

"NA", sempre que não existam categorias de unidades de participação.

Valor da operação (Campo 4): Campo que identifica o valor de cada operação, em euros, excluindo os encargos de transação.

Número de participantes (Campo 5): Campo que identifica o número de participantes associado a cada tipo de operação.

Quantidade de unidades de participação (Campo 6): Campo que identifica o número de unidades de participação associado a cada tipo de operação.

(ver documento original)

Bloco de informação n.º 3: Informação sobre os imóveis arrendados a entidades que representem 20 % ou mais do ativo total, com os seguintes campos:

País do arrendatário (Campo 1) - Campo que identifica o país de residência do arrendatário.

Código do arrendatário (Campo 2) - Campo que identifica o código da entidade arrendatária sendo preenchido com:

Código LEI da entidade arrendatária;

Na ausência do código LEI, este campo é preenchido com o respetivo número de identificação fiscal.

Descrição do arrendatário (Campo 3) - Campo que identifica o nome ou a denominação do arrendatário sem utilização de abreviaturas.

País do ativo imobiliário (Campo 4) - Campo que identifica o país onde está localizado o imóvel arrendado.

Código do ativo imobiliário (Campo 5) - Campo que identifica o imóvel em função do país, sendo preenchido com:

Código que corresponde a sua estrutura matricial quando o país do imóvel é Portugal. Este código tem por base a estrutura XXXXXX.T.YYYYYY.ZZZZZZZZ.AAA sendo que, "XXXXXX" identifica o código da freguesia, "T" identifica o tipo de prédio ("U" para prédio urbano, "R" para prédio rústico e "O" para prédio omisso), "ZZZZZZZZ" identifica a fração ou secção de cada prédio (não podendo ser identificada mais do que uma fração ou secção, mesmo que respeitem ao mesmo artigo matricial) e "AAA" (exclusivamente para prédios rústicos, caso os elementos referentes a árvore/colónia façam parte da identificação matricial);

Código de registo que corresponde ao número de registo de imóvel cuja localização seja em país diferente de Portugal.

Descrição do ativo imobiliário (Campo 6) - Campo que identifica a natureza e a denominação do imóvel de acordo com o disposto no n.º 4 do artigo 78.º do Regulamento da CMVM n.º 2/2015.

Valor do ativo imobiliário (Campo 7) - Campo preenchido com o valor do imóvel em euros.

(ver documento original)

Bloco de informação n.º 4: Informação sobre as transações de ativos imobiliários (imóveis, direitos ou participações em sociedades imobiliárias) adquiridos ou vendidos no mês, com os seguintes campos:

Tipo de transação (Campo 1) - Campo que informa sobre o tipo de transação, sendo preenchido com

"C", Compra;

"V", Venda;

"PA", Permuta Adquirido;

"PC", Permuta Cedido.

País do ativo imobiliário (Campo 2) - Campo que informa sobre o país onde está localizado o ativo imobiliário no qual o OII detém a participação.

Código do ativo imobiliário (Campo 3) - Campo que identifica o imóvel, sendo preenchido com:

Código que corresponde a sua estrutura matricial quando o país do imóvel é Portugal. Este código tem por base a estrutura XXXXXX.T.YYYYYY.ZZZZZZZZ.AAA sendo que, "XXXXXX" identifica o código da freguesia, "T" identifica o tipo de prédio ("U" para prédio urbano, "R" para prédio rústico e "O" para prédio omisso), "ZZZZZZZZ" identifica a fração ou secção de cada prédio (não podendo ser identificada mais do que uma fração ou secção, mesmo que respeitem ao mesmo artigo matricial) e "AAA" (exclusivamente para prédios rústicos, caso os elementos referentes a árvore/colónia façam parte da identificação matricial);

Código de registo que corresponde ao número de registo de imóvel cuja localização seja em país diferente de Portugal.

Código LEI da Sociedade Imobiliária. Na ausência do código LEI, é preenchido com o respetivo número de identificação fiscal.

Descrição do ativo imobiliário (Campo 4) - Campo que identifica a natureza e a denominação do ativo imobiliário, sendo preenchido com:

Natureza e denominação no caso de imóvel ou direito, nos termos do disposto no n.º 4 do artigo 78.º do Regulamento da CMVM n.º 2/2015;

Denominação social da sociedade imobiliária, sem utilização de abreviaturas.

País da contraparte (Campo 5) - Campo que identifica o país de residência da contraparte da transação.

Código da contraparte (Campo 6) - Campo que identifica a contraparte na transação, sendo preenchido com:

Código LEI da entidade contraparte;

Número de identificação fiscal, não existindo código LEI.

Descrição da contraparte (Campo 7) - Campo preenchido com o nome ou denominação da contraparte, sem utilização de abreviaturas.

Tipo de contraparte (Campo 8) - Campo que identifica a relação da contraparte com a entidade responsável pela gestão, sendo preenchido com:

"SG", Contraparte é parte relacionada com a entidade responsável pela gestão;

"DP", Entidade participante é parte relacionada com o depositário;

"OUT", Entidade participante é parte relacionada com outra entidade prevista no artigo 147.º do RGOIC;

"OIC" Entidade participante corresponde a organismo de investimento coletivo objeto de reporte ou gerido por entidade que com ela se encontre em relação de grupo para efeitos de consolidação de contas, na aceção referida no n.º 13 do artigo 176.º do RGOIC;

"NA", caso a entidade participante não corresponda a nenhuma das entidades previstas no artigo 147.º do RGOIC.

Valor de avaliação 1 (Campo 9) - Campo que identifica o valor de uma das avaliações previstas na alínea b) do n.º 1 do artigo 144.º do RGOIC.

Data I (Campo 10) - Campo preenchido com a data da avaliação I.

Avaliador I (Campo 11) - Campo que identifica o avaliador I do ativo imobiliário e é preenchido com o respetivo n.º de perito responsável pela avaliação I.

Valor de avaliação II (Campo 12) - Campo que identifica o valor de uma das avaliações previstas na alínea b) do n.º 1 do artigo 144.º do RGOIC.

Data II (Campo 13) - Campo preenchido com a data da avaliação II.

Avaliador II (Campo 14) - Campo que identifica o avaliador II do ativo imobiliário e é preenchido com o respetivo n.º de perito responsável pela avaliação II.

Data do contrato promessa de compra e venda (Campo 15) - Campo que, caso exista, identifica a data relativa à celebração do contrato de promessa de compra e venda.

Data da transação (Campo 16) - Campo que identifica a data de transação do ativo imobiliário.

Valor da transação (Campo 17) - Campo preenchido com o valor da transação em euros.

Meio de pagamento (Campo 18) - Campo que identifica o meio de pagamento da transação sendo preenchido com:

"ESP", pagamento efetuado em espécie;

"NUM", pagamento efetuado em numerário;

"CHQ", pagamento em cheque;

"TRB", pagamento efetuado através de transferência bancária.

(ver documento original)

Bloco de informação n.º 5: Informação sobre os imóveis arrendados no mês, com os seguintes campos:

País do arrendatário (Campo 1) - Campo que identifica o país de residência do arrendatário.

Código do arrendatário (Campo 2) - Campo que identifica a entidade arrendatária e é preenchido com:

Código LEI da entidade arrendatária;

N.º de identificação fiscal, na ausência de código LEI.

Descrição do arrendatário (Campo 3) - Campo preenchido com o nome ou a denominação do arrendatário, sem utilização de abreviaturas.

País do ativo imobiliário (Campo 4) - Campo que identifica o país onde está localizado o imóvel.

Código do ativo imobiliário (Campo 5) - Campo que identifica o imóvel, sendo preenchido com:

Código que corresponde a sua estrutura matricial quando o país do imóvel é Portugal. Este código tem por base a estrutura XXXXXX.T.YYYYYY.ZZZZZZZZ.AAA sendo que, "XXXXXX" identifica o código da freguesia, "T" identifica o tipo de prédio ("U" para prédio urbano, "R" para prédio rústico e "O" para prédio omisso), "ZZZZZZZZ" identifica a fração ou secção de cada prédio (não podendo ser identificada mais do que uma fração ou secção mesmo que respeitem ao mesmo artigo matricial) e "AAA" (exclusivamente para prédios rústicos, caso os elementos referentes a árvore/colónia façam parte da identificação matricial);

Código de registo que corresponde ao número de registo de imóvel cuja localização seja em país diferente de Portugal.

Descrição do ativo imobiliário (Campo 6) - Campo preenchido com a natureza e a denominação do imóvel de acordo com o disposto no n.º 4 do artigo 78.º do Regulamento da CMVM n.º 02/2015.

Contrato de arrendamento (Campo 7) - Campo que identifica se os contratos de arrendamento são novos ou se apenas foram alterados, sendo a data de aquisição sendo considerada como data de arrendamento e sendo preenchido com:

"N" - Novo contrato de arrendamento;

"A" - Alteração de contrato de arrendamento já existente.

Data do arrendamento (Campo 8) - Campo que identifica a data de celebração ou de alteração do contrato de arrendamento vigente (data de aquisição considerada como a data de arrendamento.

Data de vencimento do contrato (Campo 9) - Campo que identifica a data de vencimento do contrato de arrendamento.

Valor da renda (Campo 10) - Campo preenchido com o valor da renda mensal contratada em euros.

Tipo de Opção (Campo 11) - Campo que regista a existência de uma opção sobre o imóvel pelo arrendatário ou OII, sendo preenchido com:

"C", opção de compra do imóvel pelo arrendatário;

"V", opção de venda do imóvel pelo OII.

Preço de exercício da opção (Campo 12) - Campo preenchido com o preço de exercício da opção em euros. É preenchido com "NA" quando não é determinável.

(ver documento original)

Bloco de informação n.º 6: Informação sobre as rendas e os valores de venda em mora, com os seguintes campos:

País do ativo imobiliário (Campo 1) - Campo que informa sobre o país onde está localizado o ativo imobiliário no qual o OII detém a participação.

Código do ativo imobiliário (Campo 2) - Campo que identifica o imóvel, sendo preenchido com:

Código que corresponde a sua estrutura matricial quando o país do imóvel é Portugal. Este código tem por base a estrutura XXXXXX.T.YYYYYY.ZZZZZZZZ.AAA sendo que, "XXXXXX" identifica o código da freguesia, "T" identifica o tipo de prédio ("U" para prédio urbano, "R" para prédio rústico e "O" para prédio omisso), "ZZZZZZZZ" identifica a fração ou secção de cada prédio (não podendo ser identificada mais do que uma fração ou secção mesmo que respeitem ao mesmo artigo matricial) e "AAA" (exclusivamente para prédios rústicos, caso os elementos referentes a árvore/colónia façam parte da identificação matricial);

Código de registo que corresponde ao número de registo de imóvel cuja localização seja em país diferente de Portugal.

Descrição do ativo imobiliário (Campo 3) - Campo preenchido com a natureza e a denominação do imóvel de acordo com o disposto no n.º 4 do artigo 78.º do Regulamento da CMVM n.º 02/2015.

Tipo de valor em dívida (Campo 4) - Campo que identifica o código de tipo de valor em divida sendo preenchido com:

"R", para um valor de dívida decorrente de renda;

"V", para um valor de dívida decorrente de venda.

País do devedor (Campo 5) - Campo preenchido com a identificação do país de residência do devedor.

Código do devedor (Campo 6) - Campo que identifica a entidade devedora, sendo preenchido com:

Código LEI da entidade contraparte;

Número de identificação fiscal, não existindo código LEI.

Descrição do devedor (Campo 7) - Campo preenchido com a natureza e a denominação do devedor, sem utilização de abreviaturas.

Valor em dívida (Campo 8) - Campo preenchido com o valor em dívida em euros.

Data de mora (Campo 9) - Campo preenchido com a data a partir da qual se gerou a situação de mora.

(ver documento original)

Bloco de informação n.º 7: Informação sobre os imóveis objeto de benfeitorias no mês, com os seguintes campos:

País do ativo imobiliário (Campo 1) - Campo que informa sobre o país onde está localizado o ativo imobiliário no qual o OII detém a participação.

Código do ativo imobiliário (Campo 2) - Campo que identifica o imóvel, sendo preenchido com:

Código que corresponde a sua estrutura matricial quando o país do imóvel é Portugal. Este código tem por base a estrutura XXXXXX.T.YYYYYY.ZZZZZZZZ.AAA sendo que, "XXXXXX" identifica o código da freguesia, "T" identifica o tipo de prédio ("U" para prédio urbano, "R" para prédio rústico e "O" para prédio omisso), "ZZZZZZZZ" identifica a fração ou secção de cada prédio (não podendo ser identificada mais do que uma fração ou secção mesmo que respeitem ao mesmo artigo matricial) e "AAA" (exclusivamente para prédios rústicos, caso os elementos referentes a árvore/colónia façam parte da identificação matricial);

Código de registo que corresponde ao número de registo de imóvel cuja localização seja em país diferente de Portugal.

Descrição do ativo imobiliário (Campo 3) - Campo preenchido com a natureza e a denominação do imóvel de acordo com o disposto no n.º 4 do artigo 78.º do Regulamento da CMVM n.º 02/2015.

Valor da benfeitoria (Campo 4) - Campo preenchido com o valor da benfeitoria reconhecido no mês (montante incorporado no valor de aquisição do imóvel refletido na correspondente subconta das rubricas 31 - Terrenos ou 32 - Construções do Plano de Contas dos OII.

(ver documento original)

Bloco de informação n.º 8: Informação sobre a constituição de depósitos (empréstimos) bancários no mês, com os seguintes campos:

País da instituição de crédito (Campo 1) - Campo que informa sobre o país onde está localizada a instituição de crédito onde o OII contratou o depósito (empréstimo).

Código da instituição de crédito (Campo 2) - Campo que identifica a instituição de crédito, sendo preenchido com:

Código LEI da entidade contraparte;

Número de identificação fiscal, não existindo código LEI.

Descrição da instituição de crédito (Campo 3) - Campo preenchido com a denominação da instituição de crédito onde foi constituído o depósito (empréstimo), de acordo com o disposto no n.º 4 do artigo 78.º do Regulamento da CMVM n.º 02/2015.

Tipo de depósito (Campo 4) - Campo que identifica o código de tipo de depósito (empréstimo), sendo preenchido com

"O", para um depósito à ordem;

"P", para um depósito a prazo;

"E", para um empréstimo;

"D", para um descoberto.

Data de constituição (Campo 5) - Campo preenchido com a data de constituição do depósito (empréstimo).

Data de vencimento (Campo 6) - Campo preenchido com a data de vencimento do depósito (empréstimo).

Código da moeda (Campo 7) - Campo preenchido com a moeda do depósito (empréstimo).

Valor do depósito (Campo 8) - Campo preenchido com o valor do depósito (empréstimo) em euros.

Valor da taxa de juro (Campo 9) - Campo preenchido com a percentagem da taxa de juro do depósito (empréstimo).

(ver documento original)

Bloco de informação n.º 9: Informação sobre os contratos de promessa de compra e de venda em vigor, com os seguintes campos:

Tipo de transação (Campo 1) - Campo que informa sobre o tipo de transação, sendo preenchido com:

"C", Compra;

"V", Venda;

"PA", Permuta Adquirido;

"PC", Permuta Cedido.

País do ativo imobiliário (Campo 2) - Campo que informa sobre o país onde está localizado o ativo imobiliário no qual o OII detém a participação.

Código do ativo imobiliário (Campo 3) - Campo que identifica o imóvel, sendo preenchido com:

Código que corresponde a sua estrutura matricial quando o país do imóvel é Portugal. Este código tem por base a estrutura XXXXXX.T.YYYYYY.ZZZZZZZZ.AAA sendo que, "XXXXXX" identifica o código da freguesia, "T" identifica o tipo de prédio ("U" para prédio urbano, "R" para prédio rústico e "O" para prédio omisso), "ZZZZZZZZ" identifica a fração ou secção de cada prédio (não podendo ser identificada mais do que uma fração ou secção, mesmo que respeitem ao mesmo artigo matricial) e "AAA" (exclusivamente para prédios rústicos, caso os elementos referentes a árvore/colónia façam parte da identificação matricial);

Código de registo que corresponde ao número de registo de imóvel cuja localização seja em país diferente de Portugal.

Descrição do ativo imobiliário (Campo 4) - Campo que identifica a natureza e a denominação do ativo imobiliário, sendo preenchido com:

Natureza e denominação no caso de imóvel ou direito, nos termos do disposto no n.º 4 do artigo 78.º do Regulamento da CMVM n.º 2/2015;

Denominação social da sociedade imobiliária, sem utilização de abreviaturas.

País da contraparte (Campo 5) - Campo que identifica o país de residência da contraparte da transação.

Código da contraparte (Campo 6) - Campo que identifica a contraparte na transação, sendo preenchido com:

Código LEI da entidade contraparte;

Número de identificação fiscal, não existindo código LEI.

Descrição da contraparte (Campo 7) - Campo preenchido com o nome ou denominação da contraparte, sem utilização de abreviaturas.

Tipo de contraparte (Campo 8) - Campo que identifica a relação da contraparte com a entidade responsável pela gestão, sendo preenchido com:

"SG", Contraparte é parte relacionada com a entidade responsável pela gestão;

"DP", Entidade participante é parte relacionada com o depositário;

"OUT", Entidade participante é parte relacionada com outra entidade prevista no artigo 147.º do RGOIC;

"OIC" Entidade participante corresponde a organismo de investimento coletivo objeto de reporte ou gerido por entidade que com ela se encontre em relação de grupo para efeitos de consolidação de contas, na aceção referida no n.º 13 do artigo 176.º do RGOIC;

"NA", caso a entidade participante não corresponda a nenhuma das entidades previstas no artigo 147.º do RGOIC.

Valor de avaliação 1 (Campo 9) - Campo que identifica o valor de uma das avaliações previstas na alínea b) do n.º 1 do artigo 144.º do RGOIC.

Data I (Campo 10) - Campo preenchido com a data da avaliação I.

Avaliador I (Campo 11) - Campo que identifica o avaliador I do ativo imobiliário e é preenchido com o respetivo n.º de perito responsável pela avaliação I.

Valor de avaliação II (Campo 12) - Campo que identifica o valor de uma das avaliações previstas na alínea b) do n.º 1 do artigo 144.º do RGOIC.

Data II (Campo 13) - Campo preenchido com a data da avaliação II.

Avaliador II (Campo 14) - Campo que identifica o avaliador II do ativo imobiliário e é preenchido com o respetivo n.º de perito responsável pela avaliação II.

Data do contrato promessa de compra e venda (Campo 15) - Campo que identifica a data de celebração do contrato de promessa de compra e venda.

Data prevista para celebração da escritura (Campo 16) - Campo preenchido com a última data em que, nos termos contratuais, a escritura pode ocorrer.

Valor adiantado (Campo 17) - Campo preenchido com o valor pago ou recebido, até à data, em euros.

Valor prometido (Campo 18) - Campo preenchido com o valor acordado transacionar em euros.

(ver documento original)

> Alterado pelo/a Artigo 3.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
