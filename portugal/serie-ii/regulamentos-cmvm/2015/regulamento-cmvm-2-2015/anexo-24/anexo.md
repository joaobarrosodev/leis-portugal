## Anexo 24 — Receção e transmissão de ordens por conta de outrem

O presente Anexo é preenchido nos termos do Regulamento da CMVM n.º 3/2016.

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "RTO" a enviar à CMVM constam do documento "2020_reporte_RTO_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM."

I - Opção de reporte perante inexistência de informação ("reporte nulo")

Na inexistência de informação a enviar para determinado período de referência, o presente ficheiro é enviado à CMVM com a indicação de "NULO" nos elementos ConteudoReporte do cabeçalho e no elemento identificador de reporte nulo do corpo do ficheiro.

Nesta circunstância todos os restantes elementos do corpo do ficheiro não devem ter conteúdo.

II - Opção de reporte com conteúdo

Existindo conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Bloco de informação n.º 1: Informação sobre a atividade de receção e transmissão de ordens por conta de outrem sobre instrumentos financeiros, com os seguintes campos:

Tipo de investidor (Campo 1): Campo que identifica o tipo de investidor que transmitiu a ordem, sendo preenchido com um dos seguintes códigos:

"NP", se for investidor não profissional;

"PR", se for investidor profissional;

"CE", se for contraparte elegível.

Residência do investidor (Campo 2): Campo que identifica a residência do investidor que transmitiu a ordem, sendo preenchido com um dos seguintes códigos:

"R", para investidores residentes em Portugal;

"N", para outros investidores.

Canal de receção da ordem (Campo 3): Campo que identifica o tipo de canal de receção da ordem, sendo preenchido com um dos seguintes códigos:

"I", para ordens recebidas através de sítio da Internet disponibilizado para o efeito;

"E", para ordens recebidas por outros meios eletrónicos de comunicação à distância, nomeadamente terminais que permitam a receção de ordens;

"R", para ordens provenientes de meios de reencaminhamento automático que façam interface com sistemas de outras entidades (order routing);

"T", para ordens recebidas através de telefone, presencialmente nas instalações da entidade ou por fax;

"O", para ordens recebidas através de outros canais.

Tipo de instrumento financeiro (Campo 4): Campo que identifica a tipologia do instrumento financeiro a que se refere a ordem, sendo preenchido com um dos seguintes códigos:

"AC", para ações;

"UP", para unidades de participação em organismos de investimento coletivo não admitidas à negociação;

"EF", para unidades de participação em organismos de investimento coletivo admitidas à negociação (ETF);

"DU", para instrumentos de dívida emitidos pelo Estado ou outros entes públicos e equiparados;

"PC", para papel comercial;

"DI", para outros instrumentos de dívida emitidos por entidades privadas;

"ON", para outros instrumentos financeiros não derivados;

"FT", para contratos de futuros;

"CT" para contratos de forward;

"OC", para contratos de opções de compra;

"OV", para contratos de opções de venda;

"CD", para contratos financeiros por diferenças (CFD);

"SW", para contratos de troca (Swap);

"OD", para outros instrumentos financeiros derivados.

Tipo de subjacente (Campo 5): Campo que identifica a tipologia do subjacente do instrumento financeiro derivado, sendo preenchido com um dos seguintes códigos:

"NA", quando o instrumento financeiro do campo anterior for preenchido com um dos seguintes códigos: "AC", "UP", "EF", "DU", "PC", "DI" ou "ON";

"AC", para ações;

"IN", para índices;

"TJ", para taxas de juro;

"TC", para taxas de câmbio;

"CR", para crédito;

"MC", para mercadorias e licenças de emissão;

"OT", para outros subjacentes não especificados anteriormente.

Tipo de ordem (Campo 6): Campo que identifica o tipo de ordem, sendo preenchido com um dos seguintes códigos:

"C", para ordens de compra;

"V", para ordens de venda.

Montante (Campo 7): Campo que identifica o montante de instrumentos financeiros das ordens executadas, sendo preenchido com:

Montante efetivamente pago ou recebido pela realização da transação, excluindo-se os juros corridos no caso de instrumentos de dívida emitidos pelo Estado, entes públicos ou entidades privadas, quando a tipologia do instrumento financeiro no campo 4 do bloco de informação n.º 1 for preenchido com um dos seguintes códigos: "AC", "UP", "EF", "DU", "PC", "DI" ou "ON";

Montante correspondente ao produto entre o número de contratos negociados, a unidade de negociação dos mesmos e o respetivo preço da transação, quando a tipologia do instrumento financeiro no campo 4 do bloco de informação n.º 1 for preenchido com um dos seguintes códigos: "FT", "CT", "OC", "OV", "CD", "SW" ou "OD".

Local de Execução (Campo 8): Campo que identifica o local onde ocorreu a execução da ordem, sendo preenchido com:

O respetivo Market Identifier Code (MIC), nos termos definidos na Norma ISO 10383, para as ordens executadas em mercado regulamentado, em sistema de negociação multilateral ou em sistema de negociação organizada;

"OEFM", para as ordens executadas fora de plataformas de negociação e em que a entidade, isenta de risco, intermedia o encontro entre a ordem do comprador e a do vendedor.

(ver documento original)

Bloco de informação n.º 2: Informação sobre o detalhe dos instrumentos financeiros objeto da atividade de receção e transmissão de ordens por conta de outrem, com os seguintes campos:

Código do instrumento financeiro (Campo 1): Campo que identifica o código do instrumento financeiro transacionado, sendo preenchido com:

O International Standard Identification Number (ISIN), nos termos definidos na Norma ISO 6166, sempre que aplicável;

Não existindo ISIN, o Classification of Financial Instruments (CFI), nos termos definidos na Norma ISO 10962.

Tipo de código do instrumento financeiro (Campo 2): Campo que identifica o tipo de código do instrumento financeiro transacionado, sendo preenchido com:

"I", quando o código de instrumento financeiro no campo anterior for preenchido com um código ISIN;

"C", quando o código de instrumento financeiro no campo anterior for preenchido com um código CFI.

Designação do instrumento financeiro (Campo 3): Campo que identifica a designação do instrumento financeiro.

Mercado de admissão (Campo 4): Campo que identifica o mercado onde o instrumento financeiro está admitido à negociação, sendo preenchido com:

O respetivo Market Identifier Code (MIC), nos termos definidos na Norma ISO 10383, para as ordens executadas em mercado regulamentado, em sistema de negociação multilateral ou em sistema de negociação organizada;

Deve ser preenchido com o MIC Code do primeiro mercado onde o instrumento financeiro foi admitido à negociação. Caso exista mais do que um mercado nestas circunstâncias, deve ser considerado o mercado mais líquido;

"XXXX", para instrumentos financeiros não admitidos em plataformas de negociação.

Tipo de instrumento financeiro (Campo 5): Campo que identifica a tipologia do instrumento financeiro a que se refere a ordem, sendo preenchido com um dos seguintes códigos:

"AC", para ações;

"UP", para unidades de participação em organismos de investimento coletivo não admitidas à negociação;

"EF", para unidades de participação em organismos de investimento coletivo admitidas à negociação (ETF);

"DU", para instrumentos de dívida emitidos pelo Estado ou outros entes públicos e equiparados;

"PC", para papel comercial;

"DI", para outros instrumentos de dívida emitidos por entidades privadas;

"ON", para outros instrumentos financeiros não derivados;

"FT", para contratos de futuros;

"CT" para contratos de forward;

"OC", para contratos de opções de compra;

"OV", para contratos de opções de venda;

"CD", para contratos financeiros por diferenças (CFD);

"SW", para contratos de troca (Swap);

"OD", para outros instrumentos financeiros derivados.

Tipo de subjacente (Campo 6): Campo que identifica a tipologia do subjacente do instrumento financeiro derivado, sendo preenchido com um dos seguintes códigos:

"NA", quando o instrumento financeiro do campo 5 do bloco de informação n.º 2 for preenchido com um dos seguintes códigos: "AC", "UP", "EF", "DU", "PC", "DI" ou "ON";

"AC", para ações;

"IN", para índices;

"TJ", para taxas de juro;

"TC", para taxas de câmbio;

"CR", para crédito;

"MC", para mercadorias e licenças de emissão;

"OT", para outros subjacentes não especificados anteriormente.

Tipo de ordem (Campo 7): Campo que identifica o tipo de ordem recebida pela entidade, sendo preenchido com um dos seguintes códigos:

"C", para ordens de compra;

"V", para ordens de venda.

Quantidade (Campo 8): Campo identifica a quantidade transacionada de ordens executadas, sendo preenchido com:

Número de unidades, quando a tipologia do instrumento financeiro no campo 5 do bloco de informação n.º 2 for preenchido com um dos seguintes códigos: "AC", "UP", "EF" ou "ON";

Valor nominal, quando a tipologia do instrumento financeiro no campo 5 do bloco de informação n.º 2 for preenchido com um dos seguintes códigos: "DU", "PC", "DI", "SW" ou "ON";

Número de contratos, quando a tipologia do instrumento financeiro no campo 5 do bloco de informação n.º 2 for preenchido com um dos seguintes códigos: "FT", "CT", "OC", "OV", "CD", "SW" ou "OD".

Montante (Campo 9): Campo que identifica o montante de instrumentos financeiros das ordens executadas, sendo preenchido com o:

Montante efetivamente pago ou recebido pela realização da transação, excluindo-se os juros corridos no caso de instrumentos de dívida emitidos pelo Estado, entes públicos ou entidades privadas, quando a tipologia do instrumento financeiro no campo 5 do bloco de informação n.º 2 for preenchido com um dos seguintes códigos: "AC", "UP", "EF", "DU", "PC", "DI" ou "ON".

Montante correspondente ao produto entre o número de contratos negociados, a unidade de negociação dos mesmos e o respetivo preço da transação, quando a tipologia do instrumento financeiro no campo 5 do bloco de informação n.º 2 for preenchido com um dos seguintes códigos: "FT", "CT", "OC", "OV", "CD", "SW" ou "OD".

Local de execução (Campo 10): Campo que identifica o local onde ocorreu a execução da ordem e deve ser preenchido com:

O respetivo Market Identifier Code (MIC), nos termos definidos na Norma ISO 10383, para as ordens executadas em mercado regulamentado, em sistema de negociação multilateral ou em sistema de negociação organizada.

"OEFM", para as ordens executadas fora de plataformas de negociação e em que a entidade, isento de risco, intermedia o encontro entre a ordem do comprador e a do vendedor.

(ver documento original)

> Aditado pelo/a Artigo 3.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
