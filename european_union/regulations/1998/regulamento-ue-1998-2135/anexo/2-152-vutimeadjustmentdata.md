#### 2.152. VuTimeAdjustmentData

Informação memorizada numa VU e relativa aos ajustamentos do tempo executados fora do âmbito de uma calibração regular (requisito 101).

VuTimeAdjustmentData::= SEQUENCE {

noOfVuTimeAdjRecords INTEGER(0..6),

vuTimeAdjustmentRecords SET SIZE(noOfVuTimeAdjRecords) OF VuTimeAdjustmentRecord

}

**noOfVuTimeAdjRecords** é o número de registos em vuTimeAdjustmentRecords.

**vuTimeAdjustmentRecords** é um conjunto de registos de ajustamento do tempo.
