#### 5.1. Serviço StartDiagnosticSession

O serviço StartDiagnosticSession é utilizado para activar diversas sessões de diagnóstico no servidor. Uma sessão de diagnóstico activa um conjunto específico de serviços, em conformidade com o quadro 17. Uma sessão pode activar serviços não contemplados no presente documento e que são específicos do fabricante de veículos. As regras de execução devem cumprir os seguintes requisitos:

— Haverá sempre exactamente uma sessão de diagnóstico activa na VU.

— Uma vez ligada, a VU iniciará sempre a sessão de diagnóstico por defeito (StandardDiagnosticSession). Se não for iniciada outra sessão de diagnóstico, a StandardDiagnosticSession prosseguirá enquanto a VU estiver ligada.

— Se uma sessão de diagnóstico em curso tiver sido pedida pelo tester ou dispositivo de teste, a VU enviará uma mensagem de resposta positiva.

— Sempre que o dispositivo de teste pedir uma nova sessão de diagnóstico, a VU enviará uma mensagem de resposta positiva a StartDiagnosticSession antes de a nova sessão ser activada nela. Se não puder iniciar a nova sessão de diagnóstico pedida, a VU enviará uma resposta negativa a StartDiagnosticSession e a sessão em curso prosseguirá.

Uma sessão de diagnóstico só é iniciada se tiver sido estabelecida comunicação entre o cliente e a VU.

Os parâmetros cronológicos definidos no quadro 4 devem ficar activos após um começo StartDiagnosticSession bem sucedido, com o parâmetro diagnosticSession levado ao valor «StandardDiagnosticSession» na mensagem de pedido, se outra sessão de diagnóstico tiver estado previamente activa.

Os formatos das mensagens para as primitivas StartDiagnosticSession figuram nas tabelas seguintes:

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | EE | TGT |
| #3 | Byte de endereço-fonte | tt | SRC |
| #4 | Byte adicional de comprimento | 02 | LEN |
| #5 | StartDiagnosticSession Request Service Id | 10 | STDS |
| #6 | diagnosticSession = [um valor do quadro 17] | xx | DS_ … |
| #7 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 02 | LEN |
| #5 | StartDiagnosticSession Positive Response Service Id | 50 | STDSPR |
| #6 | DiagnosticSession = [mesmo valor que byte 6 quadro 14] | xx | DS_ … |
| #7 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 03 | LEN |
| #5 | Negative Response Service Id | 7F | NR |
| #6 | StartDiagnosticSession Request Service Id | 10 | STDS |
| #7 | ResponseCode = [subFunctionNotSupported [()](http://publications.europa.eu/resource/cellar/3a834f6f-b434-4796-a09f-526ab760bc80.0041.02/DOC_1#E0027) incorrectMessageLength [()](http://publications.europa.eu/resource/cellar/3a834f6f-b434-4796-a09f-526ab760bc80.0041.02/DOC_1#E0028) conditionsNotCorrect [()](http://publications.europa.eu/resource/cellar/3a834f6f-b434-4796-a09f-526ab760bc80.0041.02/DOC_1#E0029)] | 12 13 22 | RC_SFNS RC_IML RC_CNC |
| #8 | Soma de teste | 00-FF | CS |
| (^1^) O valor inserido no byte n.º 6 da mensagem de pedido não é suportado (não consta do quadro 17) (^2^) Erro no comprimento da mensagem (^3^) Não cumpridos os critérios no pedido de início de sessão de diagnóstico (StartDiagnosticSession) |  |  |  |

O parâmetro diagnosticSession (DS_) é utilizado pelo serviço StartDiagnosticSession para seleccionar o comportamento específico do(s) servidor(es). No presente documento são especificadas as seguintes sessões de diagnóstico:

| Hex | Descrição | Mnemónica |
| --- | --- | --- |
| 81 | StandardDiagnosticSession Esta sessão de diagnóstico possibilita todos os serviços especificados no quadro 1, coluna 4, «SD». Estes serviços permitem a leitura de dados de um servidor (VU). Esta sessão de diagnóstico fica activa uma vez concluída com êxito a inicialização entre o cliente (dispositivo de teste) e o servidor (VU). Pode ser sobreposta (overwritten) por outras sessões de diagnóstico especificadas nesta secção. | SD |
| 85 | ECUProgrammingSession Esta sessão de diagnóstico possibilita todos os serviços especificados no quadro 1, coluna 6, «ECUPS». Estes serviços suportam a programação da memória de um servidor (VU). Esta sessão de diagnóstico pode ser sobreposta (overwritten) por outras sessões de diagnóstico especificadas nesta secção. | ECUPS |
| 87 | ECUAdjustmentSession Esta sessão de diagnóstico possibilita todos os serviços especificados no quadro 1, coluna 5, «ECUAS». Estes serviços suportam o controlo do input/output de um servidor (VU). Esta sessão de diagnóstico pode ser sobreposta (overwritten) por outras sessões de diagnóstico especificadas nesta secção. | ECUAS |
