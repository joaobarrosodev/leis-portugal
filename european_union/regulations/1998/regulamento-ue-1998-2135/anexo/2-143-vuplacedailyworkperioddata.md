#### 2.143. VuPlaceDailyWorkPeriodData

Informação memorizada numa VU e relativa aos locais onde os condutores iniciam ou terminam um período de trabalho diário (requisito 087).

VuPlaceDailyWorkPeriodData::= SEQUENCE {

noOfPlaceRecords INTEGER(0..255),

vuPlaceDailyWorkPeriodRecords SET SIZE(noOfPlaceRecords) OF VuPlaceDailyWorkPeriodRecord

}

**noOfPlaceRecords** é o número de registos que constam do conjunto vuPlaceDailyWorkPeriodRecords.

**vuPlaceDailyWorkPeriodRecords** é um conjunto de registos relativos à localização.
