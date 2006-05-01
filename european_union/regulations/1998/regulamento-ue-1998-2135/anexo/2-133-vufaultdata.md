#### 2.133. VuFaultData

Informação memorizada numa VU e relativa às falhas (requisito 096).

VuFaultData::= SEQUENCE {

noOfVuFaults INTEGER(0..255),

vuFaultRecords SET SIZE(noOfVuFaults) OF VuFaultRecord

}

**noOfVuFaults** é o número de falhas que constam do conjunto vuFaultRecords.

**vuFaultRecords** é um conjunto de registos de falhas.
