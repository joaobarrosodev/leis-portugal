#### DESCRIÇÃO DOS CAMPOS

| Tipo de dados | Descrição | Exemplo |
| --- | --- | --- |
| ARC | Código de referência administrativo (ARC), ou qualquer código subsequente adotado ao abrigo do Sistema de Controlo da Circulação dos Produtos Sujeitos a Impostos Especiais de Consumo (EMCS) | «15GB0123456789ABCDEF0» |
| aUI | Identificador único a nível agregado, codificado com: quer o conjunto de carateres invariantes da norma ISO646:1991 e constituído por quatro blocos: a) prefixo do emitente de ID em conformidade com a norma ISO15459-2:2015, b) elemento de serialização no formato estabelecido pelo emitente de ID, c) código identificador da instalação segundo o Tipo de Dados: FID e d) carimbo temporal segundo o Tipo de Dados: Time(s) quer o conjunto de carateres invariantes da norma ISO646:1991, formando um código estruturado em conformidade com a norma ISO15459-1:2014 ou ISO15459-4:2014 (ou sua equivalente mais recente) |  |
| Boolean | Valor booleano | — «0» (falso/desativado) — «1» (verdadeiro/ativado) |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |
| Country | Nome do país, codificado de acordo com a norma ISO-3166-1:2013 alfa-2 (ou a sua equivalente mais recente). Para as regiões ultramarinas e as regiões autónomas, é aplicável o código do país do Estado-Membro em causa. No caso da Irlanda do Norte, é aplicável o código «XI». No caso das águas internacionais, é aplicável o código «XZ». | «DE» |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |
| Currency | Designação da moeda, codificada de acordo com a norma ISO 4217:2015 (ou a sua equivalente mais recente) | «EUR» |
| Date | Data UTC (tempo universal coordenado) correspondente ao seguinte formato: AAAA-MM-DD | «2019-05-20» |
| Decimal | Valores numéricos, sendo permitidas casas decimais | «1» ou «2.2» ou «3.33» |
| EOID | Código identificador do operador económico correspondente ao formato estabelecido pelo emitente de ID, codificado de acordo com o conjunto de carateres invariantes da norma ISO646:1991 |  |
| FID | Código identificador da instalação de tabaco correspondente ao formato estabelecido pelo emitente de ID, codificado de acordo com o conjunto de carateres invariantes da norma ISO646:1991 |  |
| Integer | Valores numéricos arredondados, sem casas decimais | «1» ou «22» ou «333» |
| MID | Código identificador da máquina correspondente ao formato estabelecido pelo emitente de ID, codificado de acordo com o conjunto de carateres invariantes da norma ISO646:1991 |  |
| MRN | O Número de Referência do Movimento (MRN) é um número único de registo aduaneiro. Contém 18 algarismos e é constituído pelos seguintes elementos: a) os dois últimos algarismos do ano da aceitação formal da exportação (AA), b) o nome de país, codificado de acordo com a norma ISO-3166-1:2013 alfa-2 (ou a sua equivalente mais recente), do Estado-Membro ao qual a declaração foi enviada, c) o identificador único de entrada/importação, por ano e por país, e d) um algarismo de controlo. | «11IT9876AB88901235» |
| SEED | Número de registo para efeitos de impostos especiais de consumo, constituído pelos seguintes elementos: a) o nome do país codificado segundo a norma ISO-3166-1:2013 alfa-2 (ou a sua equivalente mais recente) (p. ex. «LU») e b) onze carateres alfanuméricos, se necessário completados à esquerda com zeros (p. ex., «00000987ABC»). | «LU00000987ABC» |
| ITU | Código da unidade de transporte individual (p. ex. SSCC) gerado em conformidade com a norma ISO15459-1:2014 (ou a sua equivalente mais recente) | «001234560000000018» |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |
| Text | Conjunto de carateres codificado de acordo com a norma ISO8859-15:1999 | «Abcde:12345» |
| Time (L) | UTC (tempo universal coordenado) no seguinte formato: AAAA-MM-DDTHH:mm:ss.SSSZ | «2019-07-16T19:20:30.205Z» |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |
| Time(s) | UTC (tempo universal coordenado) no seguinte formato: AAMMDDhh | «19071619» |
| TPID | Identificador de um produto do tabaco (ID-PT) — identificador numérico utilizado no sistema PAC-UE no formato: NNNNN-NN-NNNNN | «02565-16-00230» |
| PN | Número do produto – identificador numérico utilizado no sistema PAC-UE para identificar as apresentações do produto [p. ex. o número GTIN (número de identificação no comércio mundial) do produto] | «00012345600012» |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |
| upUI(L) | Identificador único ao nível da embalagem individual codificado de acordo com o conjunto de carateres invariantes da norma ISO646:1991 e constituído por três blocos: i) o prefixo do emitente de ID em conformidade com a norma ISO15459-2:2015, ii) um bloco intermédio no formato estabelecido pelo emitente de ID e iii) o carimbo temporal segundo o Tipo de dados: Time(s) |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |
| upUI(i) | Identificador único ao nível da embalagem individual codificado de acordo com o conjunto de carateres invariantes da norma ISO646:1991 e constituído por dois blocos: i) o prefixo do emitente de ID em conformidade com a norma ISO15459-2:2015 e ii) o bloco intermédio no formato estabelecido pelo emitente de ID (ou seja, upUI(i) é upUI(L) sem o carimbo temporal, um código a gerar pelos emitentes de ID em conformidade com o artigo 8.º, n.º 2, do presente regulamento) |  |
| [▼M1](http://publications.europa.eu/resource/celex/32023R0448) |  |  |
| upUI(s) | Identificador único ao nível da embalagem individual codificado de acordo com o conjunto de carateres invariantes da norma ISO646:1991 e constituído por dois blocos: i) o prefixo do emitente de ID em conformidade com a norma ISO15459-2:2015 e ii) um elemento de serialização no formato estabelecido pelo emitente de ID (ou seja, o IU visualizável no formato legível pelo ser humano nas embalagens individuais em conformidade com o artigo 23.º do presente regulamento) Sempre que possível, solicita-se aos emitentes de ID que não utilizem a letra maiúscula «O» (Oscar) e a letra minúscula «l» (lima), bem como a letra maiúscula «I» (India), a fim de evitar confusões com os algarismos «0» (zero) e «1» (um), respetivamente. |  |
| [▼B](http://publications.europa.eu/resource/celex/32018R0574) |  |  |
| Year | Ano UTC (tempo universal coordenado) no seguinte formato: AAAA | «2024» |

Tipo Descrição

Simples (S) Um só valor

Múltipla (M) Múltiplos valores

Tipo Descrição

Obrigatório (M) A variável tem de ser preenchida para que se consiga enviar a mensagem

Facultativo (O) A variável refere-se a campos suplementares que são facultativos
