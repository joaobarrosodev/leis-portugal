### B. INFORMAÇÕES (DADOS) DA DECLARAÇÃO DE TRÂNSITO

Número: 1

Este grupo de dados deve ser utilizado.

Tipo/comprimento: an..22

Deve ser utilizado o número de referência local (LRN). É definido a nível nacional e atribuído pelo utilizador de acordo com as autoridades competentes para identificar cada declaração.

*Tipo de declaração* *(casa n.º 1)*

Tipo/comprimento: an..5

Este atributo deve ser utilizado.

*Número total de adições* *(casa n.º 5)*

Tipo/comprimento: an..5

Este atributo deve ser utilizado.

| *Número total de volumes* | *(casa n.º 6)* |
| --- | --- |
| [▼M22](http://publications.europa.eu/resource/celex/32003R0881) |  |
| Tipo/comprimento: an..7 |  |

O uso do atributo é facultativo. O número total de volumes é igual à soma de todos os «Número de volumes», todos os «Número de unidades» e o valor de «1» para cada «A granel» declarado.

*País de expedição* *(casa n.º 15a)*

Tipo/comprimento: a2

Este atributo deve ser utilizado se só for declarado um único país de expedição. Devem ser utilizados os códigos de país que figuram no anexo 37C. Nesse caso, o atributo «*País de expedição*» do grupo de dados «ADIÇÃO DE MERCADORIAS» não pode ser utilizado. Se for declarado mais do que um país de expedição, este atributo do grupo de dados «OPERAÇÃO DE TRÂNSITO» não pode ser utilizado. Nesse caso, será utilizado o atributo «*País de expedição*» do grupo de dados «ADIÇÃO DE MERCADORIAS».

*País de destino* *(casa n.º 17a)*

Tipo/comprimento: a2

Este atributo deve ser utilizado se só for declarado um único país de destino. Devem ser utilizados os códigos de país que figuram no anexo 37C. Nesse caso, o atributo «*País de destino*» do grupo de dados «ADIÇÃO DE MERCADORIAS» não pode ser utilizado. Se for declarado mais do que um país de destino, este atributo do grupo de dados «OPERAÇÃO DE TRÂNSITO» não pode ser utilizado. Nesse caso, deve ser utilizado o atributo «*País de destino*» do grupo de dados «ADIÇÃO DE MERCADORIAS».

*Identificação à partida* *(casa n.º 18)*

Tipo/comprimento: an..27

Este atributo deve ser utilizado de acordo com o disposto no anexo 37.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua (LNG) se for utilizado o campo de texto livre correspondente.

*Nacionalidade à partida* *(casa n.º 18)*

Tipo/comprimento: a2

O código de país que figura no anexo 37C deve ser utilizado em conformidade com o disposto no anexo 37.

*Contentor* *(casa n.º 19)*

Tipo/comprimento: n1

Serão utilizados os seguintes códigos

| 0 | : | não |
| --- | --- | --- |

| 1 | : | sim. |
| --- | --- | --- |

*Nacionalidade na passagem da fronteira* *(casa n.º 21)*

Tipo/comprimento: a2

O código de país que figura no anexo 37C deve ser utilizado em conformidade com o disposto no anexo 37.

| *Identificação da fronteira de passagem* | *(casa n.º 21)* |
| --- | --- |
| [▼M32](http://publications.europa.eu/resource/celex/32008R1192) |  |
| Tipo/comprimento: an.. 27 |  |

A utilização deste atributo é facultativa para os Estados-Membros, em conformidade com o disposto no anexo 37.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua (LNG) se for utilizado o campo de texto livre correspondente.

*Tipo de transporte na fronteira de passagem* *(casa n.º 21)*

Tipo/comprimento: n..2

A utilização deste atributo é facultativa para os Estados-Membros, em conformidade com o disposto no anexo 37.

*Modo de transporte na fronteira* *(casa n.º 25)*

Tipo/comprimento: n..2

A utilização deste atributo é facultativa para os Estados-Membros, em conformidade com o disposto no anexo 37.

*Modo de transporte interior* *(casa n.º 26)*

Tipo/comprimento: n..2

A utilização deste atributo é facultativa para os Estados-Membros. Deve ser utilizado em conformidade com a nota explicativa relativa à casa n.º 25, que consta do anexo 38.

*Local de carga* *(casa n.º 27)*

Tipo/comprimento: an..17

A utilização deste atributo é facultativa para os Estados-Membros.

*Código de localização aprovada* *(casa n.º 30)*

Tipo/comprimento: an..17

O atributo não pode ser utilizado se for utilizado o grupo de dados «RESULTADOS DO CONTROLO». Se esse grupo de dados não for utilizado, a utilização deste atributo é facultativa. Se este atributo for utilizado, é necessário indicar com precisão, sob forma codificada, o local onde as mercadorias podem ser examinadas. Os atributos «*Localização aprovada de mercadorias*»/«*Código de localização aprovada*», «*Localização autorizada de mercadorias*» e «*Sublocal aduaneiro*» não podem ser utilizados simultaneamente.

*Localização aprovada das mercadorias* *(casa n.º 30)*

Tipo/comprimento: an..35

Este atributo não pode ser utilizado se for utilizado o grupo de dados «RESULTADOS DO CONTROLO». Se esse grupo de dados não for utilizado, a utilização deste atributo é facultativa. Se este atributo for utilizado, é necessário indicar com precisão o local onde as mercadorias podem ser examinadas. Os atributos «*Localização aprovada de mercadorias*»/«*Código de localização aprovada*», «*Localização autorizada de mercadorias*» e «*Sublocal aduaneiro*» não podem ser utilizados simultaneamente.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua (LNG) se for utilizado o campo de texto livre correspondente.

*Localização autorizada de mercadorias* *(casa n.º 30)*

Tipo/comprimento: an..17

A utilização deste atributo é facultativa se for utilizado o grupo de dados «RESULTADOS DO CONTROLO». Se este atributo for utilizado, é necessário indicar com precisão o local onde as mercadorias podem ser examinadas. Se não for utilizado o grupo de dados «RESULTADOS DO CONTROLO» este atributo não pode ser utilizado. Os atributos «*Localização aprovada de mercadorias*»/«*Código de localização aprovada*», «*Localização autorizada de mercadorias*» e «*Sublocal aduaneiro*» não podem ser utilizados simultaneamente.

*Sublocal aduaneiro* *(casa n.º 30)*

Tipo/comprimento: an..17

Se for utilizado o grupo de dados «RESULTADOS DO CONTROLO» este atributo não pode ser utilizado. Se esse grupo de dados não for utilizado, a utilização deste atributo é facultativa. Se este atributo for utilizado, é necessário indicar com precisão o local onde as mercadorias podem ser examinadas. Os atributos «*Localização aprovada de mercadorias*»/«*Código de localização aprovada*», «*Localização autorizada de mercadorias*» e «*Sublocal aduaneiro*» não podem ser utilizados simultaneamente.

*Massa bruta total* *(casa n.º 35)*

Tipo/comprimento: n..11,3

Este atributo deve ser utilizado.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua do documento de acompanhamento de trânsito (documento de acompanhamento NCTS).

Tipo/comprimento: a2

A utilização do código linguístico que figura no anexo 37C é facultativa. Se este atributo não for utilizado, o sistema utilizará a língua por defeito da estância de partida.

*Data da declaração* *(casa n.º 50)*

Tipo/comprimento: n8

Este atributo deve ser utilizado.

*Local da declaração* *(casa n.º 50)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua (LNG) do campo de texto livre correspondente.

OPERADOR *expedidor* *(casa n.º 2)*

Número: 1

Este grupo de dados deve ser utilizado quando for declarado um único expedidor. Nesse caso, o grupo de dados «OPERADOR *expedidor*» do grupo de dados «ADIÇÃO DE MERCADORIAS» não pode ser utilizado.

*Nome* *(casa n.º 2)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

*Rua e número* *(casa n.º 2)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

*País* *(casa n.º 2)*

Tipo/comprimento: a2

Deve ser utilizado o código de país que figura no anexo 37C.

*Código postal* *(casa n.º 2)*

Tipo/comprimento: an..9

Este atributo deve ser utilizado.

*Cidade* *(casa n.º 2)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua do nome e endereço (NAD LNG).

*TIN* (N.º de identificação) *(casa n.º 2)*

Tipo/comprimento: an..17

A utilização deste atributo para inserir o número de identificação do operador (TIN) é facultativa para os Estados-Membros.

OPERADOR destinatário *(casa n.º 8)*

Número: 1

Este grupo de dados deve ser utilizado quando for declarado um único destinatário e o atributo «*País de destino*» do grupo de dados «OPERAÇÃO DE TRÂNSITO» indicar um Estado-Membro ou um país da EFTA tal como definido nesta convenção. Nesse caso, o grupo de dados «OPERADOR destinatário» do grupo de dados «ADIÇÃO DE MERCADORIAS» não pode ser utilizado.

*Nome* *(casa n.º 8)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

*Rua e número* *(casa n.º 8)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

*País* *(casa n.º 8)*

Tipo/comprimento: a2

Deve ser utilizado o código de país que figura no anexo 37C.

*Código postal* *(casa n.º 8)*

Tipo/comprimento: an..9

Este atributo deve ser utilizado.

*Cidade* *(casa n.º 8)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua do nome e endereço (NAD LNG).

*TIN* (N.º de identificação) *(casa n.º 8)*

Tipo/comprimento: an..17

A utilização deste atributo para inserir o número de identificação do operador (TIN) é facultativa para os Estados-Membros.

Número: 999

Deve ser utilizado o grupo de dados:

*Tipo de declaração* *(ex-casa n.º 1)*

Tipo/comprimento: an..5

Este atributo deve ser utilizado se for utilizado o código «T-» para o atributo «*Tipo de declaração*» do grupo de dados «OPERAÇÃO DE TRÂNSITO». Caso contrário, este atributo não pode ser utilizado.

*País de expedição* *(ex-casa n.º 15a)*

Tipo/comprimento: a2

Este atributo deve ser utilizado se for declarado mais do que um país de expedição. Devem ser utilizados os códigos de país que figuram no anexo 37C. O atributo «*País de expedição*» do grupo de dados «OPERAÇÃO DE TRÂNSITO» não pode ser utilizado. Se for declarado um único país de expedição, deve ser utilizado o atributo correspondente do grupo de dados «OPERAÇÃO DE TRÂNSITO».

*País de destino* *(ex-casa n.º 17a)*

Tipo/comprimento: a2

Este atributo deve ser utilizado se for declarado mais do que um país de destino. Devem ser utilizados os códigos de país que figuram no anexo 37C. O atributo «*País de destino*» do grupo de dados «OPERAÇÃO DE TRÂNSITO» não pode ser utilizado. Se for declarado um único país de destino, deve ser utilizado o atributo correspondente do grupo de dados «*OPERAÇÃO DE TRÂNSITO*».

*Descrição textual* *(casa n.º 31)*

Tipo/comprimento: an..140

Este atributo deve ser utilizado.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua (LNG) do campo de texto livre correspondente.

*Número de adição* *(casa n.º 32)*

Tipo/comprimento: n..5

Este atributo deve ser utilizado mesmo que tenha sido utilizado o valor «1» para o atributo «*Número total de adições*» do grupo de dados «OPERAÇÃO DE TRÂNSITO». Nesse caso, o valor «1» será igualmente utilizado para este atributo. Cada número de adição é único para toda a declaração.

*Código de mercadorias* *(casa n.º 33)*

Tipo/comprimento: n..8

Este atributo deve conter, pelo menos, quatro e, no máximo, oito dígitos, em conformidade com o disposto no anexo 37.

*Massa bruta* *(casa n.º 35)*

Tipo/comprimento: n..11,3

A utilização deste atributo é facultativa quando mercadorias de diferentes tipos abrangidas pela mesma declaração são embaladas conjuntamente, de uma forma que torna impossível determinar a massa bruta de cada uma dos tipos de mercadorias.

*Massa líquida* *(casa n.º 38)*

Tipo/comprimento: n..11,3

A utilização deste atributo é facultativa, em conformidade com o disposto no anexo 37.

OPERADOR *expedidor* *(casa n.º 2)*

Número: 1

O grupo de dados «OPERADOR expedidor» não pode ser utilizado quando for declarado um único expedidor. Nesse caso, é utilizado o grupo de dados «OPERADOR expedidor» da rubrica «OPERAÇÃO DE TRÂNSITO».

*Nome* *(ex-casa n.º 2)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

*Rua e número* *(ex-casa n.º 2)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

*País* *(ex-casa n.º 2)*

Tipo/comprimento: a2

Deve ser utilizado o código de país que figura no anexo 37C.

*Código postal* *(ex-casa n.º 2)*

Tipo/comprimento: an..9

Este atributo deve ser utilizado.

*Cidade* *(ex-casa n.º 2)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua do nome e endereço (NAD LNG).

*TIN* (N.º de identificação) *(ex-casa n.º 2)*

Tipo/comprimento: an..17

A utilização deste atributo para inserir o número de identificação do operador (TIN) é facultativa para os Estados-Membros.

OPERADOR *destinatário* *(ex-casa n.º 8)*

Número: 1

Este grupo de dados deve ser utilizado quando for declarado mais do que um destinatário e o atributo «*País de destino*» do grupo de dados «ADIÇÃO DE MERCADORIAS» indicar um Estado-Membro ou um país da EFTA. Quando for declarado um único destinatário, o grupo de dados «OPERADOR destinatário» do grupo de dados «ADIÇÃO DE MERCADORIAS» não pode ser utilizado.

*Nome* *(ex-casa n.º 8)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

*Rua e número* *(ex-casa n.º 8)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

*País* *(ex-casa n.º 8)*

Tipo/comprimento: a2

Deve ser utilizado o código de país que figura no anexo 37C.

*Código postal* *(ex-casa n.º 8)*

Tipo/comprimento: an..9

Este atributo deve ser utilizado.

*Cidade* *(ex-casa n.º 8)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua do nome e endereço (NAD LNG).

*TIN* (N.º de identificação) *(ex-casa n.º 8)*

Tipo/comprimento: an..17

A utilização deste atributo para inserir o número de identificação (TIN) é facultativa para os Estados-Membros.

CONTENTORES *(casa n.º 31)*

Número: 99

Este grupo de dados deve ser utilizado se o atributo «*Contentor*» do grupo de dados «OPERAÇÃO DE TRÂNSITO» contiver o valor 1.

*Número de contentores* *(casa n.º 31)*

Tipo/comprimento: an..11

Este atributo deve ser utilizado.

CÓDIGOS-MERCADORIAS SENSÍVEIS *(casa n.º 31)*

Número: 9

Este grupo de dados é utilizado quando a declaração de trânsito diz respeito a mercadorias enumeradas na lista do anexo 44C.

*Código de mercadorias sensíveis* *(casa n.º 31)*

Tipo/comprimento: n.. 2

O código que figura no anexo 37C deve ser utilizado se o código das mercadorias não for suficiente para identificar inequivocamente uma mercadoria enumerada na lista do anexo 44C.

*Quantidade de mercadorias sensíveis* *(casa n.º 31)*

Tipo/comprimento: n.. 11,3

Este atributo é utilizado quando a declaração de trânsito diz respeito a mercadorias enumeradas na lista do anexo 44C.

VOLUMES *(casa n.º 31)*

Número: 99

Este grupo de dados deve ser utilizado.

*Marcas e números de volumes* **(casa n.º 31)**

Tipo/comprimento: an..42

Este atributo deve ser utilizado quando o atributo «**Natureza dos volumes**» indicar outros códigos que figuram no anexo 38 diferentes dos utilizados para «A granel» (VQ, VG, VL, VY, VR ou VO) ou para «Desempacotado» (NE, NF, NG). A sua utilização é facultativa quando o atributo «**Natureza dos volumes**» indicar um dos códigos anteriormente mencionados.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua (LNG) se for utilizado o campo de texto livre correspondente.

*Natureza dos volumes* *(casa n.º 31)*

Tipo/comprimento an2

São utilizados os códigos previstos na lista de «códigos de embalagem» na rubrica «casa n.º 31» do anexo 38.

**Número de volumes** **(casa n.º 31)**

Tipo/comprimento: n..5

Este atributo deve ser utilizado quando o atributo «**Natureza dos volumes**» indicar outros códigos que figuram no anexo 38 diferentes dos utilizados para «A granel» (VQ, VG, VL, VY, VR ou VO) ou para «Desempacotado» (NE, NF, NG). Não pode ser utilizado quando o atributo «**Natureza dos volumes**» indicar um dos códigos anteriormente mencionados.

*Número de unidades* *(casa n.º 31)*

Tipo/comprimento: n..5

Este atributo deve ser utilizado quando o atributo «*Natureza dos volumes*» indicar um código que figura no anexo 37C para «Desempacotado» (NE). Caso contrário, este atributo não pode ser utilizado.

REFERÊNCIAS ADMINISTRATIVAS ANTERIORES *(casa n.º 40)*

Número: 9

Este grupo de dados deve ser utilizado, em conformidade com o disposto no anexo 37.

*Tipo de documento anterior* *(casa n.º 40)*

Tipo/comprimento: an..6

Se este grupo de dados for utilizado, deve ser igualmente utilizado pelo menos um dos tipos de documento anterior.

*Referência do documento anterior* *(casa n.º 40)*

Tipo/comprimento: an..20

Deve ser utilizada a referência do documento anterior.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua (LNG) do campo de texto livre correspondente.

*Complemento de informações* *(casa n.º 40)*

Tipo/comprimento: an..26

A utilização deste atributo é facultativa para os Estados-Membros.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua (LNG) se for utilizado o campo de texto livre correspondente.

DOCUMENTOS/CERTIFICADOS APRESENTADOS *(casa n.º 44)*

Número: 99

Este grupo de dados deve ser utilizado para as mensagens TIR. Nos outros casos, deve ser utilizado em conformidade com o anexo 37. Se este grupo de dados for utilizado, deve ser igualmente utilizado pelo menos um dos seguintes atributos.

*Tipo de documento* *(casa n.º 44)*

Tipo/comprimento: an..3

Deve ser utilizado o código que figura no anexo 37C.

*Referência do documento* *(Feld 44)*

Tipo/comprimento: an..20

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua (LNG) se for utilizado o campo de texto livre correspondente.

*Complemento de informações* *(casa n.º 44)*

Tipo/comprimento: an..26

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua (LNG) se for utilizado o campo de texto livre correspondente.

MENÇÕES ESPECIAIS *(casa n.º 44)*

Número: 99

Este grupo de dados deve ser utilizado em conformidade com o disposto no anexo 37. Se este grupo de dados for utilizado, deve ser utilizado o atributo «*ID informações complementares*» ou o atributo «*Texto*».

*ID informações complementares* *(casa n.º 44)*

Tipo/comprimento: an..3

O código que figura no anexo 37C deve ser utilizado para identificar (ID) as informações complementares.

*Exportação da CE* *(casa n.º 44)*

Tipo/comprimento: n1

Se o atributo «*ID informações complementares*» indicar o código «DG0» ou «DG1», deve ser utilizado o atributo «*Exportação da CE*» ou «*Exportação do país*». Os dois atributos não podem ser utilizados simultaneamente. Nos outros casos, este atributo não pode ser utilizado. Se este atributo for utilizado, devem ser utilizados os seguintes códigos:

0 = não

1 = sim.

*Exportação do país* *(casa n.º 44)*

Tipo/comprimento: a2

Se o atributo «*ID informações complementares*» indicar o código «DG0» ou «DG1», deve ser utilizado o atributo «*Exportação da CE*» ou «*Exportação do país*». Os dois atributos não podem ser utilizados simultaneamente. Nos outros casos, este atributo não pode ser utilizado. Se este atributo for utilizado, deve ser utilizado o código de país que figura no anexo 37C.

*Texto* *(casa n.º 44)*

Tipo/comprimento: an..70

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua (LNG) se for utilizado o campo de texto livre correspondente.

ESTÂNCIA ADUANEIRA de partida *(casa C)*

Número: 1

Este grupo de dados deve ser utilizado.

*Número de referência* *(casa C)*

Tipo/comprimento: an8

Deve ser utilizado o código que figura no anexo 37C.

OPERADOR responsável principal *(casa n.º 50)*

Número: 1

Este grupo de dados deve ser utilizado.

| *TIN* (N.º de identificação) | *(casa n.º 50)* |
| --- | --- |
| [▼M26](http://publications.europa.eu/resource/celex/32005R0883) |  |
| Tipo/comprimento: an..17 |  |

Este atributo é utilizado quando o grupo de dados «Controlo do resultado» contém o código A3 ou quando é utilizado o atributo «NRG».

*Nome* *(casa n.º 50)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado quando seja utilizado o atributo «TIN» e os outros atributos deste grupo de dados ainda não sejam conhecidos do sistema.

*Rua e número* *(casa n.º 50)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado quando seja utilizado o atributo «TIN» e os outros atributos deste grupo de dados ainda não sejam conhecidos do sistema.

*País* *(casa n.º 50)*

Tipo/comprimento: a2

O código de país que figura no anexo 37C deve ser utilizado quando seja utilizado o atributo «TIN» e os outros atributos deste grupo de dados ainda não sejam conhecidos do sistema.

*Código postal* *(casa n.º 50)*

Tipo/comprimento: an..9

Este atributo deve ser utilizado quando seja utilizado o atributo «TIN» e os outros atributos deste grupo de dados ainda não sejam conhecidos do sistema.

*Cidade* *(casa n.º 50)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado quando seja utilizado o atributo «TIN» e os outros atributos deste grupo de dados ainda não sejam conhecidos do sistema.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua do nome e endereço (NAD LNG), caso sejam utilizados os campos de texto livre correspondentes.

REPRESENTANTE *(casa n.º 50)*

Número: 1

Este grupo de dados deve ser utilizado se o responsável principal recorrer a um representante autorizado.

*Nome* *(casa n.º 50)*

Tipo/comprimento: an..35

Este atributo deve ser utilizado.

*Qualidade do representante* *(casa n.º 50)*

Tipo/comprimento: an..35

A utilização deste atributo é facultativa.

Tipo/comprimento: a2

O código linguístico que figura no anexo 37C deve ser utilizado para definir a língua (LNG) se for utilizado o campo de texto livre correspondente.

ESTÂNCIA ADUANEIRA de passagem *(casa n.º 51)*

Número: 9

Este grupo de dados deve ser utilizado em conformidade com o disposto no anexo 37.

*Número de referência* *(casa n.º 51)*

Tipo/comprimento: an8

Deve ser utilizado o código que figura no anexo 37C.

ESTÂNCIA ADUANEIRA de destino *(casa n.º 53)*

Número: 1

Este grupo de dados deve ser utilizado.

*Número de referência* *(casa n.º 53)*

Tipo/comprimento: an8

Deve ser utilizado o código que figura no anexo 37C.

OPERADOR *destinatário autorizado* *(casa n.º 53)*

Número: 1

Este grupo de dados pode ser utilizado para indicar que as mercadorias serão entregues a um destinatário autorizado.

*Destinatário autorizado n.º de identificação* *(casa n.º 53)*

Tipo/comprimento: an..17

Este atributo deve ser utilizado para indicar o número de identificação do operador (TIN).

RESULTADO DO CONTROLO *(casa D)*

Número: 1

Este grupo de dados deve ser utilizado se a declaração for apresentada por um expedidor autorizado.

*Código dos resultados do controlo* *(casa D)*

Tipo/comprimento: an2

Deve ser utilizado o código A3.

*Data-limite* *(casa D)*

Tipo/comprimento: n8

Este atributo deve ser utilizado.

SELOS APOSTOS *(casa D)*

Número: 1

Este grupo de dados deve ser utilizado se o expedidor autorizado apresentar uma declaração cuja autorização exija a utilização de selos ou se o responsável principal for autorizado a utilizar selos de um modelo especial.

*Número de selos* *(casa D)*

Tipo/comprimento: n..4

Este atributo deve ser utilizado.

MARCAS DOS SELOS *(casa D)*

Número: 99

Este grupo de dados deve ser utilizado.

*Identificação dos selos* *(casa D)*

Tipo/comprimento: an..20

Este atributo deve ser utilizado.

Tipo/comprimento: a2

Deve ser utilizado o código linguístico (LNG) que figura no anexo 37C.

Número: 9

Este grupo de dados deve ser utilizado.

| *Tipo de garantia* | *(casa n.º 52)* |
| --- | --- |
| [▼M26](http://publications.europa.eu/resource/celex/32005R0883) |  |
| Tipo/duração: na….1 |  |
| [▼M19](http://publications.europa.eu/resource/celex/32000R2787) |  |

Deve ser utilizado o código que figura no anexo 38.

Número: 99

Este grupo de dados é utilizado quando o atributo «Tipo de garantia» contém os códigos «0», «1», «2», «4» ou «9».

| *NRG* | *(casa n.º 52)* |
| --- | --- |
| [▼M20](http://publications.europa.eu/resource/celex/32001R0993) |  |
| [**►M26**](http://publications.europa.eu/resource/celex/32005R0883) Tipo/duração: na.. 24**◄** |  |

Este atributo é utilizado para indicar o número de referência da garantia (GRN) sempre que o atributo «Tipo de garantia» contiver os códigos «0», «1», «2», «4» ou «9». Nesse caso, não pode ser utilizado o atributo «Outra referência da garantia».

O número de referência da garantia (GRN) é atribuído pela estância de garantia para identificar cada garantia isolada e apresenta a estrutura seguinte:

| Campo | Conteúdo | Tipo de campo | Exemplos |
| --- | --- | --- | --- |
| 1 | Dois últimos algarismos do ano de aceitação da garantia (YY) | Numérico 2 | 97 |
| 2 | Código do país em que a garantia foi constituída (código do país ISO alfa 2) | Alfabético 2 | IT |
| 3 | Código único da aceitação dada pela estância de garantia por ano e por país | Alfanumérico 12 | 1234AB788966 |
| 4 | Número de controlo | Alfanumérico 1 | 8 |
| 5 | Código da garantia isolada por títulos (uma letra seguida de seis algarismos) ou NULL para os outros tipos de garantia | Alfanumérico 7 | A001017 |

Os campos 1 e 2 são preenchidos como acima indicado.

O campo 3 deve ser preenchido com um código único por ano e por país que identifique a aceitação da garantia pela estância de garantia. As administrações nacionais que desejem incluir no GRN o número de referência da estância de garantia podem utilizar até aos seis primeiros caracteres para inserir o número nacional da estância da garantia.

O campo 4 deve ser preenchido com um valor que funciona como número de controlo para os campos 1 a 3 do GRN. Este campo permite detectar eventuais erros aquando da leitura dos quatro primeiros campos do GRN.

O campo 5 só é utilizado quando o GRN diz respeito a uma garantia isolada por títulos registada no sistema de trânsito informatizado. Nesse caso, o campo é preenchido com o código do título.

| *Outras referências da garantia* | *(casa n.º 52)* |
| --- | --- |
| [▼M20](http://publications.europa.eu/resource/celex/32001R0993) |  |
| Tipo/comprimento: an..35 |  |

Este atributo é utilizado quando o atributo «Tipo de garantia» contém códigos diferentes de «0», «1», «2», «4» ou «9». Nesse caso, o atributo «GRN» não pode ser utilizado.

Tipo /comprimento: an4

Este atributo é utilizado nos casos em que for utilizado o atributo «GRN»; nos outros casos, este atributo é facultativo para cada Estado-Membro. Em função do tipo de garantia, é concedido pela estância de garantia, o fiador ou o responsável principal e é utilizado para identificar uma garantia específica.

Número: 1

*Não válido na CE* *(casa n.º 52)*

Tipo/comprimento: n1

Para o trânsito na Comunidade deve ser utilizado o código 0= não.

Número: 99

*Não válido para as outras partes contratantes* *(casa n.º 52)*

Tipo/comprimento: a2

O código de país que figura no anexo 37C deve ser utilizado para indicar o país da EFTA em causa.
