#### 2. Segurança da Informação

A aplicação Eucaris assegura a comunicação segura para os outros Estados-Membros e comunica com os sistemas *back-end* herdados dos Estados-Membros que utilizam a XML. Os Estados-Membros trocam mensagens directamente enviando-as ao destinatário. A central de dados de cada Estado-Membro está ligada à rede TESTA da União Europeia.

As mensagens XML enviadas via a rede são cifradas. Para tanto, é utilizada a técnica SSL (camada de conexão securizada). As mensagens enviadas ao *back-end* são mensagens textuais XML, uma vez que a conexão entre a aplicação e o *back-end* se processa num ambiente seguro.

É fornecida uma aplicação-cliente que pode ser utilizada no interior do Estado-Membro para efectuar buscas no próprio registo ou nos registos de outros Estados-Membros. Os clientes serão identificados mediante a identificação do utilizador/senha ou um certificado de cliente. A conexão ao utilizador pode ser cifrada, mas cabe a cada Estado-Membro tomar as medidas necessárias.

O esquema de segurança baseia-se numa combinação do protocolo HTTPS e a assinatura XML. No âmbito deste esquema, utiliza-se a assinatura XML para assinar todas as mensagens enviadas ao servidor e é possível autenticar o remetente da mensagem conferindo a assinatura. É utilizado um protocolo SSL unilateral (apenas um certificado de servidor) para proteger a confidencialidade e a integridade da mensagem em trânsito que oferece protecção contra tentativas de apagamento/reprodução e aditamento. Em vez de implementar, como previsto, o SSL bilateral, decidiu-se implementar a assinatura XML. A assinatura XML está mais próxima do roteiro de serviços *web* do que o SSL bilateral e tem, por conseguinte, vantagens estratégicas.

A assinatura XML pode ser implementada de diversas maneiras, mas a abordagem escolhida é utilizar a assinatura XML enquanto parte da segurança de serviços *web* (WSS). A WSS especifica a utilização da assinatura XML. Uma vez que a WSS está assente na norma SOAP, afigura-se lógico adoptar essa norma na medida do possível.

Os utilizadores da aplicação *web* Eucaris autenticam-se mediante um nome de utilizador e uma senha. Uma vez que se utiliza a norma de autenticação Windows, os Estados-Membros podem aumentar o nível de autenticação dos utilizadores, se for caso disso, mediante certificados de clientes.

A aplicação Eucaris suporta diferentes papéis de utilizador. Cada grupo tem a sua autorização específica. Por exemplo, os utilizadores (exclusivos) da funcionalidade «Acordo de Eucaris» não podem utilizar a funcionalidade «Prüm». Os serviços de administrador estão separados dos papéis de utilizadores finais normais.

A aplicação Eucaris permite o registo (*logging*) de todos os tipos de mensagens. A função de administrador permite ao administrador nacional determinar quais as mensagens que são registadas: pedidos dos utilizadores finais, pedidos recebidos de outros Estados-Membros, informações prestadas a partir dos registos nacionais, etc.

A aplicação pode ser configurada por forma a recorrer a uma base de dados interna para este efeito de registo ou a uma base de dados externa (Oracle). O tipo de mensagens a registar depende obviamente das outras facilidades de registo nos sistemas herdados e nas aplicações-cliente ligadas.

O cabeçalho de cada mensagem contém informações sobre o Estado-Membro requerente, o serviço requerente nesse Estado-Membro e o utilizador em causa. O motivo do pedido é igualmente assinalado.

Graças ao registo combinado no Estado-Membro requerente e no Estado-Membro que responde, é possível reconstituir na totalidade o intercâmbio de mensagens (p. ex. a pedido de um cidadão em causa).

O registo é configurado através do cliente *web* Eucaris (menu administração e configuração de registo). A funcionalidade de registo é efectuada pelo sistema central. Quando a função de registo está activada, a totalidade da mensagem (cabeçalho e corpo) é armazenada num registo. O nível de registo pode ser definido por serviço e pelo tipo de mensagem que passa pelo sistema central.

Níveis de registo

São possíveis os seguintes níveis de registo:

Privado — a mensagem é registada: o registo NÃO é acessível ao serviço de extracção de registos, sendo reservado ao nível nacional apenas para efeitos de auditorias e resolução de problemas.

Nada — A mensagem não fica registada.

Tipos de mensagens

O intercâmbio de informações entre Estados-Membros é composto por várias mensagens esquematizadas na figura *infra*.

Os tipos de mensagens possíveis (ilustradas na figura com o sistema central Eucaris do Estado-Membro X) são as seguintes:

1. Request to Core System_Request message by Client

2. Request to Other Member State_Request message by Core System of this Member State

3. Request to Core System of this Member State_Request message by Core System of other Member State

4. Request to Legacy Register_Request message by Core System

5. Request to Core System_Request message by Legacy Register

6. Response from Core System_Request message by Client

7. Response from Other Member State_Request message by Core System of this Member State

8. Response from Core System of this Member State_Request message by other Member State

9. Response from Legacy Register_Request message by Core System

10. Response from Core System_Request message by Legacy Register

— Pedido de informação do Estado-Membro X enviado ao Estado-Membro Y — setas azuis. Este pedido/resposta é composto por mensagens do tipo 1, 2, 7 e 6, respectivamente.

— Pedido de informação do Estado-Membro Z enviado ao Estado-Membro X — setas vermelhas. Este pedido/resposta é composto por mensagens do tipo 3, 4, 9 e 8, respectivamente.

— Pedido de informação do registo herdado para o respectivo sistema central (esta rota inclui um pedido de um cliente por detrás do registo herdado) — setas verdes. Este tipo de pedido é composto por mensagens do tipo 5 e 10.

Não é utilizado nenhum módulo de segurança do equipamento

Um módulo de segurança do equipamento (HMS — *Hardware Security Module*) fornece uma boa protecção para a chave utilizada para assinar mensagens e identificar servidores e aumenta o nível geral de segurança. Todavia, a sua aquisição/manutenção é onerosa e não há requisitos para optar para um FIPS 140-2 nível 2 ou HSM do nível 3. Uma vez que se utiliza uma rede fechada que atenua os riscos de forma eficaz, ficou decidido não utilizar um HMS no início. Se for necessário, por exemplo para efeitos de acreditação, pode ser acrescentado à arquitectura.
