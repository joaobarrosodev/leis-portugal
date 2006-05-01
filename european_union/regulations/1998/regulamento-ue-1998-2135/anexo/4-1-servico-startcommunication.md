#### 4.1. Serviço StartCommunication

Ao receber uma primitiva de indicação StartCommunication, a VU verifica se o elo de comunicação solicitado pode ser desencadeado sob as condições vigentes. As condições aplicáveis à iniciação de um elo de comunicação constam da norma ISO 14230-2.

A VU executa então as acções necessárias para desencadear o elo de comunicação e envia uma primitiva de resposta StartCommunication com os parâmetros Positive Response (resposta positiva) seleccionados.

Se uma VU que tiver já sido inicializada (e tiver introduzido uma sessão de diagnóstico) receber um novo StartCommunication Request (devido, p. ex., a recuperação de erro no dispositivo de teste), este novo pedido de início de comunicação é aceite e a VU é reinicializada.

Se, por alguma razão, o elo de comunicação não puder ser iniciado, a VU continua a funcionar tal como imediatamente antes da tentativa de iniciação da ligação.

A mensagem StartCommunication Request deve ser fisicamente endereçada.

A inicialização da VU para serviços é efectuada mediante um método de «inicialização rápida»:

— Há um tempo morto (*bus-idle time*) antes de qualquer actividade.

— O dispositivo de teste envia então um modelo (*pattern*) de inicialização.

— Toda a informação necessária ao estabelecimento da comunicação está contida na resposta da VU.

Após a conclusão da inicialização:

— Os parâmetros de comunicação são todos colocados em valores definidos no quadro 4, em conformidade com os bytes-chave.

— A VU fica a aguardar o primeiro pedido do dispositivo de teste.

— A VU está no modo de diagnóstico por defeito, ou seja, StandardDiagnosticSession.

— A linha de calibração de sinal I/O está no estado por defeito, ou seja, fora de serviço, desactivada (disabled).

O ritmo dos dados na linha-K será de 10 400 báudios.

A inicialização rápida é despoletada com o dispositivo de teste (*tester*) a transmitir um «modelo de despertar» (*Wake up pattern* ou Wup) sobre a linha-K. O modelo começa a seguir ao tempo morto (*idle time*) na linha-K (*K-line*), com um tempo baixo de Tinil. O dispositivo de teste transmite o primeiro bit do serviço StartCommunication depois de um tempo de Twup a seguir ao primeiro flanco descendente.

Os valores cronológicos para a inicialização rápida e comunicações em geral são indicados na tabela seguinte. Há diferentes possibilidades para o tempo morto (*idle time*):

— Primeira transmissão a seguir a *power on* (comutação), Tidle = 300 ms.

— Após a conclusão de um serviço StopCommunication, Tidle = P3 min.

— Depois de parar a comunicação no momento-limite P3 max, Tidle = 0.

| Parâmetro | Valor mín | Valor máx |  |
| --- | --- | --- | --- |
| Tinil | 25 ± 1 ms | 24 ms | 26 ms |
| Twup | 50 ± 1 ms | 49 ms | 51 ms |

| Parâmetro cronológico | Descrição do parâmetro | Limite inferior (ms) | Limite superior (ms) |
| --- | --- | --- | --- |
| mín. | máx. |  |  |
| P1 | Tempo inter-bytes para resposta da VU | 0 | 20 |
| P2 | Tempo entre pedido do dispositivo de teste e resposta da VU ou duas respostas da VU | 25 | 250 |
| P3 | Tempo entre final das respostas da VU e começo do novo pedido do dispositivo de teste | 55 | 5 000 |
| P4 | Tempo inter-bytes para pedido do dispositivo de teste | 5 | 20 |

O formato da mensagem de inicialização rápida é indicado na tabela seguinte:

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 81 | FMT |
| #2 | Byte de endereço-alvo | EE | TGT |
| #3 | Byte de endereço-fonte | tt | SRC |
| #4 | StartCommunication Request Service Id | 81 | SCR |
| #5 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 03 | LEN |
| #5 | StartCommunication Positive Response Service Id | C1 | SCRPR |
| #6 | Byte-chave 1 | EA | KB1 |
| #7 | Byte-chave 2 | 8F | KB2 |
| #8 | Soma de teste | 00-FF | CS |

Não existe resposta negativa à mensagem de pedido de início de comunicação (StartCommunication Request). Se não houver mensagem de resposta positiva a transmitir, a VU não é inicializada, mantém-se no seu funcionamento normal e nada é transmitido.
