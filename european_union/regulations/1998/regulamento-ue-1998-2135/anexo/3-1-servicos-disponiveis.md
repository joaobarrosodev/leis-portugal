#### 3.1. Serviços disponíveis

A tabela que se segue fornece uma panorâmica dos serviços disponíveis no aparelho de controlo e que são definidos no presente documento.

A tabela indica os serviços disponíveis numa sessão de diagnóstico activada (enabled).

— A 1.ª coluna enuncia os serviços disponíveis.

— A 2.ª coluna indica o número da secção do presente apêndice onde o serviço é tratado com mais detalhe.

— A 3.ª coluna indica os valores dos identificadores de serviço para mensagens de pedido.

— A 4.ª coluna especifica os serviços da «StandardDiagnosticSession» (SD) que devem ser executados em cada VU.

— A 5.ª coluna especifica os serviços da «ECUAdjustmentSession» (ECUAS) que devem ser executados para permitir o controlo da linha de sinal I/O no conector de calibração do painel frontal da VU.

— A 6.ª coluna especifica os serviços da «ECUProgrammingSession» (ECUPS) que devem ser executados para permitir a programação de parâmetros na VU.

| Nome do serviço de diagnóstico | Secção n.º | Sid Valor de pedido | Sessões de diagnóstico |  |  |
| --- | --- | --- | --- | --- | --- |
| SD | ECUAS | ECUPS |  |  |  |
| StartCommunication | 4.1 | 81 |  |  |  |
| StopCommunication | 4.2 | 82 |  |  |  |
| TesterPresent | 4.3 | 3E |  |  |  |
| StartDiagnosticSession | 5.1 | 10 |  |  |  |
| SecurityAccess | 5.2 | 27 |  |  |  |
| ReadDataByIdentifier | 6.1 | 22 |  |  |  |
| WriteDataByIdentifier | 6.2 | 2E |  |  |  |
| InputOutputControlByIdentifier | 7.1 | 2F |  |  |  |
| A ausência de símbolo indica que o serviço não é permitido na sessão de diagnóstico.Este símbolo indica que o serviço é obrigatório na sessão de diagnóstico. |  |  |  |  |  |
