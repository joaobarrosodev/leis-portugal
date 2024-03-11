#### FORMATOS, CARDINALIDADES E REFERÊNCIA ÀS LISTAS DE CÓDIGOS APLICÁVEIS DOS REQUISITOS COMUNS EM MATÉRIA DE DADOS PARA PEDIDOS E DECISÕES

O presente título contém o quadro dos elementos de dados com os formatos, as cardinalidades e, se for caso disso, a referência às listas de códigos para os pedidos e as decisões.

| E.D. N.º | Antigo E.D. N.º | Nome do elemento/classe de dados | Nome do subelemento/subclasse de dados | Nome do subelemento/atributo de dados | Formato | Card. | Lista de códigos constante do título III (S/N) | Notas/Referência à lista de códigos |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **31 01 000 000** | 1/1 | **Tipo de código de pedido/decisão** |  |  |  | 1 x |  |  |
| 31 01 000 002 | 1/1 |  |  | Tipo | an..4 | 1 x | S | Os códigos disponíveis são enumerados no título III, lista de códigos: CL-3101 |
| **31 02 000 000** | 1/2 | **Assinatura/autenticação** |  |  |  | 1 x |  |  |
| 31 02 000 202 | 1/2 |  |  | Autenticação | an..256 | 1 x | N |  |
| **31 03 000 000** | 1/3 | **Tipo de pedido** |  |  |  | 1 x |  |  |
| 31 03 000 008 | 1/3 |  |  | Código | n1 | 1 x | S | Os códigos disponíveis são enumerados no título III, lista de códigos: CL-3103 |
| 31 03 010 000 | 1/3 |  | Número de referência da decisão |  |  | 1 x |  |  |
| 31 03 010 020 | 1/3 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 31 03 010 205 | 1/3 |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 31 03 010 001 | 1/3 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| **31 04 000 000** | 1/4 | **Validade geográfica — União** |  |  |  | 1 x |  |  |
| 31 04 000 008 | 1/4 |  |  | Código | n1 | 1 x | S | Os códigos disponíveis são enumerados no título III, lista de códigos: CL-3104 |
| 31 04 010 000 | 1/4 |  | Estados-Membros da União Europeia |  |  | 99 x |  |  |
| 31 04 010 020 | 1/4 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| **31 05 000 000** | 1/5 | **Validade geográfica — Países de trânsito comum** |  |  |  | 99 x |  |  |
| 31 05 000 020 | 1/5 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| **31 06 000 000** | 1/6 | **Número de referência da decisão** |  |  |  | 1 x |  |  |
| 31 06 000 020 | 1/6 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 31 06 000 205 | 1/6 |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 31 06 000 001 | 1/6 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| **31 07 000 000** | 1/7 | **Autoridade aduaneira de decisão** |  |  |  | 1 x |  |  |
| 31 07 000 301 | 1/7 |  |  | Código da estância aduaneira | an8 | 1 x | N | A estrutura dos códigos é definida no título III (DEF-3107) |
| **32 01 000 000** | 2/1 | **Outros pedidos e decisões relativos às informações vinculativas detidos** |  |  |  | 1 x |  |  |
| 32 01 000 213 | 2/1 |  |  | Indicador | n1 | 1 x | N | Códigos disponíveis: «1» — «sim»; «0» — «não» |
| 32 01 010 000 | 2/1 |  | País do pedido |  |  | 99 x |  |  |
| 32 01 010 020 | 2/1 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 32 01 010 214 | 2/1 |  |  | Local do pedido | an..35 | 1 x | N |  |
| 32 01 020 000 | 2/1 |  | Data do pedido |  |  | 99 x |  |  |
| 32 01 020 207 | 2/1 |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| 32 01 030 000 | 2/1 |  | Número de referência da decisão |  |  | 99 x |  |  |
| 32 01 030 020 | 2/1 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 32 01 030 205 | 2/1 |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 32 01 030 001 | 2/1 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| 32 01 030 215 | 2/1 |  |  | Data de emissão da decisão | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| 32 01 040 000 | 2/1 |  | Data de início da decisão |  |  | 99 x |  |  |
| 32 01 040 207 | 2/1 |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| 32 01 050 000 | 2/1 |  | Código das mercadorias |  |  | 99 x |  |  |
| 32 01 050 056 | 2/1 |  |  | Código da subposição do Sistema Harmonizado | an6 | 1 x | N | Título I, secção 1, n.º 10, ponto 5. |
| 32 01 050 057 | 2/1 |  |  | Código da Nomenclatura Combinada | an2 | 1 x | N | Título I, secção 1, n.º 10, ponto 6. |
| 32 01 050 058 | 2/1 |  |  | Código TARIC | an2 | 1 x | N | Título I, secção 1, n.º 10, ponto 7. |
| 32 01 050 059 | 2/1 |  |  | Código adicional TARIC | an4 | 99 x | N | Título I, secção 1, n.º 10, ponto 8. Em caso do pedido IPV, a cardinalidade é limitada a 2x |
| **32 02 000 000** | 2/2 | **Decisões relativas às informações vinculativas emitidas a outros titulares** |  |  |  | 1 x |  |  |
| 32 02 000 213 | 2/2 |  |  | Indicador | n1 | 1 x | N | Códigos disponíveis: «1» — «sim»; «0» — «não» |
| 32 02 010 000 | 2/2 |  | Número de referência da decisão | 0 | 0 | 99 x |  |  |
| 32 02 010 020 | 2/2 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 32 02 010 205 | 2/2 |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 32 02 010 001 | 2/2 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| 32 02 020 000 | 2/2 |  | Data de início da decisão |  |  | 99 x |  |  |
| 32 02 020 207 | 2/2 |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| 32 02 030 000 | 2/2 |  | Código das mercadorias |  |  | 99 x |  |  |
| 32 02 030 056 | 2/2 |  |  | Código da subposição do Sistema Harmonizado | an6 | 1 x | N | Título I, secção 1, n.º 10, ponto 5. |
| 32 02 030 057 | 2/2 |  |  | Código da Nomenclatura Combinada | an2 | 1 x | N | Título I, secção 1, n.º 10, ponto 6. |
| 32 02 030 058 | 2/2 |  |  | Código TARIC | an2 | 1 x | N | Título I, secção 1, n.º 10, ponto 7. |
| 32 02 030 059 | 2/2 |  |  | Código adicional TARIC | an4 | 99 x | N | Título I, secção 1, n.º 10, ponto 8. Em caso do pedido IPV, a cardinalidade é limitada a 2x |
| **32 03 000 000** | 2/3 | **Processos judiciais ou administrativos pendentes ou já decididos** |  |  |  | 99 x |  |  |
| 32 03 000 020 | 2/3 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 32 03 000 221 | 2/3 |  |  | Nome do tribunal | an..70 | 1 x | N |  |
| 32 03 010 000 | 2/3 |  | Endereço do tribunal |  |  | 1 x |  |  |
| 32 03 010 020 | 2/3 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 32 03 010 021 | 2/3 |  |  | Código postal | an..17 | 1 x | N |  |
| 32 03 010 022 | 2/3 |  |  | Localidade | an..35 | 1 x | N |  |
| 32 03 020 000 | 2/3 |  | Referência a processos judiciais e/ou administrativos |  |  | 99 x |  |  |
| 32 03 020 222 | 2/3 |  |  | Referência e informações pertinentes | an..512 | 1 x | N |  |
| **32 04 000 000** | 2/4 | **Documentos juntos** |  |  |  | 1 x |  |  |
| 32 04 000 223 | 2/4 |  |  | Número total de documentos juntos | n..3 | 1 x | N |  |
| 32 04 010 000 | 2/4 |  | Documento |  |  | 999 x |  |  |
| 32 04 010 224 | 2/4 |  |  | Designação do documento | an..2560 | 1 x | N | 0 |
| 32 04 010 225 | 2/4 |  |  | Número de identificação do documento | an..70 | 1 x | N | 0 |
| 32 04 010 226 | 2/4 |  |  | Data do documento | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| 32 04 010 119 | 2/4 |  |  | Anexo | binário | 1 x | N | 0 |
| **32 05 000 000** | 2/5 | **Instalação de armazenamento** | 0 | 0 | 0 | 999 x | 0 | 0 |
| 32 05 010 000 | 2/5 |  | Identificação |  | 0 | 1 x | 0 | 0 |
| 32 05 010 134 | 2/5 |  |  | Identificação | an..35 | 1 x | N | 0 |
| 32 05 020 000 | 2/5 |  | Endereço | 0 | 0 | 1 x | 0 | 0 |
| 32 05 020 016 | 2/5 |  |  | Nome | an..70 | 1 x | N | 0 |
| 32 05 020 019 | 2/5 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 32 05 020 020 | 2/5 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 32 05 020 021 | 2/5 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 32 05 020 022 | 2/5 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 32 05 030 000 | 2/5 |  | Dados | 0 | 0 | 1 x | 0 | 0 |
| 32 05 030 009 | 2/5 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **33 01 000 000** | 3/1 | **Requerente/Titular da autorização ou decisão** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 33 01 000 016 | 3/1 |  |  | Nome | an..70 | 1 x | N | 0 |
| 33 01 000 227 | 3/1 |  |  | Nome completo | an..512 | 1 x | N | 0 |
| 33 01 010 000 | 3/1 |  | Endereço | 0 | 0 | 1 x | 0 | 0 |
| 33 01 010 019 | 3/1 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 33 01 010 020 | 3/1 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 33 01 010 021 | 3/1 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 33 01 010 022 | 3/1 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 33 01 020 000 | 3/1 |  | Requerente | 0 | 0 | 1 x | 0 | 0 |
| 33 01 020 228 | 3/1 |  |  | Código da língua | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 4. |
| **33 02 000 000** | 3/2 | **Identificação do requerente/titular da autorização ou decisão** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 33 02 000 229 | 3/2 |  |  | Número EORI | an..17 | 1 x | N | 0 |
| 33 02 000 230 | 3/2 |  |  | Número de identificação para efeitos de IVA | an..17 | 99 x | N | 0 |
| 33 02 000 231 | 3/2 |  |  | Número TIN | an..17 | 99 x | N | 0 |
| 33 02 000 124 | 3/2 |  |  | Número de registo legal | an..35 | 1 x | N | 0 |
| **33 03 000 000** | 3/3 | **Representante** |  | 0 | 0 | 1 x | 0 | 0 |
| 33 03 000 016 | 3/3 |  |  | Nome | an..70 | 1 x | N | 0 |
| 33 03 010 000 | 3/3 |  | Endereço | 0 | 0 | 1 x | 0 | 0 |
| 33 03 010 019 | 3/3 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 33 03 010 020 | 3/3 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 33 03 010 021 | 3/3 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 33 03 010 022 | 3/3 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 33 03 020 000 | 3/4 |  | Identificação do representante | 0 | 0 | 1 x | 0 | 0 |
| 33 03 020 229 | 3/4 |  |  | Número EORI | an..17 | 1 x | N | 0 |
| **33 05 000 000** | 3/5 | **Nome e contactos da(s) pessoa(s) responsável(is) pelos assuntos aduaneiros do requerente** | 0 | 0 | 0 | 99 x | 0 | 0 |
| 33 05 000 016 | 3/5 |  |  | Nome | an..70 | 1 x | N | 0 |
| 33 05 000 237 | 3/5 |  |  | Número de identificação nacional | an..35 | 1 x | N | 0 |
| 33 05 000 238 | 3/5 |  |  | Data de nascimento | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| 33 05 000 229 | 3/5 |  |  | Número EORI | an..17 | 1 x | N | 0 |
| 33 05 010 000 | 3/5 |  | Dados de contacto | 0 | 0 | 9 x | 0 | 0 |
| 33 05 010 234 | 3/5 |  |  | Número de telefone | an..50 | 1 x | N | 0 |
| 33 05 010 076 | 3/5 |  |  | Endereço eletrónico | an..256 | 1 x | N | 0 |
| **33 06 000 000** | 3/6 | **Pessoa de contacto responsável pelo pedido** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 33 06 000 016 | 3/6 |  |  | Nome | an..70 | 1 x | N | 0 |
| 33 06 000 234 | 3/6 |  |  | Número de telefone | an..50 | 1 x | N | 0 |
| 33 06 000 076 | 3/6 |  |  | Endereço eletrónico | an..256 | 1 x | N | 0 |
| **33 07 000 000** | 3/7 | **Pessoa responsável pelo requerente ou que controle a sua gestão** |  | 0 | 0 | 99 x | 0 | 0 |
| 33 07 010 000 | 3/7 |  | Dados de contacto |  | 0 | 1 x | 0 | 0 |
| 33 07 010 016 | 3/7 |  |  | Nome | an..70 | 1 x | N | 0 |
| 33 07 010 019 | 3/7 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 33 07 010 020 | 3/7 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 33 07 010 021 | 3/7 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 33 07 010 022 | 3/7 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 33 07 020 000 | 3/7 |  | Informações especiais | 0 | 0 | 1 x | 0 | 0 |
| 33 07 020 237 | 3/7 |  |  | Número de identificação nacional | an..35 | 1 x | N | 0 |
| 33 07 020 238 | 3/7 |  |  | Data de nascimento | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| **33 08 000 000** | 3/8 | **Proprietário das mercadorias** | 0 | 0 | 0 | 99 x | 0 | 0 |
| 33 08 000 016 | 3/8 |  |  | Nome | an..70 | 1 x | N | 0 |
| 33 08 010 000 | 3/8 |  | Endereço | 0 | 0 | 1 x | 0 | 0 |
| 33 08 010 019 | 3/8 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 33 08 010 020 | 3/8 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 33 08 010 021 | 3/8 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 33 08 010 022 | 3/8 |  |  | Localidade | an..35 | 1 x | N | 0 |
| **34 01 000 000** | 4/1 | **Local** | 0 | 0 | 0 | n.a. | 0 | 0 |
| 34 01 000 022 | 4/1 |  |  | Localidade | n.a. | n.a. | N | 0 |
| **34 02 000 000** | 4/2 | **Data** |  | 0 | 0 | 1 x | 0 | 0 |
| 34 02 000 207 | 4/2 |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| **34 03 000 000** | 4/3 | **Local onde se encontra ou está acessível a contabilidade principal para fins aduaneiros** |  | 0 | 0 | 1 x | 0 | 0 |
| 34 03 010 000 | 4/3 |  | Endereço |  | 0 | 1 x | 0 | 0 |
| 34 03 010 019 | 4/3 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 34 03 010 020 | 4/3 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 34 03 010 021 | 4/3 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 34 03 010 022 | 4/3 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 34 03 020 000 | 4/3 |  | UN/LOCODE | 0 | 0 | 1 x | 0 | 0 |
| 34 03 020 036 | 4/3 |  |  | UN/LOCODE | an..17 | 1 x | N | Título I, secção 1, n.º 10, ponto 3. |
| **34 04 000 000** | 4/4 | **Local de manutenção dos registos** | 0 | 0 | 0 | 99 x | 0 | 0 |
| 34 04 000 016 | 4/4 |  |  | Nome | an..70 | 1 x | N | 0 |
| 34 04 010 000 | 4/4 |  | Endereço | 0 | 0 | 1 x | 0 | 0 |
| 34 04 010 019 | 4/4 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 34 04 010 020 | 4/4 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 34 04 010 021 | 4/4 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 34 04 010 022 | 4/4 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 34 04 020 000 | 4/4 |  | UN/LOCODE | 0 | 0 | 1 x | 0 | 0 |
| 34 04 020 036 | 4/4 |  |  | UN/LOCODE | an..17 | 1 x | N | Título I, secção 1, n.º 10, ponto 3. |
| **34 05 000 000** | 4/5 | **Primeiro local de utilização ou de transformação** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 34 05 010 000 | 4/5 |  | Dados relativos à localização |  | 0 | 1 x | 0 | 0 |
| 34 05 010 045 | 4/5 |  |  | Tipo de localização | a1 | 1 x | S | Utilizar os códigos definidos no anexo B do presente regulamento para o E.D. 16 15 045 000 |
| 34 05 010 046 | 4/5 |  |  | Qualificador de identificação | a1 | 9 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-3405 |
| 34 05 010 036 | 4/5 |  |  | UN/LOCODE | an..17 | 1 x | N | Título I, secção 1, n.º 10, ponto 3. |
| 34 05 010 052 | 4/5 |  |  | Número da autorização | an..35 | 1 x | N | 0 |
| 34 05 010 053 | 4/5 |  |  | Identificador adicional | an..8 | 1 x | N | 0 |
| 34 05 020 000 | 4/5 |  | Estância aduaneira | 0 | 0 | 1 x | 0 | 0 |
| 34 05 020 001 | 4/5 |  |  | Número de referência | an8 | 1 x | N | Quando for utilizado o elemento «estância aduaneira», deve entender-se a estância aduaneira competente que controla a localização do primeiro local de utilização ou de transformação. O identificador «Número de referência» da estância aduaneira deve seguir a estrutura definida no título III (DEF-3107) |
| 34 05 030 000 | 4/5 |  | GNSS | 0 | 0 | 1 x | 0 | 0 |
| 34 05 030 049 | 4/5 |  |  | Latitude | an..17 | 1 x | N | 0 |
| 34 05 030 050 | 4/5 |  |  | Longitude | an..17 | 1 x | N | 0 |
| 34 05 040 000 | 4/5 |  | Operador económico | 0 | 0 | 1 x | 0 | 0 |
| 34 05 040 017 | 4/5 |  |  | Número de identificação | an..17 | 1 x | N | 0 |
| 34 05 050 000 | 4/5 |  | Endereço | 0 | 0 | 1 x | 0 | 0 |
| 34 05 050 019 | 4/5 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 34 05 050 021 | 4/5 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 34 05 050 022 | 4/5 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 34 05 050 020 | 4/5 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 34 05 060 000 | 4/5 |  | Endereço de código postal | 0 | 0 | 1 x | 0 | 0 |
| 34 05 060 021 | 4/5 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 34 05 060 025 | 4/5 |  |  | Número da porta | an..35 | 1 x | N | 0 |
| 34 05 060 020 | 4/5 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 34 05 070 000 | 4/5 |  | Pessoa a contactar | 0 | 0 | 9 x | 0 | 0 |
| 34 05 070 016 | 4/5 |  |  | Nome | an..70 | 1 x | N | 0 |
| 34 05 070 234 | 4/5 |  |  | Número de telefone | an..50 | 1 x | N | 0 |
| 34 05 070 076 | 4/5 |  |  | Endereço eletrónico | an..256 | 1 x | N | 0 |
| **34 06 000 000** | 4/6 | **Data [solicitada] de início da decisão** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 34 06 000 207 | 4/6 |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| 34 06 000 009 | 4/6 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **34 07 000 000** | 4/7 | **Data de caducidade da decisão** |  | 0 | 0 | 1 x | 0 | 0 |
| 34 07 000 207 | 4/7 |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| **34 08 000 000** | 4/8 | **Localização das mercadorias** |  | 0 | 0 | 9 999 x | 0 | 0 |
| 34 08 010 000 | 4/8 |  | Dados relativos à localização |  | 0 | 1 x | 0 | 0 |
| 34 08 010 046 | 4/8 |  |  | Qualificador de identificação | a1 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-3405 |
| 34 08 010 036 | 4/8 |  |  | UN/LOCODE | an..17 | 1 x | N | Título I, secção 1, n.º 10, ponto 3. |
| 34 08 010 052 | 4/8 |  |  | Número da autorização | an..35 | 1 x | N | 0 |
| 34 08 010 053 | 4/8 |  |  | Identificador adicional | an..8 | 1 x | N | 0 |
| 34 08 020 000 | 4/8 |  | Estância aduaneira | 0 | 0 | 1 x | 0 | 0 |
| 34 08 020 001 | 4/8 |  |  | Número de referência | an8 | 1 x | N | O identificador «Número de referência» da estância aduaneira deve seguir a estrutura definida no título III (DEF-3107) |
| 34 08 030 000 | 4/8 |  | GNSS | 0 | 0 | 1 x | 0 | 0 |
| 34 08 030 049 | 4/8 |  |  | Latitude | an..17 | 1 x | N | 0 |
| 34 08 030 050 | 4/8 |  |  | Longitude | an..17 | 1 x | N | 0 |
| 34 08 040 000 | 4/8 |  | Operador económico | 0 | 0 | 1 x | 0 | 0 |
| 34 08 040 017 | 4/8 |  |  | Número de identificação | an..17 | 1 x | N | 0 |
| 34 08 050 000 | 4/8 |  | Endereço | 0 | 0 | 1 x | 0 | 0 |
| 34 08 050 019 | 4/8 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 34 08 050 021 | 4/8 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 34 08 050 022 | 4/8 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 34 08 050 020 | 4/8 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 34 08 060 000 | 4/8 |  | Endereço de código postal | 0 | 0 | 1 x | 0 | 0 |
| 34 08 060 021 | 4/8 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 34 08 060 025 | 4/8 |  |  | Número da porta | an..35 | 1 x | N | 0 |
| 34 08 060 020 | 4/8 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 34 08 070 000 | 4/8 |  | Pessoa a contactar | 0 | 0 | 9 x | 0 | 0 |
| 34 08 070 016 | 4/8 |  |  | Nome | an..70 | 1 x | N | 0 |
| 34 08 070 234 | 4/8 |  |  | Número de telefone | an..50 | 1 x | N | 0 |
| 34 08 070 076 | 4/8 |  |  | Endereço eletrónico | an..256 | 1 x | N | 0 |
| **34 09 000 000** | 4/9 | **Local/ais de transformação ou de utilização** | 0 | 0 | 0 | 999 x | 0 | 0 |
| 34 09 010 000 | 4/9 |  | Dados relativos à localização |  | 0 | 1 x | 0 | 0 |
| 34 09 010 046 | 4/9 |  |  | Qualificador de identificação | a1 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-3405 |
| 34 09 010 036 | 4/9 |  |  | UN/LOCODE | an..17 | 1 x | N | Título I, secção 1, n.º 10, ponto 3. |
| 34 09 010 052 | 4/9 |  |  | Número da autorização | an..35 | 1 x | N | 0 |
| 34 09 010 053 | 4/9 |  |  | Identificador adicional | an..8 | 1 x | N | 0 |
| 34 09 020 000 | 4/9 |  | Estância aduaneira | 0 | 0 | 1 x | 0 | 0 |
| 34 09 020 001 | 4/9 |  |  | Número de referência | an8 | 1 x | N | Quando for utilizado o elemento «estância aduaneira», deve entender-se a estância aduaneira competente que controla a localização de transformação ou de utilização. O identificador (Número de referência) da estância aduaneira deve seguir a estrutura definida no título III (DEF-3107) |
| 34 09 030 000 | 4/9 |  | GNSS | 0 | 0 | 1 x | 0 | 0 |
| 34 09 030 049 | 4/9 |  |  | Latitude | an..17 | 1 x | N | 0 |
| 34 09 030 050 | 4/9 |  |  | Longitude | an..17 | 1 x | N | 0 |
| 34 09 040 000 | 4/9 |  | Operador económico | 0 | 0 | 1 x | 0 | 0 |
| 34 09 040 017 | 4/9 |  |  | Número de identificação | an..17 | 1 x | N | 0 |
| 34 09 050 000 | 4/9 |  | Endereço | 0 | 0 | 1 x | 0 | 0 |
| 34 09 050 019 | 4/9 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 34 09 050 021 | 4/9 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 34 09 050 022 | 4/9 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 34 09 050 020 | 4/9 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 34 09 060 000 | 4/9 |  | Endereço de código postal | 0 | 0 | 1 x | 0 | 0 |
| 34 09 060 021 | 4/9 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 34 09 060 025 | 4/9 |  |  | Número da porta | an..35 | 1 x | N | 0 |
| 34 09 060 020 | 4/9 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 34 09 070 000 | 4/9 |  | Pessoa a contactar | 0 | 0 | 9 x | 0 | 0 |
| 34 09 070 016 | 4/9 |  |  | Nome | an..70 | 1 x | N | 0 |
| 34 09 070 234 | 4/9 |  |  | Número de telefone | an..50 | 1 x | N | 0 |
| 34 09 070 076 | 4/9 |  |  | Endereço eletrónico | an..256 | 1 x | N | 0 |
| **34 10 000 000** | 4/10 | **Estância(s) aduaneira(s) de sujeição** | 0 | 0 | 0 | 999 x | 0 | 0 |
| 34 10 000 301 | 4/10 |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **34 11 000 000** | 4/11 | **Estância(s) aduaneira(s) de apuramento** |  | 0 | 0 | 999 x | 0 | 0 |
| 34 11 000 301 | 4/11 |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **34 12 000 000** | 4/12 | **Estância aduaneira de garantia** |  | 0 | 0 | 1 x | 0 | 0 |
| 34 12 000 301 | 4/12 |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **34 13 000 000** | 4/13 | **Estância aduaneira de controlo** |  | 0 | 0 | 1 x | 0 | 0 |
| 34 13 000 301 | 4/13 |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **34 14 000 000** | 4/14 | **Estância(s) aduaneira(s) de destino** |  | 0 | 0 | 9 999 x | 0 | 0 |
| 34 14 000 301 | 4/14 |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **34 15 000 000** | 4/15 | **Estância(s) aduaneira(s) de partida** |  | 0 | 0 | 9 999 x | 0 | 0 |
| 34 15 000 301 | 4/15 |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **34 16 000 000** | 4/16 | **Prazo** |  | 0 | 0 | 99 x | 0 | 0 |
| 34 16 000 313 | 4/16 |  |  | Minutos | n..4 | 1 x | N | 0 |
| 34 16 000 314 | 4/16 |  |  | Código do país do Estado-Membro | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| **34 17 000 000** | 4/17 | **Prazo de apuramento** |  | 0 | 0 | 1 x | 0 | 0 |
| 34 17 000 213 | 4/17 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para «sim»; «0» para «não») para indicar se o prazo de apuramento é automaticamente prorrogado para todas as mercadorias ainda sujeitas ao regime nessa data, quando o prazo de apuramento termina numa data específica para todas as mercadorias sujeitas ao regime num determinado período. |
| 34 17 000 008 | 4/17 |  |  | Código | n1 | 1 x | S | Os códigos disponíveis estão enumerados no título III, CL-3417 |
| 34 17 000 245 | 4/17 |  |  | Período | n..2 | 1 x | N | 0 |
| 34 17 000 009 | 4/17 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **34 18 000 000** | 4/18 | **Relação de apuramento** |  | 0 | 0 | 1 x |  | 0 |
| 34 18 000 213 | 4/18 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para «sim»; «0» para «não») para indicar se é necessário utilizar a relação de apuramento |
| 34 18 000 246 | 4/18 |  |  | Prazo | n2 | 1 x | N | 0 |
| 34 18 000 009 | 4/18 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **35 01 000 000** | 5/1 | **Informações relativas às mercadorias** |  | 0 | 0 | 9 999 x |  | No que respeita às decisões relativas às informações vinculativas (colunas IPV, IVO, IVVA) a cardinalidade é 1x |
| 35 01 010 000 | 5/1 |  | Código das mercadorias |  | 0 | 1 x |  | 0 |
| 35 01 010 056 | 5/1 |  |  | Código da subposição do Sistema Harmonizado | an..6 | 1 x | N | Título I, secção 1, n.º 10, ponto 5. |
| 35 01 010 057 | 5/1 |  |  | Código da Nomenclatura Combinada | an2 | 1 x | N | Título I, secção 1, n.º 10, ponto 6. |
| 35 01 010 058 | 5/1 |  |  | Código TARIC | an2 | 1 x | N | Título I, secção 1, n.º 10, ponto 7. |
| 35 01 011 000 | 5/1 |  | Código adicional TARIC | 0 | 0 | 99 x | 0 | 0 |
| 35 01 011 247 | 5/1 |  |  | Código adicional TARIC (União) | an4 | 1 x | N | Título I, secção 1, n.º 10, ponto 8. |
| 35 01 011 060 | 5/1 |  |  | Código adicional nacional | an..4 | 1 x | N | Título I, secção 1, n.º 10, ponto 8. |
| 35 01 012 000 | 5/1 |  | Informações adicionais | 0 | 0 | 9 x | 0 | 0 |
| 35 01 012 315 | 5/1 |  |  | Tipo de medida TARIC | an..6 | 1 x | N | Título I, secção 1, n.º 10, ponto 9. |
| 35 01 012 020 | 5/1 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 35 01 012 009 | 5/1 |  |  | Texto | an..2560 | 1 x | N | 0 |
| 35 01 020 000 | 5/2 |  | Designação das mercadorias | 0 | 0 | 1 x | N | 0 |
| 35 01 020 213 | 5/2 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para «sim»; «0» para «não») para indicar se a descrição inclui uma declaração de disposições especiais |
| 35 01 020 009 | 5/2 |  |  | Texto | an..2560 | 1 x | N | 0 |
| 35 01 020 321 | [NOVO] |  |  | Descrição física | an..2560 | 1 x | N | 0 |
| 35 01 020 322 | [NOVO] |  |  | Função ou utilização | an..2560 | 1 x | N | 0 |
| 35 01 020 323 | [NOVO] |  |  | Composição das mercadorias | an..2560 | 1 x | N | 0 |
| 35 01 020 324 | [NOVO] |  |  | Características dos componentes/ingredientes das mercadorias | an..2560 | 1 x | N | 0 |
| 35 01 030 000 | 5/3 |  | Quantidade de mercadorias | 0 | 0 | 1 x | 0 | 0 |
| 35 01 031 000 | 5/3 |  | Quantidade de mercadorias que não estejam relacionadas com informações vinculativas |  | 0 | 1 x | 0 | 0 |
| 35 01 031 249 | 5/3 |  |  | Unidade de medida | an..4 | 1 x | N | 0 |
| 35 01 031 006 | 5/3 |  |  | Quantidade | n..16,6 | 1 x | N | 0 |
| 35 01 032 000 | 5/3 |  | Quantidade de mercadorias relacionadas com informações vinculativas | 0 | 0 | 1 x | 0 | 0 |
| 35 01 032 249 | 5/3 |  |  | Unidade de medida | an..4 | 1 x | N | 0 |
| 35 01 032 006 | 5/3 |  |  | Quantidade | n..16,6 | 1 x | N | 0 |
| 35 01 040 000 | 5/4 |  | Valor das mercadorias | 0 | 0 | 1 x | 0 | 0 |
| 35 01 040 012 | 5/4 |  |  | Moeda | a3 | 1 x | N | Título I, secção 1, n.º 10, ponto 1. |
| 35 01 040 014 | 5/4 |  |  | Montante | n..16,2 | 1 x | N | 0 |
| 35 01 050 000 | 5/5 |  | Taxa de rendimento | 0 | 0 | 1 x | 0 | 0 |
| 35 01 050 009 | 5/5 |  |  | Texto | an..2560 | 1 x | N | 0 |
| 35 01 060 000 | 5/6 |  | Mercadorias equivalentes | 0 | 0 | 1 x | 0 | 0 |
| 35 01 060 213 | 5/6 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para «sim»; «0» para «não») para indicar se as mercadorias não-UE seriam sujeitas a direitos *anti-dumping* provisórios ou definitivos, de compensação e de salvaguarda ou a quaisquer outros direitos decorrentes de uma suspensão das concessões, caso fossem declaradas para introdução em livre prática. |
| 35 01 060 008 | 5/6 |  |  | Código | n1 | 1 x | S | Os códigos disponíveis estão enumerados no título III, CL-3501-1 |
| 35 01 060 253 | 5/6 |  |  | Qualidade comercial e características técnicas das mercadorias | an..2560 | 1 x | N | 0 |
| 35 01 061 000 | 5/6 |  | Código das mercadorias relativo às mercadorias equivalentes | 0 | 0 | 1 x |  | 0 |
| 35 01 061 056 | 5/6 |  |  | Código da subposição do Sistema Harmonizado | an6 | 1 x | N | Título I, secção 1, n.º 10, ponto 5. |
| 35 01 061 057 | 5/6 |  |  | Código da Nomenclatura Combinada | an2 | 1 x | N | Título I, secção 1, n.º 10, ponto 6. |
| 35 01 080 000 | 5/8 |  | Identificação das mercadorias | 0 | 0 | 9 x | 0 | 0 |
| 35 01 080 008 | 5/8 |  |  | Código | n1 | 1 x | S | Os códigos disponíveis estão enumerados no título III, CL-3501-1 |
| 35 01 080 009 | 5/8 |  |  | Texto | an..2560 | 1 x | N | 0 |
| 35 01 090 000 | 6/2 |  | Condições económicas | 0 | 0 | 1 x | 0 | 0 |
| 35 01 090 008 | 6/2 |  |  | Código | n..2 | 1 x | S | Os códigos disponíveis estão enumerados no título III, CL-3501-2 |
| 35 01 090 009 | 6/2 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **35 07 000 000** | 5/7 | **Produtos transformados** | 0 | 0 | 0 | 999 x | 0 | 0 |
| 35 07 010 000 | 5/7 |  | Código das mercadorias |  | 0 | 1 x |  | 0 |
| 35 07 010 056 | 5/7 |  |  | Código da subposição do Sistema Harmonizado | an..6 | 1 x | N | Título I, secção 1, n.º 10, ponto 5. |
| 35 07 010 057 | 5/7 |  |  | Código da Nomenclatura Combinada | an2 | 1 x | N | Título I, secção 1, n.º 10, ponto 6. |
| 35 07 010 058 | 5/7 |  |  | Código TARIC | an2 | 1 x | N | Título I, secção 1, n.º 10, ponto 7. |
| 35 07 011 000 | 5/7 |  | Código adicional TARIC | 0 | 0 | 99 x | 0 | 0 |
| 35 07 011 247 | 5/7 |  |  | Código adicional TARIC (União) | an4 | 1 x | N | Título I, secção 1, n.º 10, ponto 8. |
| 35 07 020 000 | 5/7 |  | Designação das mercadorias | 0 | 0 | 1 x | 0 | 0 |
| 35 07 020 254 | 5/7 |  | 0 | Designação das mercadorias | an..2560 | 1 x | N | 0 |
| **35 09 000 000** | 5/9 | **Categorias ou movimentos de mercadorias excluídos** |  | 0 | 0 | 999 x | 0 | 0 |
| 35 09 000 056 | 5/9 |  |  | Código da subposição do Sistema Harmonizado | an6 | 1 x | N | Título I, secção 1, n.º 10, ponto 5. |
| 35 09 010 000 | 5/9 |  | Circulação | 0 | 0 | 999 x |  | 0 |
| 35 09 010 009 | 5/9 |  |  | Texto | an..512 | 1 x | N | 0 |
| **36 01 000 000** | 6/1 | **Proibições e restrições** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 36 01 000 009 | 6/1 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **36 03 000 000** | 6/3 | **Observações gerais** |  | 0 | 0 | 1 x | 0 | 0 |
| 36 03 000 009 | 6/3 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **36 04 000 000** | NOVO | **Intercâmbio normalizado de informações (INF)** |  | 0 | 0 | 1 x | 0 | 0 |
| 36 04 000 002 | NOVO |  |  | Tipo | n1 | 1 x | S | Os códigos disponíveis estão enumerados no título III, CL-3604 |
| 36 04 000 009 | NOVO |  |  | Texto | an..2560 | 1 x | N | Este elemento de dados deve ser utilizado se for utilizado outro meio que não o INF (caso seja utilizado o código «0» ou «2») para especificar os outros meios de intercâmbio eletrónico de informações ou para especificar o tipo INF (caso seja utilizado o código «1»). |
| **37 01 000 000** | 7/1 | **Tipo de transação** |  | 0 | 0 | 1 x | 0 | 0 |
| 37 01 000 213 | 7/1 |  |  | Indicador | n1 | 1 x | N | Os códigos disponíveis estão enumerados no título III, CL-3701 |
| 37 01 000 256 | 7/1 |  |  | Tipo de regime especial | an..70 | 1 x | N | 0 |
| **37 02 000 000** | 7/2 | **Tipo de regimes aduaneiros** |  | 0 | 0 | 99 x | 0 | 0 |
| 37 02 000 257 | 7/2 |  |  | Código de regime | an2 | 1 x | N | Os códigos previstos no anexo B no que se refere ao E.D. 11 09 001 000 (Regime solicitado) devem ser utilizados para a indicação do tipo de regime aduaneiro. |
| 37 02 010 000 | 7/2 |  | Número de referência da decisão | 0 | 0 | 99 x |  | 0 |
| 37 02 010 020 | 7/2 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 37 02 010 205 | 7/2 |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 37 02 010 001 | 7/2 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| 37 02 020 000 | 7/2 |  | Número de referência do pedido | 0 | 0 | 99 x |  | 0 |
| 37 02 020 020 | 7/2 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 37 02 020 205 | 7/2 |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 37 02 020 001 | 7/2 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| **37 03 000 000** | 7/3 | **Tipo de declaração** | 0 | 0 | 0 | 99 x | 0 | 0 |
| 37 03 000 008 | 7/3 |  |  | Código | n1 | 1 x | S | Os códigos disponíveis constam da lista de códigos CL-3703 |
| 37 03 010 000 | 7/3 |  | Número de referência da decisão | 0 | 0 | 1 x |  | 0 |
| 37 03 010 020 | 7/3 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 37 03 010 205 | 7/3 |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 37 03 010 001 | 7/3 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| 37 03 020 000 | 7/3 |  | Número de referência do pedido | 0 | 0 | 1 x |  | 0 |
| 37 03 020 020 | 7/3 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 37 03 020 205 | 7/3 |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 37 03 020 001 | 7/3 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| **37 04 000 000** | 7/4 | **Número de operações** | 0 | 0 | 0 | 99 x | 0 | 0 |
| 37 04 000 258 | 7/4 |  |  | Número de remessas | n..7 | 1 x | N | 0 |
| 37 04 000 259 | 7/4 |  |  | Operações por mês | n..7 | 1 x | N | 0 |
| 37 04 000 298 | 7/4 |  |  | Estado-Membro | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| **37 05 000 000** | 7/5 | **Pormenores das atividades previstas** |  | 0 | 0 | 99 x | 0 | 0 |
| 37 05 000 298 | 7/5 |  |  | Estado-Membro | a2 | 1 x | 0 | Título I, secção 1, n.º 10, ponto 2. |
| 37 05 000 244 | 7/5 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **38 01 000 000** | 8/1 | **Tipo de contabilidade principal para fins aduaneiros** |  | 0 | 0 | 1 x | 0 | 0 |
| 38 01 000 009 | 8/1 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **38 02 000 000** | 8/2 | **Tipo de registos** |  | 0 | 0 | 99 x | 0 | 0 |
| 38 02 000 009 | 8/2 |  |  | Texto | an..2560 | 1 x | N | 0 |
| 38 02 000 316 | 8/2 |  |  | Extrato de tipo de registos | binário | 1 x | N | Os ficheiros em formato binário não são ficheiros de texto comuns. Os exemplos típicos incluem, nomeadamente, os formatos pdf, jpg, png. Os tipos de ficheiros permitidos no intercâmbio de informações são especificados nas especificações técnicas pertinentes dos respetivos sistemas de informação. |
| **38 03 000 000** | 8/3 | **Acesso aos dados** |  | 0 | 0 | 1 x | 0 | 0 |
| 38 03 000 009 | 8/3 |  |  | Texto | an..512 | 1 x | N | 0 |
| **38 04 000 000** | 8/4 | **Amostras, etc.** |  | 0 | 0 | 1 x | 0 | 0 |
| 38 04 000 213 | 8/4 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| **38 05 000 000** | 8/5 | **Informações adicionais** |  | 0 | 0 | 1 x | 0 | 0 |
| 38 05 000 009 | 8/5 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **38 06 000 000** | 8/6 | **Garantia** |  | 0 | 0 | 1 x | 0 | 0 |
| 38 06 000 260 | 8/6 |  |  | Indicador de requisito | n1 | 1 x | N | Introduzir 1 ou 0 («1» para «sim, é exigida garantia»; «0» para «não, não é exigida garantia») |
| 38 06 000 069 | 8/6 |  |  | NRG | an..24 | 99 x | N | 0 |
| 38 06 000 001 | 8/6 |  |  | Número de referência (outro) | an..35 | 99 x | N | 0 |
| 38 06 000 009 | 8/6 |  |  | Texto | an..512 | 1 x | N | 0 |
| **38 07 000 000** | 8/7 | **Montante de referência por autorização** |  | 0 | 0 | 1 x | 0 | 0 |
| 38 07 000 012 | 8/7 |  |  | Moeda | a3 | 1 x | N | Título I, secção 1, n.º 10, ponto 1. |
| 38 07 000 071 | 8/7 |  |  | Montante a cobrir | n..16,2 | 1 x | N | 0 |
| **38 08 000 000** | 8/8 | **Transferência de direitos e obrigações** |  | 0 | 0 | 1 x | 0 | 0 |
| 38 08 000 213 | 8/8 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») para indicar se é solicitada uma autorização de transferência de direitos e obrigações entre titulares do regime em conformidade com o artigo 218.º do Código. |
| 38 08 000 009 | 8/8 |  |  | Texto | an..2560 | 1 x | N | 0 |
| 38 08 010 000 | NOVO |  | Cessionário | 0 | 0 | 99 x | 0 | 0 |
| 38 08 010 016 | NOVO |  |  | Nome | an..70 | 1 x | N | 0 |
| 38 08 010 019 | NOVO |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 38 08 010 020 | NOVO |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 38 08 010 021 | NOVO |  |  | Código postal | an..17 | 1 x | N | 0 |
| 38 08 010 022 | NOVO |  |  | Localidade | an..35 | 1 x | N | 0 |
| 38 08 010 134 | NOVO |  |  | Identificação | an..17 | 1 x | N | 0 |
| 38 08 010 317 | NOVO |  |  | Referência da autorização de transferência de direitos e obrigações (TORO) | an..35 | 1 x | N | 0 |
| 38 08 010 009 | NOVO |  |  | Texto | an..512 | 1 x | N | 0 |
| **38 09 000 000** | 8/9 | **Palavras-chave** | 0 | 0 | 0 | 99 x | 0 | 0 |
| 38 09 000 262 | 8/9 |  |  | Palavras-chave | an..70 | 1 x | N | 0 |
| **38 11 000 000** | 8/11 | **Armazenagem de mercadorias UE** |  | 0 | 0 | 1 x | 0 | 0 |
| 38 11 000 213 | 8/11 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 38 11 000 009 | 8/11 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **38 12 000 000** | 8/12 | **Autorização de publicação na lista de titulares de autorizações** |  | 0 | 0 | 1 x | 0 | 0 |
| 38 12 000 213 | 8/12 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| **38 13 000 000** | 8/13 | **Método de cálculo do montante dos direitos de importação em conformidade com o artigo 86.º, n.º 3, do Código** |  | 0 | 0 | 1 x | 0 | 0 |
| 38 13 000 008 | 8/13 |  |  | Código | n1 | 1 x | S | Os códigos disponíveis constam do título III, CL-3813 |
| 38 13 000 009 | NOVO |  |  | Texto | an..2560 | 1 x | N | 0 |
| **42 01 000 000** | II/1 | **Reemissão de uma decisão IPV** |  | 0 | 0 | 1 x | 0 | 0 |
| 42 01 010 000 | II/1 |  | Número de referência da decisão IPV | 0 | 0 | 1 x |  | 0 |
| 42 01 010 020 | II/1 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 42 01 010 205 | II/1 |  |  | Tipo de código da decisão | an..4 | 1 x | N | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 42 01 010 001 | II/1 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| 42 01 020 000 | II/1 |  | Validade da decisão IPV | 0 | 0 | 1 x |  | 0 |
| 42 01 020 207 | II/1 |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| 42 01 030 000 | II/1 |  | Código das mercadorias | 0 | 0 | 1 x |  | 0 |
| 42 01 030 008 | II/1 |  |  | Código | an..22 | 1 x | N | 0 |
| **42 02 000 000** | II/2 | **Nomenclatura aduaneira** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 42 02 000 008 |  |  |  | Código | an2 | 1 x | S | Os códigos disponíveis estão enumerados no título III, CL-4202 |
| 42 02 000 266 | II/2 |  |  | Designação de outra nomenclatura | an..70 | 1 x | N | 0 |
| **42 03 000 000** | II/3 | **Denominação comercial e informações adicionais** |  | 0 | 0 | 1 x | 0 | 0 |
| 42 03 000 009 | II/3 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **42 04 000 000** | II/4 | **Justificação da classificação das mercadorias** |  | 0 | 0 | 1 x | 0 | 0 |
| 42 04 000 009 | II/4 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **42 05 000 000** | II/5 | **Material fornecido pelo requerente com base no qual foi emitida a decisão IPV** |  | 0 | 0 | 99 x | 0 | 0 |
| 42 05 000 213 | II/5 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 42 05 010 000 | II/5 |  | Anexo | 0 | 0 | 99 x | 0 | 0 |
| 42 05 010 267 | II/5 |  |  | ID | an..40 | 1 x | N | 0 |
| 42 05 010 121 | II/5 |  |  | Descrição | an..2560 | 1 x | N | 0 |
| 42 05 010 269 | II/5 |  |  | Representação | binário | 1 x | N | Os ficheiros em formato binário não são ficheiros de texto comuns. Os exemplos típicos incluem, nomeadamente, os formatos pdf, jpg, png. Os tipos de ficheiros permitidos no intercâmbio de informações são especificados nas especificações técnicas pertinentes dos respetivos sistemas de informação. |
| 42 05 010 270 | II/5 |  |  | Representação miniatura | binário | 1 x | N | Os ficheiros em formato binário não são ficheiros de texto comuns. Os exemplos típicos incluem, nomeadamente, os formatos pdf, jpg, png. Os tipos de ficheiros permitidos no intercâmbio de informações são especificados nas especificações técnicas pertinentes dos respetivos sistemas de informação. |
| 42 05 010 271 | II/5 |  |  | Indicador de confidencialidade | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| **42 06 000 000** | II/6 | **Imagens** | 0 | 0 | 0 | 99 x | 0 | 0 |
| 42 06 000 213 | II/6 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 42 06 010 000 | II/6 |  | Imagem | 0 | 0 | 99 x | 0 | 0 |
| 42 06 010 267 | II/6 |  |  | ID | an..40 | 1 x | N | 0 |
| 42 06 010 121 | II/6 |  |  | Descrição | an..2560 | 1 x | N | 0 |
| 42 06 010 269 | II/6 |  |  | Representação | binário | 1 x | N | Os ficheiros em formato binário não são ficheiros de texto comuns. Os exemplos típicos incluem, nomeadamente, os formatos pdf, jpg, png. Os tipos de ficheiros permitidos no intercâmbio de informações são especificados nas especificações técnicas pertinentes dos respetivos sistemas de informação. |
| 42 06 010 270 | II/6 |  |  | Representação miniatura | binário | 1 x | N | Os ficheiros em formato binário não são ficheiros de texto comuns. Os exemplos típicos incluem, nomeadamente, os formatos pdf, jpg, png. Os tipos de ficheiros permitidos no intercâmbio de informações são especificados nas especificações técnicas pertinentes dos respetivos sistemas de informação. |
| 42 06 010 271 | II/6 |  |  | Indicador de confidencialidade | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| **42 07 000 000** | II/7 | **Data do pedido** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 42 07 000 207 | II/7 |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| **42 08 000 000** | II/8 | **Data final de utilização prolongada** |  | 0 | 0 | 1 x | 0 | 0 |
| 42 08 000 207 | II/8 |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| **42 09 000 000** | II/9 | **Motivo de anulação** |  | 0 | 0 | 1 x | 0 | 0 |
| 42 09 000 008 | II/9 |  |  | Código | n2 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-4209 |
| **42 10 000 000** | II/10 | **Número de registo do pedido** |  | 0 | 0 | 1 x | 0 | A estrutura é definida no título III (DEF-3106) |
| 42 10 000 020 | II/10 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 42 10 000 205 | II/10 |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 42 10 000 001 | II/10 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| **43 01 000 000** | III/1 | **Base jurídica** |  | 0 | 0 | 1 x | 0 | 0 |
| 43 01 000 009 | III/1 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **43 02 000 000** | III/2 | **Descrição das mercadorias** |  | 0 | 0 | 99 x | 0 | 0 |
| 43 02 000 325 | III/2 |  |  | Denominação comercial | an..2560 | 1 x | N | 0 |
| 43 02 010 000 | III/2 |  | Composição das mercadorias | 0 | 0 | 1 x |  | 0 |
| 43 02 010 009 | III/2 |  |  | Texto | an..2560 | 1 x | N | 0 |
| 43 02 010 271 | III/2 |  |  | Indicador de confidencialidade | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| **43 03 000 000** | III/3 | **Informações que permitam a determinação da origem** | 0 | 0 | 0 | 99 x | 0 | 0 |
| 43 03 000 327 | III/3 |  |  | Mudança de posição pautal | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») quando adequado, se tiver ocorrido mudança de posição pautal |
| 43 03 000 328 | III/3 |  |  | Valor acrescentado | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») quando adequado, se a determinação da origem se basear no valor acrescentado |
| 43 03 010 000 | III/3 |  | Circunstâncias determinantes para a aquisição da origem | 0 | 0 | 1 x |  | 0 |
| 43 03 010 009 | III/3 |  |  | Texto | an..2560 | 1 x | N | 0 |
| 43 03 010 271 | III/3 |  |  | Indicador de confidencialidade | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 43 03 020 000 | III/3 |  | Descrição da operação ou da transformação | 0 | 0 | 1 x |  | 0 |
| 43 03 020 009 | III/3 |  |  | Texto | an..2560 | 1 x | N | 0 |
| 43 03 020 271 | III/3 |  |  | Indicador de confidencialidade | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| **43 05 000 000** | III/5 | **País de origem e quadro jurídico** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 43 05 000 020 | III/5 |  |  | Código do país | a2 | 1 x | N | 0 |
| 43 05 000 274 | III/5 |  |  | Quadro jurídico | an..2560 | 1 x | N | 0 |
| **43 06 000 000** | III/6 | **Justificação da avaliação da origem** |  | 0 | 0 | 1 x | 0 | 0 |
| 43 06 000 009 | III/6 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **43 07 000 000** | III/7 | **Preço à saída da fábrica** |  | 0 | 0 | 1 x | 0 | 0 |
| 43 07 000 014 | III/7 |  |  | Montante | n..16,2 | 1 x | N | 0 |
| **43 08 000 000** | III/8 | **Matérias utilizadas, país de origem, código da Nomenclatura Combinada e valor** |  | 0 | 0 | 99 x | 0 | 0 |
| 43 08 000 275 | III/8 |  |  | Matérias utilizadas | an..2560 | 1 x | N | 0 |
| 43 08 000 273 | III/8 |  |  | País de origem | a2 | 1 x | N | 0 |
| 43 08 000 057 | III/8 |  |  | Código da Nomenclatura Combinada | an..22 | 1 x | N | Título I, secção 1, n.º 10, ponto 6. |
| 43 08 000 276 | III/8 |  |  | Valor | n..16,2 | 1 x | N | 0 |
| **43 09 000 000** | III/9 | **Descrição da transformação necessária para obter a origem** |  | 0 | 0 | 1 x | 0 | 0 |
| 43 09 000 009 | III/9 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **43 10 000 000** | III/10 | **Língua** |  | 0 | 0 | 1 x | 0 | 0 |
| 43 10 000 228 | III/10 |  |  | Código da língua | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 4. |
| **43 11 000 000** | [NOVO] | **Material fornecido pelo requerente com base no qual foi emitida a decisão IVO** |  | 0 | 0 | 1 x | 0 | 0 |
| 43 11 000 213 | [NOVO] |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 43 11 010 000 | [NOVO] |  | Anexo | 0 | 0 | 99 x | 0 | 0 |
| 43 11 010 267 | [NOVO] |  |  | ID | an..40 | 1 x | N | 0 |
| 43 11 010 121 | [NOVO] |  |  | Descrição | an..2560 | 1 x | N | 0 |
| 43 11 010 269 | [NOVO] |  |  | Representação | binário | 1 x | N | Os ficheiros em formato binário não são ficheiros de texto comuns. Os exemplos típicos incluem, nomeadamente, os formatos pdf, jpg, png. Os tipos de ficheiros permitidos no intercâmbio de informações são especificados nas especificações técnicas pertinentes dos respetivos sistemas de informação. |
| 43 11 010 270 | [NOVO] |  |  | Representação miniatura | binário | 1 x | N | Os ficheiros em formato binário não são ficheiros de texto comuns. Os exemplos típicos incluem, nomeadamente, os formatos pdf, jpg, png. Os tipos de ficheiros permitidos no intercâmbio de informações são especificados nas especificações técnicas pertinentes dos respetivos sistemas de informação. |
| 43 11 010 271 | [NOVO] |  |  | Indicador de confidencialidade | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| **43 12 000 000** | [NOVO] | **Imagens** | 0 | 0 | 0 | 99 x | 0 | 0 |
| 43 12 000 213 | [NOVO] |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 43 12 010 000 | [NOVO] |  | Imagem | 0 | 0 | 99 x | 0 | 0 |
| 43 12 010 267 | [NOVO] |  |  | ID | an..40 | 1 x | N | 0 |
| 43 12 010 121 | [NOVO] |  |  | Descrição | an..2560 | 1 x | N | 0 |
| 43 12 010 269 | [NOVO] |  |  | Representação | binário | 1 x | N | Os ficheiros em formato binário não são ficheiros de texto comuns. Os exemplos típicos incluem, nomeadamente, os formatos pdf, jpg, png. Os tipos de ficheiros permitidos no intercâmbio de informações são especificados nas especificações técnicas pertinentes dos respetivos sistemas de informação. |
| 43 12 010 270 | [NOVO] |  |  | Representação miniatura | binário | 1 x | N | Os ficheiros em formato binário não são ficheiros de texto comuns. Os exemplos típicos incluem, nomeadamente, os formatos pdf, jpg, png. Os tipos de ficheiros permitidos no intercâmbio de informações são especificados nas especificações técnicas pertinentes dos respetivos sistemas de informação. |
| 43 12 010 271 | [NOVO] |  |  | Indicador de confidencialidade | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| **43 13 000 000** | [NOVO] | **Data do pedido** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 43 13 000 207 | [NOVO] |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| **43 14 000 000** | [NOVO] | **Data final de utilização prolongada** |  | 0 | 0 | 1 x | 0 | 0 |
| 43 14 000 207 | [NOVO] |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| **43 15 000 000** | [NOVO] | **Motivo de anulação** |  | 0 | 0 | 1 x | 0 | 0 |
| 43 15 000 008 | [NOVO] |  |  | Código | n2 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-4315 |
| **43 16 000 000** | [NOVO] | **Número de registo do pedido** |  | 0 | 0 | 1 x | 0 | A estrutura é definida no título III (DEF-3106) |
| 43 16 000 020 | [NOVO] |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 43 16 000 205 | [NOVO] |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 43 16 000 001 | [NOVO] |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| **43 17 000 000** | [NOVO] | **Tipo de transação (IVO)** |  | 0 | 0 | 1 x | 0 | 0 |
| 43 17 000 008 | [NOVO] |  |  | Código | an..2 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-4317 |
| **63 01 000 000** | [NOVO] | **Base jurídica para a determinação do valor aduaneiro** |  | 0 | 0 | 1 x | 0 | 0 |
| 63 01 000 008 | [NOVO] |  |  | Código | n..2 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-6301 |
| **63 02 000 000** | [NOVO] | **Âmbito de aplicação IVVA** |  | 0 | 0 | 1 x | 0 | 0 |
| 63 02 000 008 | [NOVO] |  |  | Código | n2 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-6302 |
| **63 03 000 000** | [NOVO] | **Informações sobre o método ou critérios de avaliação** |  | 0 | 0 | 1 x | 0 | 0 |
| 63 03 000 009 | [NOVO] |  |  | Texto | an..2650 | 1 x | N | 0 |
| 63 03 000 213 | [NOVO] |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 63 03 010 000 | [NOVO] |  | Anexo | 0 |  | 1 x |  | 0 |
| 63 03 010 017 | [NOVO] |  |  | Número de identificação | an..70 | 1 x | N | 0 |
| 63 03 010 207 | [NOVO] |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| 63 03 010 224 | [NOVO] |  |  | Designação do documento | an..70 | 1 x | N | 0 |
| 63 03 010 121 | [NOVO] |  |  | Descrição | an..2650 | 1 x | N | 0 |
| 63 03 010 269 | [NOVO] |  |  | Representação | binário | 1 x | N | Os ficheiros em formato binário não são ficheiros de texto comuns. Os exemplos típicos incluem, nomeadamente, os formatos pdf, jpg, png. Os tipos de ficheiros permitidos no intercâmbio de informações são especificados nas especificações técnicas pertinentes dos respetivos sistemas de informação. |
| 63 03 010 270 | [NOVO] |  |  | Representação miniatura | binário | 1 x | N | Os ficheiros em formato binário não são ficheiros de texto comuns. Os exemplos típicos incluem, nomeadamente, os formatos pdf, jpg, png. Os tipos de ficheiros permitidos no intercâmbio de informações são especificados nas especificações técnicas pertinentes dos respetivos sistemas de informação. |
| **63 04 000 000** | [NOVO] | **Indicador de confidencialidade** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 63 04 000 009 | [NOVO] |  |  | Texto | an..512 | 1 x | N | 0 |
| **63 05 000 000** | [NOVO] | **Justificação do método ou critérios de avaliação adequados** |  | 0 | 0 | 1 x | 0 | 0 |
| 63 05 000 009 | [NOVO] |  |  | Texto | an..2650 | 1 x | N | 0 |
| **63 06 000 000** | [NOVO] | **Data do pedido** |  | 0 | 0 | 1 x | 0 | 0 |
| 63 06 000 207 | [NOVO] |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| **63 07 000 000** | [NOVO] | **Data final de utilização prolongada** |  | 0 | 0 | 1 x | 0 | 0 |
| 63 07 000 207 | [NOVO] |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| **63 08 000 000** | [NOVO] | **Motivo de anulação** |  | 0 | 0 | 1 x | 0 | 0 |
| 63 08 000 008 | [NOVO] |  |  | Código | n2 | 1 x | S | Os códigos disponíveis estão enumerados em CL-6308 |
| **63 09 000 000** | [NOVO] | **Número de registo do pedido** |  | 0 | 0 | 1 x | 0 | A estrutura é definida no título III (DEF-3106) |
| 63 09 000 020 | [NOVO] |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 63 09 000 205 | [NOVO] |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 63 09 000 001 | [NOVO] |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| **63 10 000 000** | [NOVO] | **Língua** |  | 0 | 0 | 1 x | 0 | 0 |
| 63 10 000 228 | [NOVO] |  |  | Código da língua | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 4. |
| **44 01 000 000** | IV/1 | **Estatuto jurídico do requerente** |  | 0 | 0 | 1 x | 0 | 0 |
| 44 01 000 244 | IV/1 |  |  | Texto livre | an..50 | 1 x | N | 0 |
| **44 02 000 000** | IV/2 | **Data de constituição** |  | 0 | 0 | 1 x | 0 | 0 |
| 44 02 000 207 | IV/2 |  |  | Data | n8 | 1 x | N | O formato é definido como «aaaammdd», em que «aaaa» indica o ano, «mm» o mês e «dd» o dia. |
| **44 03 000 000** | IV/3 | **Função(ões) do requerente na cadeia de abastecimento internacional** |  | 0 | 0 | 99 x | 0 | 0 |
| 44 03 000 008 | IV/3 |  |  | Código | an..3 | 1 x | S | Os códigos disponíveis estão enumerados em CL-4403 |
| 44 03 000 009 | IV/3 |  |  | Texto | an..100 | 1 x | N | 0 |
| **44 04 000 000** | IV/4 | **Estados-Membros onde se realizam as atividades de âmbito aduaneiro** |  | 0 | 0 | 99 x | 0 | 0 |
| 44 04 010 000 | IV/4 |  | Endereço |  | 0 | 1 x | 0 | 0 |
| 44 04 010 020 | IV/4 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 44 04 010 019 | IV/4 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 44 04 010 021 | IV/4 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 44 04 010 022 | IV/4 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 44 04 020 000 | IV/4 |  | Tipo de instalação | 0 | 0 | 1 x |  | 0 |
| 44 04 020 244 | IV/4 |  |  | Texto livre | an..70 | 1 x | N | 0 |
| **44 05 000 000** | IV/5 | **Informações relativas à passagem de fronteira** | 0 | 0 | 0 | 99 x | 0 | 0 |
| 44 05 000 301 | IV/5 |  |  | Código da estância aduaneira | an8 | 1 x | N | A estrutura dos códigos é definida no título III (DEF-3107) |
| **44 06 000 000** | IV/6 | **Simplificações e facilitações já concedidas, certificados de segurança e proteção** |  | 0 | 0 | 99 x | 0 | 0 |
| 44 06 000 278 | IV/6 |  |  | Tipo de simplificação/facilitação | an..70 | 1 x | N | 0 |
| 44 06 000 279 | IV/6 |  |  | Número de identificação do certificado | an..35 | 1 x | N | 0 |
| 44 06 000 020 | IV/6 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 44 06 000 280 | IV/6 |  |  | Código do regime aduaneiro | an..5 | 1 x | N | Os códigos previstos no anexo B no que se refere ao E.D. 11 09 001 000 (Regime solicitado) devem ser utilizados para a indicação do tipo de regime aduaneiro. |
| **44 07 000 000** | IV/7 | **Consentimento para a troca de informações** |  | 0 | 0 | 1 x | 0 | 0 |
| 44 07 000 213 | IV/7 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 44 07 000 281 | IV/7 |  |  | Nome transliterado | an..70 | 1 x | N | 0 |
| 44 07 000 283 | IV/7 |  |  | Rua e número transliterados | an..70 | 1 x | N | 0 |
| 44 07 000 284 | IV/7 |  |  | Código postal transliterado | an..17 | 1 x | N | 0 |
| 44 07 000 285 | IV/7 |  |  | Localidade transliterada | an..35 | 1 x | N | 0 |
| 44 07 000 286 | IV/7 |  |  | Correio eletrónico | an..70 | 1 x | N | 0 |
| 44 07 000 020 | IV/7 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| **44 08 000 000** | IV/8 | **Estabelecimento comercial permanente (ECP)** |  | 0 | 0 | 99 x | 0 | 0 |
| 44 08 000 016 | IV/8 |  |  | Nome | an..70 | 1 x | N | 0 |
| 44 08 000 019 | IV/8 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 44 08 000 020 | IV/8 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 44 08 000 021 | IV/8 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 44 08 000 022 | IV/8 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 44 08 000 230 | IV/8 |  |  | Número de identificação para efeitos de IVA | an..17 | 1 x | N | 0 |
| **44 09 000 000** | IV/9 | **Escritório(s) onde a documentação aduaneira é conservada e se encontra acessível** |  | 0 | 0 | 99 x | 0 | 0 |
| 44 09 000 016 | IV/9 |  |  | Nome | an..70 | 1 x | N | 0 |
| 44 09 000 019 | IV/9 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 44 09 000 020 | IV/9 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 44 09 000 021 | IV/9 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 44 09 000 022 | IV/9 |  |  | Localidade | an..35 | 1 x | N | 0 |
| **44 10 000 000** | IV/10 | **Local onde a informação sobre as suas atividades gerais de gestão logística na União é conservada e se encontra acessível** |  | 0 | 0 | 1 x | 0 | 0 |
| 44 10 000 016 | IV/10 |  |  | Nome | an..70 | 1 x | N | 0 |
| 44 10 000 019 | IV/10 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 44 10 000 020 | IV/10 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 44 10 000 021 | IV/10 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 44 10 000 022 | IV/10 |  |  | Localidade | an..35 | 1 x | N | 0 |
| **44 11 000 000** | IV/11 | **Atividades comerciais** |  | 0 | 0 | 99 x | 0 | 0 |
| 44 11 000 287 | IV/11 |  |  | Código NACE | an..4 | 1 x | N | 0 |
| 44 11 010 000 | IV/11 |  | Descrição | 0 | 0 | 1 x | 0 | 0 |
| 44 11 010 009 | IV/11 |  |  | Texto | an..512 | 1 x | N | 0 |
| **44 12 000 000** | NOVO | **Código de dimensão do requerente** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 44 12 000 288 | NOVO |  |  | Código de dimensão | an..3 | 1 x | S | Os códigos disponíveis estão enumerados no título III, CL-4412 |
| **44 13 000 000** | NOVO | **Endereço para correspondência** |  | 0 | 0 | 1 x | 0 | 0 |
| 44 13 000 016 | NOVO |  |  | Nome | an..70 | 1 x | N | 0 |
| 44 13 000 019 | NOVO |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 44 13 000 020 | NOVO |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 44 13 000 021 | NOVO |  |  | Código postal | an..17 | 1 x | N | 0 |
| 44 13 000 022 | NOVO |  |  | Localidade | an..35 | 1 x | N | 0 |
| **44 14 000 000** | NOVO | **Número de referência do pedido** |  | 0 | 0 | 1 x | 0 | 0 |
| 44 14 000 020 | NOVO |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 44 14 000 205 | NOVO |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 44 14 000 001 | NOVO |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| **45 01 000 000** | V/1 | **Objeto e natureza da simplificação** |  | 0 | 0 | 1 x | 0 | 0 |
| 45 01 000 009 | V/1 |  |  | Texto | an..512 | 1 x | N | 0 |
| **46 01 000 000** | VI/5 | **Montante de referência total** |  | 0 | 0 | 1 x | 0 | 0 |
| 46 01 000 295 | VI/5 |  |  | Valor do montante | n..16,2 | 1 x | N | 0 |
| 46 01 000 296 | VI/5 |  |  | Moeda do montante | a3 | 1 x | N | Título I, secção 1, n.º 10, ponto 1. |
| 46 01 000 297 | VI/5 |  |  | Descrição do montante | an..512 | 1 x | N | 0 |
| **46 02 000 000** | [NOVO] | **Montante de referência por regime aduaneiro** |  | 0 | 0 | 99 x | 0 | 0 |
| 46 02 000 257 | [NOVO] |  |  | Código de regime | an2 | 1 x | S | Os códigos disponíveis estão enumerados no título III, CL-4602-1 |
| 46 02 010 000 | [NOVO] |  | Número de referência do pedido ou da decisão | 0 | 0 | 99 x | 0 | 0 |
| 46 02 011 000 | [NOVO] |  | Número de referência da decisão |  | 0 | 1 x |  | 0 |
| 46 02 011 020 | [NOVO] |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 46 02 011 205 | [NOVO] |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 46 02 011 001 | [NOVO] |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| 46 02 012 000 | [NOVO] |  | Número de referência do pedido | 0 | 0 | 1 x |  | 0 |
| 46 02 012 020 | [NOVO] |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 46 02 012 205 | [NOVO] |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 46 02 012 001 | [NOVO] |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| 46 02 020 000 | VI/1 |  | Montante dos direitos e outros encargos | 0 | 0 | 1 x | 0 | 0 |
| 46 02 020 295 | VI/1 |  |  | Valor do montante | n..16,2 | 1 x | N | 0 |
| 46 02 020 296 | VI/1 |  |  | Moeda do montante | a3 | 1 x | N | Título I, secção 1, n.º 10, ponto 1. |
| 46 02 030 000 | VI/2 |  | Período médio entre a sujeição ao regime e o apuramento do regime | 0 | 0 | 1 x |  | 0 |
| 46 02 030 289 | VI/2 |  |  | Tipo de período médio | n2 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-4602-2 |
| 46 02 030 290 | VI/2 |  |  | Número de período médio | n..7 | 1 x | N | 0 |
| 46 02 040 000 | [NOVO] |  | Montante de referência correspondente à dívida aduaneira existente para o regime aduaneiro em causa | 0 | 0 | 1 x | 0 | 0 |
| 46 02 040 295 | [NOVO] |  |  | Valor do montante | n..16,2 | 1 x | N | 0 |
| 46 02 040 296 | [NOVO] |  |  | Moeda do montante | a3 | 1 x | N | Título I, secção 1, n.º 10, ponto 1. |
| 46 02 040 297 | [NOVO] |  |  | Descrição do montante | an..512 | 1 x | N | 0 |
| 46 02 050 000 | [NOVO] |  | Montante de referência correspondente à dívida aduaneira potencial para o regime aduaneiro em causa | 0 | 0 | 1 x | 0 | 0 |
| 46 02 050 295 | [NOVO] |  |  | Valor do montante | n..16,2 | 1 x | N | 0 |
| 46 02 050 296 | [NOVO] |  |  | Moeda do montante | a3 | 1 x | N | Título I, secção 1, n.º 10, ponto 1. |
| 46 02 050 297 | [NOVO] |  |  | Descrição do montante | an..512 | 1 x | N | 0 |
| 46 02 060 000 | [NOVO] |  | Montante de referência correspondente ao regime aduaneiro em causa por Estado-Membro | 0 | 0 | 99 x | 0 | 0 |
| 46 02 060 298 | [NOVO] |  |  | EM | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 46 02 061 000 | [NOVO] |  | Montante de referência correspondente à dívida aduaneira existente para o regime aduaneiro em causa por Estado-Membro | 0 | 0 | 1 x | 0 | 0 |
| 46 02 061 295 | [NOVO] |  |  | Valor do montante | n..16,2 | 1 x | N | 0 |
| 46 02 061 296 | [NOVO] |  |  | Moeda do montante | a3 | 1 x | N | Título I, secção 1, n.º 10, ponto 1. |
| 46 02 061 297 | [NOVO] |  |  | Descrição do montante | an..512 | 1 x | N | 0 |
| 46 02 062 000 | [NOVO] |  | Montante de referência correspondente à dívida aduaneira potencial para o regime aduaneiro em causa | 0 | 0 | 1 x | 0 | 0 |
| 46 02 062 295 | [NOVO] |  |  | Valor do montante | n..16,2 | 1 x | N | 0 |
| 46 02 062 296 | [NOVO] |  |  | Moeda do montante | a3 | 1 x | N | Título I, secção 1, n.º 10, ponto 1. |
| 46 02 062 297 | [NOVO] |  |  | Descrição do montante | an..512 | 1 x | N | 0 |
| **46 03 000 000** | VI/6 | **Prazo de pagamento** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 46 03 000 299 | VI/6 |  |  | Código do prazo | n1 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-4603 |
| **46 04 000 000** | VI/3 | **Nível de garantia** |  | 0 | 0 | 99 x | 0 | 0 |
| 46 04 000 291 | VI/3 |  |  | Código de nível de garantia | a2 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-4604 |
| 46 04 000 244 | VI/3 |  |  | Texto livre | an..512 | 1 x | N | 0 |
| **46 05 000 000** | VI/4 | **Forma da garantia** |  | 0 | 0 | 99 x | 0 | 0 |
| 46 05 010 000 | VI/4 |  | Formulário de garantia |  | 0 | 1 x | 0 | 0 |
| 46 05 010 292 | VI/4 |  |  | Formulário de garantia | n..2 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-4605 |
| 46 05 020 000 | VI/4 |  | Entidade garante | 0 | 0 | 99 x | 0 | 0 |
| 46 05 020 016 | VI/4 |  |  | Nome | an..70 | 1 x | N | 0 |
| 46 05 020 019 | VI/4 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 46 05 020 020 | VI/4 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 46 05 020 021 | VI/4 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 46 05 020 022 | VI/4 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 46 05 030 000 | VI/4 |  | Descrição em texto livre | 0 | 0 | 1 x |  | 0 |
| 46 05 030 244 | VI/4 |  |  | Texto livre | an..512 | 1 x | N | 0 |
| **46 06 000 000** | [NOVO] | **Montante a garantir** | 0 | 0 | 0 | 1 x |  | 0 |
| 46 06 000 295 | [NOVO] |  |  | Valor do montante | n..16,2 | 1 x | N | 0 |
| 46 06 000 296 | [NOVO] |  |  | Moeda do montante | a3 | 1 x | N | Título I, secção 1, n.º 10, ponto 1. |
| **47 01 000 000** | VII/1 | **Tipo de diferimento do pagamento** |  | 0 | 0 | 999 x | 0 | 0 |
| 47 01 000 002 | VII/1 |  |  | Tipo | n1 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-4701 |
| **47 02 000 000** | NOVO | **Período de globalização** |  | 0 | 0 | 99 x | 0 | 0 |
| 47 02 000 298 | NOVO |  |  | EM | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 47 02 000 002 | NOVO |  |  | Tipo | n1 | 1 x | S | Os códigos disponíveis constam do título III, lista de códigos CL-4702 |
| 47 02 000 009 | NOVO |  |  | Texto | an..512 | 1 x | N | 0 |
| **48 01 000 000** | VIII/1 | **Título de cobrança** |  | 0 | 0 | 999 x | 0 | 0 |
| 48 01 000 300 | VIII/1 |  |  | Título | an..35 | 1 x | N | 0 |
| **48 02 000 000** | VIII/2 | **Estância aduaneira onde a dívida aduaneira foi notificada** |  | 0 | 0 | 1 x | 0 | 0 |
| 48 02 000 301 | VIII/2 |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **48 03 000 000** | VIII/3 | **Estância aduaneira responsável pelo local onde as mercadorias se encontram** |  | 0 | 0 | 1 x | 0 | 0 |
| 48 03 000 301 | VIII/3 |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **48 04 000 000** | VIII/4 | **Observações da estância aduaneira responsável pelo local onde as mercadorias se encontram** |  | 0 | 0 | 1 x | 0 | 0 |
| 48 04 000 009 | VIII/4 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **48 05 000 000** | VIII/5 | **Regime aduaneiro (pedido de cumprimento prévio das formalidades)** |  | 0 | 0 | 1 x | 0 | 0 |
| 48 05 000 257 | VIII/5 |  |  | Código de regime | an2 | 1 x | N | Os códigos previstos no anexo A no que se refere ao E.D. 37 02 000 257 (Tipo de regimes aduaneiros — código de regime) devem ser utilizados para a indicação do tipo de regime aduaneiro. |
| 48 05 000 213 | VIII/5 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para «sim»; «0» para «não») para indicar se é solicitado o cumprimento prévio das formalidades |
| 48 05 010 000 | VIII/5 |  | Número de referência da decisão | 0 | 0 | 1 x |  | 0 |
| 48 05 010 020 | VIII/5 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 48 05 010 205 | VIII/5 |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 48 05 010 001 | VIII/5 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| **48 06 000 000** | VIII/6 | **Valor aduaneiro** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 48 06 000 012 | VIII/6 |  |  | Moeda | a3 | 1 x | N | Título I, secção 1, n.º 10, ponto 1. |
| 48 06 000 014 | VIII/6 |  |  | Montante | n..16,2 | 1 x | N | 0 |
| **48 07 000 000** | VIII/7 | **Montante dos direitos de importação ou de exportação a reembolsar ou a dispensar do pagamento** |  | 0 | 0 | 1 x | 0 | 0 |
| 48 07 000 012 | VIII/7 |  |  | Moeda | a3 | 1 x | N | Título I, secção 1, n.º 10, ponto 1. |
| 48 07 000 014 | VIII/7 |  |  | Montante | n..16,2 | 1 x | N | 0 |
| **48 08 000 000** | VIII/8 | **Tipo de direitos de importação ou de exportação** |  | 0 | 0 | 99 x | 0 | 0 |
| 48 08 000 302 | VIII/8 |  |  | Códigos da União | a1+n2 | 1 x | S | Devem ser utilizados os códigos previstos no anexo B no que se refere ao E.D. 14 03 039 000 Tipo de imposição. |
| 48 08 000 303 | VIII/8 |  |  | Códigos nacionais | n1+an2 | 1 x | N | 0 |
| **48 09 000 000** | VIII/9 | **Base jurídica** |  | 0 | 0 | 1 x | 0 | 0 |
| 48 09 000 304 | VIII/9 |  |  | Código da base jurídica | a1 | 1 x | S | Os códigos disponíveis constam da lista de códigos CL-4809 |
| **48 10 000 000** | VIII/10 | **Utilização ou destino das mercadorias** |  | 0 | 0 | 1 x | 0 | 0 |
| 48 10 000 009 | VIII/10 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **48 11 000 000** | VIII/11 | **Prazo de cumprimento das formalidades** |  | 0 | 0 | 99 x | 0 | 0 |
| 48 11 000 305 | VIII/11 |  |  | Número de dias | n..3 | 1 x | N | 0 |
| **48 12 000 000** | VIII/12 | **Declaração da autoridade aduaneira decisória** |  | 0 | 0 | 1 x | 0 | 0 |
| 48 12 000 009 | VIII/12 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **48 13 000 000** | VIII/13 | **Descrição das razões do reembolso ou da dispensa de pagamento** |  | 0 | 0 | 1 x | 0 | 0 |
| 48 13 000 009 | VIII/13 |  |  | Texto | an..9999 | 1 x | N | 0 |
| **48 14 000 000** | VIII/14 | **Dados do banco e da conta bancária** |  | 0 | 0 | 1 x | 0 | 0 |
| 48 14 000 009 | VIII/14 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **49 01 000 000** | IX/1 | **Circulação de mercadorias** |  | 0 | 0 | 999 x | 0 | 0 |
| 49 01 000 306 | IX/1 |  |  | Código da base jurídica | an1 | 1 x | S | Os códigos disponíveis constam da lista de códigos CL-4901 |
| 49 01 000 229 | IX/1 |  |  | Número EORI | an..17 | 1 x | N | 0 |
| 49 01 000 020 | IX/1 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 49 01 000 240 | IX/1 |  |  | Código de tipo de localização | a1 | 1 x | N | 0 |
| 49 01 000 046 | IX/1 |  |  | Qualificador de identificação | a1 | 1 x | N | Os códigos disponíveis constam da lista de códigos CL-3405 |
| 49 01 010 000 | IX/1 |  | Código de identificação | 0 | 0 | 1 x |  | 0 |
| 49 01 010 242 | IX/1 |  |  | Identificação da localização | an..35 | 1 x | N | 0 |
| 49 01 010 053 | IX/1 |  |  | Identificador adicional | n..3 | 1 x | N | 0 |
| 49 01 020 000 | IX/1 |  | Endereço | 0 | 0 | 1 x |  | 0 |
| 49 01 020 016 | IX/1 |  |  | Nome | an..70 | 1 x | N | 0 |
| 49 01 020 019 | IX/1 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 49 01 020 020 | IX/1 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 49 01 020 021 | IX/1 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 49 01 020 022 | IX/1 |  |  | Localidade | an..35 | 1 x | N | 0 |
| **50 01 000 000** | X/1 | **Estado(s)-Membro(s) envolvido(s) no serviço de linha regular** | 0 | 0 | 0 | 99 x | 0 | 0 |
| 50 01 000 307 | X/1 |  |  | Qualificador | n1 | 1 x | S | Os códigos disponíveis constam da lista de códigos CL-5001 |
| 50 01 000 020 | X/1 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| **50 02 000 000** | X/2 | **Nome dos navios** |  | 0 | 0 | 1 x | 0 | 0 |
| 50 02 000 308 | X/2 |  |  | Nome do navio | an..35 | 1 x | N | 0 |
| 50 02 000 309 | X/2 |  |  | Número OMI do navio | OMI+n7 | 1 x | N | 0 |
| **50 03 000 000** | X/3 | **Portos de escala** |  | 0 | 0 | 99 x | 0 | 0 |
| 50 03 000 301 | X/3 |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **50 04 000 000** | X/4 | **Empresa** |  | 0 | 0 | 1 x | 0 | 0 |
| 50 04 000 213 | X/4 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| **50 05 000 000** | NOVO | **Estância aduaneira do porto** |  | 0 | 0 | 99 x | 0 | 0 |
| 50 05 000 301 | NOVO |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **51 01 000 000** | XI/1 | **Estância(s) aduaneira(s) competente(s) para o registo da prova do estatuto aduaneiro de mercadorias UE** |  | 0 | 0 | 999 x | 0 | 0 |
| 51 01 000 301 | XI/1 |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **52 01 000 000** | XII/1 | **Prazo para a apresentação de uma declaração complementar** |  | 0 | 0 | 1 x | 0 | 0 |
| 52 01 000 305 | XII/1 |  |  | Número de dias | n..3 | 1 x | N | 0 |
| **52 02 000 000** | XII/2 | **Subcontratante** |  | 0 | 0 | 999 x | 0 | 0 |
| 52 02 000 016 | XII/2 |  |  | Nome | an..70 | 1 x | N | 0 |
| 52 02 000 019 | XII/2 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 52 02 000 020 | XII/2 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 52 02 000 021 | XII/2 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 52 02 000 022 | XII/2 |  |  | Localidade | an..35 | 1 x | N | 0 |
| **52 03 000 000** | XII/3 | **Identificação do subcontratante** |  | 0 | 0 | 999 x | 0 | 0 |
| 52 03 000 229 | XII/3 |  |  | Número EORI | an..17 | 1 x | N | 0 |
| **53 01 000 000** | XIII/1 | **Empresas envolvidas na autorização noutros Estados-Membros** |  | 0 | 0 | 999 x | 0 | 0 |
| 53 01 000 016 | XIII/1 |  |  | Nome | an..70 | 1 x | N | 0 |
| 53 01 000 019 | XIII/1 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 53 01 000 020 | XIII/1 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 53 01 000 021 | XIII/1 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 53 01 000 022 | XIII/1 |  |  | Localidade | an..35 | 1 x | N | 0 |
| **53 02 000 000** | XIII/2 | **Identificação das empresas envolvidas na autorização noutros Estados-Membros** |  | 0 | 0 | 999 x | 0 | 0 |
| 53 02 000 229 | XIII/2 |  |  | Número EORI | an..17 | 1 x | N | 0 |
| **53 03 000 000** | XIII/3 | **Estância(s) aduaneira(s) de apresentação** |  | 0 | 0 | 999 x | 0 | 0 |
| 53 03 000 301 | XIII/3 |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **53 04 000 000** | XIII/4 | **Identificação das autoridades competentes em matéria de IVA, de impostos especiais de consumo e de estatísticas** |  | 0 | 0 | 999 x | 0 | 0 |
| 53 04 000 016 | XIII/4 |  |  | Nome | an..70 | 1 x | N | 0 |
| 53 04 000 019 | XIII/4 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 53 04 000 020 | XIII/4 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 53 04 000 021 | XIII/4 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 53 04 000 022 | XIII/4 |  |  | Localidade | an..35 | 1 x | N | 0 |
| **53 05 000 000** | XIII/5 | **Método de pagamento do IVA** |  | 0 | 0 | 99 x | 0 | 0 |
| 53 05 000 310 | XIII/5 |  |  | Indicador de método | a1 | 1 x | S | Devem ser utilizados os códigos previstos no anexo B no que se refere ao E.D. 14 03 038 000 (Direitos e imposições —- Método de pagamento). |
| 53 05 000 298 | XIII/5 |  |  | EM | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| **53 06 000 000** | XIII/6 | **Representante fiscal** |  | 0 | 0 | 99 x | 0 | 0 |
| 53 06 000 016 | XIII/6 |  |  | Nome | an..70 | 1 x | N | 0 |
| 53 06 010 000 | XIII/6 |  | Identificação | 0 | 0 | 1 x | 0 | 0 |
| 53 06 010 230 | XIII/6 |  |  | Número de identificação para efeitos de IVA | an..17 | 1 x | N | 0 |
| 53 06 020 000 | XIII/6 |  | Endereço | 0 | 0 | 1 x | 0 | 0 |
| 53 06 020 019 | XIII/6 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 53 06 020 020 | XIII/6 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 53 06 020 021 | XIII/6 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 53 06 020 022 | XIII/6 |  |  | Localidade | an..35 | 1 x | N | 0 |
| **53 08 000 000** | XIII/8 | **Código do estatuto do representante fiscal** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 53 08 000 002 | XIII/8 |  |  | Tipo | n1 | 1 x (por representante) | N | Os códigos disponíveis constam da lista de códigos CL-5308 |
| **53 09 000 000** | XIII/9 | **Pessoa responsável pelas formalidades relativas aos impostos especiais de consumo** |  | 0 | 0 | 99 x | 0 | 0 |
| 53 09 000 016 | XIII/9 |  |  | Nome | an..70 | 1 x | N | 0 |
| 53 09 010 000 | XIII/9 |  | Dados | 0 | 0 | 1 x | 0 | 0 |
| 53 09 010 019 | XIII/9 |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 53 09 010 020 | XIII/9 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 53 09 010 021 | XIII/9 |  |  | Código postal | an..17 | 1 x | N | 0 |
| 53 09 010 022 | XIII/9 |  |  | Localidade | an..35 | 1 x | N | 0 |
| 53 09 020 000 | XIII/9 |  | Identificação | 0 | 0 | 1 x | 0 | 0 |
| 53 09 020 229 | XIII/9 |  |  | Número EORI | an..17 | 1 x | N | 0 |
| **54 01 000 000** | XIV/1 | **Dispensa da notificação de apresentação** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 54 01 000 213 | XIV/1 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 54 01 000 009 | XIV/1 |  |  | Texto | an..512 | 1 x | N | 0 |
| **54 02 000 000** | XIV/2 | **Dispensa da declaração prévia de saída** |  | 0 | 0 | 1 x | 0 | 0 |
| 54 02 000 009 | XIV/2 |  |  | Texto | an..512 | 1 x | N | 0 |
| **54 03 000 000** | XIV/3 | **Estância aduaneira responsável pelo local onde as mercadorias estão disponíveis para os controlos** |  | 0 | 0 | 9 999 x | 0 | 0 |
| 54 03 000 301 | XIV/3 |  |  | Código da estância aduaneira | an8 | 1 x | N | O identificador da estância aduaneira (Código da estância aduaneira) deve seguir a estrutura definida no título III (DEF-3107) |
| **54 04 000 000** | XIV/4 | **Prazo para apresentação dos dados da declaração aduaneira completa** |  | 0 | 0 | 1 x | 0 | 0 |
| 54 04 000 305 | XIV/4 |  |  | Número de dias | n..2 | 1 x | N | 0 |
| **55 01 000 000** | XV/1 | **Identificação das formalidades e controlos a delegar ao operador económico** |  | 0 | 0 | 1 x | 0 | 0 |
| 55 01 000 009 | XV/1 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **56 01 000 000** | XVI/1 | **Atividade económica** |  | 0 | 0 | 1 x | 0 | 0 |
| 56 01 000 002 | XVI/1 |  |  | Tipo | n1 | 1 x | S | Os códigos disponíveis constam da lista de códigos CL-5601 |
| **56 02 000 000** | XVI/2 | **Equipamento de pesagem** |  | 0 | 0 | 1 x | 0 | 0 |
| 56 02 000 009 | XVI/2 |  |  | Texto | an..512 | 1 x | N | 0 |
| **56 03 000 000** | XVI/3 | **Garantias adicionais** |  | 0 | 0 | 1 x | 0 | 0 |
| 56 03 000 009 | XVI/3 |  |  | Texto | an..512 | 1 x | N | 0 |
| **56 04 000 000** | XVI/4 | **Notificação prévia às autoridades aduaneiras** |  | 0 | 0 | 1 x | 0 | 0 |
| 56 04 000 009 | XVI/4 |  |  | Texto | an..512 | 1 x | N | 0 |
| **57 01 000 000** | XVII/1 | **Exportação antecipada (AA EX/IM)** |  | 0 | 0 | 1 x | 0 | 0 |
| 57 01 000 213 | XVII/1 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 57 01 000 311 | XVII/1 |  |  | Prazo | n..2 | 1 x | N | 0 |
| **57 02 000 000** | XVII/2 | **Introdução em livre prática utilizando a relação de apuramento** |  | 0 | 0 | 1 x | 0 | 0 |
| 57 02 000 213 | XVII/2 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| **58 01 000 000** | XVIII/1 | **Sistema de trocas comerciais padrão** |  | 0 | 0 | 1 x | 0 | 0 |
| 58 01 000 213 | XVIII/1 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 58 01 000 312 | XVIII/1 |  |  | Tipo de sistema de trocas comerciais padrão | n1 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-5801 |
| 58 01 000 009 | XVIII/1 |  |  | Texto | an..2560 | 1 x | N | 0 |
| **58 02 000 000** | XVIII/2 | **Produtos de substituição** |  | 0 | 0 | 9 999 x | 0 | 0 |
| 58 02 000 106 | XVIII/2 |  |  | Código das mercadorias | an8 | 1 x | N | Título I, secção 1, n.º 10, 6 e título I, secção 1, n.º 10, 7, combinados |
| 58 02 000 121 | XVIII/2 |  |  | Descrição | an..2560 | 1 x | N | 0 |
| 58 02 000 008 | XVIII/2 |  |  | Código | n1 | 1 x | S | Os códigos disponíveis estão enumerados na lista de códigos CL-5802 |
| 58 02 000 009 | [NOVO] |  |  | Texto | an..512 | 1 x | N |  |
| **58 03 000 000** | XVIII/3 | **Importação antecipada de produtos de substituição** |  | 0 | 0 | 1 x | 0 | 0 |
| 58 03 000 213 | XVIII/3 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 58 03 000 311 | XVIII/3 |  |  | Prazo | n..2 | 1 x | N | 0 |
| **58 04 000 000** | XVIII/4 | **Importação antecipada de produtos transformados (AP IM/EX)** |  | 0 | 0 | 1 x | 0 | 0 |
| 58 04 000 213 | XVIII/4 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 58 04 000 311 | XVIII/4 |  |  | Prazo | n..2 | 1 x | N | 0 |
| **59 01 000 000** | XIX/1 | **Levantamento temporário** |  | 0 | 0 | 1 x | 0 | 0 |
| 59 01 000 213 | XIX/1 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») |
| 59 01 000 009 | XIX/1 |  |  | Texto | an..512 | 1 x | N | 0 |
| **59 02 000 000** | XIX/2 | **Taxa de perdas** |  | 0 | 0 | 1 x | 0 | 0 |
| 59 02 000 009 | XIX/2 |  |  | Texto | an..512 | 1 x | N | 0 |
| **60 01 000 000** | XX/1 | **Medidas de identificação** |  | 0 | 0 | 1 x | 0 | 0 |
| 60 01 000 009 | XX/1 |  |  | Texto | an..512 | 1 x | N | 0 |
| 60 01 010 000 | XX/1 |  | Número de referência da decisão | 0 | 0 | 1 x | 0 | 0 |
| 60 01 010 020 | XX/1 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 60 01 010 205 | XX/1 |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 60 01 010 001 | XX/1 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| **60 02 000 000** | XX/2 | **Garantia global** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 60 02 000 213 | XX/2 |  |  | Indicador | n1 | 1 x | N | Introduzir 1 ou 0 («1» para “sim; «0» para «não») para indicar se é utilizada uma garantia global |
| 60 02 010 000 | XX/2 |  | Número de referência da decisão | 0 | 0 | 1 x | 0 | 0 |
| 60 02 010 020 | XX/2 |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 60 02 010 205 | XX/2 |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 60 02 010 001 | XX/2 |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| 60 02 020 000 | NOVO |  | Número de referência do pedido | 0 | 0 | 1 x |  | 0 |
| 60 02 020 020 | NOVO |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 60 02 020 205 | NOVO |  |  | Tipo de código da decisão | an..4 | 1 x | S | Tal como definido para o E.D. 31 01 000 002 (CL-3101) |
| 60 02 020 001 | NOVO |  |  | Número de referência | an..29 | 1 x | N | Número de referência único atribuído pela autoridade aduaneira de decisão |
| **61 01 000 000** | XXI/1 | **Tipo de selo** | 0 | 0 | 0 | 1 x | 0 | 0 |
| 61 01 000 009 | XXI/1 |  |  | Texto | an..512 | 1 x | N | 0 |
| **62 01 000 000** | NOVO | **Agente (de movimentação de carga) envolvido** |  | 0 | 0 | 999 x | 0 | 0 |
| 62 01 000 318 | NOVO |  |  | Nome do porto ou aeroporto | an..70 | 1 x | N | 0 |
| 62 01 000 319 | NOVO |  |  | Estância aduaneira envolvida | an8 | 1 x | N | O identificador da estância aduaneira (Estância aduaneira envolvida) deve seguir a estrutura definida no título III (DEF-3107) |
| 62 01 010 000 | NOVO |  | Agente de movimentação de carga | 0 | 0 | 1 x | 0 | 0 |
| 62 01 010 016 | NOVO |  |  | Nome | an..70 | 1 x | N | 0 |
| 62 01 010 134 | NOVO |  |  | Identificação | an..17 | 1 x | N | 0 |
| 62 01 020 000 | NOVO |  | Endereço do agente de movimentação de carga | 0 | 0 | 1 x | 0 | 0 |
| 62 01 020 019 | NOVO |  |  | Rua e número | an..70 | 1 x | N | 0 |
| 62 01 020 020 | NOVO |  |  | Código do país | a2 | 1 x | N | Título I, secção 1, n.º 10, ponto 2. |
| 62 01 020 021 | NOVO |  |  | Código postal | an..17 | 1 x | N | 0 |
| 62 01 020 022 | NOVO |  |  | Localidade | an..35 | 1 x | N | 0 |
