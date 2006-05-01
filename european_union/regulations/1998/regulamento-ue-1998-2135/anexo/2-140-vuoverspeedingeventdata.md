#### 2.140. VuOverSpeedingEventData

Informação memorizada numa VU e relativa a incidentes de excesso de velocidade (requisito 094).

VuOverSpeedingEventData::= SEQUENCE {

noOfVuOverSpeedingEvents INTEGER(0..255),

vuOverSpeedingEventRecords SET SIZE(noOfVuOverSpeedingEvents) OF VuOverSpeedingEventRecord

}

**noOfVuOverSpeedingEvents** é o número de incidentes que constam do conjunto vuOverSpeedingEventRecords.

**vuOverSpeedingEventRecords** é um conjunto de registos de incidentes de excesso de velocidade.
