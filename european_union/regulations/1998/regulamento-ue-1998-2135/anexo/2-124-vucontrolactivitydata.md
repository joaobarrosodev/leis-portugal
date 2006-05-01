#### 2.124. VuControlActivityData

Informação memorizada numa VU e relativa aos controlos executados por meio da mesma (requisito 102).

VuControlActivityData::= SEQUENCE {

noOfControls INTEGER(0..20),

vuControlActivityRecords SET SIZE(noOfControls) OF VuControlActivityRecord

}

**noOfControls** é o número de controlos que constam de vuControlActivityRecords.

**vuControlActivityRecords** é o conjunto de registos da actividade de controlo.
