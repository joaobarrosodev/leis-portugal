#### 5.1. Segurança do envio de mensagens (envio seguro de mensagens)

A integridade das transferências de dados entre as VU e os cartões deve ser protegida mediante o mecanismo de segurança do envio de mensagens, em conformidade com as normas ISO/CEI 7816-4 e ISO/CEI 7816-8.

Se for necessário proteger os dados durante a transferência, apende-se um objecto de dados «soma criptográfica de controlo», incorporado no comando ou na resposta, aos objectos de dados enviados. A soma criptográfica de controlo deve ser verificada pelo receptor.

A soma criptográfica de controlo dos dados enviados deve integrar o cabeçalho do comando no qual é incorporada e todos os objectos de dados enviados (= > CLA = ′0C′, e todos os objectos de dados devem ser encapsulados com marcadores nos quais b1 = 1).

Os bytes de informação sobre a situação da resposta devem ser protegidos por uma soma criptográfica de controlo se a resposta não contiver campo de dados.

As somas criptográficas de controlo devem ter 4 bytes de comprimento.

Se se recorrer ao envio seguro de mensagens, a estrutura dos comandos e das respostas será, portanto, a seguinte:

| Marcador | Mnemónica | Significado |
| --- | --- | --- |
| ′81′ | TPV | Valor simples não codificado em BER-TLV (a proteger por CC) |
| ′97′ | TLE | Valor de Le no comando não seguro (a proteger por CC) |
| ′99′ | TSW | Informação sobre situação (a proteger por CC) |
| ′8E′ | TCC | Soma criptográfica de controlo |
| ′87′ | TPI CG | Byte indicador de enchimento \|\| Criptograma (valor simples não codificado em BER-TLV) |

Cabeçalho do comando Corpo do comando

CLA INS P1 P2 [Campo Lc] [Campo de dados] [Campo Le]

quatro bytes bytes L, indicados de B1 a BL

| Corpo da resposta | Indicador de fim da resposta |  |
| --- | --- | --- |
| [Campo de dados] | SW1 | SW2 |
| bytes dos dados Lr | dois bytes |  |

| Cabeçalho do comando (CH) | Corpo do comando |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CLA INS P1 P2 | [Novo campo Lc] | [Novo campo de dados] | [Novo campo Le] |  |  |  |  |  |  |  |  |
| ′OC′ | Comprimento do novo campo de dados | TPV | LPV | PV | TLE | LLE | Le | TCC | LCC | CC | ′00′ |
| ′81′ | Lc | Campo de dados | ′97′ | ′01′ | Le | ′8E′ | ′04′ | CC |  |  |  |

1. Caso em que o campo de dados da resposta não está vazio mas não precisa de ser protegido para efeitos de confidencialidade:

| Corpo da resposta | Indicador de fim da resposta |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| [Novo campo de dados] | Novo SW1 SW2 |  |  |  |  |  |
| TPV | LPV | PV | TCC | LCC | CC |  |
| ′81′ | Lr | Campo de dados | ′8E′ | ′04′ | CC |  |

2. Caso em que o campo de dados da resposta não está vazio e precisa de ser protegido para efeitos de confidencialidade:

| Corpo da resposta | Indicador de fim da resposta |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| [Novo campo de dados] | Novo SW1 SW2 |  |  |  |  |  |
| TPI CG | LPI CG | PI CG | TCC | LCC | CC |  |
| ′87′ |  | PI \|\| CG | ′8E′ | ′04′ | CC |  |

3. Caso em que o campo de dados da resposta está vazio:

| Corpo da resposta | Indicador de fim da resposta |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| [Novo campo de dados] | Novo SW1 SW2 |  |  |  |  |  |
| TSW | LSW | SW | TCC | LCC | CC |  |
| ′99′ | ′02′ | Novo SW1 SW2 | ′8E′ | ′04′ | CC |  |
