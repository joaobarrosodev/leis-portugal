#### 5.2. Serviço SecurityAccess

Não é possível escrever dados de calibração nem aceder à linha de *input/output* de calibração se a VU não estiver em modo CALIBRATION. Além da inserção de um cartão válido de centro de ensaio na VU, é necessário introduzir o PIN devido na VU, para ser garantido o acesso ao modo CALIBRATION.

O serviço SecurityAccess fornece um meio para introduzir o PIN e indicar ao dispositivo de teste se a VU está ou não em modo CALIBRATION.

São aceitáveis métodos alternativos para introduzir o PIN.

O serviço SecurityAccess («acesso à segurança») consiste numa mensagem SecurityAccess «requestSeed», seguida de uma mensagem SecurityAccess «sendKey». O serviço SecurityAccess deve ser executado depois do serviço StartDiagnosticSession.

O dispositivo de teste utiliza a mensagem SecurityAccess «requestSeed» para verificar se a unidade-veículo está pronta a aceitar um PIN.

Se já estiver em modo CALIBRATION, a VU responde ao pedido enviando um «seed» de 0x0000 por meio do serviço SecurityAccess Positive Response.

Se estiver pronta a aceitar um PIN para verificação por um cartão de centro de ensaio, a VU responde ao pedido enviando um «seed» maior do que 0x0000 por meio do serviço SecurityAccess Positive Response.

Se não estiver pronta para aceitar um PIN do dispositivo de teste (quer porque o cartão de centro de ensaio inserido não é válido, quer porque não foi inserido nenhum cartão de centro de ensaio, quer ainda porque espera o PIN por outro método), a VU responde ao pedido por uma Negative Response, com um código de resposta expresso por conditionsNotCorrectOrRequestSequenceError.

O dispositivo de teste recorre então à mensagem SecurityAccess «sendKey» para encaminhar o PIN para a unidade-veículo. A fim de permitir que se efectue o processo de autenticação do cartão, a VU utiliza o código de resposta negativa requestCorrectlyReceived-ResponsePending para ampliar o tempo destinado à resposta (o qual, em todo o caso, não excederá 5 minutos). Logo que o serviço pedido esteja concluído, a VU envia uma mensagem de resposta positiva ou uma mensagem de resposta negativa com um código de resposta diferente deste. O código de resposta negativa request CorrectlyReceived-ResponsePending pode ser repetido pela VU até o serviço pedido estar concluído e a mensagem de resposta final ser enviada.

A VU responde a este pedido utilizando o serviço SecurityAccess Positive Response somente quando em modo CALIBRATION.

Nos casos que se seguem, a VU responde a este pedido por uma Negative Response, com os seguintes códigos de resposta:

— subFunctionNotSupported: formato não válido para o parâmetro da sub-função (accessType)

— conditionsNotCorrectOrRequestSequenceError: VU não pronta para aceitar entrada de PIN

— ivalidKey: PIN não válido e número de tentativas de verificação do PIN não excedido

— exceededNumberOfAttempts: PIN não válido e número de tentativas de verificação do PIN excedido

— generalReject: PIN correcto mas falhou autenticação mútua com o cartão de centro de ensaio

Os formatos das mensagens para as primitivas «requestSeed» do SecurityAccess figuram nas tabelas seguintes:

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | EE | TGT |
| #3 | Byte de endereço-fonte | tt | SRC |
| #4 | Byte adicional de comprimento | 02 | LEN |
| #5 | SecurityAccess Request Service Id | 27 | SA |
| #6 | accessType — requestSeed | 7D | AT_RSD |
| #7 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 04 | LEN |
| #5 | SecurityAccess Positive Response Service Id | 67 | SAPR |
| #6 | accessType — requestSeed | 7D | AT_RSD |
| #7 | Seed High | 00-FF | SEEDH |
| #8 | Seed Low | 00-FF | SEEDL |
| #9 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 03 | LEN |
| #5 | negativeResponse Service Id | 7F | NR |
| #6 | SecurityAccess Request Service Id | 27 | SA |
| #7 | responseCode = [conditionsNotCorrectOrRequestSequenceError incorrectMessageLength] | 22 13 | RC_CNC RC_IML |
| #8 | Soma de teste | 00-FF | CS |

Os formatos das mensagens para as primitivas «sendKey» do SecurityAccess figuram nas tabelas seguintes:

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | EE | TGT |
| #3 | Byte de endereço-fonte | tt | SRC |
| #4 | Byte adicional de comprimento | m+2 | LEN |
| #5 | SecurityAccess Request Service Id | 27 | SA |
| #6 | accessType — sendKey | 7E | AT_SK |
| #7 a #m+6 | Clave #1 (alto) … Chave #m (baixa: m deve ser no mínimo 4 e no máximo 8) | xx … xx | KEY |
| #m+7 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 02 | LEN |
| #5 | SecurityAccess Positive Response Service Id | 67 | SAPR |
| #6 | accessType — sendKey | 7E | AT_SK |
| #7 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 03 | LEN |
| #5 | NegativeResponse Service Id | 7F | NR |
| #6 | SecurityAccess Request Service Id | 27 | SA |
| #7 | ResponseCode = [generalReject subFunctionNotSupported incorrectMessageLength conditionsNotCorrectOrRequestSequenceError invalidKey exceededNumberOfAttempts requestCorrectlyReceived-ResponsePending] | 10 12 13 22 35 36 78 | RC_GR RC_SFNS RC_IML RC_CNC RC_IK RC_ENA RC_RCR_RP |
| #8 | Soma de teste | 00-FF | CS |
