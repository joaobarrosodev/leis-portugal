#### 2.14. CardDrivingLicenceInformation

Informação memorizada num cartão de condutor e relativa aos dados da carta de condução do titular do cartão (requisito 196).

CardDrivingLicenceInformation::= SEQUENCE {

drivingLicenceIssuingAuthority Name,

drivingLicenceIssuingNation NationNumeric,

drivingLicenceNumber IA5String(SIZE(16))

}

**drivingLicenceIssuingAuthority** é a autoridade responsável pela emissão da carta de condução.

**drivingLicenceIssuingNation** é a nacionalidade da autoridade que emite a carta de condução.

**drivingLicenceNumber** é o número da carta de condução.
