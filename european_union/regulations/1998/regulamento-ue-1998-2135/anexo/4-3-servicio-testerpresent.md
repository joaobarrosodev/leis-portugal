#### 4.3. Servicio TesterPresent

O serviço TesterPresent é utilizado pelo *tester* (dispositivo de teste) para indicar ao servidor que está ainda presente, a fim de evitar que o servidor regresse automaticamente ao funcionamento normal e possa interromper a comunicação. Este serviço, enviado periodicamente, mantém activa a sessão de diagnóstico/comunicação recolocando no seu estado de defeito o cronómetro (*timer*) P3 cada vez que é recebido um pedido relativo ao serviço.

Os formatos das mensagens para as primitivas TesterPresent figuram nas tabelas seguintes:

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | EE | TGT |
| #3 | Byte de endereço-fonte | tt | SRC |
| #4 | Byte adicional de comprimento | 02 | LEN |
| #5 | TesterPresent Request Service Id | 3E | TP |
| #6 | Sub-função = responseRequired = [yes no] | 01 02 | RESPREQ_Y RESPREQ_NO |
| #7 | Soma de teste | 00-FF | CS |

Se o parâmetro responseRequired tomar o valor «no», não é enviada qualquer resposta pelo servidor; se o parâmetro responseRequired tomar o valor «yes», o servidor responde com a seguinte mensagem de resposta positiva:

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 01 | LEN |
| #5 | TesterPresent Positive Response Service Id | 7E | TPPR |
| #6 | Soma de teste | 00-FF | CS |

O serviço deve suportar os seguintes códigos de resposta negativa:

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 03 | LEN |
| #5 | negative Response Service Id | 7F | NR |
| #6 | TesterPresent Request Service Identification | 3E | TP |
| #7 | responseCode = [SubFunctionNotSupported-InvalidFormat incorrectMessageLength] | 12 13 | RC_SFNS_IF RC_IML |
| #8 | Soma de teste | 00-FF | CS |
