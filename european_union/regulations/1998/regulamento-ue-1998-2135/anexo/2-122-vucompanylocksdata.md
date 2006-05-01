#### 2.122. VuCompanyLocksData

Informação memorizada numa VU e relativa aos bloqueios de uma empresa (requisito 104).

VuCompanyLocksData::= SEQUENCE {

noOfLocks INTEGER(0..20),

vuCompanyLocksRecords SET SIZE(noOfLocks) OF VuCompanyLocksRecord

}

**noOfLocks** é o número de bloqueios que constam de VuCompanyLocksRecords.

**vuCompanyLocksRecords** é o conjunto de registos de bloqueios da empresa.
