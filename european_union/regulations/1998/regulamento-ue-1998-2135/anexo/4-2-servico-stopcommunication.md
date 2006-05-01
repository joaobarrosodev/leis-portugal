#### 4.2. Serviço StopCommunication

O propósito deste serviço de camada (ou nível) de comunicação é interromper uma sessão de comunicação.

Ao receber uma primitiva de indicação StopCommunication, a VU verifica se as condições vigentes permitem parar a comunicação em curso. Em caso afirmativo, a VU executa as acções necessárias para pôr termo à comunicação.

Se for possível pôr termo à comunicação, a VU emite uma primitiva de resposta StopCommunication com os parâmetros Positive Response (resposta positiva) seleccionados, antes de a comunicação ser interrompida.

Se, por alguma razão, não for possível pôr termo à comunicação, a VU emite uma primitiva de resposta StopCommunication com os parâmetros Negative Response (resposta negativa) seleccionados.

Se a VU detectar o tempo-limite P3 max, é posto termo à comunicação, sem emissão de qualquer primitiva de resposta.

Os formatos das mensagens para as primitivas StopCommunication figuram nas tabelas seguintes:

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | EE | TGT |
| #3 | Byte de endereço-fonte | tt | SRC |
| #4 | Byte adicional de comprimento | 01 | LEN |
| #5 | StopCommunication Request Service Id | 82 | SPR |
| #6 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 01 | LEN |
| #5 | StopCommunication Positive Response Service Id | C2 | SPRPR |
| #6 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 03 | LEN |
| #5 | negative Response Service Id | 7F | NR |
| #6 | StopCommunication Request Service Identification | 82 | SPR |
| #7 | responseCode = generalReject | 10 | RC_GR |
| #8 | Soma de teste | 00-FF | CS |

Este serviço não requer definição de parâmetros.
