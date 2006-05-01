### 4. DESCARREGAMENTO DE UM CARTÃO TACOGRÁFICO VIA UMA UNIDADE-VEÍCULO

A VU deve permitir descarregar para um IDE a ela conectado o conteúdo de um cartão de condutor inserido.

O IDE envia à VU uma mensagem «Transfer Data Request Card Download», para iniciar este modo (ver 2.2.2.9).

A VU descarrega então todo o cartão, ficheiro a ficheiro, em conformidade com o protocolo de descarregamento do cartão, definido na secção 3, e encaminha todos os dados recebidos do cartão para o IDE dentro do formato adequado TLV do ficheiro (ver 3.4.2) e encapsulados dentro de uma mensagem «Positive Response Transfer Data».

O IDE saca os dados da mensagem «Positive Response Transfer Data»" (seleccionando todos os cabeçalhos, SID, TREP, contadores de sub-mensagens e somas de teste) e memoriza-os num ficheiro físico, em conformidade com a secção 2.3.

Conforme o caso, a VU actualiza então o ficheiro ControlActivityData ou o ficheiro Card_Download do cartão de condutor.
