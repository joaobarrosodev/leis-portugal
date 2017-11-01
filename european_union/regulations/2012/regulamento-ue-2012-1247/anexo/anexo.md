## ANEXO

|  | Campo | Formato |
| --- | --- | --- |
| Partes no contrato |  |  |
| 1 | Data e hora da transmissão do relatório | Data ISO 8601 e Tempo Universal Coordenado (UTC) no formato AAAA-MM-DDThh:mm:ssZ |
| 2 | Identificação ID da contraparte que apresenta o relatório | Código Identificador de Entidade Jurídica (LEI) ISO 17442, com 20 carateres alfanuméricos. |
| 3 | Tipo de identificação ID da outra contraparte | «LEI» para o Identificador de Entidade Jurídica (LEI) ISO 17442 «CLC» para o Código de cliente |
| 4 | Identificação ID da outra contraparte | Código Identificador de Entidade Jurídica (LEI) ISO 17442, com 20 carateres alfanuméricos. Código de cliente (até 50 carateres alfanuméricos). |
| 5 | País da outra contraparte | Código de país ISO 3166 com 2 carateres |
| 6 | Setor empresarial da contraparte que apresenta o relatório | Taxonomia das Contrapartes Financeiras: A = Empresa de seguros autorizada nos termos da Diretiva 2009/138/CE do Parlamento Europeu e do Conselho [(^1^)](http://publications.europa.eu/resource/cellar/1580721b-ec8c-404c-8a04-615ac7a0d576.0015.02/DOC_1#E0003) C = Instituição de crédito autorizada nos termos da Diretiva 2013/36/UE do Parlamento Europeu e do Conselho [(^2^)](http://publications.europa.eu/resource/cellar/1580721b-ec8c-404c-8a04-615ac7a0d576.0015.02/DOC_1#E0004) F = Empresa de investimento autorizada nos termos da Diretiva 2004/39/UE do Parlamento Europeu e do Conselho [(^3^)](http://publications.europa.eu/resource/cellar/1580721b-ec8c-404c-8a04-615ac7a0d576.0015.02/DOC_1#E0005) I = Empresa de seguros autorizada nos termos da Diretiva 2009/138/CE L = Fundo de investimento alternativo gerido por gestores de fundos de investimento alternativos (GFIA) autorizados ou registados em conformidade com a Diretiva 2011/61/UE do Parlamento Europeu e do Conselho [(^4^)](http://publications.europa.eu/resource/cellar/1580721b-ec8c-404c-8a04-615ac7a0d576.0015.02/DOC_1#E0006) O = Instituição de realização de planos de pensões profissionais na aceção do artigo 6.º, alínea a), da Diretiva 2003/41/CE do Parlamento Europeu e do Conselho [(^5^)](http://publications.europa.eu/resource/cellar/1580721b-ec8c-404c-8a04-615ac7a0d576.0015.02/DOC_1#E0007) R = Empresa de resseguros autorizada nos termos da Diretiva 2009/138/CE U = Organismos de investimento coletivo em valores mobiliários (OICVM) e as suas sociedades gestoras autorizadas nos termos da Diretiva 2009/65/CE do Parlamento Europeu e do Conselho [(^6^)](http://publications.europa.eu/resource/cellar/1580721b-ec8c-404c-8a04-615ac7a0d576.0015.02/DOC_1#E0008) Taxonomia das Contrapartes Não-Financeiras: As seguintes categorias correspondem às principais secções da nomenclatura estatística das atividades económicas na Comunidade Europeia (NACE), conforme definida no Regulamento (CE) n.º 1893/2006 do Parlamento Europeu e do Conselho [(^7^)](http://publications.europa.eu/resource/cellar/1580721b-ec8c-404c-8a04-615ac7a0d576.0015.02/DOC_1#E0009) 1 = Agricultura, silvicultura e pesca 2 = Indústrias extrativas 3 = Indústria transformadora 4 = Produção e distribuição de eletricidade, gás, vapor e ar condicionado 5 = Captação, tratamento e distribuição de água, saneamento, gestão de resíduos e despoluição 6 = Construção 7 = Comércio por grosso e a retalho; reparação de veículos automóveis e motociclos 8 = Transportes e armazenagem 9 = Atividades de alojamento e restauração 10 = Informação e comunicação 11 = Atividades financeiras e de seguros 12 = Atividades imobiliárias 13 = Atividades de consultoria, científicas, técnicas e similares 14 = Atividades administrativas e de serviços de apoio 15 = Administração pública e defesa; segurança social obrigatória 16 = Educação 17 = Saúde humana e ação social 18 = Atividades artísticas, de espetáculos e recreativas 19 = Outras atividades de serviços 20 = Atividades das famílias empregadoras de pessoal doméstico; atividades de produção de bens — e serviços — indiferenciados pelas famílias para uso próprio 21 = Atividades dos organismos internacionais e outras instituições extraterritoriais Sempre que seja comunicada mais do que uma atividade, indicar os códigos por ordem da importância relativa das respetivas atividades, separados por «-». Deixar em branco no caso das CCP e outros tipos de contrapartes nos termos do artigo 1.º, n.º 5, do Regulamento (UE) n.º 648/2012. |
| 7 | Natureza da contraparte que apresenta p relatório | F = Contraparte financeira N = Contraparte não financeira C = Contraparte central O = Outras |
| 8 | Identificação ID do corretor | Código Identificador de Entidade Jurídica (LEI) ISO 17442, com 20 carateres alfanuméricos. |
| 9 | Identificação IS da entidade que apresenta o relatório | Código Identificador de Entidade Jurídica (LEI) ISO 17442, com 20 carateres alfanuméricos |
| 10 | Identificação do membro compensador | Código Identificador de Entidade Jurídica (LEI) ISO 17442, com 20 carateres alfanuméricos |
| 11 | Tipo de identificação do beneficiário | «LEI» para o Identificador de Entidade Jurídica (LEI) ISO 17442 «CLC» para o Código de cliente |
| 12 | Identificação do beneficiário | Código Identificador de Entidade Jurídica (LEI) ISO 17442, com 20 carateres alfanuméricos ou código de cliente com até 50 carateres alfanuméricos nos casos em que o cliente não seja elegível para um Identificador de Entidade Jurídica |
| 13 | Qualidade do interveniente na transação | P = Principal A = Mandatário |
| 14 | Lado em que se situa a contraparte | B = Comprador S = Vendedor Preencher de acordo com o artigo 3.º-A |
| 15 | Ligação direta a atividade comercial ou gestão de tesouraria | Y = Sim N = Não |
| 16 | Limiar de compensação | Y = Acima do limiar N = Abaixo do limiar |
| 17 | Valor do contrato | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. O sinal negativo, se for utilizado, não é contabilizado como um carater numérico. |
| 18 | Moeda em que é expresso o valor | Código de moeda ISO 4217, 3 carateres alfabéticos |
| 19 | Data e hora da avaliação | Data ISO 8601 e Tempo Universal Coordenado (UTC) no formato AAAA-MM-DDThh:mm:ssZ |
| 20 | Tipo de avaliação | M = Avaliação ao preço de mercado O = Avaliação com recurso a um modelo C = Avaliação por uma CCP |
| 21 | Garantias | U = sem garantia PC = garantia parcial OC = garantia unilateral FC = garantia plena Preencher de acordo com o artigo 3.º-B |
| 22 | Carteira de garantias | Y = Sim N = Não |
| 23 | Código da carteira de garantias | Até 52 carateres alfanuméricos, incluindo quatro carateres especiais:«. - _.» Não são permitidos carateres especiais no início e no final do código. Não são permitidos espaços. |
| 24 | Margem inicial entregue | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. |
| 25 | Moeda da margem inicial entregue | Código de moeda ISO 4217, 3 carateres alfabéticos |
| 26 | Margem de variação entregue | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. |
| 27 | Moeda das margens de variação entregues | Código de moeda ISO 4217, 3 carateres alfabéticos |
| 28 | Margem inicial recebida | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. |
| 29 | Moeda da margem inicial recebida | Código de moeda ISO 4217, 3 carateres alfabéticos |
| 30 | Margem de variação recebida | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. |
| 31 | Moeda das margens de variação recebidas | Código de moeda ISO 4217, 3 carateres alfabéticos |
| 32 | Garantias entregues em excesso | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. |
| 33 | Moeda das garantias entregues em excesso | Código de moeda ISO 4217, 3 carateres alfabéticos |
| 34 | Garantias recebidas em excesso | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. |
| 35 | Moeda das garantias recebidas em excesso | Código de moeda ISO 4217, 3 carateres alfabéticos |
| (^1^)Diretiva 2009/138/CE do Parlamento Europeu e do Conselho, de 25 de novembro de 2009, relativa ao acesso à atividade de seguros e resseguros e ao seu exercício (Solvência II) (JO L 335 de 17.12.2009, p. 1). (^2^)Diretiva 2013/36/UE do Parlamento Europeu e do Conselho, de 26 de junho de 2013, relativa ao acesso à atividade das instituições de crédito e à supervisão prudencial das instituições de crédito e empresas de investimento, que altera a Diretiva 2002/87/CE e revoga as Diretivas 2006/48/CE e 2006/49/CE (JO L 176 de 27.6.2013, p. 338). (^3^)Diretiva 2004/39/CE do Parlamento Europeu e do Conselho, de 21 de abril de 2004, relativa aos mercados de instrumentos financeiros, que altera as Diretivas 85/611/CEE e 93/6/CEE do Conselho e a Diretiva 2000/12/CE do Parlamento Europeu e do Conselho e que revoga a Diretiva 93/22/CEE do Conselho (JO L 145 de 30.4.2004, p. 1). (^4^)Diretiva 2011/61/UE do Parlamento Europeu e do Conselho, de 8 de junho de 2011, relativa aos gestores de fundos de investimento alternativos e que altera as Diretivas 2003/41/CE e 2009/65/CE e os Regulamentos (CE) n.º 1060/2009 e (UE) n.º 1095/2010 (JO L 174 de 1.7.2011, p. 1). (^5^)Diretiva 2003/41/CE do Parlamento Europeu e do Conselho, de 3 de junho de 2003, relativa às atividades e à supervisão das instituições de realização de planos de pensões profissionais (JO L 235 de 23.9.2003, p. 10**).** (^6^)Diretiva 2009/65/CE do Parlamento Europeu e do Conselho, de 13 de julho de 2009, que coordena as disposições legislativas, regulamentares e administrativas respeitantes a alguns organismos de investimento coletivo em valores mobiliários (OICVM) (JO L 302 de 17.11.2009, p. 32). (^7^)Regulamento (CE) n.º 1893/2006 do Parlamento Europeu e do Conselho, de 20 de dezembro de 2006, que estabelece a nomenclatura estatística das atividades económicas da NACE Revisão 2 e que altera o Regulamento (CEE) n.º 3037/90, assim como certos regulamentos CE relativos a domínios estatísticos específicos (JO L 393 de 30.12.2006, p. 1). |  |  |

|  | Campo | Formato | Tipos de contratos de derivados aplicáveis |
| --- | --- | --- | --- |
|  | **Secção 2a — Tipo de contrato** |  | **Todos os contratos** |
| 1 | Tipo de contrato | CD = Contratos financeiros sobre diferenças FR = Contratos a prazo sobre taxas de juro FU = Futuros FW = Contratos a prazo OP = Opções SB = *Spreadbet* SW = *Swap* ST = *Swaption* OT = Outros |  |
| 2 | Classe de ativos | CO = Mercadorias e licenças de emissão CR = Crédito CU = Moeda EQ = Instrumento de capital próprio IR = Taxa de juro |  |
|  | **Secção 2b — Informações sobre os contratos** |  | **Todos os contratos** |
| 3 | Tipo de classificação do produto | C = CFI U = UPI |  |
| 4 | Classificação do produto | Código de país ISO 10692 com 6 carateres alfabéticos UPI aprovado |  |
| 5 | Tipo de identificação do produto | Especificar a identificação aplicável: I = ISIN A = AII |  |
| 6 | Identificação do produto | Para o identificador de produto de tipo I: Código alfanumérico ISIN ISO 6166 com 12 carateres Para o identificador de produto de tipo A: Código AII a preencher em conformidade com o artigo 4.º, n.º 8 |  |
| 7 | Tipo de identificação do subjacente | I = ISIN A = AII U = UPI B = Cabaz X = índice |  |
| 8 | Identificação do subjacente | Para a identificação de subjacentes do tipo I: Código alfanumérico ISIN ISO 6166 com 12 carateres Para a identificação de subjacentes do tipo A: Código AII a preencher em conformidade com o artigo 4.º, n.º 8 Para a identificação de subjacentes do tipo U: UPI Para a identificação de subjacentes do tipo B: Identificação de todos os componentes individuais através do código ISIN ISO 6166 ISIN ou do código AII completo em conformidade com o artigo 4.º, n.º 8. Os identificadores de componentes individuais deve ser separados por «-». Para a identificação de subjacentes do tipo X: Código ISIN ISO 6166 quando disponível, caso contrário nome completo do índice atribuído pelo respetivo fornecedor |  |
| 9 | Moeda nocional 1 | Código de moeda ISO 4217, 3 carateres alfabéticos |  |
| 10 | Moeda nocional 2 | Código de moeda ISO 4217, 3 carateres alfabéticos |  |
| 11 | Moeda a entregar | Código de moeda ISO 4217, 3 carateres alfabéticos |  |
|  | **Secção 2c — Pormenores da transação** |  | **Todos os contratos** |
| 12 | Identificação da transação | Até que esteja disponível um UTI global, código com um máximo de 52 carateres alfanuméricos, incluindo quatro carateres especiais:«. - _.» Não são permitidos carateres especiais no início e no final do código. Não são permitidos espaços. |  |
| 13 | Número de referência do relatório | Campo alfanumérico com um máximo de 52 carateres |  |
| 14 | Identificação da componente de uma transação complexa | Campo alfanumérico com um máximo de 35 carateres |  |
| 15 | Local de execução | Código de Identificação do Mercado (MIC) ISO 10383, com 4 carateres alfanuméricos, em conformidade com o artigo 4.º, alínea b). |  |
| 16 | Compressão | Y = O contrato resulta de compressão N = O contrato não resulta de compressão |  |
| 17 | Preço/taxa | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. O sinal negativo, se for utilizado, não é contabilizado como um carater numérico. Caso o preço seja indicado em percentagem, deverá ser expresso em valor numérico, 100 % correspondendo a «100» |  |
| 18 | Notação do preço | U = Unidades P = Percentagem Y = Rendimento |  |
| 19 | Moeda do preço | Código de moeda ISO 4217, 3 carateres alfabéticos |  |
| 20 | Nocional | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. O sinal negativo, se for utilizado, não é contabilizado como um carater numérico. |  |
| 21 | Multiplicador de preço | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. |  |
| 22 | Quantidade | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. |  |
| 23 | Pagamento inicial | Até 20 carateres numéricos, incluindo casas decimais. Utilizar o símbolo negativo para indicar que o pagamento foi efetuado, não recebido. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. O sinal negativo, se for utilizado, não é contabilizado como um carater numérico. |  |
| 24 | Tipo de entrega | C = Dinheiro P = Bens físicos O — Opcional para a contraparte ou conforme determinado por um terceiro |  |
| 25 | Data e hora de execução | Data ISO 8601 e Tempo Universal Coordenado (UTC) no formato AAAA-MM-DDThh:mm:ssZ |  |
| 26 | Data de eficácia | Formato de data ISO 8601 (AAAA-MM-DD) |  |
| 27 | Data de vencimento | Formato de data ISO 8601 (AAAA-MM-DD) |  |
| 28 | Data de cessação | Formato de data ISO 8601 (AAAA-MM-DD) |  |
| 29 | Data de liquidação | Formato de data ISO 8601 (AAAA-MM-DD) |  |
| 30 | Tipo de acordo-quadro | Texto livre, campo com até 50 carateres, que identifica o nome do acordo-quadro utilizado, se existir. |  |
| 31 | Versão do acordo-quadro | Formato de data ISO 8601 (AAAA) |  |
|  | **Secção 2d — Atenuação de riscos/Comunicação de informações** |  | **Todos os contratos** |
| 32 | Data e hora de confirmação | Data ISO 8601 e Tempo Universal Coordenado (UTC) no formato AAAA-MM-DDThh:mm:ssZ |  |
| 33 | Meio pelo qual foi feita a confirmação | Y = Sem confirmação eletrónica N = Sem confirmação E = Confirmação eletrónica |  |
|  | **Secção 2e — Compensação** |  | **Todos os contratos** |
| 34 | Obrigação de compensação | Y = Sim N = Não |  |
| 35 | Compensação efetuada | Y = Sim N = Não |  |
| 36 | Data e hora de compensação | Data ISO 8601 e Tempo Universal Coordenado (UTC) no formato AAAA-MM-DDThh:mm:ssZ |  |
| 37 | CCP | Identificador de Entidade Jurídica (LEI) ISO 17442 Código de 20 carateres alfanuméricos |  |
| 38 | Intragrupo | Y = Sim N = Não |  |
|  | **Secção 2f — Taxas de juro** |  | **Derivados de taxas de juro** |
| 39 | Taxa fixa da componente 1 | Máximo de 10 carateres numéricos, incluindo casas decimais, expresso em percentagem, onde 100 % é representado por «100». O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. O sinal negativo, se for utilizado, não é contabilizado como um carater numérico. |  |
| 40 | Taxa fixa da componente 2 | Máximo de 10 carateres numéricos, incluindo casas decimais, expresso em percentagem, onde 100 % é representado por «100». O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. O sinal negativo, se for utilizado, não é contabilizado como um carater numérico. |  |
| 41 | Contagem de dias correspondentes à taxa fixa da componente 1 | Numerador/Denominador, em que tanto o numerador como o denominador são carateres numéricos ou a expressão «Actual», por exemplo: 30/360 ou Actual/365 |  |
| 42 | Contagem de dias correspondentes à taxa fixa da componente 2 | Numerador/Denominador, em que tanto o numerador como o denominador são carateres numéricos ou a expressão «Actual», por exemplo: 30/360 ou Actual/365 |  |
| 43 | Frequência dos pagamentos correspondentes à taxa fixa para a componente 1 — Período | Período que descreve a frequência com que as contrapartes trocam pagamentos, aplicando as seguintes abreviaturas: Y = Anual M = Mensal W = Semanal D = Diário |  |
| 44 | Frequência dos pagamentos correspondentes à taxa fixa para a componente 1 — Multiplicador | Número inteiro multiplicador do período que descreve a frequência com que as contrapartes trocam pagamentos. Até 3 carateres numéricos. |  |
| 45 | Frequência dos pagamentos correspondentes à taxa fixa para a componente 2 — Período | Período que descreve a frequência com que as contrapartes trocam pagamentos, aplicando as seguintes abreviaturas: Y = Anual M = Mensal W = Semanal D = Diário |  |
| 46 | Frequência dos pagamentos correspondentes à taxa fixa para a componente 2 — Multiplicador | Número inteiro multiplicador do período que descreve a frequência com que as contrapartes trocam pagamentos. Até 3 carateres numéricos. |  |
| 47 | Frequência dos pagamentos correspondentes à taxa variável para a componente 1 — Período | Período que descreve a frequência com que as contrapartes trocam pagamentos, aplicando as seguintes abreviaturas: Y = Anual M = Mensal W = Semanal D = Diário |  |
| 48 | Frequência dos pagamentos correspondentes à taxa variável para a componente 1 — Multiplicador | Número inteiro multiplicador do período que descreve a frequência com que as contrapartes trocam pagamentos. Até 3 carateres numéricos. |  |
| 49 | Frequência dos pagamentos correspondentes à taxa variável para a componente 2 — Período | Período que descreve a frequência com que as contrapartes trocam pagamentos, aplicando as seguintes abreviaturas: Y = Anual M = Mensal W = Semanal D = Diário |  |
| 50 | Frequência dos pagamentos correspondentes à taxa variável para a componente 2 — Multiplicador | Número inteiro multiplicador do período que descreve a frequência com que as contrapartes trocam pagamentos. Até 3 carateres numéricos. |  |
| 51 | Frequência de ajustamento da taxa variável para a componente 1 — Período | Período que descreve a frequência com que as contrapartes ajustam a taxa variável, aplicando as seguintes abreviaturas: Y = Anual M = Mensal W = Semanal D = Diário |  |
| 52 | Frequência de ajustamento da taxa variável para a componente 1 — Multiplicador | Número inteiro multiplicador do período que descreve a frequência com que as contrapartes ajustam a taxa variável. Até 3 carateres numéricos. |  |
| 53 | Frequência de ajustamento da taxa variável para a componente 2 — Período | Período que descreve a frequência com que as contrapartes ajustam a taxa variável, aplicando as seguintes abreviaturas: Y = Anual M = Mensal W = Semanal D = Diário |  |
| 54 | Frequência de ajustamento da taxa variável para a componente 2 — Multiplicador | Número inteiro multiplicador do período que descreve a frequência com que as contrapartes ajustam a taxa variável. Até 3 carateres numéricos. |  |
| 55 | Taxa variável para a componente 1 | Designação do índice da taxa variável «EONA» — EONIA «EONS» — EONIA SWAP «EURI» — EURIBOR «EUUS» — EURODOLLAR «EUCH» — EuroSwiss «GCFR» — GCF REPO «ISDA» — ISDAFIX «LIBI» — LIBID «LIBO» — LIBOR «MAAA» — Muni AAA «PFAN» — Pfandbriefe «TIBO» — TIBOR «STBO» — STIBOR «BBSW» — BBSW «JIBA» — JIBAR «BUBO» — BUBOR «CDOR» — CDOR «CIBO» — CIBOR «MOSP» — MOSPRIM «NIBO» — NIBOR «PRBO» — PRIBOR «TLBO» — TELBOR «WIBO» — WIBOR «TREA» — Tesouro «SWAP» — SWAP «FUSW» — Futuro SWAP Ou até 25 carateres alfanuméricos se a taxa de referência não estiver incluída na lista supra |  |
| 56 | Período de referência da taxa variável para a componente 1 — Período | Descrição do período de referência, aplicando as seguintes abreviaturas: Y = Anual M = Mensal W = Semanal D = Diário |  |
| 57 | Período de referência da taxa variável para a componente 1 — Multiplicador | Número inteiro multiplicador do período de referência. Até 3 carateres numéricos. |  |
| 58 | Taxa variável para a componente 2 | Designação do índice da taxa variável «EONA» — EONIA «EONS» — EONIA SWAP «EURI» — EURIBOR «EUUS» — EURODOLLAR «EUCH» — EuroSwiss «GCFR» — GCF REPO «ISDA» — ISDAFIX «LIBI» — LIBID «LIBO» — LIBOR «MAAA» — Muni AAA «PFAN» — Pfandbriefe «TIBO» — TIBOR «STBO» — STIBOR «BBSW» — BBSW «JIBA» — JIBAR «BUBO» — BUBOR «CDOR» — CDOR «CIBO» — CIBOR «MOSP» — MOSPRIM «NIBO» — NIBOR «PRBO» — PRIBOR «TLBO» — TELBOR «WIBO» — WIBOR «TREA» — Tesouro «SWAP» — SWAP «FUSW» — Futuro SWAP Ou até 25 carateres alfanuméricos se a taxa de referência não estiver incluída na lista supra |  |
| 59 | Período de referência da taxa variável para a componente 2 — Período | Descrição do período de referência, aplicando as seguintes abreviaturas: Y = Anual M = Mensal W = Semanal D = Diário |  |
| 60 | Período de referência da taxa variável para a componente 2 — Multiplicador | Número inteiro multiplicador do período de referência. Até 3 carateres numéricos. |  |
|  | **Secção 2g — Divisas** |  | **Derivados sobre divisas** |
| 61 | Moeda de entrega 2 | Código de moeda ISO 4217, 3 carateres alfabéticos |  |
| 62 | Taxa de câmbio 1 | Até 10 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. O sinal negativo, se for utilizado, não é contabilizado como um carater numérico. |  |
| 63 | Taxa de câmbio a prazo | Até 10 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. O sinal negativo, se for utilizado, não é contabilizado como um carater numérico. |  |
| 64 | Base da taxa de câmbio | Dois códigos de divisa ISO 4217 separados por «/». O primeiro código indicará a moeda de base e o segundo a moeda da oferta. |  |
|  | **Seção 2h — Mercadorias e licenças de emissão** |  | **Derivados sobre mercadorias e licenças de emissão** |
| **Aspetos gerais** |  |  |  |
| 65 | Tipo de mercadoria | AG = Agrícola EN = Energia FR = Tarifas de afretamento ME = Metais IN = Índice EV = Ambiental EX = Exótica OT = Outros |  |
| 66 | Pormenores relativos à mercadoria | Agrícola GO = Grãos, sementes oleaginosas DA = Produtos lácteos LI = Gado FO = Silvicultura SO = «Softs» SF = Marisco OT = Outros Energia OI = Petróleo NG = Gás natural CO = Carvão EL = Eletricidade IE = Inter-energia OT = Outros Transporte de mercadorias DR = Sólidos WT = Líquidos OT = Outros Metais PR = Preciosos NP = Não preciosos Ambiental WE = Clima EM = Emissões OT = Outros |  |
| **Energia** |  |  |  |
| 67 | Zona ou ponto de entrega | Código EIC, código de 16 carateres alfanuméricos. Este campos pode ser repetido. |  |
| 68 | Ponto de interligação | Código EIC, código de 16 carateres alfanuméricos. |  |
| 69 | Tipo de carga | BL = Carga de base PL = Horas de pico OP = Fora das horas de pico BH = Horário/Blocos horários SH = Adaptado GD = Dia Gás OT = Outros |  |
| A secção dos campos 70-77 pode ser repetida |  |  |  |
| 70 | Intervalos de entrega da carga | hh:mmZ |  |
| 71 | Data e hora de início da entrega | Data ISO 8601 e Tempo Universal Coordenado (UTC) no formato AAAA-MM-DDThh:mm:ssZ |  |
| 72 | Data e hora de fim da entrega | Data ISO 8601 e Tempo Universal Coordenado (UTC) no formato AAAA-MM-DDThh:mm:ssZ |  |
| 73 | Duração | N = Minutos H = Horária D = Diária W = Semanal M = Mensal Q = Trimestral S = Sazonal Y = Anual O = Outra |  |
| 74 | Dias da semana | WD = Dias Úteis WN = Fim de semana MO = Segunda-feira TU = Terça-feira WE = Quarta-feira TH = Quinta-feira FR = Sexta-feira SA = Sábado SU = Domingo Pode ser indicados vários valores separados por «/» |  |
| 75 | Capacidade de entrega | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. O sinal negativo, se for utilizado, não é contabilizado como um carater numérico. |  |
| 76 | Unidade de quantidade | KW KWh/h KWh/d MW MWh/h MWh/d GW GWh/h GWh/d Therm/d KTherm/d MTherm/d cm/d mcm/d |  |
| 77 | Intervalos de preço/tempo | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. O sinal negativo, se for utilizado, não é contabilizado como um carater numérico. |  |
|  | **Secção 2i — Opções** |  | **Contratos que contêm uma opção** |
| 78 | Tipo de opção | P = Opção de Venda C = Opção de compra O = Quando não é possível determinar se se trata de uma opção de compra ou de venda |  |
| 79 | Modalidade de exercício da opção | A = Americana B = Bermudas EU = Europeia S = Asiática É permitido mais do que um valor |  |
| 80 | Preço de exercício (taxa máxima/mínima) | Até 20 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. O sinal negativo, se for utilizado, não é contabilizado como um carater numérico. Caso o preço de exercício seja indicado em percentagem, deverá ser expresso em valor numérico, 100 % correspondendo a «100» |  |
| 81 | Notação do preço de exercício | U = Unidades P = Percentagem Y = Rendimento |  |
| 82 | Data de vencimento do subjacente | Formato de data ISO 8601 (AAAA-MM-DD) |  |
|  | **Secção 2j — Derivados de crédito** |  |  |
| 83 | Grau hierárquico | SNDB = Prioritário, como por exemplo Dívida Prioritária Não Garantida (Empresas/Setor Financeiro), Dívida Soberana em Moeda Estrangeira (Governos), SBOD = Subordinado, como por exemplo Dívida Subordinada ou de Nível 2 Inferior (Bancos), Dívida Não Prioritária ou de Nível 2 Superior (Bancos), OTHR = Outros, como por exemplo Ações Preferenciais ou Capital de Nível 1 (Bancos) ou outros derivados de crédito |  |
| 84 | Entidade de referência | Código de país ISO 3166 com 2 carateres ou Código de país de 2 carateres de acordo com a norma ISO 3166-2 seguido de travessão «-» e do código de subdivisão de país com até 3 carateres alfanuméricos ou Código Identificador de Entidade Jurídica (LEI) ISO 17442, com 20 carateres alfanuméricos |  |
| 85 | Frequência de pagamento | MNTH = Mensal QURT = Trimestral MIAN = Semestral YEAR = Anual |  |
| 86 | Base de cálculo | Numerador/Denominador, em que tanto o numerador como o denominador são carateres numéricos ou a expressão «Actual», por exemplo: 30/360 ou Actual/365 |  |
| 87 | Série | Campo alfanumérico com um máximo de 5 carateres |  |
| 88 | Versão | Campo alfanumérico com um máximo de 5 carateres |  |
| 89 | Fator do índice | Até 10 carateres numéricos, incluindo casas decimais. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. |  |
| 90 | Tranche | T = Em *tranches* U = Não estruturado em *tranches* |  |
| 91 | Ponto de conexão (*Attachment point*) | Máximo de 10 carateres numéricos, incluindo casas decimais, expresso em fração decimal entre 0 e 1. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. |  |
| 92 | Ponto de desconexão (*Detachment point*) | Máximo de 10 carateres numéricos, incluindo casas decimais, expresso em fração decimal entre 0 e 1. O sinal decimal não é contabilizado como um carater numérico. Se for utilizado, deve ser representado por um ponto. |  |
|  | **Seção 2k — Alterações ao contrato** |  |  |
| 93 | Tipo de ação | N = Novo M = Modificação E = Erro C = Cessação antecipada R = Correção Z = Compressão V = Atualização da avaliação P = Componente da posição |  |
| 94 | Nível | T = Transação P = Posição |  |

---
