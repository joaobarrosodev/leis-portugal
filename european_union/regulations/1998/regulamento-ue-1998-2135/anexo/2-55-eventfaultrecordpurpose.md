#### 2.55. EventFaultRecordPurpose

Código que explica por que foram registados um incidente ou uma falha.

EventFaultRecordPurpose::= OCTET STRING (SIZE(1))

**Comprimento atribuído:**

′00′H um dos 10 mais recentes (ou últimos) incidentes ou falhas

′01′H o incidente mais longo de um dos últimos 10 dias de ocorrência

′02′H um dos 5 incidentes mais longos dos últimos 365 dias

′03′H o último incidente de um dos últimos 10 dias de ocorrência

′04′H o incidente mais grave de um dos últimos 10 dias de ocorrência

′05′H um dos 5 incidentes mais graves dos últimos 365 dias

′06′H o primeiro incidente ou falha desde a última calibração

′07′H incidente ou falha activos ou em curso

′08′H.. ′7F′H RFU

′80′H.. ′FF′H específico do fabricante.
