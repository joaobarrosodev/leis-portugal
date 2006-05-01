#### 2.132. VuEventRecord

Informação memorizada numa VU e relativa a um incidente (requisito 094, com excepção do incidente «excesso de velocidade»).

VuEventRecord::= SEQUENCE {

eventType EventFaultType,

eventRecordPurpose EventFaultRecordPurpose,

eventBeginTime TimeReal,

eventEndTime TimeReal,

cardNumberDriverSlotBegin FullCardNumber,

cardNumberCodriverSlotBegin FullCardNumber,

cardNumberDriverSlotEnd FullCardNumber,

cardNumberCodriverSlotEnd FullCardNumber,

similarEventsNumber SimilarEventsNumber

}

**eventType** é o tipo de incidente.

**eventRecordPurpose** é o objectivo (motivo, finalidade) pelo qual este incidente foi registado.

**eventBeginTime** é a data e a hora de início do incidente.

**eventEndTime** é a data e a hora de cessação do incidente.

**cardNumberDriverSlotBegin** identifica o cartão que se encontrava inserido na ranhura do condutor principal no momento em que se iniciou o incidente.

**cardNumberCodriverSlotBegin** identifica o cartão que se encontrava inserido na ranhura do ajudante no momento em que se iniciou o incidente.

**cardNumberDriverSlotEnd** identifica o cartão que se encontrava inserido na ranhura do condutor principal no momento em que terminou o incidente.

**cardNumberCodriverSlotEnd** identifica o cartão que se encontrava inserido na ranhura do ajudante no momento em que terminou o incidente.

**similarEventsNumber** é o número de incidentes similares no dia em questão.

Esta sequência pode ser utilizada para quaisquer incidentes, com excepção dos incidentes de excesso de velocidade.
