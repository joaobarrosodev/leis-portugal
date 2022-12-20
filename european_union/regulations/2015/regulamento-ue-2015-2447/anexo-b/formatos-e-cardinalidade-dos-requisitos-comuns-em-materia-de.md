#### Formatos e cardinalidade dos requisitos comuns em matéria de dados para declarações e notificações

| Elemento/ classe de dados Subelemento/ subclasse de dados Número do subelemento de dados | Nome do elemento/classe de dados | Nome do subelem ento/sub-classe de dados | Nome do subelemento de dados | Forma-to | Lista de códigos constan-te do Título II (S/N) | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| 11 01 000 000 | Tipo de declaração |  |  | an..5 | S |  |
| 11 02 000 000 | Tipo de declaração adicional |  |  | a1 | S |  |
| 11 03 000 000 | Número da adição |  |  | n..5 | N |  |
| 11 04 00 0000 | Indicador de circunstância específica |  |  | an3 | S |  |
| 11 05 000 000 | Indicador de reentrada |  |  | n1 | S |  |
| 11 06 000 000 | Fracionamento de uma remessa |  |  |  | N |  |
| 11 06 001 000 |  | Indicador de remessa fracionada |  | n1 | S |  |
| 11 06 002 000 |  | MRN anterior |  | an18 | N |  |
| 11 07 000 000 | Segurança |  |  | n1 | S |  |
| 11 08 000 000 | Indicador de conjunto de dados reduzido |  |  | n1 | S |  |
| 11 09 000 000 | Regime |  |  |  | N |  |
| 11 09 001 000 |  | Regime solicitado |  | an2 | S |  |
| 11 09 002 000 |  | Regime anterior |  | an2 | S |  |
| 11 10 000 000 | Regime adicional |  |  | an3 | S | Os códigos da União são especificados no Título II. Os Estados-Membros podem definir códigos nacionais. Os códigos nacionais devem ter o formato n1an2. |
| 12 01 000 000 | Documento precedente |  |  |  | N |  |
| 12 01 001 000 |  | Número de referência |  | an..70 | N |  |
| 12 01 002 000 |  | Tipo |  | an4 | N | Os códigos constam da base de dados TARIC. |
| 12 01 003 000 |  | Tipo de volumes |  | an..2 | N | Código de tipo de embalagem referido na nota introdutória 13 número 1. |
| 12 01 004 000 |  | Número de volumes |  | n..8 | N |  |
| 12 01 005 000 |  | Unidade de medida e qualificador |  | an..4 | N | Devem ser utilizados as unidades de medida e os qualificadores definidos na TARIC. Nesse caso, o formato das unidades de medida e dos qualificadores deve ser an..4, mas nunca deve ser o formato n..4, que se reserva às unidades de medida e qualificadores nacionais. Na ausência de tais unidades de medida e qualificadores na TARIC, podem ser utilizados unidades de medida e qualificadores nacionais. O seu formato deve ser n..4. |
| 12 01 006 000 |  | Quantidade |  | n..16,6 | N |  |
| 12 01 079 000 |  | Complemento de informações |  | an..35 | N |  |
| 12 01 007 000 |  | Identificador da adição |  | n..5 | N |  |
| 12 02 000 000 | Informações adicionais |  |  |  | N |  |
| 12 02 008 000 |  | Código |  | an5 | S | Os códigos da União são especificados no Título II. Os Estados-Membros podem definir códigos nacionais. Os códigos nacionais devem ter o formato a1an4. |
| 12 02 009 000 |  | Texto |  | an..512 | N |  |
| 12 03 000 000 | Documento de suporte |  |  |  | N |  |
| 12 03 001 000 |  | Número de referência |  | an..70 | N |  |
| 12 03 002 000 |  | Tipo |  | an4 | N | Os códigos dos documentos, certificados e autorizações da União ou internacionais constam da base de dados TARIC. O seu formato é a1an3. Para os documentos, certificados e autorizações nacionais, os Estados-Membros podem definir códigos nacionais. Os códigos nacionais devem ter o formato n1an3. |
| 12 03 010 000 |  | Designação da entidade emissora |  | an..70 | N |  |
| 12 03 005 000 |  | Unidade de medida e qualificador | — | an..4 | N | Devem ser utilizados as unidades de medida e os qualificadores definidos na TARIC. Nesse caso, o formato das unidades de medida e dos qualificadores deve ser an..4, mas nunca deverá ser n..4 formatos, que se reserva às unidades de medida e qualificadores nacionais. Na ausência de tais unidades de medida e qualificadores na TARIC, podem ser utilizados unidades de medida e qualificadores nacionais. O seu formato deve ser n..4. |
| 12 03 006 000 |  | Quantidade | — | n..16,6 | N |  |
| 12 03 011 000 |  | Data de validade |  | an..19 | N |  |
| 12 03 012 000 |  | Moeda |  | a3 | N | Código de moeda referido na nota introdutória 13 número 2. |
| 12 03 013 000 |  | Número da linha da adição no documento |  | n..5 | N |  |
| 12 03 014 000 |  | Montante |  | n..16,2 | N |  |
| 12 03 079 000 |  | Complemento de informações |  | an..35 | N |  |
| 12 04 000 000 | Referência adicional |  |  |  | N |  |
| 12 04 001 000 |  | Número de referência |  | an..70 | N |  |
| 12 04 002 000 |  | Tipo |  | an4 | N | Os códigos da União constam da base de dados TARIC. O seu formato é a1an3. Os Estados-Membros podem definir códigos nacionais. Os códigos nacionais devem ter o formato n1an3. |
| 12 05 000 000 | Documento de transporte |  |  |  | N |  |
| 12 05 001 000 |  | Número de referência |  | an..70 | N |  |
| 12 05 002 000 |  | Tipo |  | an4 | N | Os códigos constam da base de dados TARIC. |
| 12 06 000 000 | Número da caderneta TIR |  |  | an..12 | N |  |
| 12 07 000 000 | Referência do pedido de remissão |  |  | an..17 | N |  |
| 12 08 000 000 | Número de referência/NRUR |  |  | an..35 | N |  |
| 12 09 000 000 | NRL |  |  | an..22 | N |  |
| 12 10 000 000 | Diferimento de pagamento |  |  | an..35 | N |  |
| 12 11 000 000 | Entreposto |  |  |  | N |  |
| 12 11 002 000 |  | Tipo |  | a1 | S |  |
| 12 11 015 000 |  | Identificador |  | an..35 | N |  |
| 12 12 000 000 | Autorização |  |  |  | N |  |
| 12 12 002 000 |  | Tipo |  | an..4 | N | Os códigos constam da base de dados TARIC. |
| 12 12 001 000 |  | Número de referência |  | an..35 | N |  |
| 12 12 080 000 |  | Titular da autorização |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 13 01 000 000 | Exportador |  |  |  | N |  |
| 13 01 016 000 |  | Nome |  | an..70 | N |  |
| 13 01 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. A estrutura de um número de identificação único de um país terceiro reconhecido pela União é definida no Título II. |
| 13 01 018 000 |  | Endereço |  |  | N |  |
| 13 01 018 019 |  |  | Rua e número | an..70 | N |  |
| 13 01 018 020 |  |  | País | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 13 01 018 021 |  |  | Código postal | an..17 | N |  |
| 13 01 018 022 |  |  | Localidade | an..35 | N |  |
| 13 02 000 000 | Expedidor |  |  |  | N |  |
| 13 02 016 000 |  | Nome |  | an..70 | N |  |
| 13 02 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. A estrutura de um número de identificação único de um país terceiro reconhecido pela União é definida no Título II para o E.D. 1 301 017 000 Número de identificação. |
| 13 02 028 000 |  | Tipo de pessoa |  | n1 | S |  |
| 13 02 018 000 |  | Endereço |  |  | N |  |
| 13 02 018 019 |  |  | Rua e número | an..70 | N |  |
| 13 02 018 023 |  |  | Rua | an..70 | N |  |
| 13 02 018 024 |  |  | Linha adicional para rua | an..70 | N |  |
| 13 02 018 025 |  |  | Número | an..35 | N |  |
| 13 02 018 026 |  |  | Caixa postal | an..70 | N |  |
| 13 02 018 027 |  |  | Subdivisão | an..35 | N |  |
| 13 02 018 020 |  |  | País | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 13 02 018 021 |  |  | Código postal | an..17 | N |  |
| 13 02 018 022 |  |  | Localidade | an..35 | N |  |
| 13 02 029 000 |  | Comunicação |  |  | N |  |
| 13 02 029 015 |  |  | Identificador | an..512 | N |  |
| 13 02 029 002 |  |  | Tipo | an..3 | S |  |
| 13 02 074 000 |  | Pessoa a contactar |  |  |  |  |
| 13 02 074 016 |  |  | Nome | an..70 | N |  |
| 13 02 074 075 |  |  | Número de telefone | an..35 | N |  |
| 13 02 074 076 |  |  | Endereço eletrónico | an..256 | N |  |
| 13 03 000 000 | Destinatário |  |  |  | N |  |
| 13 03 016 000 |  | Nome |  | an..70 | N |  |
| 13 03 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. A estrutura de um número de identificação único de um país terceiro reconhecido pela União é definida no Título II para o E.D. 1 301 017 000 Número de identificação. |
| 13 03 028 000 |  | Tipo de pessoa |  | n1 | S | Deve ser utilizado o código do tipo de pessoa conforme definido no Título II para o E.D. 13 02 028 000 (Expedidor - Tipo de pessoa). |
| 13 03 018 000 |  | Endereço |  |  | N |  |
| 13 03 018 019 |  |  | Rua e número | an..70 | N |  |
| 13 03 018 023 |  |  | Rua | an..70 | N |  |
| 13 03 018 024 |  |  | Linha adicional para rua | an..70 | N |  |
| 13 03 018 025 |  |  | Número | an..35 | N |  |
| 13 03 018 026 |  |  | Caixa postal | an..70 | N |  |
| 13 03 018 027 |  |  | Subdivisão | an..35 | N |  |
| 13 03 018 020 |  |  | País | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 13 03 018 021 |  |  | Código postal | an..17 | N |  |
| 13 03 018 022 |  |  | Localidade | an..35 | N |  |
| 13 03 029 000 |  | Comunicação |  |  | N |  |
| 13 03 029 015 |  |  | Identificador | an..512 | N |  |
| 13 03 029 002 |  |  | Tipo | an..3 | S | Deve ser utilizado o código do tipo de comunicação conforme definido no Título II para o E.D. 13 02 029 002 (Expedidor - Comunicação - Tipo). |
| 13 04 000 000 | Importador |  |  |  | N |  |
| 13 04 016 000 |  | Nome |  | an..70 | N |  |
| 13 04 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 13 04 018 000 |  | Endereço |  |  | N |  |
| 13 04 018 019 |  |  | Rua e número | an..70 | N |  |
| 13 04 018 029 |  |  | País | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 13 04 018 021 |  |  | Código postal | an..17 | N |  |
| 13 04 018 022 |  |  | Localidade | an..35 | N |  |
| 13 05 000 000 | Declarante |  |  |  | N |  |
| 13 05 016 000 |  | Nome |  | an..70 | N |  |
| 13 05 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 13 05 018 000 |  | Endereço |  |  | N |  |
| 13 05 018 019 |  |  | Rua e número | an..70 | N |  |
| 13 05 018 023 |  |  | Rua | an..70 | N |  |
| 13 05 018 024 |  |  | Linha adicional para rua | an..70 | N |  |
| 13 05 018 025 |  |  | Número | an..35 | N |  |
| 13 05 018 026 |  |  | Caixa postal | an..70 | N |  |
| 13 05 018 027 |  |  | Subdivisão | an..35 | N |  |
| 13 05 018 020 |  |  | País | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 13 05 018 021 |  |  | Código postal | an..17 | N |  |
| 13 05 018 022 |  |  | Localidade | an..35 | N |  |
| 13 05 029 000 |  | Comunicação |  |  | N |  |
| 13 05 029 015 |  |  | Identificador | an..512 | N |  |
| 13 05 029 002 |  |  | Tipo | an..3 | S | Deve ser utilizado o código do tipo de comunicação conforme definido no Título II para o E.D. 13 02 029 002 (Expedidor - Comunicação - Tipo). |
| 13 05 074 000 |  | Pessoa a contactar |  |  | N |  |
| 13 05 074 016 |  |  | Nome | an..70 | N |  |
| 13 05 074 075 |  |  | Número de telefone | an..35 | N |  |
| 13 05 074 076 |  |  | Endereço eletrónico | an..256 | N |  |
| 13 06 000 000 | Representante |  |  |  | N |  |
| 13 06 016 000 |  | Nome |  | an..70 | N |  |
| 13 06 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. A estrutura de um número de identificação único de um país terceiro reconhecido pela União é definida no Título II para o E.D. 1 301 017 000 Número de identificação |
| 13 06 030 000 |  | Estatuto |  | n1 | S |  |
| 13 06 018 000 |  | Endereço |  |  | N |  |
| 13 06 018 023 |  |  | Rua | an..70 | N |  |
| 13 06 018 024 |  |  | Linha adicional para rua | an..70 | N |  |
| 13 06 018 025 |  |  | Número | an..35 | N |  |
| 13 06 018 026 |  |  | Caixa postal | an..70 | N |  |
| 13 06 018 027 |  |  | Subdivisão | an..35 | N |  |
| 13 06 018 020 |  |  | País | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 13 06 018 021 |  |  | Código postal | an..17 | N |  |
| 13 06 018 022 |  |  | Localidade | an..35 | N |  |
| 13 06 029 028 |  | Comunicação |  |  | N |  |
| 13 06 029 015 |  |  | Identificador | an..512 | N |  |
| 13 06 029 002 |  |  | Tipo | an..3 | S | Deve ser utilizado o código do tipo de comunicação conforme definido no Título II para o E.D. 13 02 029 002 (Expedidor - Comunicação - Tipo). |
| 13 06 074 000 |  | Pessoa a contactar |  |  | N |  |
| 13 06 074 016 |  |  | Nome | an..70 | N |  |
| 13 06 074 075 |  |  | Número de telefone | an..35 | N |  |
| 13 06 074 076 |  |  | Endereço eletrónico | an..256 | N |  |
| 13 07 000 000 | Titular do regime de trânsito |  |  |  | N |  |
| 13 07 016 000 |  | Nome |  | an..70 | N |  |
| 13 07 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 13 07 078 000 |  | Número de identificação do titular TIR |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 13 07 018 000 |  | Endereço |  |  | N |  |
| 13 07 019 019 |  |  | Rua e número | an..70 | N |  |
| 13 07 020 020 |  |  | País | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 13 07 021 021 |  |  | Código postal | an..17 | N |  |
| 13 07 022 022 |  |  | Localidade | an..35 | N |  |
| 13 07 074 000 |  | Pessoa a contactar |  |  | N |  |
| 13 07 074 016 |  |  | Nome | an..70 | N |  |
| 13 07 074 075 |  |  | Número de telefone | an..35 | N |  |
| 13 07 074 076 |  |  | Endereço eletrónico | an..256 | N |  |
| 13 08 000 000 | Vendedor |  |  |  | N |  |
| 13 08 016 000 |  | Nome |  | an..70 | N |  |
| 13 08 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. A estrutura de um número de identificação único de um país terceiro reconhecido pela União é definida no Título II para o E.D. 13 01 017 000 Número de identificação. |
| 13 08 028 000 |  | Tipo de pessoa |  | n1 | S | Deve ser utilizado o código do tipo de pessoa conforme definido no Título II para o E.D. 13 02 028 000 (Expedidor - Tipo de pessoa). |
| 13 08 018 000 |  | Endereço |  |  | N |  |
| 13 08 018 019 |  |  | Rua e número | an..70 | N |  |
| 13 08 018 023 |  |  | Rua | an..70 | N |  |
| 13 08 018 024 |  |  | Linha adicional para rua | an..70 | N |  |
| 13 08 018 025 |  |  | Número | an..35 | N |  |
| 13 08 018 026 |  |  | Caixa postal | an..70 | N |  |
| 13 08 018 027 |  |  | Subdivisão | an..35 | N |  |
| 13 08 018 020 |  |  | País | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 13 08 018 021 |  |  | Código postal | an..17 | N |  |
| 13 08 018 022 |  |  | Localidade | an..35 | N |  |
| 13 08 029 000 |  | Comunicação |  |  | N |  |
| 13 08 029 015 |  |  | Identificador | an..512 | N |  |
| 13 08 029 002 |  |  | Tipo | an..3 | S | Deve ser utilizado o código do tipo de comunicação conforme definido no Título II para o E.D. 13 02 029 002 (Expedidor - Comunicação - Tipo). |
| 13 09 000 000 | Comprador |  |  |  | N |  |
| 13 09 016 000 |  | Nome |  | an..70 | N |  |
| 13 09 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. A estrutura de um número de identificação único de um país terceiro reconhecido pela União é definida no Título II para o E.D. 13 01 017 000 Número de identificação. |
| 13 09 028 000 |  | Tipo de pessoa |  | n1 | S | Deve ser utilizado o código do tipo de pessoa conforme definido no Título II para o E.D. 13 02 028 000 (Expedidor - Tipo de pessoa). |
| 13 09 018 000 |  | Endereço |  |  | N |  |
| 13 09 018 019 |  |  | Rua e número | an..70 | N |  |
| 13 09 018 023 |  |  | Rua | an..70 | N |  |
| 13 09 018 024 |  |  | Linha adicional para rua | an..70 | N |  |
| 13 09 018 025 |  |  | Número | an..35 | N |  |
| 13 09 018 026 |  |  | Caixa postal | an..70 | N |  |
| 13 09 018 027 |  |  | Subdivisão | an..35 | N |  |
| 13 09 018 020 |  |  | País | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 13 09 018 021 |  |  | Código postal | an..17 | N |  |
| 13 09 018 022 |  |  | Localidade | an..35 | N |  |
| 13 09 029 000 |  | Comunicação |  |  | N |  |
| 13 09 029 015 |  |  | Identificador | an..512 | N |  |
| 13 09 029 002 |  |  | Tipo | an..3 | S | Deve ser utilizado o código do tipo de comunicação conforme definido no Título II para o E.D. 13 02 029 002 (Expedidor - Comunicação - Tipo). |
| 13 10 000 000 | Pessoa que notifica a chegada |  |  |  | N |  |
| 13 10 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 13 10 029 000 |  | Comunicação |  |  | N |  |
| 13 10 029 015 |  |  | Identificador | an..512 | N |  |
| 13 10 029 002 |  |  | Tipo | an..3 | S | Deve ser utilizado o código do tipo de comunicação conforme definido no Título II para o E.D. 13 02 029 002 (Expedidor - Comunicação - Tipo). |
| 13 11 000 000 | Pessoa que apresenta as mercadorias |  |  |  | N |  |
| 13 11 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 13 12 000 000 | Transportador |  |  |  | N |  |
| 13 12 016 000 |  | Nome |  | an..70 | N |  |
| 13 12 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. A estrutura de um número de identificação único de um país terceiro reconhecido pela União é definida no Título II para o E.D. 13 01 017 000 Número de identificação. |
| 13 12 018 000 |  | Endereço |  |  | N |  |
| 13 12 018 023 |  |  | Rua | an..70 | N |  |
| 13 12 018 024 |  |  | Linha adicional para rua | an..70 | N |  |
| 13 12 018 025 |  |  | Número | an..35 | N |  |
| 13 12 018 026 |  |  | Caixa postal | an..70 | N |  |
| 13 12 018 027 |  |  | Subdivisão | an..35 | N |  |
| 13 12 018 020 |  |  | País | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 13 12 018 021 |  |  | Código postal | an..17 | N |  |
| 13 12 018 022 |  |  | Localidade | an..35 | N |  |
| 13 12 029 000 |  | Comunicação |  |  | N |  |
| 13 12 029 015 |  |  | Identificador | an..512 | N |  |
| 13 12 029 002 |  |  | Tipo | an..3 | S | Deve ser utilizado o código do tipo de comunicação conforme definido no Título II para o E.D. 13 02 029 002 (Expedidor - Comunicação - Tipo). |
| 13 12 074 000 |  | Pessoa a contactar |  |  | N |  |
| 13 12 074 016 |  |  | Nome | an..70 | N |  |
| 13 12 074 075 |  |  | Número de telefone | an..35 | N |  |
| 13 12 074 076 |  |  | Endereço eletrónico | an..256 | N |  |
| 13 13 000 000 | Parte a notificar |  |  |  | N |  |
| 13 13 016 000 |  | Nome |  | an..70 | N |  |
| 13 13 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. A estrutura de um número de identificação único de um país terceiro reconhecido pela União é definida no Título II para o E.D. 1 301 017 000 Número de identificação. |
| 13 13 028 000 |  | Tipo de pessoa |  | n1 | S | Deve ser utilizado o código do tipo de pessoa conforme definido no Título II para o E.D. 13 02 028 000 (Expedidor - Tipo de pessoa). |
| 13 13 018 000 |  | Endereço |  |  | N |  |
| 13 13 018 023 |  |  | Rua | an..70 | N |  |
| 13 13 018 024 |  |  | Linha adicional para rua | an..70 | N |  |
| 13 13 018 025 |  |  | Número | an..35 | N |  |
| 13 13 018 026 |  |  | Caixa postal | an..70 | N |  |
| 13 13 018 027 |  |  | Subdivisão | an..35 | N |  |
| 13 13 018 020 |  |  | País | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 13 13 018 021 |  |  | Código postal | an..17 | N |  |
| 13 13 018 022 |  |  | Localidade | an..35 | N |  |
| 13 13 029 000 |  | Comunicação |  |  | N |  |
| 13 13 029 015 |  |  | Identificador | an..512 | N |  |
| 13 13 029 002 |  |  | Tipo | an..3 | N |  |
| 13 14 000 000 | Interveniente adicional na cadeia logística |  |  |  | N |  |
| 13 14 031 000 |  | Função |  | a..3 | S |  |
| 13 14 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. A estrutura de um número de identificação único de um país terceiro reconhecido pela União é definida no Título II para o E.D. 13 01 017 000 Número de identificação. |
| 13 15 000 000 | Declarante suplementar |  |  |  | N |  |
| 13 15 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 13 15 032 000 |  | Tipo de apresentação suplementar |  | an..3 | S |  |
| 13 16 000 000 | Referência fiscal adicional |  |  |  | N |  |
| 13 16 031 000 |  | Função |  | an3 | S |  |
| 13 16 034 000 |  | Número de identificação do IVA |  | an..17 | N |  |
| 13 17 000 000 | Pessoa que apresenta o manifesto aduaneiro das mercadorias |  |  |  | N |  |
| 13 17 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 13 18 000 000 | Pessoa que solicita uma prova do estatuto aduaneiro de mercadorias UE |  |  |  | N | . |
| 13 18 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 13 19 000 000 | Pessoa que notifica a chegada das mercadorias na sequência da circulação em depósito temporário |  |  |  | N |  |
| 13 19 017 000 |  | Número de identificação |  | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 13 20 000 000 | Pessoa que presta uma garantia |  |  |  | N |  |
| 13 20 017 000 |  | Número de identificação |  | an..17 |  | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 13 21 000 000 | Pessoa responsável pelo pagamento dos direitos aduaneiros |  |  |  | N |  |
| 13 21 017 000 |  | Número de identificação |  | an..17 |  | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 14 01 000 000 | Condições de entrega |  |  |  | N |  |
| 14 01 035 000 |  | Código INCOTERM |  | a3 | S | Os códigos e os títulos que descrevem o contrato comercial são definidos no Título II. |
| 14 01 036 000 |  | UN/LOCODE |  | an..17 | N | Código UN/LOCODE referido na nota introdutória 13 número 4. |
| 14 01 020 000 |  | País |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 14 01 037 000 |  | Localização |  | an..35 | N |  |
| 14 02 000 000 | Despesas de transporte |  |  |  | N |  |
| 14 02 038 000 |  | Método de pagamento |  | a1 | S |  |
| 14 03 000 000 | Direitos e imposições |  |  |  | N |  |
| 14 03 039 000 |  | Tipo de imposição |  | an3 | S | Os códigos da União são especificados no Título II. Os Estados-Membros podem definir códigos nacionais. Os códigos nacionais devem ter o formato n1an2. |
| 14 03 038 000 |  | Método de pagamento |  | a1 | S |  |
| 14 03 042 000 |  | Montante da imposição devido |  | n..16,2 | N |  |
| 14 03 040 000 |  | Base tributável |  |  | N |  |
| 14 03 040 041 |  |  | Taxa da imposição | n..17,3 | N |  |
| 14 03 040 005 |  |  | Unidade de medida e qualificador | an..4 | N | Devem ser utilizados as unidades de medida e os qualificadores definidos na TARIC. Nesse caso, o formato das unidades de medida e dos qualificadores deve ser an..4, mas nunca deverá ser n..4 formatos, que se reserva às unidades de medida e qualificadores nacionais. Na ausência de tais unidades de medida e qualificadores na TARIC, devem ser utilizados unidades de medida e qualificadores nacionais. O seu formato deve ser n..4. |
| 14 03 040 006 |  |  | Quantidade | n..16,6 | N |  |
| 14 03 040 014 |  |  | Montante | n..16,2 | N |  |
| 14 03 040 043 |  |  | Montante da imposição | n..16,6 | N |  |
| 14 16 000 000 | Montante total dos direitos e imposições |  |  | n..16,2 | N |  |
| 14 17 000 000 | Unidade monetária interna |  |  | a3 | N | Código de moeda referido na nota introdutória 13 número 2. |
| 14 04 000 000 | Acréscimos e deduções |  |  |  | N |  |
| 14 04 008 000 |  | Código |  | a2 | S |  |
| 14 04 014 000 |  | Montante |  | n..16,2 | N |  |
| 14 05 000 000 | Moeda de faturação |  |  | a3 | N | Código de moeda referido na nota introdutória 13 número 2. |
| 14 06 000 000 | Montante total faturado |  |  | n..16,2 | N |  |
| 14 07 000 000 | Indicadores de avaliação |  |  | an4 | S |  |
| 14 08 000 000 | Montante da adição faturado |  |  | n..16,2 | N |  |
| 14 09 000 000 | Taxa de câmbio |  |  | n..12,5 | N |  |
| 14 10 000 000 | Método de avaliação |  |  | n1 | S |  |
| 14 11 000 000 | Preferência |  |  | n3 | S |  |
| 14 12 000 000 | Valor postal |  |  |  | N |  |
| 14 12 012 000 |  | Código de moeda |  | a3 | N | Código de moeda referido na nota introdutória 13 número 2. |
| 14 12 0140 00 |  | Montante |  | n..16,2 | N |  |
| 14 13 000 000 | Taxas postais |  |  |  | N |  |
| 14 13 012 000 |  | Código de moeda |  | a3 | N | Código de moeda referido na nota introdutória 13 número 2. |
| 14 13 014 000 |  | Montante |  | n..16,2 | N |  |
| 14 14 000 000 | Valor intrínseco |  |  |  | N |  |
| 14 14 012 000 |  | Código de moeda |  | a3 | N | Código de moeda referido na nota introdutória 13 número 2. |
| 14 14 014 000 |  | Montante |  | n..16,2 | N |  |
| 14 15 000 000 | Custos de transporte e de seguro até ao destino |  |  |  | N |  |
| 14 15 012 000 |  | Código de moeda |  | a3 | N | Código de moeda referido na nota introdutória 13 número 2. |
| 14 15 014 000 |  | Montante |  | n..16,2 | N |  |
| 15 01 000 000 | Data e hora de partida previstas |  |  | an..19 | N |  |
| 15 02 000 000 | Data e hora de partida efetivas |  |  | an..19 | N |  |
| 15 03 000 000 | Data e hora previstas de chegada |  |  | an..19 | N |  |
| 15 04 000 000 | Data e hora previstas de chegada ao porto de descarga |  |  | an..19 | N |  |
| 15 05 000 000 | Data e hora efetivas de chegada |  |  | an..19 | N |  |
| 15 06 000 000 | Data da declaração |  |  | an..19 | N |  |
| 15 07 000 000 | Período de validade da prova requerido |  |  | n..3 | N |  |
| 15 08 000 000 | Data e hora de apresentação das mercadorias |  |  | an..19 | N |  |
| 15 09 000 000 | Data de aceitação |  |  | an..19 | N |  |
| 16 02 000 000 | Estado-Membro consultado |  |  |  | N |  |
| 16 02 020 000 |  | País |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 16 03 000 000 | País de destino |  |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. No contexto de operações de trânsito, deve ser utilizado o código do país ISO 3166 - alfa-2. |
| 16 04 000 000 | Região de destino |  |  | an..35 | N | Os códigos são definidos pelo Estado-Membro em causa. |
| 16 05 000 000 | Local de entrega |  |  |  | N |  |
| 16 05 036 000 |  | UN/LOCODE |  | an..17 | N | Código UN/LOCODE referido na nota introdutória 13 número 4. |
| 16 05 020 000 |  | País |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 16 05 037 000 |  | Localização |  | an..35 | N |  |
| 16 06 000 000 | País de expedição |  |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 16 07 000 000 | País de exportação |  |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 16 08 000 000 | País de origem |  |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 16 09 000 000 | País de origem preferencial |  |  | an..4 | N | Código GEONOM referido na nota introdutória 13 número 3. Sempre que a prova de origem se refere a um(a) região/grupo de países, utilizar os códigos numéricos de identificação especificados na pauta integrada estabelecida em conformidade com o artigo 2.º do Regulamento (CEE) n.º 2658/87 do Conselho. |
| 16 10 000 000 | Região de expedição |  |  | an..9 | N | Os códigos são definidos pelo Estado-Membro em causa. |
| 16 11 000 000 | Países de rota dos meios de transporte |  |  |  | N |  |
| 16 11 020 000 |  | País |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 16 12 000 000 | País de rota da remessa |  |  |  | N |  |
| 16 12 020 000 |  | País |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 16 13 000 000 | Local de carga |  |  |  | N |  |
| 16 13 036 000 |  | UN/LOCODE |  | an..17 | N | Código UN/LOCODE referido na nota introdutória 13 número 4. |
| 16 13 020 000 |  | País |  | a2 | N | Se o local de carga não estiver codificado de acordo com o UN/LOCODE, o país em que se situa o local de carga deve ser identificado pelo código GEONOM referido na nota introdutória 13 número 3. |
| 16 13 037 000 |  | Localização |  | an..35 | N |  |
| 16 14 000 000 | Local de descarga |  |  |  | N |  |
| 16 14 036 000 |  | UN/LOCODE |  | an..17 | N | Código UN/LOCODE referido na nota introdutória 13 número 4. |
| 16 14 020 000 |  | País |  | a2 | N | Se o local de descarga não estiver codificado de acordo com o UN/LOCODE, o país em que se situa o local de descarga deve ser identificado pelo código GEONOM referido na nota introdutória 13 número 3. |
| 16 14 037 000 |  | Localização |  | an..35 | N |  |
| 16 15 000 000 | Localização das mercadorias |  |  |  | N | Só pode ser utilizado um único tipo de localização das mercadorias. |
| 16 15 045 000 |  | Tipo de localização |  | a1 | S |  |
| 16 15 046 000 |  | Qualificador de identificação |  | a1 | S |  |
| 16 15 036 000 |  | UN/LOCODE |  | an..17 | N | Código UN/LOCODE referido na nota introdutória 13 número 4. |
| 16 15 047 000 |  | Estância aduaneira |  |  | N |  |
| 16 15 047 001 |  |  | Número de referência | an8 | N | O identificador da estância aduaneira deve seguir a estrutura definida para o E.D. 17 01 001 000 Número de referência |
| 16 15 048 000 |  | GNSS |  |  | N |  |
| 16 15 048 049 |  |  | Latitude | an..17 | N |  |
| 16 15 048 050 |  |  | Longitude | an..17 | N |  |
| 16 15 051 000 |  | Operador económico |  |  | N |  |
| 16 15 051 017 |  |  | Número de identificação | an..17 | N | A estrutura do número EORI é definida no Título II do anexo 12-01. |
| 16 15 052 000 |  | Número da autorização |  | an..35 | N |  |
| 16 15 053 000 |  | Identificador adicional |  | an..4 | N |  |
| 16 15 018 000 |  | Endereço |  |  | N |  |
| 16 15 018 019 |  |  | Rua e número | an..70 | N |  |
| 16 15 018 021 |  |  | Código postal | an..17 | N |  |
| 16 15 018 022 |  |  | Localidade | an..35 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 16 15 018 020 |  |  | País | a2 | N |  |
| 16 15 081 000 |  | Endereço de código postal |  |  |  |  |
| 16 15 081 021 |  |  | Código postal | an..17 | N |  |
| 16 15 081 025 |  |  | Número da porta | an..35 | N |  |
| 16 15 081 020 |  |  | País | a2 | N |  |
| 16 15 074 000 |  | Pessoa a contactar |  |  | N |  |
| 16 15 074 016 |  |  | Nome | an..70 | N |  |
| 16 15 074 075 |  |  | Número de telefone | an..35 | N |  |
| 16 15 074 076 |  |  | Endereço eletrónico | an..256 | N |  |
| 16 16 000 000 | Local de aceitação |  |  |  | N |  |
| 16 16 036 000 |  | UN/LOCODE |  | an..17 | N | Código UN/LOCODE referido na nota introdutória 13 número 4. |
| 16 16 020 000 |  | País |  | a2 | N | Se o local de aceitação não estiver codificado de acordo com o UN/LOCODE, o país em que se situa o local de aceitação deve ser identificado pelo código GEONOM referido na nota introdutória 13 número 3. |
| 16 16 037 000 |  | Localização |  | an..35 | N |  |
| 16 17 000 000 | Itinerário obrigatório |  |  | n1 | S |  |
| 17 01 000 000 | Estância aduaneira de saída |  |  |  | N |  |
| 17 01 001 000 |  | Número de referência |  | an8 | N | A estrutura do identificador da estância aduaneira é definida no Título II. |
| 17 02 000 000 | Estância aduaneira de exportação |  |  |  | N |  |
| 17 02 001 000 |  | Número de referência |  | an8 | N | O identificador da estância aduaneira deve seguir a estrutura definida para o E.D. 17 01 001 000 Número de referência |
| 17 03 000 000 | Estância aduaneira de partida |  |  |  | N |  |
| 17 03 001 000 |  | Número de referência |  | an8 | N | O identificador da estância aduaneira deve seguir a estrutura definida para o E.D. 17 01 001 000 Número de referência |
| 17 04 000 000 | Estância aduaneira de passagem |  |  |  | N |  |
| 17 04 001 000 |  | Número de referência |  | an8 | N | O identificador da estância aduaneira deve seguir a estrutura definida para o E.D. 17 01 001 000 Número de referência |
| 17 05 000 000 | Estância aduaneira de destino |  |  |  | N |  |
| 17 05 001 000 |  | Número de referência |  | an8 | N | O identificador da estância aduaneira deve seguir a estrutura definida para o E.D. 17 01 001 000 Número de referência |
| 17 06 000 000 | Estância aduaneira de saída de passagem |  |  |  | N |  |
| 17 06 001 000 |  | Número de referência |  | an8 | N | O identificador da estância aduaneira deve seguir a estrutura definida para o E.D. 17 01 001 000 Número de referência |
| 17 07 000 000 | Primeira estância aduaneira de entrada |  |  |  | N |  |
| 17 07 001 000 |  | Número de referência |  | an8 | N | O identificador da estância aduaneira deve seguir a estrutura definida para o E.D. 17 01 001 000 Número de referência |
| 17 08 000 000 | Primeira estância aduaneira de entrada efetiva |  |  |  | N |  |
| 17 08 001 000 |  | Número de referência |  | an8 | N | O identificador da estância aduaneira deve seguir a estrutura definida para o E.D. 17 01 001 000 Número de referência |
| 17 09 000 000 | Estância aduaneira de apresentação |  |  |  | N |  |
| 17 09 001 000 |  | Número de referência |  | an8 | N | O identificador da estância aduaneira deve seguir a estrutura definida para o E.D. 17 01 001 000 Número de referência |
| 17 10 000 000 | Estância aduaneira de controlo |  |  |  | N |  |
| 17 10 001 000 |  | Número de referência |  | an8 | N | O identificador da estância aduaneira deve seguir a estrutura definida para o E.D. 17 01 001 000 Número de referência |
| 18 01 000 000 | Massa líquida |  |  | n..16,6 | N |  |
| 18 02 000 000 | Unidades suplementares |  |  | n..16,6 | N |  |
| 18 03 000 000 | Massa bruta total |  |  | n..16,6 | N |  |
| 18 04 000 000 | Massa bruta |  |  | n..16,6 | N |  |
| 18 05 000 000 | Designação das mercadorias |  |  | an..512 | N |  |
| 18 06 000 000 | Volumes |  |  |  | N |  |
| 18 06 003 000 |  | Tipo de volumes |  | an2 | N | Código de tipo de embalagem referido na nota introdutória 13 número 1. |
| 18 06 004 000 |  | Número de volumes |  | n..8 | N |  |
| 18 06 054 000 |  | Marcas de expedição |  | an..512 | N |  |
| 18 07 000 000 | Mercadorias perigosas |  |  |  | N |  |
| 18 07 055 000 |  | Número ONU |  | an4 | N | Número ONU referido na nota introdutória 13 número 5. |
| 18 08 000 000 | Código CUS |  |  | an9 | N | Código CUS referido na nota introdutória 13 número 9 |
| 18 09 000 000 | Código das mercadorias |  |  |  | N |  |
| 18 09 056 000 |  | Código da subposição do Sistema Harmonizado |  | an6 | N |  |
| 18 09 057 000 |  | Código da Nomenclatura Combinada |  | an2 | N |  |
| 18 09 058 000 |  | Código TARIC |  | an2 | N | A preencher em conformidade com o código TARIC (dois carateres respeitantes à aplicação de medidas específicas da União para o cumprimento das formalidades no destino) |
| 18 09 059 000 |  | Código adicional TARIC |  | an4 | N | A preencher em conformidade com os códigos TARIC (códigos adicionais). |
| 18 09 060 000 |  | Código adicional nacional |  | an..4 | N | Códigos a adotar pelos Estados-Membros em causa |
| 18 10 000 000 | Tipo de mercadorias |  |  | a..3 | N | Códigos de indicação da natureza da adição UPU referidos na nota introdutória 13 número 8 |
| 19 01 000 000 | Indicador de contentor |  |  | n1 | S |  |
| 19 02 000 000 | Número de referência do transporte |  |  | an..17 | N |  |
| 19 03 000 000 | Modo de transporte na fronteira |  |  | n1 | S |  |
| 19 04 000 000 | Modo de transporte interior |  |  | n1 | S | Devem ser utilizados os códigos previstos no Título II no que se refere ao E.D. 19 03 000 000 Modo de transporte na fronteira. |
| 19 05 000 000 | Meios de transporte à partida |  |  |  | N |  |
| 19 05 061 000 |  | Tipo de identificação |  | n2 | S |  |
| 19 05 017 000 |  | Número de identificação |  | an..35 | N |  |
| 19 05 062 000 |  | Nacionalidade |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 19 06 000 000 | Meio de transporte à chegada |  |  |  | - |  |
| 19 06 061 000 |  | Tipo de identificação |  | n2 | S | Os códigos definidos no Título II para o E.D.19 05 061 000 Tipo de identificação são utilizados para o tipo de identificação. |
| 19 06 017 000 |  | Número de identificação |  | an..35 | N |  |
| 19 07 000 000 | Equipamento de transporte |  |  |  | N |  |
| 19 07 063 000 |  | Número de identificação do contentor |  | an..17 | N |  |
| 19 07 044 000 |  | Referência das mercadorias |  | n..5 | N |  |
| 19 07 064 000 |  | Dimensões e tipo do contentor |  | an..10 | S |  |
| 19 07 065 000 |  | Estado de acondicionamento do contentor |  | an..3 | S |  |
| 19 07 066 000 |  | Código do tipo de fornecedor do contentor |  | an..3 | S |  |
| 19 08 000 000 | Meio de transporte ativo na fronteira |  |  |  | N |  |
| 19 08 061 000 |  | Tipo de identificação |  | n2 | S | Os códigos definidos no Título II para o E.D. 19 05 061 000 Tipo de identificação é utilizado para o tipo de identificação. |
| 19 08 017 000 |  | Número de identificação |  | an..35 | N |  |
| 19 08 062 000 |  | Nacionalidade |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 19 08 067 000 |  | Tipo de meio de transporte |  | an..4 | N | Código para o tipos de meio de transporte referido na nota introdutória 13 número 6. |
| 19 09 000 000 | Meio de transporte passivo na fronteira |  |  |  | N |  |
| 19 09 061 000 |  | Tipo de identificação |  | n2 | S | Os códigos definidos no Título II para o E.D. 1 905 061 000 Tipo de identificação são utilizados para o tipo de identificação. |
| 19 09 017 000 |  | Número de identificação |  | an..35 | N |  |
| 19 09 062 000 |  | Nacionalidade |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 19 09 067 000 |  | Tipo de meio de transporte |  | an..4 | N | Código para o tipos de meio de transporte referido na nota introdutória 13 número 6. |
| 19 10 000 000 | Selo |  |  |  | N |  |
| 19 10 068 000 |  | Número de selos |  | n..4 | N |  |
| 19 10 015 000 |  | Identificador |  | an..20 | N |  |
| 19 11 000 000 | Número de identificação do recetáculo |  |  | an..35 | N |  |
| 99 01 000 000 | Número de ordem do contingente |  |  | an6 | N |  |
| 99 02 000 000 | Tipo de garantia |  |  | an1 | S |  |
| 99 03 000 000 | Referência da garantia |  |  |  | N |  |
| 99 03 069 000 |  | NRG |  | an..24 | N |  |
| 99 03 070 000 |  | Código de acesso |  | an..4 | N |  |
| 99 03 012 000 |  | Moeda |  | a3 | N | Código de moeda referido na nota introdutória 13 número 2. |
| 99 03 071 000 |  | Montante a cobrir |  | n..16,2 | N |  |
| 99 03 072 000 |  | Estância aduaneira de garantia |  | an8 | N | O identificador da estância aduaneira deve seguir a estrutura definida para o E.D. 17 01 001 000 Número de referência |
| 99 03 073 000 |  | Outra referência da garantia |  | an..35 | N |  |
| 99 04 000 000 | Garantia não válida em |  |  | a2 | N | Código GEONOM referido na nota introdutória 13 número 3. |
| 99 05 000 000 | Natureza da transação |  |  | n..2 | N | Código para natureza da transação referido na nota introdutória 13 número 7. |
| 99 06 000 000 | Valor estatístico |  |  | n..16,2 | N |  |

MC 1x (por declaração)

MI 9,999x (por MC)

HC 99,999x (por MC para entrada)

HC 999x (por MC para trânsito)

HI 9,999x (por HC)

GS 1x (por declaração de exportação e importação)

GS 9,999x (por declaração complementar recapitulativa)

GS 1x (por HC)

SI 9,999x (por GS)

| Elemento/ classe de dados Subelemento/ subclasse de dados | Nome do elemento/classe de dados | Nome do subelemento/sub-classe de dados | Cardinalida-de Declaração | Cardinali-dade MC | Cardinali-dade MI | Cardinali-dade HC | Cardinali-dade HI | Cardinali-dade GS | Cardinali-dade SI |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 11 01 000 000 | Tipo de declaração |  | 1x |  |  |  | 1x |  |  |
| 11 02 000 000 | Tipo de declaração adicional |  | 1x |  |  |  |  |  |  |
| 11 03 000 000 | Número da adição |  |  |  | 1x |  | 1x |  | 1x |
| 11 04 000 000 | Indicador de circunstância específica |  | 1x |  |  |  |  |  |  |
| 11 05 000 000 | Indicador de reentrada |  | 1x |  |  |  |  |  |  |
| 11 06 000 000 | Fracionamento de uma remessa |  | 1x |  |  |  |  |  |  |
| 11 06 001 000 |  | Indicador de remessa fracionada | 1x |  |  |  |  |  |  |
| 11 06 002 000 |  | MRN anterior | 1x |  |  |  |  |  |  |
| 11 07 000 000 | Segurança |  | 1x |  |  |  |  |  |  |
| 11 08 000 000 | Indicador de conjunto de dados reduzido |  | 1x |  |  |  |  |  |  |
| 11 09 000 000 | Regime |  |  |  |  |  |  |  | 1x |
| 11 09 001 000 |  | Regime solicitado |  |  |  |  |  |  | 1x |
| 11 09 002 000 |  | Regime anterior |  |  |  |  |  |  | 1x |
| 11 10 000 000 | Regime adicional |  |  |  |  |  |  |  | 99x |
| 12 01 000 000 | Documento precedente |  | 9,999x | 9,999x | 99x | 99x | 99x | 99x | 99x |
| 12 01 001 000 |  | Número de referência | 1x | 1x | 1x | 1x | 1x | 1x | 1x |
| 12 01 002 000 |  | Tipo | 1x | 1x | 1x | 1x | 1x | 1x | 1x |
| 12 01 003 000 |  | Tipo de volumes |  |  | 1x |  | 1x |  | 1x |
| 12 01 004 000 |  | Número de volumes |  |  | 1x |  | 1x |  | 1x |
| 12 01 005 000 |  | Unidade de medida e qualificador |  |  | 1x |  | 1x |  | 1x |
| 12 01 006 000 |  | Quantidade |  |  | 1x |  | 1x |  | 1x |
| 12 01 079 000 |  | Complemento de informações |  | 1x |  | 1x | 1x |  |  |
| 12 01 007 000 |  | Identificador da adição |  | 1x | 1x | 1x | 1x |  | 1x |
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
| 13 01 000 000 | Exportador |  | 1x |  |  |  |  | 1x | 1x |
| 13 01 016 000 |  | Nome | 1x |  |  |  |  | 1x | 1x |
| 13 01 017 000 |  | Número de identificação | 1x |  |  |  |  | 1x | 1x |
| 13 01 018 000 |  | Endereço | 1x |  |  |  |  | 1x | 1x |
| 13 02 000 000 | Expedidor |  |  | 1x | 1x | 1x |  | 1x | 1x |
| 13 02 016 000 |  | Nome |  | 1x | 1x | 1x |  | 1x | 1x |
| 13 02 017 000 |  | Número de identificação |  | 1x | 1x | 1x |  | 1x | 1x |
| 13 02 028 000 |  | Tipo de pessoa |  | 1x | 1x | 1x |  | 1x | 1x |
| 13 02 018 000 |  | Endereço |  | 1x | 1x | 1x |  | 1x | 1x |
| 13 02 029 000 |  | Comunicação |  | 9x |  | 9x |  |  |  |
| 13 02 074 000 |  | Pessoa a contactar |  | 9x |  | 9x | 9x |  |  |
| 13 03 000 000 | Destinatário |  | 1x | 1x | 1x | 1x | 1x | 1x | 1x |
| 13 03 016 000 |  | Nome | 1x | 1x | 1x | 1x | 1x | 1x | 1x |
| 13 03 017 000 |  | Número de identificação | 1x | 1x | 1x | 1x | 1x | 1x | 1x |
| 13 03 028 000 |  | Tipo de pessoa |  | 1x |  | 1x |  |  |  |
| 13 03 018 000 |  | Endereço | 1x | 1x | 1x | 1x | 1x | 1x | 1x |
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
| 13 14 000 000 | Interveniente adicional na cadeia logística |  |  | 99x | 99x | 99x | 99x | 99x | 99x |
| 13 14 031 000 |  | Função |  | 1x | 1x | 1x | 1x | 1x | 1x |
| 13 14 017 000 |  | Número de identificação |  | 1x | 1x | 1x | 1x | 1x | 1x |
| 13 15 000 000 | Declarante suplementar |  |  | 1x |  | 1x |  |  |  |
| 13 15 017 000 |  | Número de identificação |  | 1x |  | 1x |  |  |  |
| 13 15 032 000 |  | Tipo de apresentação suplementar |  | 1x |  | 1x |  |  |  |
| 13 16 000 000 | Referência fiscal adicional |  |  |  |  |  |  | 99x | 99x |
| 13 16 031 000 |  | Função |  |  |  |  |  | 1x | 1x |
| 13 16 034 000 |  | Número de identificação do IVA |  |  |  |  |  | 1x | 1x |
| 13 17 000 000 | Pessoa que apresenta o manifesto aduaneiro das mercadorias |  | 1x |  |  |  |  |  |  |
| 13 17 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 18 000 000 | Pessoa que solicita uma prova do estatuto aduaneiro de mercadorias UE |  | 1x |  |  |  |  |  |  |
| 13 18 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 19 000 000 | Pessoa que notifica a chegada das mercadorias na sequência da circulação em regime de depósito temporário |  | 1x |  |  |  |  |  |  |
| 13 19 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 20 000 000 | Pessoa que presta uma garantia |  | 1x |  |  |  |  |  |  |
| 13 20 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 13 21 000 000 | Pessoa responsável pelo pagamento dos direitos aduaneiros |  | 1x |  |  |  |  |  |  |
| 13 21 017 000 |  | Número de identificação | 1x |  |  |  |  |  |  |
| 14 01 000 000 | Condições de entrega |  |  |  |  |  |  | 1x |  |
| 14 01 035 000 |  | Código INCOTERM |  |  |  |  |  | 1x |  |
| 14 01 036 000 |  | UN/LOCODE |  |  |  |  |  | 1x |  |
| 14 01 020 000 |  | País |  |  |  |  |  | 1x |  |
| 14 01 037 000 |  | Localização |  |  |  |  |  | 1x |  |
| 14 02 000 000 | Despesas de transporte |  |  | 1x | 1x | 1x |  |  |  |
| 14 02 038 000 |  | Método de pagamento |  | 1x | 1x | 1x |  |  |  |
| 14 03 000 000 | Direitos e imposições |  |  |  |  |  |  |  | 99x |
| 14 03 039 000 |  | Tipo de imposição |  |  |  |  |  |  | 1x |
| 14 03 038 000 |  | Método de pagamento |  |  |  |  |  |  | 99x |
| 14 03 042 000 |  | Montante da imposição devido |  |  |  |  |  |  | 1x |
| 14 03 040 000 |  | Base tributável |  |  |  |  |  |  | 99x |
| 14 16 000 000 |  | Montante total dos direitos e imposições |  |  |  |  |  |  | 1x |
| 14 17 000 000 | Unidade monetária interna |  | 1x |  |  |  |  |  |  |
| 14 04 000 000 | Acréscimos e deduções |  |  |  |  |  |  | 99x | 99x |
| 14 04 008 000 |  | Código |  |  |  |  |  | 1x | 1x |
| 14 04 014 000 |  | Montante |  |  |  |  |  | 1x | 1x |
| 14 05 000 000 | Moeda de faturação |  | 1x |  |  |  |  | 1x |  |
| 14 06 000 000 | Montante total faturado |  | 1x |  |  |  |  | 1x |  |
| 14 07 000 000 | Indicadores de avaliação |  |  |  |  |  |  |  | 1x |
| 14 08 000 000 | Montante da adição faturado |  |  |  |  |  |  |  | 1x |
| 14 09 000 000 | Taxa de câmbio |  | 1x |  |  |  |  |  |  |
| 14 10 000 000 | Método de avaliação |  |  |  |  |  |  |  | 1x |
| 14 11 000 000 | Preferência |  |  |  |  |  |  |  | 1x |
| 14 12 000 000 | Valor postal |  |  |  |  |  | 1x |  | 1x |
| 14 12 012 000 |  | Código de moeda |  |  |  |  | 1x |  | 1x |
| 14 12 014 000 |  | Montante |  |  |  |  | 1x |  | 1x |
| 14 13 000 000 | Taxas postais |  | 1x |  |  | 1x |  |  |  |
| 14 13 012 000 |  | Código de moeda | 1x |  |  | 1x |  |  |  |
| 14 13 014 000 |  | Montante | 1x |  |  | 1x |  |  |  |
| 14 14 000 000 | Valor intrínseco |  |  |  |  |  |  |  | 1x |
| 14 14 012 000 |  | Código de moeda |  |  |  |  |  |  | 1x |
| 14 14 014 000 |  | Montante |  |  |  |  |  |  | 1x |
| 14 15 000 000 | Custos de transporte e de seguro até ao destino |  |  |  |  |  |  | 1x | 1x |
| 14 15 012 000 |  | Código de moeda |  |  |  |  |  | 1x | 1x |
| 14 15 014 000 |  | Montante |  |  |  |  |  | 1x | 1x |
| 15 01 000 000 | Data e hora de partida previstas |  | 1x |  |  |  |  |  |  |
| 15 02 000 000 | Data e hora de partida efetivas |  | 1x |  |  |  |  |  |  |
| 15 03 000 000 | Data e hora previstas de chegada |  | 1x |  |  |  |  |  |  |
| 15 04 000 000 | Data e hora previstas de chegada ao porto de descarga |  | 1x | 1x |  |  |  |  |  |
| 15 05 000 000 | Data e hora efetivas de chegada |  | 1x |  |  |  |  |  |  |
| 15 06 000 000 | Data da declaração |  | 1x |  |  |  |  |  |  |
| 15 07 000 000 | Período de validade exigido para a prova |  | 1x |  |  |  |  |  |  |
| 15 08 000 000 | Data e hora de apresentação das mercadorias |  | 1x |  |  |  |  |  |  |
| 15 09 000 000 | Data de aceitação |  |  |  |  |  |  | 1x | 1x |
| 16 02 000 000 | Estado-Membro consultado |  | 1x |  |  |  |  |  |  |
| 16 02 020 000 |  | País | 1x |  |  |  |  |  |  |
| 16 03 000 000 | País de destino |  |  | 1x |  |  | 1x | 1x | 1x |
| 16 04 000 000 | Região de destino |  |  |  |  |  |  | 1x | 1x |
| 16 05 000 000 | Local de entrega |  |  | 1x |  | 1x |  |  |  |
| 16 05 036 000 |  | UN/LOCODE |  | 1x |  | 1x |  |  |  |
| 16 05 020 000 |  | País |  | 1x |  | 1x |  |  |  |
| 16 05 037 000 |  | Localização |  | 1x |  | 1x |  |  |  |
| 16 06 000 000 | País de expedição |  |  | 1x |  | 1x | 1x | 1x | 1x |
| 16 07 000 000 | País de exportação |  |  |  |  |  |  | 1x | 1x |
| 16 08 000 000 | País de origem |  |  |  |  |  | 1x |  | 1x |
| 16 09 000 000 | País de origem preferencial |  |  |  |  |  |  |  | 1x |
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
| 16 17 000 000 | Itinerário obrigatório |  | 1x |  |  |  |  |  |  |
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
| 18 02 000 000 | Unidades suplementares |  |  |  |  |  |  |  | 1x |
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
| 19 02 000 000 | Número de referência do transporte |  | 9x |  |  |  |  |  |  |
| 19 03 000 000 | Modo de transporte na fronteira |  | 1x | 1x |  |  |  | 1x |  |
| 19 04 000 000 | Modo de transporte interior |  |  | 1x |  |  |  | 1x |  |
| 19 05 000 000 | Meios de transporte à partida |  |  | 999x |  | 999x |  | 999x |  |
| 19 05 061 000 |  | Tipo de identificação |  | 1x |  |  |  | 1x |  |
| 19 05 017 000 |  | Número de identificação |  | 1x |  |  |  | 1x |  |
| 19 05 062 000 |  | Nacionalidade |  | 1x |  |  |  | 1x |  |
| 19 06 000 000 | Meio de transporte à chegada |  |  | 1x |  |  |  | 1x |  |
| 19 06 061 000 |  | Tipo de identificação |  | 1x |  |  |  | 1x |  |
| 19 06 017 000 |  | Número de identificação |  | 1x |  |  |  | 1x |  |
| 19 07 000 000 | Equipamento de transporte |  |  | 9,999x | 9,999x | 9,999x | 9,999x | 9,999x |  |
| 19 07 063 000 |  | Número de identificação do contentor |  | 1x | 1x | 1x | 1x | 1x |  |
| 19 07 044 000 |  | Referência das mercadorias |  | 9,999x |  |  |  | 9,999x |  |
| 19 07 064 000 |  | Dimensões e tipo do contentor |  | 1x | 1x | 1x | 1x |  |  |
| 19 07 065 000 |  | Estado de acondicionamento do contentor |  | 1x | 1x | 1x | 1x |  |  |
| 19 07 066 000 |  | Código do tipo de fornecedor do contentor |  | 1x | 1x | 1x | 1x |  |  |
| 19 08 000 000 | Meio de transporte ativo na fronteira |  | 1x | 9x |  |  |  | 1x |  |
| 19 08 061 000 |  | Tipo de identificação | 1x | 1x |  |  |  | 1x |  |
| 19 08 017 000 |  | Número de identificação | 1x | 1x |  |  |  | 1x |  |
| 19 08 062 000 |  | Nacionalidade | 1x | 1x |  |  |  | 1x |  |
| 19 08 067 000 |  | Tipo de meio de transporte | 1x |  |  |  |  |  |  |
| 19 09 000 000 | Meio de transporte passivo na fronteira |  |  | 999x |  | 999x | 999x |  |  |
| 19 09 061 000 |  | Tipo de identificação |  | 1x |  | 1x | 1x |  |  |
| 19 09 017 000 |  | Número de identificação |  | 1x |  | 1x | 1x |  |  |
| 19 09 062 000 |  | Nacionalidade |  | 1x |  | 1x | 1x |  |  |
| 19 09 067 000 |  | Tipo de meio de transporte |  | 1x |  | 1x | 1x |  |  |
| 19 10 000 000 | Selo |  |  | 99x | 99x | 99x | 99x |  |  |
| 19 10 068 000 |  | Número de selos |  | 1x [(^*1^)](http://publications.europa.eu/resource/cellar/a804529c-80a8-11ed-9887-01aa75ed71a1.0023.02/DOC_1#E0032) | 1x [(^*1^)](http://publications.europa.eu/resource/cellar/a804529c-80a8-11ed-9887-01aa75ed71a1.0023.02/DOC_1#E0032) | 1x [(^*1^)](http://publications.europa.eu/resource/cellar/a804529c-80a8-11ed-9887-01aa75ed71a1.0023.02/DOC_1#E0032) | 1x [(^*1^)](http://publications.europa.eu/resource/cellar/a804529c-80a8-11ed-9887-01aa75ed71a1.0023.02/DOC_1#E0032) |  |  |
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
| 99 04 000 000 | Garantia não válida em |  | 99x |  |  |  |  |  |  |
| 99 05 000 000 | Natureza da transação |  |  |  |  |  |  | 1x | 1x |
| 99 06 000 000 | Valor estatístico |  |  |  |  |  |  |  | 1x |
| (^*1^) A cardinalidade para o número de selos deve ser entendida em relação ao equipamento de transporte, ou seja, 1x por contentor. |  |  |  |  |  |  |  |  |  |
