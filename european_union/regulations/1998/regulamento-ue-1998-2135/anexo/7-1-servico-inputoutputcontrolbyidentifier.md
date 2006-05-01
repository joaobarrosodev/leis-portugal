#### 7.1. Serviço InputOutputControlByIdentifier

Através do conector frontal, existe uma ligação que permite controlar ou acompanhar os impulsos de teste por meio de um dispositivo de teste adequado.

Esta linha de calibração de sinal I/O pode ser configurada pelo comando da linha-K por intermédio do serviço InputOutputControlByIdentifier, a fim de seleccionar a função de entrada (input) ou de saída (output) pretendida para a linha. Estados que a linha pode apresentar:

— desactivada

— speedSignalInput, em que a linha de calibração de sinal I/O é utilizada para dar entrada a um sinal de velocidade (sinal de teste) em substituição do sinal de velocidade do sensor de movimentos

— realTimeSpeedSignalOutputSensor, em que a linha de calibração de sinal I/O é utilizada para dar saída ao sinal de velocidade do sensor de movimentos

— RTCOutput, em que a linha de calibração de sinal I/O é utilizada para dar saída ao sinal do relógio UTC.

Para configurar o estado da linha, a unidade-veículo deve ter dado entrada a uma sessão de ajustamento e estar em modo CALIBRATION. Saindo da sessão de ajustamento ou do modo CALIBRATION, a VU deve assegurar que a linha de sinal I/O regressa ao estado *disabled* (desactivada, o estado por defeito).

Se forem recebidos impulsos de velocidade na linha de entrada do sinal de velocidade em tempo real da VU enquanto a linha de calibração de sinal I/O estiver apontada para *input*, então a linha de sinal I/O deve ser apontada para *output* ou recolocada em estado *disabled*.

É a seguinte a sequência:

— estabelecer comunicações pelo serviço StartCommunication

— introduzir uma sessão de ajustamento pelo serviço StartDiagnosticSession e ficar em modo de funcionamento CALIBRATION (a ordem destas duas operações é arbitrária)

— mudar o estado da saída pelo serviço InputOutputControlByIdentifier.

Os formatos das mensagens para as primitivas InputOutputControlByIdentifier figuram nas tabelas seguintes:

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | EE | TGT |
| #3 | Byte de endereço-fonte | tt | SRC |
| #4 | Byte adicional de comprimento | xx | LEN |
| #5 | InputOutputControlByIdentifier Request Sid | 2F | IOCBI |
| #6 y #7 | InputOutputIdentifier = [CalibrationInputOutput] | F960 | IOI_CIO |
| #8 o #8 a #9 | ControlOptionRecord = [ inputOutputControlParameter — um valor do quadro 36 controlState — um valor do quadro 37 (ver nota infra)] | xx xx | COR_ … IOCP_ … CS_ … |
| #9 o #10 | Soma de teste | 00-FF | CS |
| Nota: O parâmetro controlState está presente somente em alguns casos (ver 7.1.3). |  |  |  |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | xx | LEN |
| #5 | inputOutputControlByIdentifier Positive Response SId | 6F | IOCBIPR |
| #6 y #7 | inputOutputIdentifier = [CalibrationInputOutput] | F960 | IOI_CIO |
| #8 o #8 a #9 | controlStatusRecord = [ inputOutputControlParameter (mesmo valor que byte 8 quadro 33) controlState (mesmo valor que byte 9 quadro 33) (se for caso) | xx xx | CSR_ IOCP_ … CS_ … |
| #9 o #10 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 03 | LEN |
| #5 | negativeResponse Service Id | 7F | NR |
| #6 | inputOutputControlByIdentifier Request SId | 2F | IOCBI |
| #7 | responseCode = [ incorrectMessageLength conditionsNotCorrect requestOutOfRange deviceControlLimitsExceeded] | 13 22 31 7A | RC_IML RC_CNC RC_ROOR RC_DCLE |
| #8 | Soma de teste | 00-FF | CS |

O parâmetro InputOutputControlParameter (IOCP_) é definido na tabela seguinte:

| Hex | Descrição | Mnemónica |
| --- | --- | --- |
| 01 | ReturnControlToECU Este valor indica ao servidor (VU) que o dispositivo de teste (tester) deixou de ter controlo sobre a linha de calibração de sinal I/O | RCTECU |
| 01 | ResetToDefault Este valor indica ao servidor (VU) que lhe é pedido recolocar no seu estado de defeito a linha de calibração de sinal I/O | RTD |
| 03 | ShortTermAdjustment Este valor indica ao servidor (VU) que lhe é pedido ajustar ao valor incluído no parâmetro controlState a linha de calibração de sinal I/O | STA |

O parâmetro controlState, definido na tabela seguinte, está presente somente quando o inputOutputControlParameter (parâmetro de controlo de entrada/saída) é colocado em ShortTermAdjustment (ajustamento de curta duração):

| Modo | Valor hex | Descrição |
| --- | --- | --- |
| Desactivação | 00 | Linha I/O desactivada (estado por defeito) |
| Activação | 01 | Activar a linha I/O como speedSignalInput |
| Activação | 02 | Activar a linha I/O como realTimeSpeedSignalOutputSensor |
| Activação | 03 | Activar a linha I/O como RTCOutput |
