#### Formatos dos requisitos comuns em matéria de dados para pedidos e decisões

| Referência ao título constante do anexo A do Regulamento Delegado (UE) 2015/2446 | Número de ordem E.D. | Nome E.D. | Formato E.D. (Tipo/comprimento) | Cardinalidade | Lista de códigos constante do título II (S/N) | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| Título I | 1/1 | Tipo de código de pedido/decisão | an..4 | 1x | S |  |
| Título I | 1/2 | Assinatura/autenticação | an..256 | 1x | N |  |
| Título I | 1/3 | Tipo de pedido | *Código:* n1 + (se aplicável) *Número de referência da decisão:* — código do país: a2 + — tipo de código da decisão: an..4 + — número de referência: an..29 | 1x | S |  |
| Título I | 1/4 | Validade geográfica — União | *Código:* n1 + (se aplicável) *Código do país:* a2 | Código de validade: 1x Código do país: 99x | S | Tal como para o código do país, é utilizado o código definido no Regulamento (UE) n.º 1106/2012 da Comissão [(^1^)](http://publications.europa.eu/resource/cellar/a31154e8-3954-11eb-b27b-01aa75ed71a1.0019.02/DOC_1#E0025). |
| Título I | 1/5 | Validade geográfica — países de trânsito comum | *Código do país:* a2 | 99x | N | O código de cada país é constituído pelo código ISO alfa 2 países (ISO 3166). |
| Título I | 1/6 | Número de referência da decisão | *Código do país:* a2 + *Tipo de código da decisão:* an..4 + *Número de referência:.* an..29 | 1x | S | A estrutura é definida no título II. |
| Título I | 1/7 | Autoridade aduaneira de decisão | *Codificada:* an8 Ou *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 | 1x | N | A estrutura dos códigos é definida no título II. |
| Título I | 2/1 | Outros pedidos e decisões relativos às informações vinculativas detidos | *Casa correspondente:* n1 + *País do pedido:* a2 + *Local do pedido:* an..35 + *Data do pedido:* n8 + (aaaammdd) + *Número de referência da decisão:* a2 (código do país + an.. 4 (código do tipo de decisão) + an..29 (número de referência) + *Data de início da decisão:* n8 (aaaammdd) + *Código das mercadorias:* an..22 | *Casa correspondente:* 1x *Caso contrário:* 99x | N |  |
| Título I | 2/2 | Decisões relativas às informações vinculativas emitidas por outros detentores | *Casa correspondente:* n1 + *Número de referência da decisão:* a2 (código do país) + an..4 (tipo de código de decisão) + an..29 (número de referência) + *Data de início da decisão:* n8 (aaaammdd) + *Código das mercadorias:* an..22 | *Casa correspondente:* 1x *Caso contrário:* 99x | N |  |
| Título I | 2/3 | Processos judiciais ou administrativos pendentes ou já decididos | *Código do país:* a2 + *Nome do tribunal:* an..70 + *Endereço do tribunal:* *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 + *Referência a processos judiciais e/ou administrativos:* an..512 | 99x | N |  |
| Título I | 2/4 | Documentos juntos | [**►M1**](http://publications.europa.eu/resource/celex/32017R0989) *Número total de documentos:* n..3 + *Tipo de documento:* an..70 + *Identificador do documento:* an..35 + *Data do documento:* n8 (aaaammdd) | 1x 99x**◄** |  |  |
| Título I | 2/5 | Número de identificação da instalação de armazenamento | an..35 | 999x | N |  |
| Título I | 3/1 | Requerente/Titular da autorização ou decisão | *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 | 1x | N |  |
| Título I | 3/2 | Requerente/Titular da identificação da autorização ou da decisão | an..17 | 1x | N |  |
| Título I | 3/3 | Representante | *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 | 1x | N |  |
| Título I | 3/4 | Identificação do representante | an..17 | 1x | N |  |
| Título I | 3/5 | Nome e dados de contacto da pessoa responsável pelos assuntos aduaneiros | *Nome:* an..70 + *Número de telefone:* an..50 + *Número de fax:* an..50 + *Endereço eletrónico:* an..50 + | 1x | N |  |
| Título I | 3/6 | Pessoa de contacto responsável pelo pedido | *Nome:* an..70 + *Número de telefone:* an..50 + *Número de fax:* an..50 + *Endereço eletrónico:* an..50 + | 1x | N |  |
| Título I | 3/7 | Pessoa responsável pela empresa requerente ou que controle a sua gestão | *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 + *N.º de identificação nacional:* an..35 + *Data de nascimento:* n8 (aaaammdd) | 99x | N |  |
| Título I | 3/8 | Proprietário das mercadorias | *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 | 99x | N |  |
| Título I | 4/1 | Local | n.a. |  | N | Elemento de dados utilizado apenas para pedidos e decisões em suporte papel. |
| Título I | 4/2 | Data | n8 (aaaammdd) | 1x | N |  |
| Título I | 4/3 | Local onde se encontra ou está acessível a contabilidade principal para fins aduaneiros | *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 OU *UN/LOCODE:* an..17 | 1x | N | Se o UN/LOCODE for utilizado para definir a localização em causa, a estrutura deve respeitar a descrição prevista na Recomendação n.º 16 da UNECE sobre o Código — UN/LOCODE para portos e outros locais. |
| Título I | 4/4 | Local de arquivo de registos | *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 OU *UN/LOCODE:* an..17 | 99x | N | Se o UN/LOCODE for utilizado para definir a localização em causa, a estrutura deve respeitar a descrição prevista na Recomendação n.º 16 da UNECE sobre o Código — UN/LOCODE para portos e outros locais. |
| Título I | 4/5 | Primeiro local de utilização ou de tratamento | *País:* a2 + *Tipo de código de local:* a1 + *Qualificador de identificação:* a1 + Codificado: *Identificação da localização:* an..35 + *Identificador suplementar:* n..3 OU Descrição em texto livre: *Rua e número:* an..70 + *Código postal:* an..9 + *Localidade:* an..35 | 1x | N | A estrutura e os códigos definidos no anexo B para E.D. 5/23 Localização das mercadorias devem ser utilizados para a indicação da localização. |
| Título I | 4/6 | Data [solicitada] de início da decisão | n8 (aaaammdd) OU *Texto livre:* an..512 | 1x | N |  |
| Título I | 4/7 | Data de caducidade da decisão | n8 (aaaammdd) | 1x | N |  |
| Título I | 4/8 | Localização das mercadorias | *País:* a2 + *Tipo de código de local:* a1 + *Qualificador de identificação:* a1 + Codificado: *Identificação da localização:* an..35 + *Identificador suplementar:* n..3 OU Descrição em texto livre: *Nome:* an..70 + *Rua e número:* an..70 + *Código postal:* an..9 + *Localidade:* an..35 | 9999x | N | A estrutura e os códigos definidos no anexo B para E.D. 5/23 Localização das mercadorias devem ser utilizados para a indicação da localização. |
| Título I | 4/9 | Local/ais de transformação ou de utilização | *País:* a2 + *Tipo de código de local:* a1 + *Qualificador de identificação:* a1 + Codificado: *Identificação da localização:* an..35 + *Identificador suplementar:* n..3 OU Descrição em texto livre: *Nome:* an..70 + *Rua e número:* an..70 + *Código postal:* an..9 + *Localidade:* an..35 | 999x | N | A estrutura e os códigos definidos no anexo B para E.D. 5/23 Localização das mercadorias devem ser utilizados para a indicação da localização. |
| Título I | 4/10 | Estância(s) aduaneira(s) de entrada | an8 | 999x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título I | 4/11 | Estância(s) aduaneira(s) de saída | an8 | 999x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título I | 4/12 | Estância aduaneira de garantia | an8 | 1x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título I | 4/13 | Estância aduaneira de controlo | an8 | 1x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título I | 4/14 | Estância(s) aduaneira(s) de destino | an8 | 999x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título I | 4/15 | Estância(s) aduaneira(s) de partida | an8 | 999x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título I | 4/16 | Prazo | n..4 | 1x | N |  |
| Título I | 4/17 | Prazo de apuramento | *Prazo:* n..2 + *Casa correspondente: n*1 + *Texto livre:* an..512 | 1x | N |  |
| Título I | 4/18 | Relação de apuramento | *Casa correspondente: n*1 + *Prazo:* n2 + *Texto livre:* an..512 | 1x | N |  |
| Título I | 5/1 | Código das mercadorias | *1ª subcasa (código da Nomenclatura Combinada):* an.. 8 + *2ª subcasa (subposição TARIC):* an 2 + *3ª subcasa (código(s) adicional/ais TARIC):* an4 + *4ª subcasa (código(s) adicional/ais nacional/ais):* an.. 4 | 999x No que respeita às decisões relativas às informações vinculativas: 1x | N |  |
| Título I | 5/2 | Designação das mercadorias | *Texto livre:* an..512 No que diz respeito ao pedido e à decisão relativa às informações pautais vinculativas, o formato deve ser o an.. 2560 | 999x No que respeita às decisões relativas às informações vinculativas: 1x | N |  |
| Título I | 5/3 | Quantidade de mercadorias | *Unidade de medida:* an..4 + *Quantidade:* n.. 16,6 | [**►M1**](http://publications.europa.eu/resource/celex/32017R0989) 999x No que respeita às decisões relativas às informações vinculativas: 1x**◄** | N |  |
| Título I | 5/4 | Valor das mercadorias | *Moeda:* a3 + *Montante:* n..16,2 | 999x | N | Devem ser utilizados para a moeda em questão os códigos de divisas ISO-alfa-3 (ISO 4217). |
| Título I | 5/5 | Taxa de rendimento | *Texto livre:* an..512 | 999x | N |  |
| Título I | 5/6 | Mercadorias equivalentes | *Código das mercadorias*: an8 + *Casa correspondente:* n1 + *Código:* n1 + *Qualidade comercial e características técnicas das mercadorias*: an..512 | 999x | N | Podem ser utilizados os códigos previstos para o E.D. 5/8 Identificação das mercadorias constante do título II. |
| Título I | 5/7 | Produtos transformados | *Código das mercadorias*: an8 + *Designação das mercadorias*: an..512 | 999x | N |  |
| Título I | 5/8 | Identificação das mercadorias | *Código:* n1 + *Texto livre:* an..512 | 999x | S |  |
| Título I | 5/9 | Categorias ou movimentos de mercadorias excluídos | an6 | 999x | N |  |
| Título I | 6/1 | Proibições e restrições | *Texto livre:* an..512 | 1x | N |  |
| Título I | 6/2 | Condições económicas | n..2 + *Texto livre:* an..512 | 999x | S |  |
| Título I | 6/3 | Observações gerais | *Texto livre:* an..512 | 1x | N |  |
| Título I | 7/1 | Tipo de operação | *Casa correspondente:* n1 + *Tipo de regime especial:* a..70 | 99x | N |  |
| Título I | 7/2 | Tipo de regimes aduaneiros | *Código de regime:* an2 + *N.º de referência da decisão (Código do país:* a2 + tipo de código da decisão: an..4 + *N.º de referência*: an..29) | 99x | N | Os códigos previstos no anexo B no que se refere a E.D. 1/10 Regime devem ser utilizados para a indicação do tipo de regime aduaneiro. Quando a autorização se destina a ser utilizada no contexto do regime de trânsito, deve ser utilizado o código «80». Quando a autorização se destina a ser utilizada para operação de um armazém de depósito temporário, deve ser utilizado o código «XX». [**►M1**](http://publications.europa.eu/resource/celex/32017R0989) Quando a autorização se destina a ser utilizada para operação de entrepostos aduaneiros, devem ser utilizados os seguintes códigos: — código «XR» para um entreposto aduaneiro público de tipo I, — código «XS» para um entreposto aduaneiro público de tipo II, — código «XU» para um entreposto aduaneiro privado.**◄** |
| Título I | 7/3 | Tipo de declaração | *Tipo de declaração:* n1 + *N.º de referência da decisão (Código do país:* a2 + t*ipo de código da decisão:* an..4 + *N.º de referência*: an..29) | 9x | S |  |
| Título I | 7/4 | Número de operações | n..7 | 1x | N |  |
| Título I | 7/5 | Pormenores das atividades previstas | *Texto livre:* an..512 | 1x | N |  |
| Título I | 8/1 | Tipo de contabilidade principal para fins aduaneiros | *Texto livre:* an..512 | 1x | N |  |
| Título I | 8/2 | Tipo de registos | *Texto livre:* an..512 | 99x | N |  |
| Título I | 8/3 | Acesso aos dados | *Texto livre:* an..512 | 1x | N |  |
| Título I | 8/4 | Amostras, etc. | *Casa correspondente: n1* | 1x | N |  |
| Título I | 8/5 | Informações adicionais | *Texto livre:* an..512 | 1x | N |  |
| Título I | 8/6 | Garantia | *Casa correspondente: n1 +* *NRG*: an..24 | 1x | S |  |
| Título I | 8/7 | Montante de garantia | *Moeda:* a3 + *Montante*: n..16,2 | 1x | N | Devem ser utilizados para a moeda em questão os códigos de divisas ISO-alfa-3 (ISO 4217). |
| Título I | 8/8 | Transferência de direitos e obrigações | *Casa correspondente:* n1 + *Texto livre:* an..512 | 1x | N |  |
| Título I | 8/9 | Palavras-chave | *Texto livre:* an..70 | 99x | N |  |
| Título I | 8/10 | Pormenores sobre as instalações de armazenamento | *Texto livre:* an..512 | 999x | N |  |
| Título I | 8/11 | Armazenagem de [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) mercadorias UE**◄** | *Casa correspondente:* n1 + *Texto livre:* an..512 | 1x | N |  |
| Título I | 8/12 | Autorização de publicação na lista de titulares de autorizações | *Casa correspondente:* n1 | 1x | N |  |
| Título I | 8/13 | Cálculo do montante dos direitos de importação em conformidade com o artigo 86.º, n.º 3, do Código | *Casa correspondente:* n1 | 1x | N |  |
| Título II | II/1 | Reemissão de uma decisão IPV | *Casa correspondente*: n1 + *Número de referência da decisão IPV:* a2 (código do país + an..4 (tipo de código da decisão) + an..29 (número de referência) + *Validade da decisão IPV:* n8 + (aaaammdd) + *Código das mercadorias:* an..22 | 1x | N |  |
| Título II | II/2 | Nomenclatura aduaneira | *Casa correspondente:* n1 + an..70 | 1x | N |  |
| Título II | II/3 | Denominação comercial e informações adicionais | *Texto livre:* an..2560 | 1x | N |  |
| Título II | II/4 | Justificação da classificação das mercadorias | *Texto livre:* an..2560 | 1x | N |  |
| Título II | II/5 | Material fornecido pelo requerente com base no qual foi emitida a decisão IPV | *Casa correspondente:* n1 | 99x | N |  |
| Título II | II/6 | Imagens | *Casa correspondente:* n1 | 1x | N |  |
| Título II | II/7 | Data do pedido | n8 (aaaammdd) | 1x | N |  |
| Título II | II/8 | Data final de utilização prolongada | n8 (aaaammdd) | 1x | N |  |
| Título II | II/9 | Motivo de anulação | n2 | 1x | S |  |
| Título II | II/10 | Número de registo do pedido | *Código do país:* a2 + *Tipo de código da decisão:* an..4 + *Número de referência:.* an..29 |  | N | A estrutura definida no título II para E.D. 1/6 Número de referência da decisão deverá ser utilizada. |
| Título III | III/1 | Base jurídica | n.a. |  | N |  |
| Título III | III/2 | Composição das mercadorias | n.a. |  | N |  |
| Título III | III/3 | Informações que permitam a determinação da origem | n.a. |  | N |  |
| Título III | III/4 | Indicar quais os dados que devem ser tratados como confidenciais | n.a. |  | N |  |
| Título III | III/5 | País de origem e quadro jurídico | n.a. |  | N |  |
| Título III | III/6 | Justificação da avaliação da origem | n.a. |  | N |  |
| Título III | III/7 | Preço à saída da fábrica | n.a. |  | N |  |
| Título III | III/8 | Matérias utilizadas, país de origem, código da Nomenclatura Combinada e valor | n.a. |  | N |  |
| Título III | III/9 | Descrição da transformação necessária para adquirir o caráter de produto originário | n.a. |  | N |  |
| Título III | III/10 | Língua | a2 |  | N | Devem ser utilizados para a língua os códigos ISO alfa 2 definidos na norma ISO — 639-1 de 2002. |
| Título IV | IV/1 | Estatuto jurídico do requerente | an.. 50 | 1x | N |  |
| Título IV | IV/2 | Data de constituição | n8 (aaaammdd) | 1x | N |  |
| Título IV | IV/3 | Função(ões) do requerente na cadeia de abastecimento internacional | *an..3* | 99x | S |  |
| Título IV | IV/4 | Estados-Membros onde se realizam as atividades de âmbito aduaneiro | *Pais:* a2 + *Rua e número:* an..70 + *Código postal:* an..9 + Localidade: an..35 + Tipo de instalação: an..70 (*texto livre)* | 99x | N |  |
| Título IV | IV/5 | Informações relativas à passagem de fronteira | an8 | 99x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título IV | IV/6 | [**►M3**](http://publications.europa.eu/resource/celex/32019R1394) Simplificações e facilitações já concedidas, certificados de segurança e proteção emitidos com base em convenções internacionais, numa norma internacional da Organização Internacional de Normalização ou numa norma europeia de um organismo de normalização europeu, ou certificados que concedam um estatuto equivalente ao de um AEO emitidos em países terceiros e reconhecidos num acordo**◄** | *Tipo de simplificação/facilitação* an.. 70 + *Número de identificação do certificado:* an.. 35 + *Código do país:* a2 + *Código do regime aduaneiro:* an2 | 99x | N | Os códigos previstos no anexo B no que se refere a E.D. 1/10 Regime devem ser utilizados para a indicação do tipo de regime aduaneiro. |
| Título IV | IV/7 | Autorização da troca de informação da autorização AEO de modo a assegurar o correto funcionamento dos sistemas previstos nos [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) acordos internacionais com países terceiros**◄** relacionados com o reconhecimento mútuo do estatuto de operador económico autorizado e das medidas relacionadas com a segurança. | *Casa correspondente:* n1 + *Nome transliterado:* an..70 + *Rua e número transliterados:* an..70 + *Código postal transliterado:* an..9 + *Cidade transliterada:* an..35 | 1x | N |  |
| Título IV | IV/8 | Estabelecimento comercial permanente (*Permanent Business Establishment* — PBE) | *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 + *Número de IVA:* an..17 | 99x | N |  |
| Título IV | IV/9 | [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) Escritório(s)**◄** onde a documentação aduaneira é conservada e se encontra acessível | *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 + | 99x | N |  |
| Título IV | IV/10 | Local onde se realizam as atividades gerais de logística | *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 + | 1x | N |  |
| Título IV | IV/11 | Atividades comerciais | an..4 | 99x | N | Devem ser utilizados os códigos estabelecidos no Regulamento (CE) n.º 1893/2006 do Parlamento Europeu e do Conselho [(^2^)](http://publications.europa.eu/resource/cellar/a31154e8-3954-11eb-b27b-01aa75ed71a1.0019.02/DOC_1#E0026). |
| Título V | V/1 | Objeto e natureza da simplificação | *Texto livre:* an..512 | 1x | N |  |
| Título VI | VI/1 | Montante dos direitos e outros encargos | *Moeda:* a3 + *Montante:* n..16,2 | 99x | N | Devem ser utilizados para a moeda em questão os códigos de divisas ISO-alfa-3 (ISO 4217). |
| Título VI | VI/2 | Período médio entre a sujeição das mercadorias ao regime e o apuramento do regime | *Texto livre:* an..35 | 99x | N |  |
| Título VI | VI/3 | Nível de garantia | *Código de nível de garantia:* a2 *Texto livre:* an..512 | 99x | S |  |
| Título VI | VI/4 | Forma da garantia | *Formulário de garantia:* n..2 + *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 + *Texto livre:* an..512 | 1x | S |  |
| Título VI | VI/5 | Montante de referência | *Moeda:* a3 + *Montante*: n..16,2 *Texto livre:* an..512 | 1x | N | Devem ser utilizados para a moeda em questão os códigos de divisas ISO-alfa-3 (ISO 4217). |
| Título VI | VI/6 | Prazo de pagamento | n1 | 1x | S |  |
| Título VII | VII/1 | Tipo de diferimento do pagamento | n1 | 1x | S |  |
| Título VIII | VIII/1 | Título de cobrança | an..35 | 999x | N |  |
| Título VIII | VIII/2 | Estância aduaneira onde a dívida aduaneira foi notificada | an8 | 1x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título VIII | VIII/3 | Estância aduaneira responsável pelo local onde as mercadorias se encontram | an8 | 1x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título VIII | VIII/4 | Observações da estância aduaneira responsável pelo local onde as mercadorias se encontram | *Texto livre:* an..512 | 1x | N |  |
| Título VIII | VIII/5 | Regime aduaneiro (pedido de conclusão antecipada das formalidades) | *Código de regime:* an2 + *Casa correspondente:* n1 + *N.º de referência da decisão (Código do país:* a2 + t*ipo de código da decisão:* an..4 + *N.º de referência*: an..29) | 1x | N | Devem ser utilizados os códigos previstos no anexo B no que se refere a E.D. 1/10 Regime. |
| Título VIII | VIII/6 | Valor aduaneiro | *Moeda:* a3 + *Montante:* n..16,2 | 1x | N | Devem ser utilizados para a moeda em questão os códigos de divisas ISO-alfa-3 (ISO 4217). |
| Título VIII | VIII/7 | Montante dos direitos de importação ou de exportação a reembolsar ou a dispensar do pagamento | *Moeda:* a3 + *Montante:* n..16,2 | 1x | N | Devem ser utilizados para a moeda em questão os códigos de divisas ISO-alfa-3 (ISO 4217). |
| Título VIII | VIII/8 | Tipo de direitos de importação ou de exportação | *Códigos da União:* a1+n2 *Códigos nacionais:*n1+an2 | 99x | N | Devem ser utilizados os códigos constantes do anexo B no que se refere a E.D. 4/3 Cálculo dos impostos — tipo de imposto. |
| Título VIII | VIII/9 | Base jurídica | a1 | 1x | S |  |
| Título VIII | VIII/10 | Utilização ou destino das mercadorias | *Texto livre:* an..512 | 1x | N |  |
| Título VIII | VIII/11 | Prazo de conclusão das formalidades | n..3 | 1x | N |  |
| Título VIII | VIII/12 | Declaração da autoridade aduaneira decisória | *Texto livre:* an..512 | 1x | N |  |
| Título VIII | VIII/13 | Descrição das razões do reembolso ou da dispensa de pagamento | *Texto livre:* an..512 | 1x | N |  |
| Título VIII | VIII/14 | Dados do banco e da conta bancária | *Texto livre:* an..512 | 1x | N |  |
| Título IX | IX/1 | Circulação de mercadorias | *Código da base jurídica:* an1 + *Número EORI:* an..17 + *País:* a2 + *Tipo de código de local:* a1 + *Qualificador de identificação:* a1 + Codificado: *Identificação da localização:* an..35 + *Identificador suplementar:* n..3 OU Descrição em texto livre: *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 | 999x | S | A estrutura e os códigos definidos no anexo B para E.D. 5/23 Localização das mercadorias devem ser utilizados para a indicação do endereço do armazém de depósito temporário. |
| Título X | X/1 | Estado(s)-Membro(s) afetado(s) pelo serviço de linha regular | *Qualificador:* n1 + *Código do país:* a2 | 99x | S | Devem ser utilizados os códigos definidos no Regulamento (UE) n.º 1106/2012. |
| Título X | X/2 | Nome dos navios | *Nome do navio:* an..35 + *Número OMI do navio:* OMI + n7 | 99x | N |  |
| Título X | X/3 | Portos de escala | an8 | 99x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título X | X/4 | Empresa | *Casa correspondente:* n1 | 1x | N |  |
| Título XI | XI/1 | Estância(s) aduaneira(s) competente(s) para o registo da prova do estatuto aduaneiro de [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) mercadorias UE**◄** | an8 | 999x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título XII | XII/1 | Prazo para a apresentação de uma declaração complementar | n..2 | 1x | N |  |
| Título XII | XII/2 | Subcontratante | *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 | 1x | N |  |
| Título XII | XII/3 | Identificação do subcontratante | an..17 | 1x | N |  |
| Título XIII | XIII/1 | Empresas envolvidas na autorização noutros Estados-Membros | *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 | 999x | N |  |
| Título XIII | XIII/2 | Empresas envolvidas na autorização na identificação de outros Estados-Membros | an..17 | 999x | N |  |
| Título XIII | XIII/3 | Estância(s) aduaneira(s) de apresentação | an8 | 999x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título XIII | XIII/4 | Identificação do IVA, dos impostos especiais de consumo e das autoridades estatísticas | *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 + | 999x | N |  |
| Título XIII | XIII/5 | Método de pagamento do IVA | a1 | 1x | N | Devem ser utilizados os códigos previstos no anexo B no que se refere a E.D. 4/8 Cálculo dos impostos — Método de pagamento. |
| Título XIII | XIII/6 | Representante fiscal | *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 + | 99x | N |  |
| Título XIII | XIII/7 | Identificação do representante fiscal | an..17 | 99x | N | Deve ser utilizado o número IVA |
| Título XIII | XIII/8 | Código do estatuto do representante fiscal | n1 | 1x (por representante) | S |  |
| Título XIII | XIII/9 | Pessoa responsável pelas formalidades relativas aos impostos especiais de consumo | *Nome:* an..70 + *Rua e número:* an..70 + *País:* a2 + *Código postal:* an..9 + *Localidade:* an..35 + | 99x | N |  |
| Título XIII | XIII/10 | Pessoa responsável pela identificação das formalidades relativas aos impostos especiais de consumo | an..17 | 99x | N |  |
| Título XIV | XIV/1 | Dispensa da notificação de apresentação | *Casa correspondente:* n1 + *Texto livre:* an..512 | 1x | N |  |
| Título XIV | XIV/2 | Dispensa da declaração prévia de saída | *Texto livre:* an..512 | 1x | N |  |
| Título XIV | XIV/3 | Estância aduaneira responsável pelo local onde as mercadorias são disponibilizadas para controlo | an8 | 1x | N | A estrutura dos códigos é definida no título II para E.D. 1/7 Autoridade aduaneira decisória. |
| Título XIV | XIV/4 | [**►M3**](http://publications.europa.eu/resource/celex/32019R1394) Prazo para a apresentação da declaração complementar**◄** | n..2 | 1x | N |  |
| Título XV | XV/1 | Identificação das formalidades e controlos a delegar junto do operador económico | *Texto livre:* an..512 | 1x | N |  |
| Título XVI | XVI/1 | Atividade económica | n1 | 1x | S |  |
| Título XVI | XVI/2 | Equipamento de pesagem | *Texto livre:* an..512 | 1x | N |  |
| Título XVI | XVI/3 | Garantias adicionais | *Texto livre:* an..512 | 1x | N |  |
| Título XVI | XVI/4 | Notificação prévia às autoridades aduaneiras | *Texto livre:* an..512 | 1x | N |  |
| Título XVII | XVII/1 | Exportação antecipada (AA EX/IM) | *Casa correspondente:* n1 + *Prazo:* n..2 | 1x | N |  |
| Título XVII | XVII/2 | Introdução em livre prática por utilização da relação de apuramento | *Casa correspondente:* n1 | 1x | N |  |
| Título XVIII | XVIII/1 | Sistema de trocas comerciais padrão | *Casa correspondente:* n1 + *Tipo de sistema de trocas comerciais padrão:* n1 + *Texto livre:* an..512 | 1x | S |  |
| Título XVIII | XVIII/2 | Produtos de substituição | *Código das mercadorias*: an..8 + *Descrição:* an..512 + *Código:* n1 | 999x | S |  |
| Título XVIII | XVIII/3 | Importação antecipada de produtos de substituição | *Casa correspondente:* n1 + *Prazo:* n..2 | 1x | N |  |
| Título XVIII | XVIII/4 | Importação antecipada de produtos transformados (AP IM/EX) | *Casa correspondente:* n1 + *Prazo:* n..2 | 1x | N |  |
| Título XIX | XIX/1 | Levantamento temporário | *Casa correspondente:* n1 + *Texto livre:* an..512 | 1x | N |  |
| Título XIX | XIX/2 | Taxa de perdas | *Texto livre:* an..512 | 1x | N |  |
| Título XX | XX/1 | Medidas de identificação | *Texto livre:* an..512 *Número de referência da decisão (Código do país* a2 + *Tipo de código da decisão:* an..4 + *Número de referência:* an..29) | 1x | N | A estrutura das autorizações para a utilização de selos especiais deve seguir a estrutura definida no título II em relação com E.D. 1/6 Número de referência da decisão. |
| Título XX | XX/2 | Garantia global | *Casa correspondente:* n1 + *Número de referência da decisão (Código do país* a2 + *Tipo de código da decisão:* an..4 + *Número de referência:* an..29) | 1x | N | A estrutura das autorizações para a prestação de uma garantia global ou de uma dispensa de garantia deve seguir a estrutura definida no título II em relação com E.D. 1/6 Número de referência da decisão. |
| Título XXI | XXI/1 | Tipo de selo | *Texto livre:* an..512 | 1x | N |  |
| (^1^) Regulamento (UE) n.º 1106/2012 da Comissão, de 27 de novembro de 2012, que dá execução ao Regulamento (CE) n.º 471/2009 do Parlamento Europeu e do Conselho relativo às estatísticas comunitárias do comércio externo com países terceiros, no que respeita à atualização da nomenclatura dos países e territórios (JO L 328 de 28.11.2012, p. 7). (^2^) Regulamento (CE) n.º 1893/2006 do Parlamento Europeu e do Conselho, de 20 de dezembro de 2006, que estabelece a nomenclatura estatística das atividades económicas NACE Revisão 2 e que altera o Regulamento (CEE) n.º 3037/90 do Conselho, assim como certos regulamentos CE relativos a domínios estatísticos específicos (JO L 393 de 30.12.2006, p. 1). |  |  |  |  |  |  |
