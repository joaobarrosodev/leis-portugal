## Anexo II — Informação relativa à composição da carteira e aquisição e alienação de elementos patrimoniais dos organismos de investimento em capital de risco (OICR) [fundos de capital de risco (FCR) e sociedades de investimento em capital de risco (SICR)], sociedades gestoras de fundos de capital de risco (SGFCR), sociedades de capital de risco (SCR), sociedades de empreendedorismo social (SES) e fundos de empreendedorismo social (FES).

O presente Anexo é preenchido nos termos do Regulamento da CMVM n.º 3/2016.

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "CRT" a enviar à CMVM constam do documento "2020_reporte_CRT_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM.

Opção de reporte com conteúdo

No conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Bloco de informação n.º 1: Informação sobre a carteira dos organismos de investimento em capital de risco (OICR), das sociedades de capital de risco (SCR), das sociedades gestoras de fundos de capital de risco (SGFCR), sociedades de empreendedorismo social (SES) e fundos de empreendedorismo social (FES), com os seguintes campos:

Código de categoria (Campo 1): Campo de preenchimento obrigatório que identifica o código de categoria do elemento patrimonial, sendo preenchido com o código de categoria da Tabela 1.

Código do elemento (Campo 2): Campo de preenchimento obrigatório que identifica o código do elemento patrimonial, sendo preenchido com:

Para instrumentos financeiros:

O International Standard Identification Number (ISIN), sempre que aplicável;

O Classification of Financial Instruments (CFI), não existindo ISIN;

"NA", para outros elementos patrimoniais que não sejam instrumentos financeiros.

Descrição (Campo 3): Campo de preenchimento obrigatório que identifica a designação do elemento patrimonial.

Mercado de admissão (Campo 4): Campo de preenchimento obrigatório que identifica o mercado onde o elemento patrimonial está admitido à negociação, sendo preenchido com:

Para instrumentos financeiros:

O Market Identifier Code (MIC), para instrumentos financeiros admitidos à negociação em plataformas de negociação (PN);

"XXXX", para instrumentos financeiros não admitidos em PN.

"NA", para outros elementos patrimoniais que não sejam instrumentos financeiros.

Código do emitente (Campo 5): Campo de preenchimento obrigatório que identifica o código da entidade visada pelo investimento em capital de risco, sendo preenchido com:

O Legal Entity Identifier (LEI), sempre que aplicável;

O número de identificação fiscal, não existindo LEI.

Grupo (Campo 6): Campo de preenchimento obrigatório que identifica se o elemento patrimonial é referente à mesma sociedade ou grupo de sociedades, para efeitos de consolidação de contas, de outros elementos patrimoniais da carteira, sendo preenchido com "G" seguido de um número sequencial, com início em "0001" para a primeira sociedade ou grupo de sociedades até "nnnnn" para a n-ésima sociedade ou grupo de sociedades a que o elemento patrimonial é referente.

Data de aquisição (Campo 7): Campo de preenchimento obrigatório que identifica a primeira data de aquisição do elemento patrimonial.

Valor de aquisição (Campo 8): Campo de preenchimento obrigatório que identifica o valor de aquisição à data a que respeita a informação, sendo preenchido com o valor a que o elemento patrimonial foi adquirido e refletindo as posteriores aquisições e alienações.

Fase de investimento (Campo 9): Campo de preenchimento obrigatório que identifica a fase de investimento à primeira entrada no capital da sociedade, sendo preenchido com:

"SSE", para seed capital, start-up ou early stage;

"EXP", para expansão;

"TUR", para turnaround;

"MBO", para management buy-out;

"MBI", para management buy-in;

"OUT", para outra fase de investimento.

Percentagem (Campo 10): Campo de preenchimento obrigatório que identifica a percentagem detida no capital da sociedade a que o elemento patrimonial é referente, sendo preenchido com:

Percentagem detida do capital social da participada, quando o código de categoria do campo 1 do bloco de informação n.º 1 for preenchido com CC01 a CC05 ou CC13;

Percentagem detida do ativo líquido da participada, para os elementos patrimoniais de CC01, CC06 a CC10 ou CC13.

Critério Valorimétrico (Campo 11): Campo de preenchimento obrigatório que identifica o critério valorimétrico utilizado na valorização do elemento patrimonial, sendo preenchido com:

"MER", para instrumentos financeiros admitidos em PN;

"AQU", para valor de aquisição;

"TMR", para transações materialmente relevantes efetuadas nos últimos doze meses face ao momento da avaliação;

"MUL", para múltiplos de sociedades comparáveis;

"DCF", para fluxos de caixa descontados;

"NAV", para net asset value, quando respeite a participações em organismos de investimento coletivo;

"OUT", para outros critérios internacionalmente reconhecidos.

Quantidade (Campo 12): Campo de preenchimento obrigatório que identifica a quantidade do elemento patrimonial, sendo preenchido com:

Número de unidades, quando o código de categoria do campo 1 do bloco de informação n.º 1 for preenchido com CC01 a CC05 ou CC13;

Valor nominal, quando o código de categoria do campo 1 do bloco de informação n.º 1 for preenchido com CC06 a CC10 ou CC13;

Número de contratos, quando o código de categoria do campo 1 do bloco de informação n.º 1 for preenchido com CC11 a CC13.

Código da moeda (Campo 13): Campo de preenchimento obrigatório que identifica o código da moeda em que o elemento patrimonial se encontra denominado.

Valor (Campo 14): Campo de preenchimento obrigatório que identifica o valor em carteira do elemento patrimonial em euros, sendo preenchido com um valor positivo ou negativo, consoante o valor contribua de modo positivo ou negativo para o valor líquido global do OICR ou FES ou para o capital próprio da SCR, SGFCR ou SES.

(ver documento original)

TABELA 1

Códigos de categoria dos elementos patrimoniais

(ver documento original)

Bloco de informação n.º 2: Informação sobre outros ativos e passivos na carteira dos OICR, SCR, SGFCR, SES e FES, com os seguintes campos:

Código de categoria (Campo 1): Campo de preenchimento obrigatório que identifica o código da categoria do ativo ou passivo, sendo preenchido com o código de categoria da Tabela 2.

Descrição (Campo 2): Campo de preenchimento obrigatório que identifica a designação do ativo ou passivo.

Código de moeda (Campo 3): Campo de preenchimento obrigatório que identifica o código de moeda em que o ativo ou passivo se encontra denominado.

Valor (Campo 4): Campo de preenchimento obrigatório que identifica o valor do ativo ou passivo em euros, sendo preenchido com um valor positivo ou negativo, consoante o valor contribua de modo positivo ou negativo para o valor líquido global do OICR ou FES ou para o capital próprio da SCR, SGFCR ou SES.

(ver documento original)

TABELA 2

Códigos de categoria de outros ativos e passivos

(ver documento original)

Bloco de informação n.º 3: Informação sobre os elementos extrapatrimoniais da carteira dos OICR, SCR, SGFCR, SES e FES, com os seguintes campos:

Código de categoria (Campo 1): Campo de preenchimento obrigatório que identifica o código de categoria do elemento extrapatrimonial, sendo preenchido com o código de categoria da Tabela 3.

Código do elemento (Campo 2): Campo de preenchimento obrigatório que identifica o código do elemento extrapatrimonial, sendo preenchido com:

O ISIN, sempre que aplicável;

O CFI, não existindo ISIN.

Descrição (Campo 3): Campo de preenchimento obrigatório que identifica a designação do elemento extrapatrimonial.

Objetivo (Campo 4): Campo de preenchimento obrigatório que identifica a finalidade subjacente à transação do elemento extrapatrimonial, sendo preenchido com:

"E", para beneficiar de diferenças entre o preço de compra e venda;

"H", para cobertura de risco.

Posição (Campo 5): Campo de preenchimento obrigatório que identifica a posição aberta do contrato, sendo preenchido com:

"C", para posições compradoras;

"V", para posições vendedoras.

Quantidade (Campo 6): Campo de preenchimento obrigatório que identifica a quantidade do elemento extrapatrimonial, sendo preenchido com o número de contratos.

Exposição (Campo 7): Campo de preenchimento obrigatório que identifica a exposição inerente ao elemento extrapatrimonial, sendo preenchido com o valor correspondente ao produto entre o número de contratos negociados, a unidade de negociação e o valor de mercado do ativo subjacente.

(ver documento original)

TABELA 3

Códigos de categoria de elementos extrapatrimoniais

(ver documento original)

Bloco de informação n.º 4: Informação adicional sobre a carteira, com os seguintes campos:

Valor líquido global do OICR ou capital próprio da entidade gestora (Campo 1): Campo de preenchimento obrigatório que identifica o valor líquido global dos OICR ou FES ou o valor do capital próprio da SCR, SGFCR ou SES, em euros.

Ativo sob gestão (Campo 2): Campo de preenchimento obrigatório que identifica o ativo sob gestão (AUM) do respetivo OICR ou FES ou o total do ativo sob gestão da SCR, SGFCR ou SES e dos OICR ou FES por si geridos, em euros, sendo calculado nos termos definidos no Regulamento Delegado (UE) n.º 231/2013 da Comissão de 19 de dezembro de 2012.

Ativos líquidos (Campo 4): Campo de preenchimento obrigatório que identifica o valor total de ativos líquidos, em euros; por ativos líquidos entendem-se os previstos no n.º 1 do artigo 416.º do Regulamento (UE) n.º 575/2013, excluindo a condição prevista na alínea d) do n.º 3 do referido artigo, e as disponibilidades e aplicações em outras instituições de crédito com prazo residual inferior a 30 dias ou mobilizáveis sem penalização num prazo máximo de 30 dias

(ver documento original)

Bloco de informação n.º 5: Informação sobre a aquisição e alienação de elementos patrimoniais da carteira, com os seguintes campos:

Tipo de operação (Campo 1): Campo de preenchimento obrigatório que identifica o tipo de operação, sendo preenchido com:

"AQ", para aquisição de elementos patrimoniais;

"AL", para alienação de elementos patrimoniais.

Código de categoria (Campo 2): Campo de preenchimento obrigatório que identifica o código da categoria do elemento patrimonial adquirido ou alienado, sendo preenchido com o código de categoria da Tabela 1.

Descrição (Campo 3): Campo de preenchimento obrigatório que identifica a designação do elemento patrimonial adquirido ou alienado.

Data da operação (Campo 4): Campo de preenchimento obrigatório que identifica a data de aquisição ou da alienação do elemento patrimonial.

Código do emitente (Campo 5): Campo de preenchimento obrigatório que identifica o código da entidade visada pelo elemento patrimonial, sendo preenchido com:

O LEI, sempre que aplicável;

O número de identificação fiscal, não existindo LEI.

Código da contraparte (Campo 6): Campo de preenchimento obrigatório que identifica o código da contraparte que alienou ou adquiriu o elemento patrimonial, sendo preenchido com:

Para operações executadas em plataformas de negociação, o respetivo MIC;

Para operações executadas fora de PN:

O LEI, sempre que aplicável;

O número de identificação fiscal, não existindo LEI.

Designação da contraparte (Campo 7): Campo que identifica a descrição da contraparte que alienou ou adquiriu o elemento patrimonial, sendo de preenchimento obrigatório quando a operação é executada fora de PN.

Jurisdição da contraparte (Campo 8): Campo que identifica o país de residência da contraparte que alienou ou adquiriu o elemento patrimonial, sendo de preenchido obrigatório quando a operação é executada fora de PN.

Valor de aquisição (Campo 9): Campo de preenchimento obrigatório que identifica o valor de aquisição do elemento patrimonial no caso do tipo de operação do campo 1 do bloco de informação n.º 5 ser "AL", sendo preenchido com o valor de aquisição do elemento patrimonial registado na carteira à data de alienação, em euros.

Valor em carteira (Campo 10): Campo de preenchimento obrigatório que identifica o valor do elemento patrimonial no caso do tipo de operação do campo 1 do bloco de informação n.º 5 ser "AL", sendo preenchido com o valor do elemento patrimonial registado na carteira à data de alienação, em euros.

Valor da operação (Campo 11): Campo de preenchimento obrigatório que identifica o valor de aquisição ou alienação do elemento patrimonial, em euros.

(ver documento original)

Bloco de informação n.º 6: Informação sobre o desreconhecimento de elementos patrimoniais da carteira, com os seguintes campos:

Código de categoria (Campo 1): Campo de preenchimento obrigatório que identifica o código do elemento patrimonial desreconhecido, sendo preenchido com o código de categoria da tabela 1.

Descrição (Campo 2): Campo de preenchimento obrigatório que identifica a designação do elemento patrimonial desreconhecido.

Data da operação (Campo 3): Campo de preenchimento obrigatório que identifica a data do desreconhecimento do elemento patrimonial.

Código do emitente (Campo 4): Campo de preenchimento obrigatório que identifica o código da entidade visada pelo elemento patrimonial, sendo preenchido com:

LEI, sempre que aplicável;

O número de identificação fiscal, não existindo LEI.

Valor de aquisição (Campo 5): Campo de preenchimento obrigatório que identifica o valor de aquisição do elemento patrimonial desreconhecido, sendo preenchido com o valor de aquisição à data do desreconhecimento, em euros.

Valor em carteira (Campo 6): Campo de preenchimento obrigatório que identifica o valor em carteira do elemento patrimonial desreconhecido, sendo preenchido com o valor em carteira à data do desreconhecimento, em euros.

(ver documento original)

> Aditado pelo/a Artigo 5.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
