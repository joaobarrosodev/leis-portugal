#### 3.1. Criação e distribuição de chaves

As chaves RSA devem ser criadas segundo três níveis hierárquicos de funcionamento:

— nível europeu,

— nível nacional,

— nível do equipamento ou aparelho.

A nível europeu, é criado um único par de chaves (EUR.SK e EUR.PK). A chave privada europeia é utilizada para certificar (ou seja, homologar) as chaves públicas dos Estados-Membros. Devem ser mantidos registos de todas as chaves certificadas. Estas funções são asseguradas por um organismo europeu de certificação (ou de homologação), sob a autoridade e a responsabilidade da Comissão Europeia.

A nível nacional (ou nível de Estado-Membro), é criado um par de chaves (MS.SK e MS.PK) para cada Estado-Membro. As chaves públicas dos Estados-Membros são certificadas pelo organismo europeu de certificação. A chave privada de um Estado-Membro é utilizada para certificar as chaves públicas introduzidas no equipamento (VU ou cartão tacográfico). Devem ser mantidos, juntamente com a identificação do equipamento, registos de todas as chaves públicas certificadas que a ele se destinem. Estas funções são asseguradas por um organismo nacional de certificação. Um Estado-Membro pode modificar regularmente o seu par de chaves.

A nível do equipamento, é criado um único par de chaves (EQT.SK e EQT.PK), que se introduz em cada aparelho. As chaves públicas do equipamento são certificadas pelo organismo nacional de certificação. Estas funções podem ser asseguradas por fabricantes ou personalizadores do equipamento ou por autoridades do Estado-Membro. Este par de chaves é utilizado para autenticação, assinatura digital e serviços de cifragem.

Durante a criação, o eventual encaminhamento e a memorização, deve ser mantida a confidencialidade das chaves privadas.

O quadro seguinte sintetiza o fluxo dos dados neste processo:

Para efeitos de ensaio do equipamento (ensaios de interoperabilidade incluídos), o organismo europeu de certificação deve criar um outro par único de chaves europeias de ensaio e pelo menos dois pares de chaves nacionais de ensaio, cujas chaves públicas serão certificadas com a chave privada europeia de ensaio. Os fabricantes devem introduzir, no equipamento que é objecto dos ensaios de homologação de tipo, as chaves de ensaio certificadas por uma destas chaves nacionais de ensaio.

A confidencialidade das três chaves TDES a seguir descritas deve ser adequadamente mantida durante a geração, o eventual transporte e o armazenamento.

Para que os aparelhos de controlo cumpram a norma ISO 16844, as autoridades competentes em matéria de certificação e a nível europeu e a nível de cada Estado-Membro devem, complementarmente, assegurar o seguinte:

A autoridade europeia de certificação gera KmVU e KmWC, duas chaves Triple DES independentes e únicas, e gera Km como:

Mediante um procedimento adequadamente securizado, envia seguidamente estas chaves às autoridades de certificação de cada Estado-Membro, a seu pedido.

A autoridade de certificação de cada Estado-Membro:

— utiliza Km para encriptar dados dos sensores de movimentos pedidos pelos seus fabricantes (esses dados são definidos na norma ISO 16844-3),

— mediante um procedimento adequadamente securizado, envia KmVU aos fabricantes de unidades-veículo, para inserção nestas últimas,

— assegura a inserção de KmWC em todos os cartões de centro de ensaio (SensorInstallationSecData no ficheiro elementar Sensor_Installation_Data), durante a personalização do cartão.

No âmbito do processo de autenticação mútua, as VU e os cartões tacográficos devem criar e intercambiar os dados necessários para elaborar uma chave de sessão DES tripla comum. A confidencialidade deste intercâmbio de dados deve ser protegida por meio de um mecanismo de criptagem RSA.

Esta chave será utilizada em todas as operações criptográficas subsequentes, por meio do envio seguro de mensagens. A sua validade termina no final da sessão (retirada ou reinicialização do cartão) e/ou ao cabo de 240 utilizações (uma utilização da chave = um comando que utilize o envio seguro de mensagens, transmitido ao cartão e seguido da correspondente resposta).
