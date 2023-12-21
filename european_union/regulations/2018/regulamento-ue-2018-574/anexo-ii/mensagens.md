#### MENSAGENS

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 1–1 |
|  | EO_Name1 | Denominação social do operador económico | Text | S | M |  |
|  | EO_Name2 | Nome alternativo ou abreviado do operador económico | Text | S | O |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | EO_street | Nome da rua e número de porta do operador económico (ou número da estrada e quilómetro) | Text | S | M |  |
|  | EO_municipality | Município do operador económico (cidade, vila ou aldeia) | Text | S | M |  |
|  | EO_postcode | Código postal do operador económico | Text | S | M | «n/a» é um valor permitido se não tiver sido atribuído um código postal |
|  | EO_A_info | Informações adicionais relativas ao endereço do operador económico (p. ex., localização no centro comercial ou na zona industrial) | Text | S | O |  |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | EO_CountryReg | País de registo do operador económico | Country | S | M |  |
|  | EO_Email | Endereço de correio eletrónico do operador económico utilizado para informar sobre o processo de registo, incluindo as alterações posteriores e demais correspondência necessária | Text | S | M |  |
|  | VAT_R | Indicação do estado de registo para efeitos de IVA | Boolean | S | M | 0 – sem registo para efeitos de IVA 1 – existe um número de IVA |
|  | VAT_N | Número de IVA do operador económico | Text | S | M, se VAT_R = 1 |  |
|  | TAX_N | Número de identificação fiscal do operador económico | Text | S | M, se VAT_R = 0 |  |
|  | EO_ExciseNumber1 | Indicação sobre se o operador económico dispõe de um número de imposto especial de consumo emitido pela autoridade competente para efeitos de identificação de pessoas/instalações | Boolean | S | M | 0 – sem número SEED 1 – existe um número SEED |
|  | EO_ExciseNumber2 | Número de imposto especial de consumo do operador económico emitido pela autoridade competente para efeitos de identificação de pessoas/instalações | SEED | S | M, se EO_ExciseNumber1 = 1 |  |
|  | OtherEOID_R | Indicação sobre se foi atribuído um identificador ao operador económico por outro emitente de ID | Boolean | S | M | 0 = não 1 – sim |
|  | OtherEOID_N | Códigos identificadores do operador económico atribuídos por outros emitentes de ID | EOID | M | M, se OtherEOID_R = 1 |  |
|  | Reg_3RD | Indicação sobre se o registo é efetuado em nome de um operador de estabelecimento retalhista que não está envolvido de outro modo no comércio de tabaco | Boolean | S | M | 0 = não 1 – sim |
|  | Reg_EOID | Identificador do operador económico que atua em nome de um operador de estabelecimento retalhista que não está envolvido de outro modo no comércio de tabaco | EOID | S | M, se Reg_3RD = 1 |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 1–2 |
|  | EO_ID | Código identificador do operador económico | EOID | S | M |  |
|  | EO_CODE | Código de confirmação do operador económico fornecido em resposta ao registo do operador económico | Text | S | M |  |
|  | EO_Name1 | Denominação social do operador económico | Text | S | M |  |
|  | EO_Name2 | Nome alternativo ou abreviado do operador económico | Text | S | O |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | EO_street | Nome da rua e número de porta do operador económico (ou número da estrada e quilómetro) | Text | S | M |  |
|  | EO_municipality | Município do operador económico (cidade, vila ou aldeia) | Text | S | M |  |
|  | EO_postcode | Código postal do operador económico | Text | S | M | «n/a» é um valor permitido se não tiver sido atribuído um código postal |
|  | EO_A_info | Informações adicionais relativas ao endereço do operador económico (p. ex., localização no centro comercial ou na zona industrial) | Text | S | O |  |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | EO_CountryReg | País de registo do operador económico | Country | S | M |  |
|  | EO_Email | Endereço de correio eletrónico do operador económico utilizado para informar sobre o processo de registo, incluindo alterações posteriores | Text | S | M |  |
|  | VAT_R | Indicação do estado de registo para efeitos de IVA | Boolean | S | M | 0 – sem registo para efeitos de IVA 1 – existe um número de IVA |
|  | VAT_N | Número de IVA do operador económico | Text | S | M, se VAT_R = 1 |  |
|  | TAX_N | Número de identificação fiscal do operador económico | Text | S | M, se VAT_R = 0 |  |
|  | EO_ExciseNumber1 | Indicação sobre se o operador económico dispõe de um número de imposto especial de consumo emitido pela autoridade competente para efeitos de identificação de pessoas/instalações | Boolean | S | M | 0 – sem número SEED 1 – existe um número SEED |
|  | EO_ExciseNumber2 | Número de imposto especial de consumo do operador económico emitido pela autoridade competente para efeitos de identificação de pessoas/instalações | SEED | S | M, se EO_ExciseNumber1 = 1 |  |
|  | OtherEOID_R | Indicação sobre se foi atribuído um identificador ao operador económico por outro emitente de ID | Boolean | S | M | 0 = não 1 – sim |
|  | OtherEOID_N | Códigos identificadores do operador económico atribuídos por outros emitentes de ID | EOID | M | M, se OtherEOID_R = 1 |  |
|  | Reg_3RD | Indicação sobre se o registo é efetuado em nome do operador de um estabelecimento retalhista que não está envolvido de outro modo no comércio de tabaco | Boolean | S | M | 0 = não 1 – sim |
|  | Reg_EOID | Identificador do operador económico que atua em nome do operador de um estabelecimento retalhista que não está envolvido de outro modo no comércio de tabaco | EOID | S | M, se Reg_3RD = 1 |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 1-3 |
|  | EO_ID | Código identificador do operador económico | EOID | S | M |  |
|  | EO_CODE | Código de confirmação do operador económico fornecido em resposta ao registo do operador económico | Text | S | M |  |
|  | Reg_3RD | Indicação sobre se o registo é efetuado em nome do operador de um estabelecimento retalhista que não está envolvido de outro modo no comércio de tabaco | Boolean | S | M | 0 = não 1 – sim |
|  | Reg_EOID | Identificador do operador económico que atua em nome do operador de um estabelecimento retalhista que não está envolvido de outro modo no comércio de tabaco | EOID | S | M, se Reg_3RD = 1 |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 1-4 |
|  | EO_ID | Código identificador do operador económico | EOID | S | M |  |
|  | EO_CODE | Código de confirmação do operador económico fornecido em resposta ao registo do operador económico | Text | S | M |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | F_street | Nome da rua e número de porta da instalação (ou número da estrada e quilómetro) | Text | S | M |  |
|  | F_municipality | Município da instalação (cidade, vila ou aldeia) | Text | S | M |  |
|  | F_postcode | Código postal da instalação | Text | S | M | «n/a» é um valor permitido se não tiver sido atribuído um código postal |
|  | F_A_info | Informações adicionais relativas ao endereço da instalação (p. ex., localização no centro comercial ou na zona industrial) | Text | S | O |  |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | F_Country | País da instalação | Country | S | M |  |
|  | F_Type | Tipo de instalação | Integer | S | M | 1 – instalação de fabrico com armazém 2 – armazém autónomo 3 – estabelecimento retalhista 4 – outro |
|  | F_Type_Other | Descrição do outro tipo de instalação | Text | S | M, se F_Type = 4 |  |
|  | F_Status | Indicação sobre se uma parte da instalação tem estatuto de entreposto fiscal (para efeitos de imposto especial de consumo) | Boolean | S | M | 0 = não 1 – sim |
|  | F_ExciseNumber1 | Indicação sobre se a instalação dispõe de um número de imposto especial de consumo emitido pela autoridade competente para efeitos de identificação de pessoas/instalações | Boolean | S | M | 0 – sem número SEED 1 – existe um número SEED |
|  | F_ExciseNumber2 | Número de imposto especial de consumo da instalação emitido pela autoridade competente para efeitos de identificação de pessoas/instalações | SEED | S | M, se F_ExciseNumber1 = 1 |  |
|  | OtherFID_R | Indicação sobre se foi atribuído um identificador à instalação por outro emitente de ID | Boolean | S | M | 0 = não 1 – sim (apenas possível para instalações não-UE) |
|  | OtherFID_N | Códigos identificadores da instalação atribuídos por outros emitentes de ID | FID | M | M, se OtherFID_R = 1 |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | PrevFID_B | Indicação sobre se a instalação foi adquirida a outro operador e já tinha um código identificador da instalação | Boolean | S | M | 0 – não (primeiro registo) 1 – sim |
|  | PrevFID_ID | Identificador da instalação anterior utilizado pelo antigo operador da instalação | FID | S | M, se PrevFID_B = 1 |  |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | Reg_3RD | Indicação sobre se o registo é efetuado em nome de um operador de estabelecimento retalhista que não está envolvido de outro modo no comércio de tabaco | Boolean | S | M | 0 = não 1 – sim (apenas possível se F_Type = 3) |
|  | Reg_EOID | Identificador do operador económico que atua em nome do operador de um estabelecimento retalhista que não está envolvido de outro modo no comércio de tabaco | EOID | S | M, se Reg_3RD = 1 |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 1-5 |
|  | EO_ID | Código identificador do operador económico | EOID | S | M |  |
|  | EO_CODE | Código de confirmação do operador económico fornecido em resposta ao registo do operador económico | Text | S | M |  |
|  | F_ID | Código identificador da instalação | FID | S | M |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | F_street | Nome da rua e número da casa da instalação (ou número da estrada e quilómetro) | Text | S | M |  |
|  | F_municipality | Município da instalação (cidade, vila ou aldeia) | Text | S | M |  |
|  | F_postcode | Código postal da instalação | Text | S | M | «n/a» é um valor permitido se não tiver sido atribuído um código postal |
|  | F_A_info | Informações adicionais relativas ao endereço da instalação (p. ex., localização no centro comercial ou na zona industrial) | Text | S | O |  |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | F_Country | País da instalação | Country | S | M |  |
|  | F_Type | Tipo de instalação | Integer | S | M | 1 – instalação de fabrico com armazém 2 – armazém autónomo 3 – estabelecimento retalhista 4 – outro |
|  | F_Type_Other | Descrição do outro tipo de instalação | Text | S | M, se F_Type = 4 |  |
|  | F_Status | Indicação sobre se uma parte da instalação tem estatuto de entreposto fiscal (para efeitos de imposto especial de consumo) | Boolean | S | M | 0 = não 1 – sim |
|  | F_ExciseNumber1 | Indicação sobre se a instalação dispõe de um número de imposto especial de consumo emitido pela autoridade competente para efeitos de identificação de pessoas/instalações | Boolean | S | M | 0 – sem número SEED 1 – existe um número SEED |
|  | F_ExciseNumber2 | Número de imposto especial de consumo da instalação emitido pela autoridade competente para efeitos de identificação de pessoas/instalações | SEED | S | M, se F_ExciseNumber1 = 1 |  |
|  | OtherFID_R | Indicação sobre se foi atribuído um identificador à instalação por outro emitente de ID | Boolean | S | M | 0 = não 1 – sim (apenas possível para instalações não-UE) |
|  | OtherFID_N | Códigos identificadores da instalação atribuídos por outros emitentes de ID | FID | M | M, se OtherFID_R = 1 |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | PrevFID_B | Indicação sobre se a instalação foi adquirida a outro operador e já tinha um código identificador da instalação | Boolean | S | M | 0 – não (primeiro registo) 1 – sim |
|  | PrevFID_ID | Identificador da instalação anterior utilizado pelo antigo operador da instalação | FID | S | M, se PrevFID_B = 1 |  |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | Reg_3RD | Indicação sobre se o registo é efetuado em nome do operador de um estabelecimento retalhista que não está envolvido de outro modo no comércio de tabaco | Boolean | S | M | 0 = não 1 – sim (apenas possível se F_Type = 3) |
|  | Reg_EOID | Identificador do operador económico que atua em nome do operador de um estabelecimento retalhista que não está envolvido de outro modo no comércio de tabaco | EOID | S | M, se Reg_3RD = 1 |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 1-6 |
|  | EO_ID | Código identificador do operador económico | EOID | S | M |  |
|  | EO_CODE | Código de confirmação do operador económico fornecido em resposta ao registo do operador económico | Text | S | M |  |
|  | F_ID | Código identificador da instalação | FID | S | M |  |
|  | Reg_3RD | Indicação sobre se o cancelamento é efetuado em nome do operador de um estabelecimento retalhista que não está envolvido de outro modo no comércio de tabaco | Boolean | S | M | 0 = não 1 – sim |
|  | Reg_EOID | Identificador do operador económico que atua em nome do operador de um estabelecimento retalhista que não está envolvido de outro modo no comércio de tabaco | EOID | S | M, se Reg_3RD = 1 |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 1-7 |
|  | EO_ID | Código identificador do operador económico | EOID | S | M |  |
|  | EO_CODE | Código de confirmação do operador económico fornecido em resposta ao registo do operador económico | Text | S | M |  |
|  | F_ID | Código identificador da instalação | FID | S | M |  |
|  | PrevMID_B | Indicação sobre se o objeto deste pedido já estava registado, por exemplo, em relação a outro código identificador da instalação | Boolean | S | M | 0 – não (primeiro registo) 1 – sim |
|  | PrevMID_ID | Identificador da máquina anterior utilizado para o objeto deste pedido | MID | S | M, se PrevMID_B = 1 |  |
|  | M_entirety | Indicação sobre se este pedido diz respeito à máquina (*vs*. a uma parte da mesma) | Boolean | S | M | 0 – não (peça de máquina) 1 – sim (máquina) |
|  | P_Producer | Fabricante da peça | Text | S | M, se M_entirety = 0 |  |
|  | P_Model | Modelo da peça | Text | S | M, se M_entirety = 0 |  |
|  | P_Number | Número de série da peça | Text | S | M, se M_entirety = 0 |  |
|  | P_Mobile | Indicação sobre se esta peça se destina a ser utilizada em várias máquinas (peça fixa *vs.* peça móvel) | Boolean | S | M, se M_entirety = 0 | 0 – não (peça fixa) 1 – sim (peça móvel) |
|  | P_ATD1 | Indicação sobre se um dispositivo de antialteração na aceção do artigo 2.º, n.º 7, regista o funcionamento desta peça | Boolean | S | M, se M_entirety = 0 | 0 – não 1 – sim |
|  | P_ATD2 | Número de série do dispositivo de antialteração | Text | S | M, se M_entirety = 0 e P_ATD1 = 1 |  |
|  | P_Description | Descrição da peça, que explica a sua função técnica | Text | S | O |  |
|  | M_Producer | Fabricante da máquina | Text | S | M, se M_entirety = 1 |  |
|  | M_Model | Modelo da máquina | Text | S | M, se M_entirety = 1 |  |
|  | M_Number | Número de série da máquina | Text | S | M, se M_entirety = 1 |  |
|  | M_parts | Indicação sobre se a máquina é constituída por várias peças identificáveis separadamente | Boolean | S | M, se M_entirety = 1 | 0 – não 1 – sim |
|  | M_plist | Lista das peças identificáveis | MID | M | M, se M_entirety = 1 e M_parts = 1 |  |
|  | M_ATD | Número de série do dispositivo de antialteração na aceção do artigo 2.º, n.º 7 | Text | S | M, se M_entirety = 1 e M_parts = 0 |  |
|  | M_Capacity | Capacidade máxima de produção ao longo de um ciclo de produção de 24 horas, expressa em embalagens individuais | Integer | S | M, se M_entirety = 1 |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 1-8 |
|  | EO_ID | Código identificador do operador económico | EOID | S | M |  |
|  | EO_CODE | Código de confirmação do operador económico fornecido em resposta ao registo do operador económico | Text | S | M |  |
|  | F_ID | Código identificador da instalação | FID | S | M |  |
|  | M_ID | Código identificador da máquina (sujeito à correção de informações) | MID | S | M |  |
|  | PrevMID_B | Indicação sobre se o objeto deste pedido já estava registado, por exemplo, em relação a outro código identificador da instalação | Boolean | S | M | 0 – não (primeiro registo) 1 – sim |
|  | PrevMID_ID | Código identificador da máquina utilizado anteriormente para o objeto deste pedido | MID | S | M, se PrevMID_B = 1 |  |
|  | M_entirety | Indicação sobre se este pedido diz respeito à máquina (*vs*. a uma parte da mesma) | Boolean | S | M | 0 – não (peça de máquina) 1 – sim (máquina) |
|  | P_Producer | Fabricante da peça | Text | S | M, se M_entirety = 0 |  |
|  | P_Model | Modelo da peça | Text | S | M, se M_entirety = 0 |  |
|  | P_Number | Número de série da peça | Text | S | M, se M_entirety = 0 |  |
|  | P_Mobile | Indicação sobre se esta peça se destina a ser utilizada em várias máquinas (peça fixa *vs.* peça móvel) | Boolean | S | M, se M_entirety = 0 | 0 – não (peça fixa) 1 – sim (peça móvel) |
|  | P_ATD1 | Indicação sobre se um dispositivo de antialteração na aceção do artigo 2.º, n.º 7, regista o funcionamento desta peça | Boolean | S | M, se M_entirety = 0 | 0 – não 1 – sim |
|  | P_ATD2 | Número de série do dispositivo de antialteração | Text | S | M, se M_entirety = 0 e P_ATD1 = 1 |  |
|  | P_Description | Descrição da peça, que explica a sua função técnica | Text | S | O |  |
|  | M_Producer | Fabricante da máquina | Text | S | M, se M_entirety = 1 |  |
|  | M_Model | Modelo da máquina | Text | S | M, se M_entirety = 1 |  |
|  | M_Number | Número de série da máquina | Text | S | M, se M_entirety = 1 |  |
|  | M_parts | Indicação sobre se a máquina é constituída por várias peças identificáveis separadamente | Boolean | S | M, se M_entirety = 1 | 0 – não 1 – sim |
|  | M_plist | Lista das peças identificáveis | MID | M | M, se M_entirety = 1 e M_parts = 1 |  |
|  | M_ATD | Número de série do dispositivo de antialteração na aceção do artigo 2.º, n.º 7 | Text | S | M, se M_entirety = 1 e M_parts = 0 |  |
|  | M_Capacity | Capacidade máxima de produção ao longo de um ciclo de produção de 24 horas, expressa em embalagens individuais | Integer | S | M, se M_entirety = 1 |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 1-9 |
|  | EO_ID | Código identificador do operador económico | EOID | S | M |  |
|  | EO_CODE | Código de confirmação do operador económico fornecido em resposta ao registo do operador económico | Text | S | M |  |
|  | F_ID | Código identificador da instalação | FID | S | M |  |
|  | M_ID | Código identificador da máquina | MID | S | M |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 2-1 |
|  | EO_ID | Código identificador do operador económico da entidade transmitente (fabricante da UE ou importador na UE) | EOID | S | M |  |
|  | F_ID | Código identificador da instalação | FID | S | M |  |
|  | Process_Type | Indicação sobre se o processo de produção envolve o uso de máquinas | Boolean | S | M | 0 – não (apenas no caso de produtos inteiramente fabricados à mão) 1 – sim |
|  | M_ID | Código identificador da máquina | MID | S | M, se Process_Type = 1 |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | P_Type | Tipo de produto do tabaco | Integer | S | M | 1 - Cigarros 2 - Charutos 3 - Cigarrilhas 4 - Tabaco de enrolar 5 - Tabaco para cachimbo 6 - Tabaco para cachimbo de água 7 - Tabaco de uso oral 8 - Rapé 9 - Tabaco de mascar 11 - Novo produto de tabaco 12 - Outro (produto colocado no mercado antes de 19 de maio de 2014, não abrangido pelas categorias 1-9) |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | P_OtherType | Descrição do outro tipo de produto de tabaco | Text | S | M, se P_Type = 11 |  |
|  | P_CN | Código da Nomenclatura Combinada (NC) | Text | S | O |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | P_Brand | Marca do produto do tabaco sob a qual o produto será comercializado no mercado a que se destina | Text | S | M |  |
|  | P_SubType_Exist | Indica se o «nome do subtipo» do produto existe. O nome do subtipo permite uma melhor identificação do produto, para além do nome da marca do produto. | Boolean | S | M | 0 – não 1 – sim |
|  | P_SubType_Name | O «nome do subtipo» (se existir) do produto, tal como comercializado no mercado a que se destina | Text | S | M, se P_SubType_Exist = 1 |  |
|  | P_units | O número de unidades individuais na embalagem individual (número de rolos na embalagem). | Integer | S | M, se P_Type = 1 ou 2 ou 3 |  |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | P_weight | Peso bruto médio da embalagem individual, incluindo a embalagem, em gramas, com uma exatidão de 0,1 gramas | Decimal | S | M |  |
|  | TP_ID | Identificador do produto de tabaco utilizado no sistema PAC-UE | TPID | S | M, se Intended_Market for um país da UE |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | TP_PN | Número do produto do tabaco utilizado no sistema PAC-UE (EAN, GTIN ou SKU ou UPC) | PN | S | M, se Intended_ Market é um Estado-Membro O, se Intended_ Market é um país terceiro |  |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | Intended_Market | País de venda a retalho a que o produto se destina | Country | S | M |  |
|  | Intended_Route1 | Indicação sobre se o produto se destina a circular através das fronteiras nacionais por transporte terrestre/marítimo ou fluvial/ aéreo | Boolean | S | M | 0 = não 1 – sim |
|  | Intended_Route2 | O primeiro país de transporte terrestre/marítimo/fluvial/aéreo depois de o produto sair do Estado-Membro de fabrico ou do Estado-Membro de importação estabelecido com base num ponto de controlo na fronteira terrestre, no porto seguinte, ou no aeroporto seguinte, respetivamente | Country | S | M, se Intended_Route1 = 1 |  |
|  | Import | Indicação sobre se o produto é importados para a UE | Boolean | S | M | 0 = não 1 – sim |
|  | Req_Quantity | Quantidade de IU unitários solicitados | Integer | S | M |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 2-2 |
|  | EO_ID | Código identificador de operador económico da entidade transmitente | EOID | S | M |  |
|  | F_ID | Código identificador da instalação | FID | S | M |  |
|  | Req_Quantity | Quantidade de IU agregados solicitados | Integer | S | M |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 2-3 |
|  | EO_ID | Código identificador de operador económico da entidade transmitente | EOID | S | M |  |
|  | Deact_Type | Desativação de IU unitários ou agregados | Integer | S | M | 1 – IU unitários 2 – IU agregados |
|  | Deact_Reason1 | Identificação do motivo da desativação | Integer | S | M | 1 – Produto destruído 2 – Produto roubado 3 – IU destruído 4 – IU roubado 5 – IU não utilizado 6 – Outro |
|  | Deact_Reason2 | Descrição do outro motivo | Text | S | M, se Deact_Reason1 = 6 |  |
|  | Deact_Reason3 | Descrição adicional do motivo | Text | S | O |  |
|  | Deact_upUI | Lista de IU unitários a desativar | upUI(s) | M | M, se Deact_Type = 1 |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | Deact_upUI | Lista de IU unitários a desativar | upUI(L) ou upUI(i) ou upUI(s) | M | M, se Deact_Type = 1 |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 2-4 |
|  | EO_ID | Código identificador do operador económico da entidade transmitente | EOID | S | M |  |
|  | F_ID | Código identificador da instalação (instalação que recuperou o produto) | FID | S | M |  |
|  | React_Type | Reativação de IU unitários ou agregados | Integer | S | M | 1 – IU unitários 2 – IU agregados |
|  | React_Reason | Descrição do contexto da reativação | Text | S | O |  |
|  | React_upUI | Lista de IU unitários a reativar | upUI(L) ou upUI(i) ou upUI(s) | M | M, se React_Type = 1 |  |
|  | React_aUI | Lista de IU agregados a reativar | aUI | M | M, se React_Type = 2 |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 3-1 |
|  | EO_ID | Código identificador de operador económico da entidade transmitente | EOID | S | M |  |
|  | F_ID | Código identificador da instalação | FID | S | M |  |
|  | upUI_1 | Lista de IU unitários a registar (códigos completos) | upUI(L) | M | M |  |
|  | upUI_2 | Lista dos IU unitários correspondentes a registar (tal como ficam visíveis no formato para leitura humana) indicados na mesma ordem que os upUI_1 | upUI(s) | M | M |  |
|  | upUI_comment | Comentários da entidade que efetua a comunicação | Text | S | O |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 3-2 |
|  | EO_ID | Código identificador de operador económico da entidade transmitente | EOID | S | M |  |
|  | F_ID | Código identificador da instalação | FID | S | M |  |
|  | Event_Time | Data e hora de ocorrência do evento | Time(s) | S | M |  |
|  | aUI | IU agregado | aUI | S | M |  |
|  | Aggregation_Type | Identificação do tipo de agregação | Integer | S | M | 1 – agregação unicamente de IU unitários 2 – agregação unicamente de IU agregados 3 – agregação de IU unitários e agregados |
|  | Aggregated_UIs1 | Lista de IU unitários objeto de agregação | upUI(L) | M | M, se Aggregation_ Type = 1 ou 3 |  |
|  | Aggregated_UIs2 | Lista de IU agregados objeto de posterior agregação | aUI | M | M, se Aggregation_ Type = 2 ou 3 |  |
|  | aUI_comment | Comentários da entidade que efetua a comunicação | Text | S | O |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 3-3 |
|  | EO_ID | Código identificador de operador económico da entidade transmitente | EOID | S | M |  |
|  | Event_Time | Data e hora previstas de ocorrência do evento | Time(s) | S | M |  |
|  | F_ID | Código identificador da instalação de expedição | FID | S | M |  |
|  | Destination_ID1 | Indicação do tipo de destino: indicação sobre se a instalação de destino está situada no território da UE e se se trata de entrega a uma máquina de venda automática (MV) ou por meio de um veículo de venda (VV) que entrega produtos a múltiplos estabelecimentos retalhistas em quantidades que não tenham sido previamente determinadas antes da entrega | Integer | S | M | 1 – destino não-UE 2 – destino UE que não MV – entrega de quantidades fixas 3 – MV(s) na UE 4 – destino UE que não MV – entrega por VV |
|  | Destination_ID2 | Código identificador da instalação de destino | FID | S | M, se Destination_ID1 = 2 |  |
|  | Destination_ID3 | Código(s) identificador(es) da instalação de destino — possibilidade de várias máquinas de venda automática | FID | M | M, se Destination_ID1 = 3 |  |
|  | Destination_ID4 | Código(s) identificador(es) da instalação de destino | FID | M | M, se Destination_ID1 = 4 |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | Destination_ID5 | Nome da rua e número de porta da instalação de destino (ou número da estrada e quilómetro) | Text | S | M, se Destination_ID1 = 1 |  |
|  | Destination_ID6 | Município da instalação de destino (cidade, vila ou aldeia) | Text | S | M, se Destination_ID1 = 1 |  |
|  | Destination_ID7 | Código postal da instalação de destino | Text | S | M, se Destination_ID1 = 1 | «n/a» é um valor permitido se não tiver sido atribuído um código postal |
|  | Destination_ID8 | País da instalação de destino | Country | S | M, se Destination_ID1 = 1 |  |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | Transport_mode | Modo de transporte em que o produto sai da instalação, ver: Regulamento (CE) n.º 684/2009 da Comissão, anexo II, lista de códigos 7 | Integer | S | M | 0 – Outro 1 – Transporte marítimo 2 – Transporte ferroviário 3 – Transporte rodoviário 4 – Transporte aéreo 5 – Remessa postal 6 – Instalações de transporte fixas 7 – Transporte por via navegável interior |
|  | Transport_vehicle | Identificação do veículo (número de matrícula, número do comboio, avião/número do voo, nome do navio ou outra identificação) | Text | S | M | «n/a» é um valor permitido se Transport_mode = 0 e se os produtos circularem entre instalações adjacentes e forem entregues manualmente |
|  | Transport_cont1 | Indicação sobre se o transporte é efetuado em contentores, sendo utilizado um código de unidade de transporte individual (por exemplo, SSCC) | Boolean | S | M | 0 = não 1 – sim |
|  | Transport_cont2 | Código de unidade de transporte individual do contentor | ITU | S | M, se Transport_cont1 = 1 |  |
|  | Transport_s1 | Indicação sobre se a expedição é feita recorrendo a um operador logístico/postal que aplica o seu próprio sistema de localização e seguimento aceite pelo Estado-Membro da instalação de expedição. Apenas para pequenas quantidades de produtos do tabaco (peso líquido dos produtos expedidos inferior a 10 kg), destinados a exportação para países terceiros | Boolean | S | M | 0 = não 1 – sim |
|  | Transport_s2 | O número de seguimento do operador logístico | Text | S | M, se Transport_s1 = 1 |  |
|  | EMCS | Expedição ao abrigo do Sistema de Controlo da Circulação dos Produtos Sujeitos a Impostos Especiais de Consumo (EMCS) | Boolean | S | M | 0 = não 1 – sim |
|  | EMCS_ARC | Código de referência administrativo (ARC) | ARC | S | M, se EMCS = 1 |  |
|  | SAAD | Expedição com um documento de acompanhamento simplificado, ver: Regulamento (CEE) n.º 3649/92 da Comissão | Boolean | S | M | 0 = não 1 – sim |
|  | SAAD_number | Número de referência da declaração e/ou autorização que tem de ser emitido pela autoridade competente do Estado-Membro de destino antes de se iniciar o movimento. | Text | S | M, se SAAD = 1 |  |
|  | Exp_Declaration | Indicação sobre se o Número de Referência do Movimento (NRM) foi emitido pela estância aduaneira | Boolean | S | M | 0 = não 1 – sim |
|  | Exp_ DeclarationNumber | Número de referência do movimento (NRM) | MRN | S | M, se Exp_Declaration = 1 |  |
|  | UI_Type | Identificação dos tipos de IU a expedir (registados ao mais elevado nível de agregação disponível) | Integer | S | M | 1 – unicamente IU unitários 2 – unicamente IU agregados 3 – IU unitários e agregados |
|  | upUIs | Lista dos IU unitários a expedir | upUI(L) | M | M, se UI_Type = 1 ou 3 |  |
|  | aUIs | Lista dos IU agregados a expedir | aUI | M | M, se UI_Type = 2 ou 3 |  |
|  | Dispatch_comment | Comentários da entidade que efetua a comunicação | Text | S | O |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 3-4 |
|  | EO_ID | Código identificador de operador económico da entidade transmitente | EOID | S | M |  |
|  | F_ID | Código identificador da instalação de chegada | FID | S | M |  |
|  | Event_Time | Data e hora de ocorrência do evento | Time(s) | S | M |  |
|  | Product_Return | Indicação sobre se os produtos recebidos são uma devolução devido a não-entrega total ou parcial | Boolean | S | M | 0 = não 1 – sim |
|  | UI_Type | Identificação dos tipos de IU recebidos (registados ao mais elevado nível de agregação disponível) | Integer | S | M | 1 – unicamente IU unitários 2 – unicamente IU agregados 3 – IU unitários e agregados |
|  | upUIs | Lista de IU unitários recebidos | upUI(L) | M | M, se UI_Type = 1 ou 3 |  |
|  | aUIs | Lista de IU agregados recebidos | aUI | M | M, se UI_Type = 2 ou 3 |  |
|  | Arrival_comment | Comentários da entidade que efetua a comunicação | Text | S | O |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 3-5 |
|  | EO_ID | Código identificador de operador económico da entidade transmitente | EOID | S | M |  |
|  | Event_Time | Data e hora previstas de ocorrência do evento | Time(s) | S | M |  |
|  | Destination_ID1 | Indicação sobre se a instalação de destino está situada no território da UE | Boolean | S | M | 0 = não 1 – sim |
|  | Destination_ID2 | Código identificador da instalação de destino | FID | S | M, se Destination_ID1 = 1 |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | Destination_ID3 | Nome da rua e número de porta da instalação de destino (ou número da estrada e quilómetro) | Text | S | M, se Destination_ID1 = 0 |  |
|  | Destination_ID4 | Município da instalação de destino (cidade, vila ou aldeia) | Text | S | M, se Destination_ID1 = 0 |  |
|  | Destination_ID5 | Código postal da instalação de destino | Text | S | M, se Destination_ID1 = 0 | «n/a» é um valor permitido se não tiver sido atribuído um código postal |
|  | Destination_ID6 | País da instalação de destino | Country | S | M, se Destination_ID1 = 0 |  |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | Transport_mode | Modo de transporte para o qual o produto é transbordado, ver: Regulamento (CE) n.º 684/2009 da Comissão, anexo II, lista de códigos 7 | Integer | S | M | 0 – Outro 1 – Transporte marítimo 2 – Transporte ferroviário 3 – Transporte rodoviário 4 – Transporte aéreo 5 – Remessa postal 6 – Instalações de transporte fixas 7 – Transporte por via navegável interior |
|  | Transport_vehicle | Identificação do veículo (número de matrícula, número do comboio, avião/número do voo, nome do navio ou outra identificação) | Text | S | M |  |
|  | Transport_cont1 | Indicação sobre se o transporte é efetuado em contentores, sendo utilizado um código de unidade de transporte individual (por exemplo, SSCC) | Boolean | S | M | 0 = não 1 – sim |
|  | Transport_cont2 | Código de unidade de transporte individual do contentor | ITU | S | M, se Transport_cont1 = 1 |  |
|  | EMCS | Expedição ao abrigo do Sistema de Controlo da Circulação dos Produtos Sujeitos a Impostos Especiais de Consumo (EMCS) | Boolean | S | M | 0 = não 1 – sim |
|  | EMCS_ARC | Código de referência administrativo (ARC) | ARC | S | M, se EMCS = 1 |  |
|  | UI_Type | Identificação dos tipos de IU objeto do transbordo (registados ao mais elevado nível de agregação disponível) | Integer | S | M | 1 – unicamente IU unitários 2 – unicamente IU agregados 3 – IU unitários e agregados |
|  | upUIs | Lista de IU unitários objeto do transbordo | upUI(L) | M | M, se UI_Type = 1 ou 3 |  |
|  | aUIs | Lista de IU agregados objeto do transbordo | aUI | M | M, se UI_Type = 2 ou 3 |  |
|  | Transloading_comment | Comentários da entidade que efetua a comunicação | Text | S | O |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 3-6 |
|  | EO_ID | Identificador do operador económico | EOID | S | M |  |
|  | F_ID | Identificador da instalação | FID | S | M |  |
|  | Event_Time | Data e hora de ocorrência do evento | Time(s) | S | M |  |
|  | aUI | IU agregado objeto da desagregação | aUI | S | M |  |
|  | disaUI_comment | Comentários da entidade que efetua a comunicação | Text | S | O |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 3-7 |
|  | EO_ID | Código identificador de operador económico da entidade transmitente | EOID | S | M |  |
|  | F_ID | Código identificador de instalação do estabelecimento retalhista | FID | S | M |  |
|  | Event_Time | Data e hora de ocorrência do evento | Time(s) | S | M |  |
|  | UI_Type | Identificação dos tipos de IU entregues (registados ao mais elevado nível de agregação disponível) | Integer | S | M | 1 – unicamente IU unitários 2 – unicamente IU agregados 3 – IU unitários e agregados |
|  | upUIs | Lista de IU unitários entregues | upUI(L) | M | M, se UI_Type = 1 ou 3 |  |
|  | aUIs | Lista de IU agregados entregues | aUI | M | M, se UI_Type = 2 ou 3 |  |
|  | Delivery_comment | Comentários da entidade que efetua a comunicação | Text | S | O |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 3-8 |
|  | EO_ID | Código identificador do operador económico da entidade transmitente | EOID | S | M |  |
|  | Event_Time | Data e hora previstas de ocorrência do evento | Time(s) | S | M |  |
|  | F_ID | Código identificador da instalação de expedição | FID | S | M |  |
|  | Destination_1 | Indicação do tipo de destino | Integer | S | M | 1 – laboratório 2 – centro de eliminação de resíduos 3 – autoridade nacional 4 – organização governamental internacional 5 – embaixada 6 – base militar |
|  | Destination_2 | Nome da rua e número de porta de destino (ou número da estrada e quilómetro) | Text | S | M |  |
|  | Destination_3 | Município de destino (cidade, vila ou aldeia) | Text | S | M |  |
|  | Destination_4 | Código postal de destino | Text | S | M | «n/a» é um valor permitido se não tiver sido atribuído um código postal |
|  | Destination_5 | País de destino | Country | S | M |  |
|  | Transport_mode | Modo de transporte pelo qual o produto sai do estabelecimento [ver lista de códigos 7 do anexo II do Regulamento (CE) n.º 684/2009] | Integer | S | M | 0 – Outro 1 – Transporte marítimo 2 – Transporte ferroviário 3 – Transporte rodoviário 4 – Transporte aéreo 5 – Remessa postal 6 – Instalações de transporte fixas 7 – Transporte por via navegável interior |
|  | Transport_vehicle | Identificação do veículo (número de matrícula, número do comboio, avião/número do voo, nome do navio ou outra identificação) | Text | S | M | «n/a» é um valor permitido se Transport_mode = 0 e se os produtos circularem entre instalações adjacentes e forem entregues manualmente |
|  | Transport_cont1 | Indicação sobre se o transporte é efetuado em contentores, sendo utilizado um código de unidade de transporte individual (por exemplo, SSCC) | Boolean | S | M | 0 – não 1 – sim |
|  | Transport_cont2 | Código de unidade de transporte individual do contentor | ITU | S | M, se Transport_cont1 = 1 |  |
|  | UI_Type | Identificação dos tipos de IU a expedir (registados ao mais elevado nível de agregação disponível) | Integer | S | M | 1 – unicamente IU unitários 2 – unicamente IU agregados 3 – IU unitários e agregados |
|  | upUIs | Lista dos IU unitários a expedir | upUI(L) | M | M, se UI_Type = 1 ou 3 |  |
|  | aUIs | Lista dos IU agregados a expedir | aUI | M | M, se UI_Type = 2 ou 3 |  |
|  | S_Dispatch_comment | Comentários da entidade que efetua a comunicação | Text | S | O |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 4-1 |
|  | EO_ID | Código identificador de operador económico da entidade transmitente | EOID | S | M |  |
|  | Event_Time | Data e hora de ocorrência do evento | Time(s) | S | M |  |
|  | Invoice_Type1 | Tipo de fatura | Integer | S | M | 1 – Original 2 – Correção 3 – Outro |
|  | Invoice_Type2 | Descrição do outro tipo de fatura | Text | S | M, se Invoice_Type1 = 3 |  |
|  | Invoice_Number | Número da fatura | Text | S | M |  |
|  | Invoice_Date | Data da fatura | Date | S | M |  |
|  | Invoice_Seller | Identidade do vendedor | EOID | S | M |  |
|  | Invoice_Buyer1 | Indicação sobre se o comprador está localizado na UE | Boolean | S | M | 0 = não 1 – sim |
|  | Invoice_Buyer2 | Identidade do comprador | EOID | S | M, se Invoice_Buyer1 = 1 |  |
|  | Buyer_Name | Denominação social registada do comprador | Text | S | M, se Invoice_Buyer1 = 0 |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | Buyer_Address_1 | Nome da rua e número de porta do comprador (ou número da estrada e quilómetro) | Text | S | M, se Invoice_Buyer1 = 0 |  |
|  | Buyer_Address_2 | Município do comprador (cidade, vila ou aldeia) | Text | S | M, se Invoice_Buyer1 = 0 |  |
|  | Buyer_Address_3 | Código postal do comprador | Text | S | M, se Invoice_Buyer1 = 0 | «n/a» é um valor permitido se não tiver sido atribuído um código postal |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | Buyer_CountryReg | País de registo do comprador | Country | S | M, se Invoice_Buyer1 = 0 |  |
|  | Buyer_TAX_N | Número de identificação fiscal do comprador | Text | S | M, se Invoice_Buyer1 = 0 |  |
|  | First_Seller_EU | Indicação sobre se a fatura é emitida pelo primeiro vendedor na UE, ou seja, o fabricante da UE ou o importador, e se o produto se destina ao mercado da UE | Boolean | S | M | 0 = não 1 – sim |
|  | Product_Items_1 | Lista de TPID correspondentes aos artigos enumerados na fatura | TPID | M | M, se First_Seller_EU = 1 |  |
|  | Product_Items_2 | Lista dos números do produto correspondentes aos artigos enumerados na fatura (na mesma ordem que para Product_Items_1) | PN | M | M, se First_Seller_EU = 1 |  |
|  | Product_Price | Preço líquido das embalagens individuais por cada par TPID e número do produto (na mesma ordem que para Product_Items_1) | Decimal | M | M, se First_Seller_EU = 1 |  |
|  | Invoice_Net | Montante líquido total da fatura | Decimal | S | M |  |
|  | Invoice_Currency | Moeda em que a fatura é emitida | Currency | S | M |  |
|  | UI_Type | Identificação dos tipos de IU abrangidos pela fatura (registados ao mais elevado nível de agregação disponível) | Integer | S | M | 1 – unicamente IU unitários 2 – unicamente IU agregados 3 – IU unitários e agregados |
|  | upUIs | Lista de IU unitários abrangidos pela fatura | upUI(L) | M | M, se UI_Type = 1 ou 3 |  |
|  | aUIs | Lista de IU agregados abrangidos pela fatura | aUI | M | M, se UI_Type = 2 ou 3 |  |
|  | Invoice_comment | Comentários da entidade que efetua a comunicação | Text | S | O |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 4-2 |
|  | EO_ID | Código identificador de operador económico da entidade transmitente | EOID | S | M |  |
|  | Event_Time | Data e hora de ocorrência do evento | Time(s) | S | M |  |
|  | Order_Number | Número da nota de encomenda | Text | S | M |  |
|  | Order_Date | Data da nota de encomenda | Date | S | M |  |
|  | UI_Type | Identificação dos tipos de IU abrangidos pela nota de encomenda (registados ao mais elevado nível de agregação disponível) | Integer | S | M | 1 – unicamente IU unitários 2 – unicamente IU agregados 3 – IU unitários e agregados |
|  | upUIs | Lista de IU unitários abrangidos pela nota de encomenda | upUI(L) | M | M, se UI_Type = 1 ou 3 |  |
|  | aUIs | Lista de IU unitários agregados pela nota de encomenda | aUI | M | M, se UI_Type = 2 ou 3 |  |
|  | Order_comment | Descrição do motivo para o atraso no registo da nota de encomenda | Text | S | O |  |

| Item # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 4-3 |
|  | EO_ID | Código identificador de operador económico da entidade transmitente | EOID | S | M |  |
|  | Event_Time | Data e hora de ocorrência do evento | Time(s) | S | M |  |
|  | Payment_Date | Data de receção do pagamento | Date | S | M |  |
|  | Payment_Type | Tipo de pagamento | Integer | S | M | 1 – transferência bancária 2 – cartão bancário 3 – numerário 4 – outro |
|  | Payment_Amount | Montante do pagamento | Decimal | S | M |  |
|  | Payment_Currency | Moeda do pagamento | Currency | S | M |  |
|  | Payment_Payer1 | Indicação sobre se o comprador está localizado na UE | Boolean | S | M | 0 = não 1 – sim |
|  | Payment_Payer2 | Identidade do pagador | EOID | S | M, se Payment_Payer1 = 1 |  |
|  | Payer_Name | Denominação social registada do pagador | Text | S | M, se Payment_Payer1 = 0 |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |  |  |  |  |
|  | Payer_Address_1 | Nome da rua e número de porta do pagador (ou número da estrada e quilómetro) | Text | S | M, se Payment_Payer1 = 0 |  |
|  | Payer _Address_2 | Município do pagador (cidade, vila ou aldeia) | Text | S | M, se Payment_Payer1 = 0 |  |
|  | Payer _Address_3 | Código postal do pagador | Text | S | M, se Payment_Payer1 = 0 | «n/a» é um valor permitido se não tiver sido atribuído um código postal |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |  |  |  |  |
|  | Payer_CountryReg | País de registo do pagador | Country | S | M, se Payment_Payer1 = 0 |  |
|  | Payer_TAX_N | Número de identificação fiscal do pagador | Text | S | M, se Payment_Payer1 = 0 |  |
|  | Payment_Recipient | Identidade do destinatário | EOID | S | M |  |
|  | Payment_Invoice | Indicação sobre se o pagamento corresponde à fatura existente | Boolean | S | M | 0 = não 1 – sim |
|  | Invoice_Paid | Número da fatura paga com o pagamento | Text | S | M, se Payment_Invoice = 1 |  |
|  | UI_Type | Identificação dos tipos de IU abrangidos pelo pagamento (registados ao mais elevado nível de agregação disponível) | Integer | S | M, se Payment_Invoice = 0 | 1 – unicamente IU unitários 2 – unicamente IU agregados 3 – IU unitários e agregados |
|  | upUIs | Lista de IU unitários abrangidos pelo pagamento | upUI(L) | M | M, se Payment_Invoice = 0 e UI_Type = 1 ou 3 |  |
|  | aUIs | Lista de IU agregados abrangidos pelo pagamento | aUI | M | M, se Payment_Invoice = 0 e UI_Type = 2 ou 3 |  |
|  | Payment_comment | Comentários da entidade que efetua a comunicação | Text | S | O |  |

| Artigo # | Campo | Observações | Tipo de dados | Cardinalidade | Prioridade | Valores |
| --- | --- | --- | --- | --- | --- | --- |
|  | Message_Type | Identificação do tipo de mensagem | Text | S | M | 5 |
|  | EO_ID | Código identificador do operador económico da entidade transmitente | EOID | S | M |  |
|  | Recall_CODE | Código de retirada de mensagem fornecido ao remetente da mensagem no aviso de receção da mensagem original a retirar | Text | S | M | Recall_CODE |
|  | Recall_ Reason1 | Motivo da retirada da mensagem original | Integer | S | M | 1 – o evento comunicado não se concretizou (apenas para os tipos de mensagem 3-3, 3-5 e 3-8) 2 – a mensagem continha informações erradas 3 – other |
|  | Recall_ Reason2 | Descrição do motivo da retirada da mensagem original | Text | S | M, se Recall_ Reason1 = 3 |  |
|  | Recall_ Reason3 | Eventuais explicações adicionais sobre o motivo da retirada da mensagem original | Text | S | O |  |
| *Nota:* A retirada de mensagens relativas a eventos operacionais e logísticos implica que a mensagem retirada será sinalizada como anulada, mas não suprime o registo existente na base de dados. |  |  |  |  |  |  |
