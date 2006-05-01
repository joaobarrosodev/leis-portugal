#### 2.119. VuCardIWData

Informação memorizada numa VU e relativa aos ciclos de inserção e retirada de cartões de condutor ou de centro de ensaio nessa VU (requisito 081).

VuCardIWData::= SEQUENCE {

noOfIWRecords INTEGER(0..216-1),

vuCardIWRecords SET SIZE(noOfIWRecords) OF VuCardIWRecord

}

**noOfIWRecords** é o número de registos no conjunto vuCardIWRecords.

**vuCardIWRecords** é um conjunto de registos relativos aos ciclos de inserção e retirada de cartões.
