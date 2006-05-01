### 1. INTRODUÇÃO

O presente apêndice incide no modo como os dados são intercambiados entre uma unidade-veículo (VU) e um tester (dispositivo de teste) através da linha-K, que faz parte da interface de calibração referida no apêndice 6. Descreve também o controlo da linha de sinal entrada/saída (input/output) no conector de calibração.

O estabelecimento das comunicações linha-K é referido na secção 4 («Serviços de comunicação»).

O presente apêndice recorre à ideia de «sessões» de diagnóstico para determinar o âmbito do controlo da linha-K sob variadas condições. A sessão «por defeito» é a «StandardDiagnosticSession» (sessão normal de diagnóstico), em que qualquer dado pode ser lido de uma unidade-veículo mas nenhum dado pode ser escrito para uma unidade-veículo.

A selecção da sessão de diagnóstico é referida na secção 5 («Serviços de gestão»).

A «ECUProgrammingSession» (sessão de programação da ECU) permite a entrada de dados na unidade-veículo. No caso da entrada de dados de calibração (requisitos 097 e 098), a unidade-veículo deve, ademais, encontrar-se no modo de funcionamento CALIBRATION.

A transferência de dados através da linha-K é referida na secção 6 («Serviços de transmissão de dados»). Os formatos dos dados transferidos são descritos na secção 8 («Formatos dos registos de dados»).

A «ECUAdjustmentSession» permite seleccionar o modo I/O da linha de calibração de sinal I/O através da interface linha-K. O controlo da linha de calibração de sinal I/O é referido na secção 7 («Controlo de impulsos de teste — Unidade funcional de controlo de input/output ou entrada/saída»).

Ao longo do presente documento, o endereço do dispositivo de teste é referido como ′tt′. Embora possa haver endereços preferenciais para dispositivos de teste, a VU responde correctamente a qualquer endereço. O endereço físico da VU é 0xEE.
