#### CARDINALIDADES

MC 1x (por declaração)

MI 9,999x (por MC)

HC 99,999x (por MC para a entrada)

HC 999x (por MC para o trânsito)

HI 9,999x (por HC)

GS 1x (por declaração de exportação e importação)

GS 9,999x (por declaração complementar recapitulativa)

GS 1x (por HC)

SI 9,999x (por GS)

Cardinalidades para classes de dados

| Elemento/ classe de dados Subelemento/ subclasse de dados | Nome do elemento/ classe de dados | Nome do subelemento/ subclasse de dados | Cardinalidade Declaração | Cardinalidade MC | Cardinalidade MI | Cardinalidade HC | Cardinalidade HI | Cardinalidade GS | Cardinalidade SI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11 01 000 000 | Tipo de declaração |  | 1x |  |  |  | 1x |  |  |
| 11 02 000 000 | Tipo de declaração adicional |  | 1x |  |  |  |  |  |  |
| 11 03 000 000 | Número da adição |  |  |  | 1x |  | 1x |  | 1x |
| 11 04 000 000 | Indicador de circunstância específica |  | 1x |  |  |  |  |  |  |
| 11 05 000 000 | Indicador de reentrada |  | 1x |  |  |  |  |  |  |
| 11 06 000 000 | Remessa fracionada |  | 1x |  |  |  |  |  |  |
| 11 06 001 000 |  | Indicador de remessa fracionada | 1x |  |  |  |  |  |  |
| 11 06 002 000 |  | MRN anterior | 1x |  |  |  |  |  |  |
| 11 07 000 000 | Segurança |  | 1x |  |  |  |  |  |  |
| 11 08 000 000 | Indicador de conjunto de dados reduzido |  | 1x |  |  |  |  |  |  |
| 11 09 000 000 | Regime |  |  |  |  |  |  |  | 1x |
| 11 09 001 000 |  | Regime solicitado |  |  |  |  |  |  | 1x |
| 11 09 002 000 |  | Regime precedente |  |  |  |  |  |  | 1x |
| 11 10 000 000 | Regime adicional |  |  |  |  |  |  |  | 99x |
| 11 11 000 000 | Número da adição na declaração |  |  |  |  |  | 1x |  |  |
| 12 01 000 000 | Documento precedente |  | 9,999x | 9,999x | 99x | 99x | 99x | 99x | 99x |
| 12 01 001 000 |  | Número de referência | 1x | 1x | 1x | 1x | 1x | 1x | 1x |
| 12 01 002 000 |  | Tipo | 1x | 1x | 1x | 1x | 1x | 1x | 1x |
| 12 01 003 000 |  | Tipo de volumes |  |  | 1x |  | 1x |  | 1x |
| 12 01 004 000 |  | Número de volumes |  |  | 1x |  | 1x |  | 1x |
| 12 01 005 000 |  | Unidade de medida e qualificador |  |  | 1x |  | 1x |  | 1x |
| 12 01 006 000 |  | Quantidade |  |  | 1x |  | 1x |  | 1x |
| 12 01 079 000 |  | Complemento de informações |  | 1x |  | 1x | 1x |  |  |
| 12 01 007 000 |  | Número da adição*** |  | 1x | 1x | 1x | 1x |  | 1x |
| 12 02 000 000 | Informações adicionais |  |  | 99x | 99x | 99x | 99x | 99x | 99x |
| 12 02 008 000 |  | Código |  | 1x | 1x | 1x | 1x | 1x | 1x |
| 12 02 009 000 |  | Texto |  | 1x | 1x | 1x | 1x | 1x | 1x |
| 12 03 000 000 | Documento de suporte |  |  | 99x | 99x | 99x | 99x | 99x | 99x |
| 12 03 001 000 |  | Número de referência |  | 1x | 1x | 1x | 1x | 1x | 1x |
| 12 03 002 000 |  | Tipo |  | 1x | 1x | 1x | 1x | 1x | 1x |
| 12 03 010 000 |  | Designação da entidade emissora |  |  |  |  |  | 1x | 1x |
| 12 03 005 000 |  | Unidade de medida e qualificador |  |  |  |  |  |  | 1x |
| 12 03 006 000 |  | Quantidade |  |  |  |  |  |  | 1x |
| 12 03 011 000 |  | Data de validade |  |  |  |  |  | 1x | 1x |
| 12 03 012 000 |  | Moeda |  |  |  |  |  |  | 1x |
| 12 03 013 000 |  | Número da linha da adição no documento |  | 1x |  |  | 1x | 1x | 1x |
| 12 03 014 000 |  | Montante |  |  |  |  |  |  | 1x |
| 12 03 079 000 |  | Complemento de informações |  | 1x |  |  | 1x |  |  |
| 12 04 000 000 | Referência adicional |  |  | 99x | 99x | 99x | 99x | 99x | 99x |
| 12 04 001 000 |  | Número de referência |  | 1x |  | 1x | 1x | 1x | 1x |
| 12 04 002 000 |  | Tipo |  | 1x | 1x | 1x | 1x | 1x | 1x |
| 12 05 000 000 | Documento de transporte |  | 9,999x | 99x |  | 99x |  | 99x | 99x |
| 12 05 001 000 |  | Número de referência | 1x | 1x |  | 1x |  | 1x | 1x |
| 12 05 002 000 |  | Tipo | 1x | 1x |  | 1x |  | 1x | 1x |
| 12 06 000 000 | Número da caderneta TIR |  | 1x |  |  |  |  |  |  |
| 12 07 000 000 | Referência do pedido de remissão |  | 1x |  |  |  |  |  |  |
| 12 08 000 000 | Número de referência/NRUR |  |  | 1x | 1x | 1x | 1x | 1x | 1x |
| 12 09 000 000 | NRL |  | 1x |  |  |  |  |  |  |
| 12 10 000 000 | Diferimento de pagamento |  | 9x |  |  |  |  |  |  |
| 12 11 000 000 | Entreposto |  |  | 1x |  |  |  | 1x |  |
| 12 11 002 000 |  | Tipo |  | 1x |  |  |  | 1x |  |
| 12 11 015 000 |  | Identificador |  | 1x |  |  |  | 1x |  |
| 12 12 000 000 | Autorização |  | 99x |  |  |  |  |  | 99x |
| 12 12 002 000 |  | Tipo | 1x |  |  |  |  |  | 1x |
| 12 12 001 000 |  | Número de referência | 1x |  |  |  |  |  | 1x |
| 12 12 080 000 |  | Titular da autorização | 1x |  |  |  |  |  | 1x |
| 12 13 000 000 | Tipo de pedido de prova |  | 1x |  |  |  |  |  |  |
| 13 01 000 000 | Exportador |  | 1x |  |  |  |  | 1x | 1x |
| 13 01 016 000 |  | Nome | 1x |  |  |  |  | 1x | 1x |
| 13 01 017 000 |  | Número de identificação | 1x |  |  |  |  | 1x | 1x |
| 13 01 018 000 |  | Endereço | 1x |  |  |  |  | 1x | 1x |
| 13 02 000 000 | Expedidor |  |  | 1x | 1x | 1x |  | 1x | 1x |
| 13 02 016 000 |  | Nome |  | 1x | 1x | 1x |  | 1x | 1x |
| 13 02 017 000 |  | Número de identificação |  | 1x | 1x | 1x |  | 1x | 1x |
| 13 02 028 000 |  | Tipo de pessoa |  | 1x |  | 1x |  |  |  |
| 13 02 018 000 |  | Endereço |  | 1x | 1x | 1x |  | 1x | 1x |
| 13 02 029 000 |  | Comunicação |  | 9x |  | 9x |  |  |  |
| 13 02 074 000 |  | Pessoa a contactar |  | 9x |  | 9x |  |  |  |
| 13 03 000 000 | Destinatário |  | 1x | 1x | 1x | 1x |  | 1x | 1x |
| 13 03 016 000 |  | Nome | 1x | 1x | 1x | 1x |  | 1x | 1x |
| 13 03 017 000 |  | Número de identificação | 1x | 1x | 1x | 1x |  | 1x | 1x |
| 13 03 028 000 |  | Tipo de pessoa |  | 1x |  | 1x |  |  |  |
| 13 03 018 000 |  | Endereço | 1x | 1x | 1x | 1x |  | 1x | 1x |
| 13 03 029 000 |  | Comunicação |  | 9x |  | 9x |  |  |  |
| 13 04 000 000 | Importador |  | 1x |  |  |  |  |  |  |
| 13 04 016 000 |  | Nome | 1x |  |  |  |  |  |  |
| 13 04 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 04 018 000 |  | Endereço | 1x |  |  |  |  |  |  |
| 13 05 000 000 | Declarante |  | 1x |  |  |  |  |  |  |
| 13 05 016 000 |  | Nome | 1x |  |  |  |  |  |  |
| 13 05 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 05 018 000 |  | Endereço | 1x |  |  |  |  |  |  |
| 13 05 029 000 |  | Comunicação | 9x |  |  |  |  |  |  |
| 13 05 074 000 |  | Pessoa a contactar | 9x |  |  |  |  |  |  |
| 13 06 000 000 | Representante |  | 1x |  |  |  |  |  |  |
| 13 06 016 000 |  | Nome | 1x |  |  |  |  |  |  |
| 13 06 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 06 030 000 |  | Estatuto | 1x |  |  |  |  |  |  |
| 13 06 018 000 |  | Endereço | 1x |  |  |  |  |  |  |
| 13 06 029 028 |  | Comunicação | 9x |  |  |  |  |  |  |
| 13 06 074 000 |  | Pessoa a contactar | 9x |  |  |  |  |  |  |
| 13 07 000 000 | Titular do regime de trânsito |  | 1x |  |  |  |  |  |  |
| 13 07 016 000 |  | Nome | 1x |  |  |  |  |  |  |
| 13 07 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 07 078 000 |  | Número de identificação do titular TIR | 1x |  |  |  |  |  |  |
| 13 07 018 000 |  | Endereço | 1x |  |  |  |  |  |  |
| 13 07 074 000 |  | Pessoa a contactar | 1x |  |  |  |  |  |  |
| 13 08 000 000 | Vendedor |  |  |  |  |  |  | 1x | 1x |
| 13 08 016 000 |  | Nome |  |  |  |  |  | 1x | 1x |
| 13 08 017 000 |  | Número de identificação |  |  |  |  |  | 1x | 1x |
| 13 08 028 000 |  | Tipo de pessoa |  |  |  |  |  | 1x | 1x |
| 13 08 018 000 |  | Endereço |  |  |  |  |  | 1x | 1x |
| 13 08 029 000 |  | Comunicação |  |  |  |  |  | 9x |  |
| 13 09 000 000 | Comprador |  |  |  |  |  |  | 1x | 1x |
| 13 09 016 000 |  | Nome |  |  |  |  |  | 1x | 1x |
| 13 09 017 000 |  | Número de identificação |  |  |  |  |  | 1x | 1x |
| 13 09 028 000 |  | Tipo de pessoa |  |  |  |  |  | 1x | 1x |
| 13 09 018 000 |  | Endereço |  |  |  |  |  | 1x | 1x |
| 13 09 029 000 |  | Comunicação |  |  |  |  |  | 9x |  |
| 13 10 000 000 | Pessoa que notifica a chegada |  | 1x |  |  |  |  |  |  |
| 13 10 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 10 029 000 |  | Comunicação | 9x |  |  |  |  |  |  |
| 13 11 000 000 | Pessoa que apresenta as mercadorias |  | 1x |  |  |  |  |  |  |
| 13 11 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 12 000 000 | Transportador |  |  | 1x |  | 1x |  |  |  |
| 13 12 016 000 |  | Nome |  | 1x |  |  |  |  |  |
| 13 12 017 000 |  | Número de identificação |  | 1x |  | 1x |  |  |  |
| 13 12 018 000 |  | Endereço |  | 1x |  |  |  |  |  |
| 13 12 029 000 |  | Comunicação |  | 9x |  |  |  |  |  |
| 13 12 074 000 |  | Pessoa a contactar |  | 9x |  |  |  |  |  |
| 13 13 000 000 | Parte a notificar |  |  | 1x |  | 1x |  |  |  |
| 13 13 016 000 |  | Nome |  | 1x |  | 1x |  |  |  |
| 13 13 017 000 |  | Número de identificação |  | 1x |  | 1x |  |  |  |
| 13 13 028 000 |  | Tipo de pessoa |  | 1x |  | 1x |  |  |  |
| 13 13 018 000 |  | Endereço |  | 1x |  | 1x |  |  |  |
| 13 13 029 000 |  | Comunicação |  | 9x |  | 9x |  |  |  |
| 13 14 000 000 | Interveniente adicional na cadeia de abastecimento |  |  | 99x | 99x | 99x | 99x | 99x | 99x |
| 13 14 031 000 |  | Função |  | 1x | 1x | 1x | 1x | 1x | 1x |
| 13 14 017 000 |  | Número de identificação |  | 1x | 1x | 1x | 1x | 1x | 1x |
| 13 15 000 000 | Declarante suplementar |  |  | 1x |  | 1x |  |  |  |
| 13 15 017 000 |  | Número de identificação |  | 1x |  | 1x |  |  |  |
| 13 15 032 000 |  | Tipo de apresentação suplementar |  | 1x |  | 1x |  |  |  |
| 13 16 000 000 | Referência fiscal adicional |  |  |  |  |  |  | 99x | 99x |
| 13 16 031 000 |  | Função |  |  |  |  |  | 1x | 1x |
| 13 16 034 000 |  | Número de identificação de referência fiscal**** |  |  |  |  |  | 1x | 1x |
| 13 17 000 000 | Pessoa que apresenta o manifesto aduaneiro das mercadorias |  | 1x |  |  |  |  |  |  |
| 13 17 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 18 000 000 | Pessoa que solicita uma prova do estatuto aduaneiro de mercadorias UE |  | 1x |  |  |  |  |  |  |
| 13 18 016 000 |  | Nome | 1x |  |  |  |  |  |  |
| 13 18 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 18 018 000 |  | Endereço | 1x |  |  |  |  |  |  |
| 13 18 074 000 |  | Pessoa a contactar | 9x |  |  |  |  |  |  |
| 13 19 000 000 | Pessoa que notifica a chegada das mercadorias na sequência da circulação em regime de depósito temporário |  | 1x |  |  |  |  |  |  |
| 13 19 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 20 000 000 | Pessoa que presta uma garantia |  | 1x |  |  |  |  |  |  |
| 13 20 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 21 000 000 | Pessoa responsável pelo pagamento dos direitos aduaneiros |  | 1x |  |  |  |  |  |  |
| 13 21 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 22 000 000 | NOVO | Pessoa que apresenta as mercadorias na alfândega | 1x |  |  |  |  |  |  |
| 13 22 016 000 |  | Nome | 1x |  |  |  |  |  |  |
| 13 22 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 22 018 000 |  | Endereço | 1x |  |  |  |  |  |  |
| 13 22 074 000 |  | Pessoa a contactar | 9x |  |  |  |  |  |  |
| 14 01 000 000 | Condições de entrega |  |  |  |  |  |  | 1x |  |
| 14 01 035 000 |  | Código INCOTERM |  |  |  |  |  | 1x |  |
| 14 01 009 000 |  | Texto |  |  |  |  |  | 1x |  |
| 14 01 036 000 |  | UN/LOCODE |  |  |  |  |  | 1x |  |
| 14 01 020 000 |  | País |  |  |  |  |  | 1x |  |
| 14 01 037 000 |  | Localização |  |  |  |  |  | 1x |  |
| 14 02 000 000 | Despesas de transporte |  |  | 1x | 1x | 1x |  |  |  |
| 14 02 038 000 |  | Método de pagamento |  | 1x | 1x | 1x |  |  |  |
| 14 03 000 000 | Direitos e imposições |  |  |  |  |  |  |  | 99x |
| 14 03 039 000 |  | Tipo de imposição |  |  |  |  |  |  | 1x |
| 14 03 038 000 |  | Método de pagamento |  |  |  |  |  |  | 1x |
| 14 03 042 000 |  | Montante da imposição devido |  |  |  |  |  |  | 1x |
| 14 03 040 000 |  | Base tributável |  |  |  |  |  |  | 99x |
| 14 16 000 000 |  | Montante total dos direitos e imposições |  |  |  |  |  |  | 1x |
| 14 17 000 000 | Unidade monetária interna |  | 1x |  |  |  |  |  |  |
| 14 04 000 000 | Acréscimos e deduções |  |  |  |  |  |  | 99x | 99x |
| 14 04 008 000 |  | Código |  |  |  |  |  | 1x | 1x |
| 14 04 012 000**** |  | Moeda**** |  |  |  |  |  | 1x**** | 1x**** |
| 14 04 014 000 |  | Montante |  |  |  |  |  | 1x | 1x |
| 14 05 000 000 | Moeda de faturação |  |  |  |  |  |  | 1x |  |
| 14 06 000 000 | Montante total faturado |  |  |  |  |  |  | 1x |  |
| 14 07 000 000 | Indicadores de avaliação |  |  |  |  |  |  |  | 1x |
| 14 08 000 000 | Montante da adição faturado |  |  |  |  |  |  |  | 1x |
| 14 09 000 000 | Taxa de câmbio |  | 1x°°° |  |  |  |  | 1x*** |  |
| 14 10 000 000 | Método de avaliação |  |  |  |  |  |  |  | 1x |
| 14 11 000 000 | Preferência |  |  |  |  |  |  |  | 1x |
| 14 12 000 000 | Valor postal |  |  |  |  |  | 1x |  | 1x |
| 14 12 012 000 |  | Moeda |  |  |  |  | 1x |  | 1x |
| 14 12 014 000 |  | Montante |  |  |  |  | 1x |  | 1x |
| 14 13 000 000 | Taxas postais |  | 1x |  |  | 1x |  |  |  |
| 14 13 012 000 |  | Moeda | 1x |  |  | 1x |  |  |  |
| 14 13 014 000 |  | Montante | 1x |  |  | 1x |  |  |  |
| 14 14 000 000 | Valor intrínseco |  |  |  |  |  |  |  | 1x |
| 14 14 012 000 |  | Moeda |  |  |  |  |  |  | 1x |
| 14 14 014 000 |  | Montante |  |  |  |  |  |  | 1x |
| 14 15 000 000 | Custos de transporte e de seguro até ao destino |  |  |  |  |  |  | 1x | 1x |
| 14 15 012 000 |  | Moeda |  |  |  |  |  | 1x | 1x |
| 14 15 014 000 |  | Montante |  |  |  |  |  | 1x | 1x |
| 15 01 000 000 | Data e hora de partida previstas |  | 1x |  |  |  |  |  |  |
| 15 02 000 000 | Data e hora de partida efetivas |  | 1x |  |  |  |  |  |  |
| 15 03 000 000 | Data e hora previstas de chegada |  | 1x |  |  |  |  |  |  |
| 15 04 000 000 | Data e hora previstas de chegada ao porto de descarga |  | 1x | 1x |  |  |  |  |  |
| 15 05 000 000 | Data e hora efetivas de chegada |  | 1x |  |  |  |  |  |  |
| 15 06 000 000 | Data da declaração |  | 1x |  |  |  |  |  |  |
| 15 07 000 000 | Período de validade exigido para a prova |  | 1x |  |  |  |  |  |  |
| 15 07 082 000 |  | Número de dias | 1x |  |  |  |  |  |  |
| 15 07 083 000 |  | Justificação | 1x |  |  |  |  |  |  |
| 15 08 000 000 | Data e hora de apresentação das mercadorias |  | 1x |  |  |  |  |  |  |
| 15 09 000 000 | Data de aceitação |  |  |  |  |  |  | 1x |  |
| 15 10 000 000^***^ | Data efetiva da exportação^***^ |  |  |  |  |  |  | 1x^***^ |  |
| 15 11 000 000 | Data-limite |  | 1x |  |  |  |  |  |  |
| 16 02 000 000 | Estado-Membro consultado |  | 1x |  |  |  |  |  |  |
| 16 02 020 000 |  | País | 1x |  |  |  |  |  |  |
| 16 03 000 000 | País de destino |  |  | 1x |  | 1x* | 1x | 1x | 1x |
| 16 04 000 000 | Região de destino |  |  |  |  |  |  | 1x | 1x |
| 16 05 000 000 | Local de entrega |  |  | 1x |  | 1x |  |  |  |
| 16 05 036 000 |  | UN/LOCODE |  | 1x |  | 1x |  |  |  |
| 16 05 020 000 |  | País |  | 1x |  | 1x |  |  |  |
| 16 05 037 000 |  | Localização |  | 1x |  | 1x |  |  |  |
| 16 06 000 000 | País de expedição |  |  | 1x |  | 1x | 1x | 1x | 1x |
| 16 07 000 000 | País de exportação |  |  |  |  |  |  | 1x | 1x |
| 16 08 000 000 | País de origem |  |  |  |  |  | 1x |  | 1x |
| 16 09 000 000 | Região ou país de origem/estatuto preferencial**** |  |  |  |  |  |  |  | 1x |
| 16 10 000 000 | Região de expedição |  |  |  |  |  |  |  | 1x |
| 16 11 000 000 | Países de rota dos meios de transporte |  | 99x |  |  |  |  |  |  |
| 16 11 020 000 |  | País | 1x |  |  |  |  |  |  |
| 16 12 000 000 | País de rota da remessa |  |  | 99x |  | 99x |  |  |  |
| 16 12 020 000 |  | País |  | 1x |  | 1x |  |  |  |
| 16 13 000 000 | Local de carga |  |  | 1x |  |  |  |  |  |
| 16 13 036 000 |  | UN/LOCODE |  | 1x |  |  |  |  |  |
| 16 13 020 000 |  | País |  | 1x |  |  |  |  |  |
| 16 13 037 000 |  | Localização |  | 1x |  |  |  |  |  |
| 16 14 000 000 | Local de descarga |  |  | 1x |  |  |  |  |  |
| 16 14 036 000 |  | UN/LOCODE |  | 1x |  |  |  |  |  |
| 16 14 020 000 |  | País |  | 1x |  |  |  |  |  |
| 16 14 037 000 |  | Localização |  | 1x |  |  |  |  |  |
| 16 15 000 000 | Localização das mercadorias |  |  | 1x |  |  |  | 1x |  |
| 16 15 045 000 |  | Tipo de localização |  | 1x |  |  |  | 1x |  |
| 16 15 046 000 |  | Qualificador de identificação |  | 1x |  |  |  | 1x |  |
| 16 15 036 000 |  | UN/LOCODE |  | 1x |  |  |  | 1x |  |
| 16 15 047 000 |  | Estância aduaneira |  | 1x |  |  |  | 1x |  |
| 16 15 048 000 |  | GNSS |  | 1x |  |  |  | 1x |  |
| 16 15 051 000 |  | Operador económico |  | 1x |  |  |  | 1x |  |
| 16 15 052 000 |  | Número da autorização |  | 1x |  |  |  | 1x |  |
| 16 15 053 000 |  | Identificador adicional |  | 1x |  |  |  | 1x |  |
| 16 15 018 000 |  | Endereço |  | 1x |  |  |  | 1x |  |
| 16 15 081 000 |  | Endereço de código postal |  | 1x |  |  |  | 1x |  |
| 16 15 074 000 |  | Pessoa a contactar |  | 9x |  |  |  | 9x |  |
| 16 16 000 000 | Local de aceitação |  |  | 1x |  | 1x |  |  |  |
| 16 16 036 000 |  | UN/LOCODE |  | 1x |  | 1x |  |  |  |
| 16 16 020 000 |  | País |  | 1x |  | 1x |  |  |  |
| 16 16 037 000 |  | Localização |  | 1x |  | 1x |  |  |  |
| 16 17 000 000 | Itinerário obrigatório*** |  | 1x |  |  |  |  |  |  |
| 17 01 000 000 | Estância aduaneira de saída |  | 1x |  |  |  |  |  |  |
| 17 01 001 000 |  | Número de referência | 1x |  |  |  |  |  |  |
| 17 02 000 000 | Estância aduaneira de exportação |  | 1x |  |  |  |  |  |  |
| 17 02 001 000 |  | Número de referência | 1x |  |  |  |  |  |  |
| 17 03 000 000 | Estância aduaneira de partida |  | 1x |  |  |  |  |  |  |
| 17 03 001 000 |  | Número de referência | 1x |  |  |  |  |  |  |
| 17 04 000 000 | Estância aduaneira de passagem |  | 9x |  |  |  |  |  |  |
| 17 04 001 000 |  | Número de referência | 1x |  |  |  |  |  |  |
| 17 05 000 000 | Estância aduaneira de destino |  | 1x |  |  |  |  |  |  |
| 17 05 001 000 |  | Número de referência | 1x |  |  |  |  |  |  |
| 17 06 000 000 | Estância aduaneira de saída de passagem |  | 9x |  |  |  |  |  |  |
| 17 06 001 000 |  | Número de referência | 1x |  |  |  |  |  |  |
| 17 07 000 000 | Primeira estância aduaneira de entrada |  | 1x |  |  |  |  |  |  |
| 17 07 001 000 |  | Número de referência | 1x |  |  |  |  |  |  |
| 17 08 000 000 | Primeira estância aduaneira de entrada efetiva |  | 1x |  |  |  |  |  |  |
| 17 08 001 000 |  | Número de referência | 1x |  |  |  |  |  |  |
| 17 09 000 000 | Estância aduaneira de apresentação |  | 1x |  |  |  |  |  |  |
| 17 09 001 000 |  | Número de referência | 1x |  |  |  |  |  |  |
| 17 10 000 000 | Estância aduaneira de controlo |  | 1x |  |  |  |  |  |  |
| 17 10 001 000 |  | Número de referência | 1x |  |  |  |  |  |  |
| 18 01 000 000 | Massa líquida |  |  |  |  |  | 1x |  | 1x |
| 18 02 000 000 | Unidade suplementar*** |  |  |  |  |  | 1x |  | 1x |
| 18 03 000 000 | Massa bruta total |  | 1x | 1x |  | 1x |  |  |  |
| 18 04 000 000 | Massa bruta |  |  | 1x | 1x | 1x | 1x | 1x | 1x |
| 18 05 000 000 | Designação das mercadorias |  |  |  | 1x |  | 1x |  | 1x |
| 18 06 000 000 | Volumes |  |  |  | 99x |  | 99x |  | 99x |
| 18 06 003 000 |  | Tipo de volumes |  |  | 1x |  | 1x |  | 1x |
| 18 06 004 000 |  | Número de volumes |  |  | 1x |  | 1x |  | 1x |
| 18 06 054 000 |  | Marcas de expedição |  |  | 1x |  | 1x |  | 1x |
| 18 07 000 000 | Mercadorias perigosas |  |  |  | 99x |  | 99x |  |  |
| 18 07 055 000 |  | Número ONU |  |  | 1x |  | 1x |  |  |
| 18 08 000 000 | Código CUS |  |  |  | 1x |  | 1x |  | 1x |
| 18 09 000 000 | Código das mercadorias |  |  |  | 1x |  | 1x |  | 1x |
| 18 09 056 000 |  | Código da subposição do Sistema Harmonizado |  |  | 1x |  | 1x |  | 1x |
| 18 09 057 000 |  | Código da Nomenclatura Combinada |  |  | 1x |  | 1x |  | 1x |
| 18 09 058 000 |  | Código TARIC |  |  |  |  |  |  | 1x |
| 18 09 059 000 |  | Código adicional TARIC |  |  |  |  |  |  | 99x |
| 18 09 060 000 |  | Código adicional nacional |  |  |  |  |  |  | 99x |
| 18 10 000 000 | Tipo de mercadorias |  |  |  |  |  | 1x |  | 1x |
| 19 01 000 000 | Indicador de contentor |  |  | 1x |  | 1x |  | 1x |  |
| 19 02 000 000 | Número de referência do transporte |  | 9x | 9x |  |  |  |  |  |
| 19 03 000 000 | Modo de transporte na fronteira |  | 1x | 1x |  |  |  | 1x |  |
| 19 04 000 000 | Modo de transporte interior |  |  | 1x |  |  |  | 1x |  |
| 19 05 000 000 | Meios de transporte à partida |  |  | 999x |  | 999x |  | 999x |  |
| 19 05 061 000 |  | Tipo de identificação |  | 1x |  | 1x |  | 1x |  |
| 19 05 017 000 |  | Número de identificação |  | 1x |  | 1x |  | 1x |  |
| 19 05 062 000 |  | Nacionalidade |  | 1x |  | 1x |  | 1x |  |
| 19 06 000 000 | Meio de transporte à chegada |  |  | 1x |  |  |  | 1x |  |
| 19 06 061 000 |  | Tipo de identificação |  | 1x |  |  |  | 1x |  |
| 19 06 017 000 |  | Número de identificação |  | 1x |  |  |  | 1x |  |
| 19 07 000 000 | Equipamento de transporte |  | 9,999x | 9,999x | 9,999x | 9,999x | 9,999x | 9,999x |  |
| 19 07 044 000 |  | Referência das mercadorias | 9,999x | 9,999x |  |  |  | 9,999x |  |
| 19 07 063 000 |  | Número de identificação do contentor | 1x | 1x | 1x | 1x | 1x | 1x |  |
| 19 07 064 000 |  | Dimensões e tipo do contentor |  | 1x | 1x | 1x | 1x |  |  |
| 19 07 065 000 |  | Estado de acondicionamento do contentor |  | 1x | 1x | 1x | 1x |  |  |
| 19 07 066 000 |  | Código do tipo de fornecedor do contentor |  | 1x | 1x | 1x | 1x |  |  |
| 19 08 000 000 | Meio de transporte ativo na fronteira |  | 1x | 9x |  |  |  | 1x |  |
| 19 08 061 000 |  | Tipo de identificação | 1x | 1x |  |  |  | 1x |  |
| 19 08 017 000 |  | Número de identificação | 1x | 1x |  |  |  | 1x |  |
| 19 08 062 000 |  | Nacionalidade | 1x | 1x |  |  |  | 1x |  |
| 19 08 067 000 |  | Tipo de meio de transporte | 1x |  |  |  |  |  |  |
| 19 08 084 000 |  | Estância aduaneira na fronteira |  | 1x |  |  |  |  |  |
| 19 09 000 000 | Meio de transporte passivo na fronteira |  |  | 999x |  | 999x | 999x |  |  |
| 19 09 061 000 |  | Tipo de identificação |  | 1x |  | 1x | 1x |  |  |
| 19 09 017 000 |  | Número de identificação |  | 1x |  | 1x | 1x |  |  |
| 19 09 062 000 |  | Nacionalidade |  | 1x |  | 1x | 1x |  |  |
| 19 09 067 000 |  | Tipo de meio de transporte |  | 1x |  | 1x | 1x |  |  |
| 19 10 000 000 | Selo |  |  | 99x | 99x | 99x | 99x |  |  |
| 19 10 068 000 |  | Número de selos |  | 1x [(^1^)](http://publications.europa.eu/resource/cellar/b9887903-35ca-11f0-8a44-01aa75ed71a1.0019.02/DOC_1#E0030) | 1x [(^1^)](http://publications.europa.eu/resource/cellar/b9887903-35ca-11f0-8a44-01aa75ed71a1.0019.02/DOC_1#E0030) | 1x [(^1^)](http://publications.europa.eu/resource/cellar/b9887903-35ca-11f0-8a44-01aa75ed71a1.0019.02/DOC_1#E0030) | 1x [(^1^)](http://publications.europa.eu/resource/cellar/b9887903-35ca-11f0-8a44-01aa75ed71a1.0019.02/DOC_1#E0030) |  |  |
| 19 10 015 000 |  | Identificador |  | 1x | 1x | 1x | 1x |  |  |
| 19 11 000 000 | Número de identificação do recetáculo |  |  | 9,999x |  | 9,999x |  |  |  |
| 99 01 000 000 | Número de ordem do contingente |  |  |  |  |  |  |  | 1x |
| 99 02 000 000 | Tipo de garantia |  | 9x |  |  |  |  |  |  |
| 99 03 000 000 | Referência da garantia |  | 99x |  |  |  |  |  |  |
| 99 03 069 000 |  | NRG | 1x |  |  |  |  |  |  |
| 99 03 070 000 |  | Código de acesso | 1x |  |  |  |  |  |  |
| 99 03 012 000 |  | Moeda | 1x |  |  |  |  |  |  |
| 99 03 071 000 |  | Montante a cobrir | 1x |  |  |  |  |  |  |
| 99 03 072 000 |  | Estância aduaneira de garantia | 1x |  |  |  |  |  |  |
| 99 03 073 000 |  | Outra referência da garantia | 1x |  |  |  |  |  |  |
| 99 04 000 000 | Referência da garantia específica |  | 1x |  |  |  |  |  |  |
| 99 05 000 000 | Natureza da transação |  |  |  |  |  |  | 1x | 1x |
| 99 06 000 000 | Valor estatístico |  |  |  |  |  |  |  | 1x |
| (^1^) A cardinalidade para o número de selos deve ser entendida em relação ao equipamento de transporte, ou seja, 1x por contentor. |  |  |  |  |  |  |  |  |  |
