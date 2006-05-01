#### 2.141. VuOverSpeedingEventRecord

Informação memorizada numa VU e relativa a incidentes de excesso de velocidade (requisito 094).

VuOverSpeedingEventRecord::= SEQUENCE {

eventType EventFaultType,

eventRecordPurpose EventFaultRecordPurpose,

eventBeginTime TimeReal,

eventEndTime TimeReal,

maxSpeedValue SpeedMax,

averageSpeedValue SpeedAverage,

cardNumberDriverSlotBegin FullCardNumber,

similarEventsNumber SimilarEventsNumber

}

**eventType** é o tipo de incidente.

**eventRecordPurpose** é o objectivo (motivo, finalidade) pelo qual este incidente foi registado.

**eventBeginTime** é a data e a hora de início do incidente.

**eventEndTime** é a data e a hora de cessação do incidente.

**maxSpeedValue** é a velocidade máxima medida durante o incidente.

**averageSpeedValue** é a média aritmética da velocidade medida durante o incidente.

**cardNumberDriverSlotBegin** identifica o cartão que se encontrava inserido na ranhura do condutor principal no momento em que se iniciou o incidente.

**similarEventsNumber** é o número de incidentes similares no dia em questão.
