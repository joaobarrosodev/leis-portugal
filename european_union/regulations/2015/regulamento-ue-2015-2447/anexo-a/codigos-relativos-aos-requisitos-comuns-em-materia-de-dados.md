#### Códigos relativos aos requisitos comuns em matéria de dados para pedidos e decisões

O presente título inclui os códigos a utilizar nos pedidos e decisões.

Devem ser utilizados os seguintes códigos:

| Código | Tipo de pedido/decisão | Título da coluna do quadro no âmbito do anexo A do Regulamento Delegado (UE) 2015/2446 |
| --- | --- | --- |
| IPV | Pedido ou decisão relativos a informações pautais vinculativas | 1a |
| IVO | Pedido ou decisão relativos a informações vinculativas em matéria de origem | 1b |
| AEOC | [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) Pedido ou autorização do estatuto de operador económico autorizado — Simplificações aduaneiras**◄** | 2 |
| AEOS | [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) Pedido ou autorização do estatuto de operador económico autorizado — Segurança e proteção**◄** | 2 |
| AEOF | [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) Pedido ou autorização do estatuto de operador económico autorizado — Simplificações aduaneiras/Segurança e proteção**◄** | 2 |
| MVA | Pedido ou autorização para a simplificação da determinação dos montantes que fazem parte do valor aduaneiro das mercadorias | 3 |
| CGU | Pedido ou autorização de prestação de uma garantia global, incluindo a possibilidade de redução ou dispensa | 4a |
| DPO | Pedido ou autorização de diferimento do pagamento | 4b |
| REP | Pedido ou decisão de reembolso dos montantes dos direitos de importação ou de exportação | 4c |
| REM | Pedido ou decisão de dispensa de pagamento dos montantes dos direitos de importação ou de exportação | 4c |
| TST | Pedido ou autorização de exploração de armazéns de depósito temporário de mercadorias | 5 |
| SLR | Pedido ou autorização para a criação de serviços de linha regular | 6a |
| ACP | Pedido ou autorização do estatuto de emissor autorizado para estabelecer a prova do estatuto aduaneiro de [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) mercadorias UE**◄** | 6b |
| SDE | Pedido ou autorização para utilizar a declaração simplificada | 7a |
| CCL | Pedido ou autorização de desalfandegamento centralizado | 7b |
| EIR | Pedido ou autorização para efetuar uma declaração aduaneira através de uma entrada de dados nos registos do declarante, incluindo para o regime de exportação | 7c |
| SAS | Pedido ou autorização de autoavaliação | 7d |
| AWB | Pedido ou autorização do estatuto de pesador autorizado de bananas | 7e |
| IPO | Pedido ou autorização de utilização do regime de aperfeiçoamento ativo | 8a |
| OPO | Pedido ou autorização de utilização do regime de aperfeiçoamento passivo | 8b |
| EUS | Pedido ou autorização da utilização do regime de destino especial | 8c |
| TEA | Pedido ou autorização da utilização de importação temporária | 8d |
| CWP | Pedido ou autorização de exploração de instalações de armazenamento para o entreposto aduaneiro de mercadorias num entreposto aduaneiro privado. | 8e |
| CW1 | Pedido ou autorização de exploração de instalações de armazenamento para o entreposto aduaneiro de mercadorias num entreposto aduaneiro público de tipo I. | 8e |
| CW2 | Pedido ou autorização de exploração de instalações de armazenamento para o entreposto aduaneiro de mercadorias num entreposto aduaneiro público de tipo II. | 8e |
| ACT | Pedido ou autorização do estatuto de destinatário autorizado para o regime TIR | 9a |
| ACR | Pedido ou autorização do estatuto de expedidor autorizado para trânsito da União | 9b |
| ACE | Pedido ou autorização do estatuto de destinatário autorizado para trânsito da União | 9c |
| SSE | Pedido ou autorização para utilizar selos de um modelo especial | 9d |
| TRD | Pedido ou autorização do uso da declaração de trânsito com um conjunto de dados reduzido | 9e |
| ETD | Autorização para a utilização de um documento de transporte eletrónico como declaração aduaneira | 9f |

Devem ser utilizados os seguintes códigos:

1 primeiro pedido

2 pedido de alteração da decisão

3 pedido de renovação da autorização

4 pedido de revogação da decisão

Devem ser utilizados os seguintes códigos:

1 pedido ou autorização válidos em todos os Estados-Membros

2 pedido ou autorização limitados a determinados Estados-Membros

3 pedido ou autorização limitados a um Estado-Membro

O número de referência da decisão é estruturado do seguinte modo:

| Campo | Conteúdo | Formato | Exemplos |
| --- | --- | --- | --- |
| 1 | Identificador do Estado-Membro onde a decisão é tomada (código de país alfa 2) | a2 | PT |
| 2 | Tipo de código da decisão | an..4 | SSE |
| 3 | Identificador único para a decisão por país | an..29 | 1234XYZ12345678909876543210AB |

O campo 1 deve ser preenchido como acima indicado.

O campo 2 deve ser preenchido com o código da decisão tal como definido para E.D. 1/1 Tipo de código da decisão, no presente título.

O campo 3 deve ser preenchido com um código que identifica a decisão em causa. A forma como o campo é utilizado é da responsabilidade das administrações nacionais, embora cada decisão tomada num dado país deva ter um número único em relação ao tipo de decisão em causa.

A estrutura dos códigos é a seguinte:

— os primeiros dois caracteres (a2) servem para identificar o país através do código do país definido no Regulamento (UE) n.º 1106/2012,

— os seis caracteres seguintes (an6) representam a estância em causa nesse país. Nesse contexto, sugere-se que se adote a seguinte estrutura:

*Exemplo*: BEBRU000: BE = ISO 3166 para a Bélgica, BRU = designação da localização UN/LOCODE para a cidade de Bruxelas, 000 para indicar o não preenchimento da subcasa.

Os códigos necessários para a identificação das mercadorias são os seguintes:

1 número de fabrico ou de série

2 aposição de chumbos, selos, punções ou outras marcas individuais

4 recolha de amostras, ilustrações ou descrições técnicas

5 realização de análises

6 ficha de informações para facilitar a exportação temporária de mercadorias enviadas de um para outro país para operações de transformação, de complemento de fabrico ou para reparação (só para aperfeiçoamento passivo)

7 outros meios de identificação (fornecer uma explicação sobre os meios de identificação a utilizar)

8 sem medidas de identificação nos termos do artigo 250.º, n.º 2, alínea b), do Código (apenas para importação temporária)

Códigos a utilizar nos casos em que devem ser preenchidas as condições económicas para o aperfeiçoamento ativo:

Código 1 aperfeiçoamento de mercadorias não enumeradas no anexo 71-02 do Regulamento Delegado (UE) 2015/2446,

Código 2 reparação,

Código 3 aperfeiçoamento de mercadorias direta ou indiretamente colocadas à disposição do titular da autorização, realizada em conformidade com especificações e por conta de uma pessoa estabelecida fora do território aduaneiro da União, em geral contra pagamento apenas dos custos de aperfeiçoamento;

Código 4 a transformação de trigo duro em massas alimentícias,

Código 5 a colocação de mercadorias sob o regime de aperfeiçoamento ativo, nos limites da quantidade determinada com base no equilíbrio em conformidade com o artigo 18.º do Regulamento (UE) n.º 510/2014 do Parlamento Europeu e do Conselho ([^26^](http://publications.europa.eu/resource/cellar/a804529c-80a8-11ed-9887-01aa75ed71a1.0023.02/DOC_1#E0030)),

Código 6 o aperfeiçoamento de mercadorias que figuram no anexo 71-02 do Regulamento Delegado (UE) n.º 2015/2446, em caso de indisponibilidade de mercadorias produzidas na União que partilhem o mesmo código de 8 dígitos da Nomenclatura Combinada, a mesma qualidade comercial e as mesmas características técnicas das mercadorias que se pretendem importar para as operações de aperfeiçoamento previstas,

Código 7 o aperfeiçoamento de mercadorias que figuram no anexo 71-02 do Regulamento Delegado (UE) 2015/2446, desde que existam diferenças de preços entre as mercadorias produzidas na União e as que se pretendem importar, quando não podem ser utilizadas mercadorias comparáveis, em virtude de o respetivo preço permitir a viabilidade económica da operação comercial proposta

Código 8 o aperfeiçoamento de mercadorias que figuram no anexo 71-02 do Regulamento Delegado (UE) 2015/2446, desde que existam obrigações contratuais quando as mercadorias comparáveis não satisfaçam os requisitos contratuais do país terceiro comprador dos produtos transformados ou quando, em conformidade com o contrato, os produtos transformados devam ser obtidos a partir das mercadorias destinadas a ser sujeitas ao regime de aperfeiçoamento ativo, a fim de satisfazer as disposições em matéria de proteção dos direitos de propriedade comercial ou industrial

Código 9 o aperfeiçoamento de mercadorias que figuram no anexo 71-02 do Regulamento Delegado (UE) 2015/2446, desde que o valor agregado das mercadorias a sujeitar ao regime de aperfeiçoamento por requerente e ano civil para cada código da Nomenclatura Combinada de oito algarismos não exceda 150 000 EUR,

Código 10 o aperfeiçoamento de mercadorias para garantir a sua conformidade com os requisitos técnicos impostos para a sua introdução em livre prática;

Código 11 o aperfeiçoamento de mercadorias desprovidas de carácter comercial;

Código 12 o aperfeiçoamento de mercadorias obtido no âmbito de uma autorização anterior, cuja emissão foi subordinada a uma análise das condições económicas,

Código 13 a transformação de frações sólidas e líquidas de óleo de palma, óleo de coco, frações líquidas de óleo de coco, óleo de palmiste, frações líquidas de óleo de palmiste, óleo de babaçu ou óleo de rícino em produtos que não se destinem ao setor alimentar,

Código 14 [**►M3**](http://publications.europa.eu/resource/celex/32019R1394) a transformação em produtos que podem ser incorporados ou utilizados nas aeronaves civis para as quais é emitido um certificado autorizado de aptidão para serviço (Formulário 1 da AESA ou certificado equivalente),**◄**

Código 15 a transformação em produtos que beneficiam da suspensão autónoma de direitos de importação sobre determinadas armas e equipamento militar em conformidade com o Regulamento (CE) n.º 150/2003 do Conselho ([^27^](http://publications.europa.eu/resource/cellar/a804529c-80a8-11ed-9887-01aa75ed71a1.0023.02/DOC_1#E0031)),

Código 16 a transformação de mercadorias em amostras,

Código 17 a transformação de qualquer tipo de componentes, partes, montagens eletrónicos ou de quaisquer outros materiais em produtos das tecnologias de informação,

Código 18 a transformação de mercadorias dos códigos da Nomenclatura Combinada 2707 ou 2710 em produtos dos códigos da Nomenclatura Combinada 2707, 2710 ou 2902;

Código 19 a redução a desperdícios e resíduos, a destruição, a recuperação de partes ou componentes,

Código 20 desnaturação,

Código 21 manipulações usuais referidas no artigo 220.º do Código,

Código 22 O valor agregado das mercadorias a sujeitar ao regime do aperfeiçoamento, por requerente e ano civil por cada código da Nomenclatura Combinada de oito algarismos, não excede 150 000 EUR, no que respeita a mercadorias abrangidas pelo anexo 71-02 do Regulamento Delegado (UE) 2015/2446 e 300 000 EUR no que respeita a outras mercadorias, exceto quando as mercadorias destinadas a serem sujeitas ao regime de aperfeiçoamento ativo fossem objeto de direitos *anti-dumping* provisórios ou definitivos, direitos de compensação, medida de salvaguarda ou quaisquer outros direitos decorrentes de uma suspensão das concessões, se fossem declaradas para introdução em livre prática.

Devem ser utilizados os seguintes códigos para os tipos de declaração:

1 Declaração normalizada (em conformidade com o artigo 162.º do Código)

2 Declaração simplificada (em conformidade com o artigo 166.º do Código)

3 Inscrição nos registos do declarante (em conformidade com o artigo 182.º do Código)

Devem ser utilizados os seguintes códigos:

0 Não é exigida garantia

1 É necessária garantia

Inserir um dos códigos seguintes:

55 Anulada

61 Anulada devido a alterações dos códigos da nomenclatura aduaneira

62 Anulada devido a uma medida da União

63 Anulada devido a uma medida jurídica nacional

64 Revogação devido a classificação incorreta

65 Revogação por outras razões que não a classificação

66 Anulada devido à validade limitada do código de nomenclatura no momento de emissão

Devem ser utilizados os seguintes códigos:

| Código | Função | Descrição |
| --- | --- | --- |
| MF | Fabricante de mercadorias | Parte que fabrica as mercadorias. Este código deve ser usado unicamente se o operador económico fabricar as mercadorias. Não abrange os casos em que o operador económico está apenas envolvido na comercialização das mercadorias (i.e. importação, exportação). |
| IM | Importador | Parte que entrega ou por conta de quem um declarante ou outra pessoa autorizada entrega uma declaração de importação. Pode incluir-se a pessoa que detém as mercadorias ou a quem se destinam. |
| EX | Exportador | Parte que entrega, ou por conta de quem a declaração de exportação é entregue e que é proprietário das mercadorias ou tem um direito similar de dispor das mesmas na altura em que a declaração é aceite. |
| CB | Despachante Aduaneiro | Agente ou representante ou declarante profissional que lida diretamente com a administração aduaneira por conta do importador ou exportador. Este código pode, também, ser usado para operadores económicos que ajam como agentes/representantes noutros âmbitos (por ex., agente de um transportador). |
| CA | Transportador | Pessoa que se encarrega ou providencia o transporte de mercadorias entre determinados locais. |
| FW | Transitário | Parte que coordena ou organiza a expedição das mercadorias. |
| CS | Consolidador | Parte que efetua a consolidação de várias remessas, pagamentos, etc. |
| TR | Operador de terminais | Parte que trata da carga e descarga de embarcações marítimas. |
| WH | Depositário | Parte responsável pelas mercadorias que entram e saem de um armazém. Este código deve ser usado também pelos operadores económicos que têm outro tipo de instalações de armazenamento (por ex. depósito temporário, zona franca, etc.). |
| CF | Operador de contentores | Parte a quem a posse de determinados bens (por ex., contentor) foi transmitida por um período de tempo, em troca do pagamento de um aluguer. |
| DEP | Estivador | Parte que trata da carga e descarga de navios em vários terminais. |
| HR | Serviço de linha de navegação | Identifica a organização responsável pelo serviço de linha de navegação. |
| 999 | Outros |  |

Devem ser utilizados os seguintes códigos para o nível da garantia:

AA 100 % da parte relevante do montante de referência

AB 30 % da parte relevante do montante de referência

BA 100 % da parte relevante do montante de referência

BB 50 % da parte relevante do montante de referência

BC 30 % da parte relevante do montante de referência

BD 0 % da parte relevante do montante de referência

Devem ser utilizados os seguintes códigos para a forma da garantia:

1. Depósito em numerário

2. Compromisso assumido pela entidade garante

3* Outras formas especificadas no artigo 83.º do Regulamento Delegado (UE) 2015/2446 31 constituição de hipoteca, de dívida imobiliária, de consignação de rendimentos ou de outro direito equiparado a um direito relativo a bens imóveis; 32 cessão de créditos, constituição de penhor com ou sem posse nomeadamente sobre mercadorias, títulos ou créditos, sobre cadernetas de poupança ou inscrição como credor da dívida pública do Estado; 33 constituição de solidariedade passiva convencional, para o montante total da dívida, por terceiro aprovado para o efeito pelas autoridades aduaneiras ou entrega de letra de câmbio cujo pagamento é garantido por essa pessoa; 34 depósito em numerário ou outros meios de pagamento considerados equiparados, exceto em euros ou na moeda do Estado-Membro onde a garantia é exigida; 35 participação através do pagamento de uma contribuição num sistema de garantia geral gerido pelas autoridades aduaneiras.

31 constituição de hipoteca, de dívida imobiliária, de consignação de rendimentos ou de outro direito equiparado a um direito relativo a bens imóveis;

32 cessão de créditos, constituição de penhor com ou sem posse nomeadamente sobre mercadorias, títulos ou créditos, sobre cadernetas de poupança ou inscrição como credor da dívida pública do Estado;

33 constituição de solidariedade passiva convencional, para o montante total da dívida, por terceiro aprovado para o efeito pelas autoridades aduaneiras ou entrega de letra de câmbio cujo pagamento é garantido por essa pessoa;

34 depósito em numerário ou outros meios de pagamento considerados equiparados, exceto em euros ou na moeda do Estado-Membro onde a garantia é exigida;

35 participação através do pagamento de uma contribuição num sistema de garantia geral gerido pelas autoridades aduaneiras.

Devem ser utilizados os seguintes códigos para o prazo:

1. Período normal antes do pagamento, ou seja, no máximo 10 dias, a contar da data da notificação ao devedor da dívida aduaneira nos termos do artigo 108.º do Código

2. Pagamento diferido (artigo 110.º do Código)

Devem ser utilizados os seguintes códigos para o diferimento do pagamento:

1. Artigo 110.º, alínea b), do Código, ou seja, globalmente para todos os montantes dos direitos de importação ou de exportação objeto de registo de liquidação, nos termos do artigo 105.º, n.º 1, primeiro parágrafo, durante um período fixo não superior a 31 dias

2. Artigo 110.º, alínea c), do Código, ou seja, globalmente para todos os montantes dos direitos de importação ou de exportação [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) objeto de um registo de liquidação único**◄** nos termos do artigo 105.º, n.º 1, segundo parágrafo

Devem ser utilizados os seguintes códigos como base jurídica:

| Código | Descrição | Base jurídica |
| --- | --- | --- |
| A | Direitos de importação ou de exportação cobrados em excesso | Artigo 117.º do Código |
| B | Mercadorias defeituosas ou não conformes com as estipulações do contrato | Artigo 118.º do Código |
| C | Erro imputável às autoridades competentes | Artigo 119.º do Código |
| D | Equidade | Artigo 120.º do Código |
| E | Montante dos direitos de importação ou de exportação pago em relação a declaração aduaneira anulada nos termos do artigo 174.º do Código. | Artigo 116.º, n.º 1, do Código |

Devem ser utilizados os seguintes códigos como base jurídica da circulação:

*Relativamente às mercadorias em depósito temporário:*

A Artigo 148.º, n.º 5, alínea a), do Código

B Artigo 148.º, n.º 5, alínea b), do Código

C Artigo 148.º, n.º 5, alínea c), do Código

Devem ser utilizados os seguintes códigos enquanto qualificador:

0. Estados-Membros em causa;

1. Estados-Membros potencialmente em causa.

Devem ser utilizados os seguintes códigos:

1. o requerente atua em seu nome próprio e por sua própria conta;

2. existe um representante fiscal [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) que atua por conta do requerente.**◄**

Devem ser utilizados os seguintes códigos para a atividade:

1. Importação

2. Transporte

3. Armazenamento

4. Manipulação

Devem ser utilizados os seguintes códigos:

1. Sistema de trocas comerciais padrão sem importação antecipada de produtos de substituição

2. Sistema de trocas comerciais padrão com importação antecipada de produtos de substituição

Devem ser utilizados os seguintes códigos:

4. Recolha de amostras, ilustrações ou descrições técnicas

5. Realização de análises

7. Outros meios de identificação
