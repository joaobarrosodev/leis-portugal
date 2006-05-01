#### 2.2. Protocolo de descarregamento dos dados

O protocolo é estruturado numa base «mestre-escravo» (ou principal/secundário), em que o IDE desempenha o papel de mestre e a VU o de escravo.

A estrutura, os tipos e o fluxo da mensagem baseiam-se principalmente no Keyword protocol 2000 (KWP) (norma ISO 14230-2 Road vehicles — Diagnostic systems — Keyword protocol 2000 — Part 2: Data link layer).

O nível de aplicação (application layer) baseia-se principalmente no actual projecto da norma ISO 14229-1 (Road vehicles — Diagnostic systems — Part 1: Diagnostic services, version 6 of 22 February 2001).

Todas as mensagens intercambiadas entre o IDE e a VU são formatadas com uma estrutura que consiste em três partes:

— cabeçalho, composto por um byte de formato (FMT), um byte-alvo (TGT), um byte-fonte (SRC) e, possivelmente, um byte de comprimento (LEN),

— campo de dados, composto por um byte de identificador de serviço (SID) e um número variável de bytes de dados, que podem incluir um byte opcional de sessão de diagnóstico (DS_) ou um byte opcional de parâmetro de transferência (TRTP ou TREP),

— soma de teste, composta por um byte de soma de teste (CS).

| Cabeçalho | Campo de dados | soma de teste |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FMT | TGT | SRC | LEN | SID | DATA | … | … | … | CS |
| 4 bytes | Máx. 255 bytes | 1 byte |  |  |  |  |  |  |  |

Os bytes TGT e SRC representam o endereço físico do destinatário e do emitente da mensagem. Os valores são F0 Hex para o IDE e EE Hex para a VU.

O byte LEN é o comprimento (número de bits) da parte campo de dados.

O byte soma de teste é o módulo 256 da série soma de 8 bits de todos os bytes da mensagem, excluindo o próprio CS.

Os bytes FMT, SID, DS_, TRTP e TREP serão definidos adiante.

No caso de os dados a transmitir pela mensagem serem mais longos do que os espaços disponíveis na parte campo de dados, a mensagem é enviada em diversas sub-mensagens, cada uma das quais contém um cabeçalho, os mesmos SID e TREP e um contador de sub-mensagem de 2 bytes indicando o número da sub-mensagem no contexto da mensagem total. Para efeitos de verificar erros e abortar, o IDE acusa cada uma das sub-mensagens. O IDE pode aceitar a sub-mensagem, pedir a sua retransmissão, pedir o recomeço à VU ou abortar a transmissão.

Se a última sub-mensagem contiver exactamente 255 bytes no campo de dados, deve ser apensa uma sub-mensagem final com um campo de dados vazio (exceptuando SID, TREP e o contador dessa sub-mensagem), para indicar que terminou a mensagem.

Exemplo:

| Cabeçalho | SID | TREP | Mensagem | CS |
| --- | --- | --- | --- | --- |
| 4 bytes | Comprimento superior a 255 bytes |  |  |  |

| Cabeçalho | SID | TREP | 00 | 01 | Sub-mensagem 1 | CS |
| --- | --- | --- | --- | --- | --- | --- |
| 4 bytes | 255 bytes |  |  |  |  |  |

| Cabeçalho | SID | TREP | 00 | 02 | Sub-mensagem 2 | CS |
| --- | --- | --- | --- | --- | --- | --- |
| 4 bytes | 255 bytes |  |  |  |  |  |

| Cabeçalho | SID | TREP | xx | yy | Sub-mensagem n | CS |
| --- | --- | --- | --- | --- | --- | --- |
| 4 bytes | Menos de 255 bytes |  |  |  |  |  |

| Cabeçalho | SID | TREP | 00 | 01 | Sub-mensagem 1 | CS |
| --- | --- | --- | --- | --- | --- | --- |
| 4 bytes | 255 bytes |  |  |  |  |  |

| Cabeçalho | SID | TREP | 00 | 02 | Sub-mensagem 2 | CS |
| --- | --- | --- | --- | --- | --- | --- |
| 4 bytes | 255 bytes |  |  |  |  |  |

| Cabeçalho | SID | TREP | xx | yy | Sub-mensagem n | CS |
| --- | --- | --- | --- | --- | --- | --- |
| 4 bytes | 255 bytes |  |  |  |  |  |

| Cabeçalho | SID | TREP | xx | yy+1 | CS |
| --- | --- | --- | --- | --- | --- |
| 4 bytes | 4 bytes |  |  |  |  |

O protocolo de comunicação para descarregamento de dados entre a VU e o IDE exige o intercâmbio de 8 tipos diferentes de mensagens.

O quadro seguinte sintetiza essas mensagens:

|  | Máx. 4 bytes Cabeçalho | Máx. 255 bytes Dados | 1 byte Soma de teste |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IDE -> | <- VU | FMT | TGT | SRC | LEN | SID | DS_/TRTP | DATA | CS |
| Start Communication Request | 81 | EE | F0 |  | 81 |  |  | E0 |  |
| Positive Response Start Communication | 80 | F0 | EE | 03 | C1 |  | 8F,EA | 9B |  |
| Start Diagnostic Session Request | 80 | EE | F0 | 02 | 10 | 81 |  | F1 |  |
| Positive Response Start Diagnostic | 80 | F0 | EE | 02 | 50 | 81 |  | 31 |  |
| Link Control Service |  |  |  |  |  |  |  |  |  |
| Verify Baud Rate (stage 1) |  |  |  |  |  |  |  |  |  |
| 9 600 Bd | 80 | EE | F0 | 04 | 87 |  | 01,01,01 | EC |  |
| 19 200 Bd | 80 | EE | F0 | 04 | 87 |  | 01,01,02 | ED |  |
| 38 400 Bd | 80 | EE | F0 | 04 | 87 |  | 01,01,03 | ED |  |
| 57 600 Bd | 80 | EE | F0 | 04 | 87 |  | 01,01,04 | EF |  |
| 115 200 Bd | 80 | EE | F0 | 04 | 87 |  | 01,01,05 | F0 |  |
| Positive Response Verify Baud Rate | 80 | F0 | EE | 02 | C7 |  | 01 | 28 |  |
| Transition Baud Rate (stage 2) | 80 | EE | F0 | 03 | 87 |  | 02,03 | ED |  |
| Request Upload | 80 | EE | F0 | 0A | 35 |  | 00,00,00,00,00,FF,FF,FF,FF | 99 |  |
| Positive Response Request Upload | 80 | F0 | EE | 03 | 75 |  | 00,FF | D5 |  |
| Transfer Data Request |  |  |  |  |  |  |  |  |  |
| Panorâmica | 80 | EE | F0 | 02 | 36 | 01 |  | 97 |  |
| Actividades | 80 | EE | F0 | 06 | 36 | 02 | Fecha | CS |  |
| Incidentes e falhas | 80 | EE | F0 | 02 | 36 | 03 |  | 99 |  |
| Velocidade detalhada | 80 | EE | F0 | 02 | 36 | 04 |  | 9A |  |
| Dados técnicos | 80 | EE | F0 | 02 | 36 | 05 |  | 9B |  |
| Descarregamento do cartão | 80 | EE | F0 | 02 | 36 | 06 |  | 9C |  |
| Positive Response Transfer Data | 80 | F0 | EE | Len | 76 | TREP | Dados | CS |  |
| Request Transfer Exit | 80 | EE | F0 | 01 | 37 |  |  | 96 |  |
| Positive Response Request Transfer Exit | 80 | F0 | EE | 01 | 77 |  |  | D6 |  |
| Stop Communication Request | 80 | EE | F0 | 01 | 82 |  |  | E1 |  |
| Positive Response Stop Communication | 80 | F0 | EE | 01 | C2 |  |  | 21 |  |
| Acknowledge sub message | 80 | EE | F0 | Len | 83 |  | Datos | CS |  |
| Negative Responses |  |  |  |  |  |  |  |  |  |
| Rejeição geral | 80 | F0 | EE | 03 | 7F | Sid pet. | 10 | CS |  |
| Serviço não suportado | 80 | F0 | EE | 03 | 7F | Sid Req | 11 | CS |  |
| Sub-função não suportada | 80 | F0 | EE | 03 | 7F | Sid Req | 12 | CS |  |
| Comprimento de mensagem incorrecto | 80 | F0 | EE | 03 | 7F | Sid Req | 13 | CS |  |
| Condições incorrectas ou erro de sequência do pedido | 80 | F0 | EE | 03 | 7F | Sid Req | 22 | CS |  |
| Pedido fora do alcance | 80 | F0 | EE | 03 | 7F | Sid Req | 31 | CS |  |
| Carregamento não aceite | 80 | F0 | EE | 03 | 7F | Sid Req | 50 | CS |  |
| Resposta pendente | 80 | F0 | EE | 03 | 7F | Sid Req | 78 | CS |  |
| Dados não disponíveis | 80 | F0 | EE | 03 | 7F | Sid Req | FA | CS |  |
| Notas: — Sid Req = o SID do correspondente pedido; Lid Req = o LID do correspondente pedido. — TREP = o TRTP do pedido correspondente. — As células a negro indicam que nada é transmitido. — O termo «carregamento» (visto do IDE) é utilizado para compatibilidade com a norma ISO 14229. Significa o mesmo que «descarregamento» (visto da VU). — Contadores de sub-mensagens potenciais de 2 bytes não figuram neste quadro. |  |  |  |  |  |  |  |  |  |

Esta mensagem (pedido de começo da comunicação) é emitida pelo IDE para estabelecer o elo de comunicação com a VU. As comunicações iniciais são sempre executadas a 9 600 báudios (até o ritmo dos báudios ser alterado por meio dos serviços competentes de controlo de elo).

Esta mensagem é emitida pela VU em resposta positiva a um pedido de começo da comunicação. Inclui os 2 bytes-chave ′8F′ e ′EA′, o que indica que a unidade suporta o protocolo com cabeçalho, incluindo informação sobre o alvo, a fonte e o comprimento.

Esta mensagem é emitida pelo IDE para pedir uma nova sessão de diagnóstico com a VU. A sub-função «default session» ou «sessão por defeito» (81 Hex) indica que vai ser aberta uma sessão normal de diagnóstico.

Esta mensagem é enviada pela VU em resposta positiva ao pedido de sessão de diagnóstico (Diagnostic Session Request).

Este serviço de controlo de elo é utilizado pelo IDE para iniciar uma modificação no ritmo dos báudios, o que ocorre em duas fases. Na primeira fase, o IDE propõe a modificação do ritmo dos báudios, indicando o novo ritmo. Ao receber uma mensagem positiva da VU, o IDE envia-lhe a confirmação da modificação no ritmo dos báudios (segunda fase) e adopta o novo ritmo. Depois de receber a confirmação, a VU passa, por sua vez, para o novo ritmo dos báudios.

Esta mensagem é emitida pela VU em resposta positiva ao pedido de serviço de controlo de elo (Link Control Service), o qual tinha constituído a primeira fase. Note-se que não é dada resposta ao pedido de confirmação, que constituiu a segunda fase.

O IDE emite esta mensagem para especificar à VU que é pedida uma operação de descarregamento. Em cumprimento da norma ISO 14229, são incluídos elementos sobre o endereço, o tamanho e o formato dos dados pedidos. Como o IDE os desconhece antes de um descarregamento, o endereço da memória é colocado em 0, o formato é desencriptado e descomprimido e o tamanho da memória é fixado no máximo.

Esta mensagem é enviada pela VU para indicar ao IDE que está pronta para descarregar dados. Em cumprimento da norma ISO 14229, nesta mensagem de resposta positiva são incluídos dados que indicam ao IDE que as futuras mensagens de Positive Response Transfer Data (resposta positiva ao pedido de transferência de dados) incluirão no máximo 00FF hex bytes.

Esta mensagem (pedido de transferência de dados) é enviada pelo IDE para especificar à VU o tipo dos dados que devem ser descarregados. O tipo de transferência é indicado por um Transfer Request Parameter (TRTP ou parâmetro de pedido de transferência) de um byte.

Há seis tipos de transferência de dados:

— Panorâmica (TRTP 01),

— Actividades de uma data especificada (TRTP 02),

— Incidentes e falhas (TRTP 03),

— Velocidade detalhada (TRTP 04),

— Dados técnicos (TRTP 05),

— Descarregamento do cartão (TRTP 06).

Durante uma sessão de descarregamento, o IDE tem obrigatoriamente de pedir a transferência de dados panorâmica (TRTP 01), pois só assim os certificados da VU são registados no ficheiro descarregado (e pode ser verificada a assinatura digital).

No segundo caso (TRTP 02), a mensagem Transfer Data Request inclui a indicação do dia de calendário a descarregar (formato *TimeReal*).

Esta mensagem é enviada pela VU em resposta positiva ao pedido de transferência de dados (Transfer Data Request). Contém os dados pedidos, com um TREP (Transfer Response Parameter ou parâmetro de resposta de transferência) correspondente ao TRTP do pedido.

No primeiro caso (TRTP 01), a VU envia dados para ajudar o operador do IDE a escolher os que pretende descarregar mais tarde. É a seguinte a informação contida nesta mensagem:

— certificados de segurança,

— identificação do veículo,

— data e hora actuais da VU,

— data descarregável mínima e máxima (dados da VU),

— indicação de presença de cartões na VU,

— descarregamento prévio para uma empresa,

— bloqueios de empresa,

— controlos prévios.

Esta mensagem (saída do pedido de transferência) é enviada pelo IDE para informar a VU de que a sessão de descarregamento está terminada.

Esta mensagem é enviada pela VU para acusar a mensagem Request Transfer Exit.

Esta mensagem é enviada pelo IDE para desligar o elo de comunicação com a VU.

Esta mensagem é enviada pela VU para acusar a mensagem Stop Communication Request.

Esta mensagem é enviada pelo IDE para confirmar a recepção de cada parte de uma mensagem que seja transmitida sob a forma de diversas sub-mensagens. O campo de dados contém o SID recebido da VU e um código de 2 bytes, a saber:

— MsgC + 1 acusa a recepção correcta da sub-mensagem n.º MsgC.

— MsgC indica um problema na recepção da sub-mensagem n.º MsgC.

— FFFF pede que a mensagem seja interrompida.

A última sub-mensagem de uma mensagem (byte LEN < 255) pode ser acusada por intermédio de qualquer um destes códigos, ou não ser acusada.

É a seguinte a resposta da VU que consiste em diversas sub-mensagens:

— Positive Response Transfer Data (SID 76).

Quando a VU não consegue satisfazer os pedidos contidos nas mensagens supramencionadas, envia esta mensagem. O campo de dados desta mensagem contém o SID da resposta (7F), o SID do pedido e um código que especifica a razão da resposta negativa. São os seguintes os códigos disponíveis:

— 10 rejeição geral

— 11 serviço não suportado

— 12 sub-função não suportada

— 13 comprimento de mensagem incorrecto

— 22 condições incorrectas ou erro de sequência do pedido

— 31 pedido fora de alcance

— 50 carregamento não aceite

— 78 resposta pendente

— FA dados não disponíveis

É o seguinte o fluxo típico de mensagens durante um procedimento normal de descarregamento de dados:

| IDE |  | VU |
| --- | --- | --- |
| Start Communication Request |  |  |
|  |  | Positive Response |
| Start Diagnostic Service Request |  |  |
|  |  | Positive Response |
| Request Upload |  |  |
|  |  | Positive Response |
| Transfer Data Request Overview |  |  |
|  |  | Positive Response |
| Transfer Data Request #2 |  |  |
|  |  | Positive Response #1 |
| Acknowledge Sub Message #1 |  |  |
|  |  | Positive Response #2 |
| Acknowledge Sub Message #2 |  |  |
|  |  | Positive Response #m |
| Acknowledge Sub Message #m |  |  |
|  |  | Positive Response (Data Field < 255 Bytes) |
| Acknowledge Sub Message (optional) |  |  |
| … |  |  |
| Transfer Data Request #n |  |  |
|  |  | Positive Response |
| Request Transfer Exit |  |  |
|  |  | Positive Response |
| Stop Communication Request |  |  |
|  |  | Positive Response |

Durante o funcionamento normal, destacam-se os parâmetros de tempo indicados no esquema seguinte:

*Figura 1* **Fluxo de mensagens, cronologia**

Sendo:

| P1 | = | intervalo inter-bytes para a resposta da VU. |
| --- | --- | --- |

| P2 | = | intervalo entre o final do pedido do IDE e o começo da resposta da VU, ou entre o final da acusação por parte do IDE e o começo da resposta seguinte da VU. |
| --- | --- | --- |

| P3 | = | intervalo entre o final da resposta da VU e o começo do novo pedido do IDE, ou entre o final da resposta da VU e o começo da acusação por parte do IDE, ou ainda entre o final do pedido do IDE e o começo de novo pedido do IDE se a VU não responder. |
| --- | --- | --- |

| P4 | = | intervalo inter-bytes para o pedido do IDE. |
| --- | --- | --- |

| P5 | = | valor alargado de P3 para descarregamento de cartões. |
| --- | --- | --- |

Os valores autorizados para os parâmetros de tempo são indicados na tabela seguinte (conjunto de parâmetros de tempo alargado do KWP, utilizado em caso de endereçamento físico para maior rapidez de comunicação):

| Parâmetro de tempo | Limite inferior (ms) | Limite superior (ms) |
| --- | --- | --- |
| P1 | 0 | 20 |
| P2 | 20 | 1 000 [(^*1^)](http://publications.europa.eu/resource/cellar/3a834f6f-b434-4796-a09f-526ab760bc80.0041.02/DOC_1#E0026) |
| P3 | 10 | 5 000 |
| P4 | 5 | 20 |
| P5 | 10 | 20 minutos |
| (^*1^) Se a VU responder com uma Negative Response contendo um código que signifique «pedido correctamente recebido, resposta pendente», este valor é alargado para o mesmo limite superior de P3. |  |  |

Se ocorrer um erro durante o intercâmbio de mensagens, o fluxo é modificado, consoante o equipamento que tiver detectado o erro e a mensagem que lhe tiver dado origem.

Nas figuras 2 e 3 são indicados os procedimentos de tratamento de erros, respectivamente para a VU e para o IDE.

Se o IDE detectar um erro durante a fase Start Communication («iniciar comunicação»), quer pela cronologia quer pela sucessão de bits, aguarda durante um período P3mín antes de emitir novamente o pedido.

Se a VU detectar um erro na sequência proveniente do IDE, não envia qualquer resposta e aguarda nova mensagem Start Communication Request durante um período P3máx.

Podem ser definidas duas áreas distintas de tratamento de erros:

1. **A VU detecta um erro de transmissão do IDE**

2. **O IDE detecta um erro de transmissão da VU**

Esta secção especifica o conteúdo (ou teor) dos campos de dados das várias mensagens de resposta positiva.

Os elementos de dado são definidos no apêndice 1 (DICIONÁRIO DE DADOS).

O campo de dados da mensagem «Positive Response Transfer Data Overview» fornece os seguintes dados, segundo a ordem indicada, sob o SID 76 Hex e o TREP 01 Hex e com uma divisão e uma contagem adequadas das sub-mensagens:

O campo de dados da mensagem «Positive Response Transfer Data Activities» fornece os seguintes dados, segundo a ordem indicada, sob o SID 76 Hex e o TREP 02 Hex e com uma divisão e uma contagem adequadas das sub-mensagens:

O campo de dados da mensagem «Positive Response Transfer Data Events and Faults» fornece os seguintes dados, segundo a ordem indicada, sob o SID 76 Hex e o TREP 03 Hex e com uma divisão e uma contagem adequadas das sub-mensagens:

O campo de dados da mensagem «Positive Response Transfer Data Detailed Speed» fornece os seguintes dados, segundo a ordem indicada, sob o SID 76 Hex e o TREP 04 Hex e com uma divisão e uma contagem adequadas das sub-mensagens:

O campo de dados da mensagem «Positive Response Transfer Data Technical Data» fornece os seguintes dados, segundo a ordem indicada, sob o SID 76 Hex e o TREP 05 Hex e com uma divisão e uma contagem adequadas das sub-mensagens:
