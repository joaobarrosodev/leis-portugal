#### 2.131. VuEventData

Informação memorizada numa VU e relativa aos incidentes (requisito 094, com excepção do incidente «excesso de velocidade»).

VuEventData::= SEQUENCE {

noOfVuEvents INTEGER(0..255),

vuEventRecords SET SIZE(noOfVuEvents) OF VuEventRecord

}

**noOfVuEvents** é o número de incidentes que constam do conjunto vuEventRecords.

**vuEventRecords** é um conjunto de registos de incidentes.
