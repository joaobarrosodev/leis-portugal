#### 3.6. Descrição dos comandos

O presente capítulo incide nos comandos obrigatórios para os cartões tacográficos.

O apêndice 11 (Mecanismos comuns de segurança) indica elementos adicionais, com importância para as operações criptográficas em causa.

Todos os comandos são descritos independentemente do protocolo utilizado (T=0 ou T=1). Os bytes de APDU CLA, INS, P1, P2, Lc e Le são sempre indicados. Se Lc ou Le não forem necessários para o comando descrito, surgem em branco os respectivos valor, comprimento e descrição.

Sendo pedidos ambos os bytes de comprimento (Lc e Le), o comando descrito tem de ser dividido em duas partes se o IFD utilizar o protocolo T=0: o IFD envia o comando tal como descrito com P3=Lc+dados, e em seguida envia um comando GET_RESPONSE (ver ponto 3.6.6) com P3=Le.

Sendo pedidos ambos os bytes de comprimento e Le=0 (envio seguro de mensagens):

— ao utilizar o protocolo T=1, o cartão responde a Le=0 enviando todos os dados de saída (output data) disponíveis;

— ao utilizar o protocolo T=0, o IFD envia o primeiro comando com P3=Lc + dados, o cartão responde (a este implícito Le=0) pelos bytes de estatuto ′61La′, onde La é o número de bytes de resposta disponíveis; o IFD gera então um comando GET RESPONSE com P3=La para ler os dados.

Este comando cumpre a norma ISO/CEI 7816-4, mas tem uma utilização restrita, a comparar com o comando definido na norma.

O comando SELECT FILE é utilizado para:

— seleccionar uma aplicação DF (tem de ser utilizada selecção por nome)

— seleccionar um ficheiro elementar correspondente ao ID do ficheiro apresentado.

Este comando permite seleccionar um DF de aplicação no cartão.

Este comando pode ser executado a partir de qualquer ponto na estrutura do ficheiro (depois da ATR ou em qualquer momento).

A selecção de uma aplicação reinicializa (restabelece) o ambiente de segurança vigente. Executada a selecção da aplicação, mais nenhuma chave pública em curso é seleccionada, e a anterior chave de sessão deixa de estar disponível para envio seguro de mensagens. A condição de acesso AUT perde-se igualmente.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ |  |
| INS | 1 | ′A4h′ |  |
| P1 | 1 | ′04h′ | Selecção por nome (AID) |
| P2 | 1 | ′0Ch′ | Nenhuma resposta esperada |
| Lc | 1 | ′NNh′ | Número de bytes enviados ao cartão (comprimento da AID): ′06h′ para a aplicação tacográfica |
| #6-#(5+NN) | NN | ′XX..XXh′ | AID: ′FF 54 41 43 48 4F′ para a aplicação tacográfica |

Não é necessária resposta ao comando SELECT FILE (Le ausente em T=1, ou não é pedida resposta em T=0).

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se a aplicação correspondente ao AID não for encontrada, o estado de processamento devolvido é ′6A82′.

— Em T=1, se o byte Le estiver presente, o estado devolvido é ′6700′.

— Em T=0, se for pedida uma resposta depois do comando SELECT FILE, o estado devolvido é ′6900′.

— Se a aplicação seleccionada for considerada corrompida (o erro de integridade é detectado nos atributos do ficheiro), o estado de processamento devolvido é ′6400′ ou ′6581′.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ |  |
| INS | 1 | ′A4h′ |  |
| P1 | 1 | ′02h′ | Selecção de um EF sob o DF em curso |
| P2 | 1 | ′0Ch′ | Nenhuma resposta esperada |
| Lc | 1 | ′02h′ | Número de bytes enviados ao cartão |
| #6-#7 | 2 | ′XXXXh′ | Identificador de ficheiro |

Não é necessária resposta ao comando SELECT FILE (Le ausente em T=1, ou não é pedida resposta em T=0).

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se o ficheiro correspondente ao identificador não for encontrado, o estado de processamento devolvido é ′6A82′.

— Em T=1, se o byte Le estiver presente, o estado devolvido é ′6700′.

— Em T=0, se for pedida uma resposta depois do comando SELECT FILE, o estado devolvido é ′6900′.

— Se o ficheiro seleccionado for considerada corrompido (o erro de integridade é detectado nos atributos do ficheiro), o estado de processamento devolvido é ′6400′ ou ′6581′.

Este comando cumpre a norma ISO/CEI 7816-4, mas tem uma utilização restrita, a comparar com o comando definido na norma.

O comando READ BINARY é utilizado para ler dados de ficheiros transparentes.

A resposta do cartão consiste em devolver os dados lidos, opcionalmente encapsulados numa estrutura de envio seguro de mensagens.

O comando só pode ser executado se o estatuto de segurança satisfizer os atributos de segurança definidos para o EF relativamente à função READ.

Este comando permite ao IFD ler dados do EF seleccionado de momento, sem envio seguro de mensagens.

A leitura de dados de um ficheiro marcado como «criptado» não deve ser possível por intermédio deste comando.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ | Não pedido envio seguro de mensagens |
| INS | 1 | ′B0h′ |  |
| P1 | 1 | ′XXh′ | Desvio em bytes desde início do ficheiro: byte mais significativo |
| P2 | 1 | ′XXh′ | Desvio em bytes desde início do ficheiro: byte menos significativo |
| Le | 1 | ′XXh′ | Comprimento dos dados esperados: número de bytes a ler |

Nota: o bit 8 de P1 deve ser colocado em 0.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| #1-#X | X | ′XX..XXh′ | Dados lidos |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se não for seleccionado nenhum EF, o estado de processamento devolvido é ′6986′.

— Se o controlo de acesso do ficheiro seleccionado não for satisfeito, o comando é interrompido com ′6982′.

— Se o desvio não for compatível com a dimensão do EF (desvio > dimensão EF), o estado de processamento devolvido é ′6B00′.

— Se a dimensão dos dados a ler não for compatível com a dimensão do EF (desvio + Le > dimensão EF), o estado de processamento devolvido é ′6700′ ou ′6Cxx′, onde ′xx′ indica o comprimento exacto.

— Se for detectado um erro de integridade nos atributos do ficheiro, o cartão considera o ficheiro corrompido e irrecuperável e o estado de processamento devolvido é ′6400′ ou ′6581′.

— Se for detectado um erro de integridade nos dados memorizados, o cartão devolve os dados pedidos e o estado de processamento devolvido é ′6281′.

Este comando permite ao IFD ler dados do EF seleccionado de momento, com envio seguro de mensagens, a fim de verificar a integridade dos dados recebidos e proteger a sua confidencialidade caso o EF esteja marcado como «criptado».

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′0Ch′ | Pedido envio seguro de mensagens |
| INS | 1 | ′B0h′ | INS |
| P1 | 1 | ′XXh′ | P1 (desvio em bytes desde início do ficheiro): byte mais significativo |
| P2 | 1 | ′XXh′ | P2 (desvio em bytes desde início do ficheiro): byte menos significativo |
| Lc | 1 | ′09h′ | Comprimento dos dados de entrada para envio seguro de mensagens |
| #6 | 1 | ′97h′ | TLE: marcador (tag) para a especificação do comprimento esperado |
| #7 | 1 | ′01h′ | LLE: comprimento do comprimento esperado |
| #8 | 1 | ′NNh′ | Especificaç. do comprim. esperado (Le original): número de bytes a ler |
| #9 | 1 | ′8Eh′ | TCC: etiqueta ou marcador (tag) para soma criptográfica de teste |
| #10 | 1 | ′04h′ | LCC: comprimento da soma criptográfica de teste infra |
| #11-#14 | 4 | ′XX..XXh′ | Soma criptográfica de teste (4 bytes mais significativos) |
| Le | 1 | ′00h′ | Cf. norma ISO/CEI 7816-4 |

Mensagem de resposta se o EF não estiver marcado como «criptado» e o formato de entrada do envio seguro de mensagens estiver correcto:

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| #1 | 1 | ′81h′ | TPV: etiqueta/marcador (tag) para dados de valor simples |
| #2 | L | ′NNh′ ou ′81 NNh′ | LPV: comprimento dos dados devolvidos (= Le original) L é 2 bytes se LPV > 127 bytes |
| #(2+L)-#(1+L+NN) | NN | ′XX..XXh′ | Valor de dado simples |
| #(2+L+NN) | 1 | ′8Eh′ | TCC: marcador para soma criptográfica de teste |
| #(3+L+NN) | 1 | ′04h′ | LCC: comprimento da soma criptográfica de teste infra |
| #(4+L+NN)-#(7+L+NN) | 4 | ′XX..XXh′ | Soma criptográfica de teste (4 bytes mais significativos) |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

Mensagem de resposta se o EF estiver marcado como «criptado» e o formato de entrada do envio seguro de mensagens estiver correcto:

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| #1 | 1 | ′87h′ | TPI CG: marcador (tag) para dados criptados (criptograma) |
| #2 | L | ′MMh′ ou ′81 MMh′ | LPI CG: comprimento dos dados criptados devolvidos ( do Le original do comando devido a preenchimento) L é 2 bytes se LPI CG> 127 bytes |
| #(2+L)-#(1+L+MM) | MM | ′01XX..XXh′ | Dados criptados: indicador de enchimento e criptograma |
| #(2+L+MM) | 1 | ′8Eh′ | TCC: etiqueta ou marcador para soma criptográfica de teste |
| #(3+L+MM) | 1 | ′04h′ | LCC: comprimento da soma criptográfica de teste infra |
| #(4+L+MM)-#(7+L+MM) | 4 | ′XX..XXh′ | Soma criptográfica de teste (4 bytes mais significativos) |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

Os dados criptados devolvidos contêm um primeiro byte que indica o modo de preenchimento utilizado. Para a aplicação tacográfica, o indicador de preenchimento toma sempre o valor ′01h′, indicando que o modo de preenchimento utilizado é o especificado na norma ISO/CEI 7816-4 (um byte com o valor ′80h′, seguido de alguns bytes nulos: ISO/CEI 9797, método 2).

Os estados de processamento «regular», descritos relativamente ao comando READ BINARY sem envio seguro de mensagens (ver ponto 3.6.2.1), podem ser devolvidos utilizando as estruturas de mensagem de resposta acima descritas.

Podem ocorrer alguns erros especificamente relacionados com o envio seguro de mensagens. Em tal caso, o estado de processamento é simplesmente devolvido, sem ser envolvida nenhuma estrutura de envio seguro de mensagens:

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se não estiver disponível nenhuma chave de sessão em curso, o estado de processamento ′6A88′ é devolvido, o que acontece se a chave de sessão não tiver ainda sido gerada ou se a sua validade tiver expirado (neste caso, o IFD deve voltar a desencadear um processo de autenticação mútua para criar uma nova chave de sessão).

— Se no formato de envio seguro de mensagens faltarem alguns objectos de dado esperados (cf. especificação supra), o estado de processamento ′6987′ é devolvido: este erro ocorre se faltar um marcador ou etiqueta (tag) esperado ou se o corpo do comando não for construído adequadamente.

— Se alguns objectos de dado estiverem incorrectos, o estado de processamento devolvido é ′6988′: este erro ocorre se todos os marcadores (tags) requeridos estiverem presentes mas alguns comprimentos forem diferentes dos esperados.

— Se falhar a verificação da soma criptográfica de teste, o estado de processamento devolvido é ′6688′.

Este comando cumpre a norma ISO/CEI 7816-4, mas tem uma utilização restrita, a comparar com o comando definido na norma.

A mensagem de comando UPDATE BINARY inicia a actualização ou update (erase + write) dos bits já presentes num binário EF com os bits dados no comando APDU.

O comando só pode ser executado se o estatuto de segurança satisfizer os atributos de segurança definidos para o EF para a função UPDATE (se o controlo do acesso à função UPDATE incluir PRO SM, deve ser acrescentado ao comando um envio seguro de mensagens).

Este comando permite ao IFD escrever dados no EF seleccionado de momento, sem o cartão verificar a integridade dos dados recebidos. Este modo simples só é autorizado se o ficheiro correspondente não estiver marcado como «criptado».

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ | Não pedido envio seguro de mensagens |
| INS | 1 | ′D6h′ |  |
| P1 | 1 | ′XXh′ | Desvio em bytes desde início do ficheiro: byte mais significativo |
| P2 | 1 | ′XXh′ | Desvio em bytes desde início do ficheiro: byte menos significativo |
| Lc | 1 | ′NNh′ | Comprim. Lc dos dados a actualizar: número de bytes a escrever |
| #6-#(5+NN) | NN | ′XX..XXh′ | Dados a escrever |

Nota: o bit 8 de P1 deve ser colocado em 0.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se não for seleccionado nenhum EF, o estado de processamento devolvido é ′6986′.

— Se o controlo de acesso do ficheiro seleccionado não for satisfeito, o comando é interrompido com ′6982′.

— Se o desvio não for compatível com a dimensão do EF (desvio > dimensão EF), o estado de processamento devolvido é ′6B00′.

— Se a dimensão dos dados a escrever não for compatível com a dimensão do EF (desvio + Le > dimensão EF), o estado de processamento devolvido é ′6700′.

— Se for detectado um erro de integridade nos atributos do ficheiro, o cartão considera o ficheiro corrompido e irrecuperável e o estado de processamento devolvido é ′6400′ ou ′6500′.

— Se a escrita não tiver êxito, o estado de processamento devolvido é ′6581′.

Este comando permite ao IFD escrever dados no EF seleccionado de momento, com o cartão a verificar a integridade dos dados recebidos. Como não é exigida confidencialidade, os dados não são criptados.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′0Ch′ | Pedido envio seguro de mensagens |
| INS | 1 | ′D6h′ | INS |
| P1 | 1 | ′XXh′ | Desvio em bytes desde início do ficheiro: byte mais significativo |
| P2 | 1 | ′XXh′ | Desvio em bytes desde o início do ficheiro:byte menos significativo |
| Lc | 1 | ′XXh′ | Comprimento do campo de dados securizado |
| #6 | 1 | ′81h′ | TPV: etiqueta (tag) para dados de valor simples |
| #7 | L | ′NNh′ ou ′81 NNh′ | LPV: comprimento dos dados transmitidos L é 2 bytes se LPV > 127 bytes |
| #(7+L)-#(6+L+NN) | NN | ′XX..XXh′ | Valor de dado simples (dados a escrever) |
| #(7+L+NN) | 1 | ′8Eh′ | TCC: marcador para soma criptográfica de teste |
| #(8+L+NN) | 1 | ′04h′ | LCC: comprimento da soma criptográfica de teste infra |
| #(9+L+NN)-#(12+L+NN) | 4 | ′XX..XXh′ | Soma criptográf. de teste (4 bytes mais significativos) |
| Le | 1 | ′00h′ | Cf. norma ISO/CEI 7816-4 |

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| #1 | 1 | ′99h′ | TSW: etiqueta (tag) para palavras de estatuto (a proteger por CC) |
| #2 | 1 | ′02h′ | LSW: comprimento das palavras de estatuto devolvidas |
| #3-#4 | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |
| #5 | 1 | ′8Eh′ | TCC: etiqueta ou marcador para soma criptográfica de teste |
| #6 | 1 | ′04h′ | LCC: comprimento da soma criptográfica de teste infra |
| #7-#10 | 4 | ′XX..XXh′ | Soma criptográfica de teste (4 bytes mais significativos) |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

Os estados de processamento «regular», descritos relativamente ao comando UPDATE BINARY sem envio seguro de mensagens (ver ponto 3.6.3.1), podem ser devolvidos utilizando as estruturas de mensagem de resposta acima descritas.

Podem ocorrer alguns erros especificamente relacionados com o envio seguro de mensagens. Em tal caso, o estado de processamento é simplesmente devolvido, sem ser envolvida nenhuma estrutura de envio seguro de mensagens:

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se não estiver disponível nenhuma chave de sessão em curso, o estado de processamento ′6A88′ é devolvido.

— Se no formato de envio seguro de mensagens faltarem alguns objectos de dado esperados (cf. especificação supra), o estado de processamento ′6987′ é devolvido: este erro ocorre se faltar um marcador ou etiqueta (tag) esperado ou se o corpo do comando não for construído adequadamente.

— Se alguns objectos de dado estiverem incorrectos, o estado de processamento devolvido é ′6988′: este erro ocorre se todos os marcadores requeridos estiverem presentes mas alguns comprimentos forem diferentes dos esperados.

— Se falhar a verificação da soma criptográfica de teste, o estado de processamento devolvido é ′6688′.

Este comando cumpre a norma ISO/CEI 7816-4, mas tem uma utilização restrita, a comparar com o comando definido na norma.

O comando GET CHALLENGE pede ao cartão que emita um desafio (challenge), a fim de o utilizar num procedimento de segurança no âmbito do qual são enviados ao cartão um criptograma ou alguns dados cifrados.

O desafio emitido pelo cartão só é válido para o comando seguinte enviado ao cartão e que utiliza desafio.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ | CLA |
| INS | 1 | ′84h′ | INS |
| P1 | 1 | ′00h′ | P1 |
| P2 | 1 | ′00h′ | P2 |
| Le | 1 | ′08h′ | Le (comprimento do desafio esperado) |

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| #1-#8 | 8 | ′XX..XXh′ | Desafio |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se Le for diferente de ′08h′, o estado de processamento é ′6700′.

— Se os parâmetros P1 e P2 forem incorrectos, o estado de processamento é ′6A86′.

Este comando cumpre a norma ISO/CEI 7816-4, mas tem uma utilização restrita, a comparar com o comando definido na norma.

O comando VERIFY inicia a comparação, no cartão, entre os dados CHV (PIN) enviados do comando e a CHV de referência memorizada no cartão.

Nota: o PIN introduzido pelo utilizador deve ser preenchido à direita pelo IFD com bytes ′FFh′, até um comprimento de 8 bytes.

Se o comando for bem sucedido, os direitos correspondentes à apresentação da CHV são abertos e reinicializa-se o contador de tentativas remanescentes da CHV.

Uma comparação mal sucedida é registada no cartão, a fim de limitar a quantidade de novas tentativas de utilização da CHV de referência.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ | CLA |
| INS | 1 | ′20h′ | INS |
| P1 | 1 | ′00h′ | P1 |
| P2 | 1 | ′00h′ | P2 (a CHV verificada é implicitamente conhecida) |
| Lc | 1 | ′08h′ | Comprimento do código CHV transmitido |
| #6-#13 | 8 | ′XX..XXh′ | CHV |

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se a CHV de referência não for encontrada, o estado de processamento devolvido é ′6A88′.

— Se a CHV estiver bloqueada (o contador de tentativas remanescentes da CHV é nulo), o estado de processamento devolvido é ′6983′. Uma vez nesse estado, a CHV não poderá voltar a ser apresentada com êxito.

— Se a comparação não for bem sucedida, o contador de tentativas remanescentes decresce e é devolvido o estatuto ′63CX′ (X > 0 e X igual ao contador de tentativas remanescentes da CHV. Se X = ′F′, o contador de tentativas da CHV é maior do que ′F′).

— Se a CHV de referência for considerada corrompida, o estado de processamento devolvido é ′6400′ ou ′6581′.

Este comando cumpre a norma ISO/CEI 7816-4.

Este comando (somente necessário e disponível para o protocolo T=0) é utilizado para transmitir dados do cartão ao dispositivo de interface (caso em que um comando tivesse incluído tanto Lc como Le).

O comando GET RESPONSE tem de ser emitido imediatamente após o comando que prepara os dados, sob pena de estes se perderem. Uma vez executado o comando GET RESPONSE (a menos que ocorram os erros ′61xx′ ou ′6Cxx′ — ver infra), os dados preparados anteriormente deixam de estar disponíveis.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ |  |
| INS | 1 | ′C0h′ |  |
| P1 | 1 | ′00h′ |  |
| P2 | 1 | ′00h′ |  |
| Le | 1 | ′XXh′ | Número esperado de bytes |

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| #1-#X | X | ′XX..XXh′ | Dados |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se não tiverem sido preparados dados pelo cartão, o estado de processamento devolvido é ′6900′ ou ′6F00′.

— Se Le exceder o número de bytes disponíveis ou for nulo, o estado de processamento devolvido é ′6Cxx′, onde ′xx′ indica o número exacto de bytes disponíveis. Nesse caso, os dados preparados estão ainda disponíveis para um comando GET_RESPONSE subsequente.

— Se Le não for nulo e for menor do que o número de bytes disponíveis, os dados requeridos são enviados normalmente pelo cartão e o estado de processamento devolvido é ′61xx′, onde ′xx′ indica um número de bytes extra ainda disponíveis para um comando GET_RESPONSE subsequente.

— Se o comando não for suportado (protocolo T=1), o cartão devolve ′6D00′.

Este comando cumpre a norma ISO/CEI 7816-8, mas tem uma utilização restrita, a comparar com o comando definido na norma.

O comando VERIFY CERTIFICATE é utilizado pelo cartão para obter uma chave pública do exterior e verificar a sua validade.

Quando um comando VERIFY CERTIFICATE é bem sucedido, a chave pública é memorizada para futura utilização no ambiente de segurança. Esta chave deve ser explicitamente estabelecida para utilização em comandos relativos à segurança (INTERNAL AUTHENTICATE, EXTERNAL AUTHENTICATE ou VERIFY CERTIFICATE) pelo comando MSE (ver ponto 3.6.10), recorrendo ao seu identificador de chave.

Em qualquer caso, o comando VERIFY CERTIFICATE utiliza a chave pública previamente seleccionada pelo comando MSE para abrir o certificado. Esta chave pública deve ser a de um Estado-Membro ou da Europa.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ | CLA |
| INS | 1 | ′2Ah′ | Perform Security Operation (executar operação de segurança) |
| P1 | 1 | ′00h′ | P1 |
| P2 | 1 | ′AEh′ | P2: dados codificados não BER-TLV (concatenação de elementos de dado) |
| Lc | 1 | ′CEh′ | Lc: Comprimento do certificado, 194 bytes |
| #6-#199 | 194 | ′XX..XXh′ | Certificado: concatenação de elementos de dado (ver apêndice 11) |

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se a verificação do certificado falhar, o estado de processamento devolvido é ′6688′. O processo de verificação e desmontagem do certificado é descrito no apêndice 11.

— Se nenhuma chave pública estiver presente no ambiente de segurança, é devolvido ′6A88′.

— Se a chave pública seleccionada (utilizada para desmontar o certificado) for considerada corrompida, o estado de processamento devolvido é ′6400′ ou ′6581′.

— Se a chave pública seleccionada (utilizada para desmontar o certificado) tiver um CHA.LSB (CertificateHolderAuthorisation.equipmentType) diferente de ′00′ (ou seja, não for a de um Estado-Membro ou da Europa), o estado de processamento devolvido é ′6985′.

Este comando cumpre a norma ISO/CEI 7816-4.

É por intermédio do comando INTERNAL AUTHENTICATE que o IFD pode autenticar o cartão.

O processo de autenticação é descrito no apêndice 11. Inclui as seguintes declarações:

O comando INTERNAL AUTHENTICATE utiliza a chave privada do cartão (implicitamente seleccionada) para assinar dados de autenticação, incluindo K1 (primeiro elemento para acordo de chave de sessão) e RND1, e utiliza a chave pública seleccionada no momento (através do último comando MSE) para criptar a assinatura e formar o testemunho de autenticação (mais pormenores no apêndice 11).

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ | CLA |
| INS | 1 | ′88h′ | INS |
| P1 | 1 | ′00h′ | P1 |
| P2 | 1 | ′00h′ | P2 |
| Lc | 1 | ′10h′ | Comprimento dos dados enviados ao cartão |
| #6-#13 | 8 | ′XX..XXh′ | Desafio utilizado para autenticar o cartão |
| #14-#21 | 8 | ′XX..XXh′ | Desafio utilizado para autenticar o cartão |
| Le | 1 | ′80h′ | Comprimento dos dados esperados do cartão |

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| #1-#128 | 128 | ′XX..XXh′ | Testemunho de autenticação do cartão (ver apêndice 11) |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se nenhuma chave pública estiver presente no ambiente de segurança, é devolvido ′6A88′.

— Se nenhuma chave privada estiver presente no ambiente de segurança, é devolvido ′6A88′.

— Se VU.CHR não corresponder ao identificador de chave pública em curso, o estado de processamento devolvido é ′6A88′.

— Se a chave privada seleccionada for considerada corrompida, o estado de processamento devolvido é ′6400′ ou ′6581′.

Se o comando INTERNAL_AUTHENTICATE for bem sucedido, a chave de sessão em curso, se existir, é apagada e deixa de estar disponível. Para dispor de uma nova chave de sessão, tem de ser executado com êxito o comando EXTERNAL AUTHENTICATE.

Este comando cumpre a norma ISO/CEI 7816-4.

É por intermédio do comando EXTERNAL AUTHENTICATE que o cartão pode autenticar o IFD.

O processo de autenticação é descrito no apêndice 11. Inclui as seguintes declarações:

O comando EXTERNAL AUTHENTICATE deve ser imediatamente precedido por um comando GET CHALLENGE. O cartão emite um desafio (challenge) para o exterior (RND3).

A verificação do criptograma utiliza o RND3 (desafio emitido pelo cartão), a chave privada do cartão (implicitamente seleccionada) e a chave pública previamente seleccionada pelo comando MSE.

O cartão verifica o criptograma e, se este estiver correcto, abre-se a condição de acesso AUT.

O criptograma de entrada transporta o segundo elemento para acordo de chave de sessão K2.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ | CLA |
| INS | 1 | ′82h′ | INS |
| P1 | 1 | ′00h′ | P1 |
| P2 | 1 | ′00h′ | P2 (a chave pública a utilizar é implicitamente conhecida e foi previamente estabelecida pelo comando MSE) |
| Lc | 1 | ′80h′ | Lc (comprimento dos dados enviados ao cartão) |
| #6-#133 | 128 | ′XX..XXh′ | Criptograma (ver apêndice 11) |

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se nenhuma chave pública estiver presente no ambiente de segurança, é devolvido ′6A88′.

— Se o CHA da chave pública estabelecida não for a concatenação do AID da aplicação tacográfica e de um tipo de equipamento VU, o estado de processamento devolvido é ′6F00′ (ver apêndice 11).

— Se nenhuma chave privada estiver presente no ambiente de segurança, o estado de processamento devolvido é ′6A88′.

— Se a verificação do criptograma estiver errada, o estado de processamento devolvido é ′6688′.

— Se o comando não for imediatamente precedido por um comando GET CHALLENGE, o estado de processamento devolvido é ′6985′.

— Se a chave privada seleccionada for considerada corrompida, o estado de processamento devolvido é ′6400′ ou ′6581′.

Se o comando EXTERNAL AUTHENTICATE for bem sucedido, e se a primeira parte da chave de sessão estiver disponível a partir de um comando INTERNAL AUTHENTICATE recentemente executado com êxito, a chave de sessão é estabelecida para futuros comandos que utilizem o envio seguro de mensagens.

Se a primeira parte da chave de sessão não estiver disponível a partir de um anterior comando INTERNAL AUTHENTICATE, a segunda parte da chave de sessão, enviada pelo IFD, não é memorizada no cartão. Este mecanismo assegura que o processo de autenticação mútua seja efectuado segundo a ordem especificada no apêndice 11.

Este comando é utilizado para estabelecer uma chave pública com fins de autenticação.

Este comando cumpre a norma ISO/CEI 7816-8. A comparar com a norma, a sua utilização é restrita.

A chave referenciada no campo de dados MSE é válida para todos os ficheiros do DF tacográfico.

A chave referenciada no campo de dados MSE mantém-se como chave pública em curso até ao comando MSE correcto que se seguir.

Se a chave referenciada não estiver (já) presente no cartão, o ambiente de segurança mantém-se inalterado.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ | CLA |
| INS | 1 | ′22h′ | INS |
| P1 | 1 | ′C1h′ | P1: chave referenciada válida para todas as operações criptográficas |
| P2 | 1 | ′B6h′ | P2 (dados referenciados relativos à assinatura digital) |
| Lc | 1 | ′0Ah′ | Lc: comprimento do campo de dados subsequente |
| #6 | 1 | ′83h′ | Etiqueta (tag) para referenciar uma chave pública em casos assimétricos |
| #7 | 1 | ′08h′ | Comprimento da referência da chave (identificador da chave) |
| #8-#15 | 08h | ′XX..XXh′ | Identificador de chave, conforme especifica o apêndice 11 |

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se a chave referenciada não estiver presente no cartão, o estado de processamento devolvido é ′6A88′.

— Se no formato de envio seguro de mensagens faltarem alguns objectos de dado esperados, o estado de processamento ′6987′ é devolvido, o que pode ocorrer se faltar o marcador (tag) ′83h′.

— Se alguns objectos de dado estiverem incorrectos, o estado de processamento devolvido é ′6988′, o que pode ocorrer se o comprimento do identificador de chave não for ′08h′.

— Se a chave seleccionada for considerada corrompida, o estado de processamento devolvido é ′6400′ ou ′6581′.

Este comando é utilizado para transferir para o cartão o resultado de um cálculo de controlo (hash calculation) sobre alguns dados. Serve para a verificação de assinaturas digitais. O valor (hash value) é memorizado em EEPROM para o comando subsequente verificar a assinatura digital.

Este comando cumpre a norma ISO/CEI 7816-8. A comparar com a norma, a sua utilização é restrita.

| Byte | Longitud | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ | CLA |
| INS | 1 | ′2Ah′ | Perform Security Operation (executar operação de segurança) |
| P1 | 1 | ′90h′ | Devolver código de hash (hash code) |
| P2 | 1 | ′A0h′ | Etiqueta: o campo de dados contém DOs com interesse para o hashing |
| Lc | 1 | ′16h′ | Comprimento Lc de campo de dados subsequente |
| #6 | 1 | ′90h′ | Etiqueta ou marcador (tag) para o código de hash |
| #7 | 1 | ′14h′ | Comprimento do código de hash |
| #8-#27 | 20 | ′XX..XXh′ | Código de hash (hash code) |

| Byte | Longitud | Valor | Descrição |
| --- | --- | --- | --- |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se faltarem alguns objectos de dado esperados (cf. especificação supra), o estado de processamento ′6987′ é devolvido, o que pode ocorrer se faltar uma das etiquetas (tags) ′90h′.

— Se alguns objectos de dado estiverem incorrectos, o estado de processamento devolvido é ′6988′: este erro ocorre se a etiqueta requerida estiver presente mas com comprimento diferente de ′14h′.

Este comando não segue a norma ISO/CEI 7816-8. Por conseguinte, o seu byte CLA indica que existe uma utilização própria (proprietary use) do PERFORM SECURITY OPERATION/HASH.

O comando PERFORM HASH OF FILE utiliza-se para controlar em relação a dados não significativos a área do EF transparente seleccionado no momento.

O resultado da operação hash é memorizado no cartão, podendo então ser utilizado para obter uma assinatura digital do ficheiro, por intermédio do comando PSO: COMPUTE DIGITAL SIGNATURE. Este resultado mantém-se disponível para o comando COMPUTE DIGITAL SIGNATURE até ao seguinte comando PERFORM HASH OF FILE que for bem sucedido.

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′80h′ | CLA |
| INS | 1 | ′2Ah′ | Perform Security Operation (executar operação de segurança) |
| P1 | 1 | ′90h′ | Etiqueta ou marcador: hash |
| P2 | 1 | ′00h′ | P2: controlar os dados do ficheiro transparente seleccionado |

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se nenhuma aplicação for seleccionada, é devolvido o estado de processamento ′6985′.

— Se o EF seleccionado for considerado corrompido (erros de integridade nos atributos do ficheiro ou nos dados memorizados), o estado de processamento devolvido é ′6400′ ou ′6581′.

— Se o ficheiro seleccionado não for transparente, o estado de processamento devolvido é ′6986′.

Este comando é utilizado para calcular a assinatura digital de um código hash previamente calculado (ver PERFORM HASH OF FILE, ponto 3.6.12).

Este comando cumpre a norma ISO/CEI 7816-8. A comparar com a norma, a sua utilização é restrita.

A chave privada do cartão é utilizada para calcular a assinatura digital e é implicitamente conhecida pelo cartão.

O cartão executa uma assinatura digital por um método de preenchimento que segue PKCS1 (ver apêndice 11).

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ | CLA |
| INS | 1 | ′2Ah′ | Perform Security Operation (executar operação de segurança) |
| P1 | 1 | ′9Eh′ | Assinatura digital a devolver |
| P2 | 1 | ′9Ah′ | Etiqueta (tag): o campo de dados contém dados a assinar. Como nenhum campo de dados é incluído, assume-se que os dados estão já presentes no cartão (hash do ficheiro) |
| Le | 1 | ′80h′ | Comprimento da assinatura esperada |

| Byte | Comprimento | Valor | Descrição |
| --- | --- | --- | --- |
| #1-#128 | 128 | ′XX..XXh′ | Assinatura do hash previamente calculado |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se a chave privada implicitamente seleccionada for considerada corrompida, o estado de processamento devolvido é ′6400′ ou ′6581′.

Este comando é utilizado para verificar a assinatura digital, fornecida sob a forma de input (entrada), em conformidade com PKCS1 de uma mensagem, cujo hash é conhecido pelo cartão. O algoritmo da assinatura é implicitamente conhecido pelo cartão.

Este comando cumpre a norma ISO/CEI 7816-8. A comparar com a norma, a sua utilização é restrita.

O comando VERIFY DIGITAL SIGNATURE utiliza sempre a chave pública seleccionada pelo anterior comando MANAGE SECURITY ENVIRONMENT e o anterior código hash introduzido por um comando PSO: HASH.

| Byte | Longitud | Valor | Descrição |
| --- | --- | --- | --- |
| CLA | 1 | ′00h′ | CLA |
| INS | 1 | ′2Ah′ | Perform Security Operation (executar operação de segurança) |
| P1 | 1 | ′00h′ |  |
| P2 | 1 | ′A8h′ | Etiqueta: campo de dados contém DOs com interesse para verificação |
| Lc | 1 | ′83h′ | Comprimento Lc do campo de dados subsequente |
| #28 | 1 | ′9Eh′ | Marcador (tag) para assinatura digital |
| #29-#30 | 2 | ′8180h′ | Comprimento da assinatura digital (128 bytes, codificação conforme ISO/CEI 7816-6) |
| #31-#158 | 128 | ′XX..XXh′ | Conteúdo da assinatura digital |

| Byte | Longitud | Valor | Descrição |
| --- | --- | --- | --- |
| SW | 2 | ′XXXXh′ | Palavras de estatuto (SW1, SW2) |

— Se o comando for bem sucedido, o cartão devolve ′9000′.

— Se a verificação da assinatura falhar, o estado de processamento devolvido é ′6688′. Processo de verificação descrito no apêndice 11.

— Se nenhuma chave pública for seleccionada, o estado de processamento devolvido é ′6A88′.

— Se faltarem alguns objectos de dado esperados (cf. especificação supra), o estado de processamento ′6987′ é devolvido, o que pode ocorrer se faltar um dos marcadores (tags) requeridos.

— Se não estiver disponível nenhum código hash para processar o comando (em resultado de um anterior comando PSO: HASH), o estado de processamento devolvido é ′6985′.

— Se alguns objectos de dado estiverem incorrectos, o estado de processamento devolvido é ′6988′, o que pode ocorrer se for incorrecto o comprimento de um dos objectos de dado requeridos.

— Se a chave pública seleccionada for considerada corrompida, o estado de processamento devolvido é ′6400′ ou ′6581′.
