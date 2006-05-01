#### 2.12. CardCurrentUse

Informação relativa à utilização efectiva do cartão (requisito 212).

CardCurrentUse::= SEQUENCE {

sessionOpenTime TimeReal,

sessionOpenVehicle VehicleRegistrationIdentification

}

**sessionOpenTime** é o momento de inserção do cartão para a utilização em curso. Este elemento é fixado em zero ao ser retirado o cartão.

**sessionOpenVehicle** é a identificação do veículo em utilização, fixada ao ser inserido o cartão. Este elemento é fixado em zero ao ser retirado o cartão.
