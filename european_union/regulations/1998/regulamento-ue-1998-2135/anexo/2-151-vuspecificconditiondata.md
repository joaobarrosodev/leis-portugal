#### 2.151. VuSpecificConditionData

Informação memorizada numa VU e relativa às condições especiais.

VuSpecificConditionData::= SEQUENCE {

noOfSpecificConditionRecords INTEGER(0..2^16^-1)

specificConditionRecords SET SIZE (noOfSpecificConditionRecords) OF SpecificConditionRecord

}

**noOfSpecificConditionRecords** é o número de registos que constam do conjunto specificConditionRecords.

**specificConditionRecords** é um conjunto de registos relativos às condições especiais.
