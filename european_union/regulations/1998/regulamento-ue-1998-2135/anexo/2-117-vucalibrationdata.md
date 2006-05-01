#### 2.117. VuCalibrationData

Informação memorizada numa VU e relativa às calibrações do aparelho de controlo (requisito 098).

VuCalibrationData::= SEQUENCE {

noOfVuCalibrationRecords INTEGER(0..255),

vuCalibrationRecords SET SIZE(noOfVuCalibrationRecords) OF VuCalibrationRecord

}

**noOfVuCalibrationRecords** é o número de registos contidos no conjunto vuCalibrationRecords.

**vuCalibrationRecords** é o conjunto de registos de calibração.
