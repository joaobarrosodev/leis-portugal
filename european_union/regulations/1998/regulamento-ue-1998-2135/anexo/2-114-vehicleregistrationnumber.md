#### 2.114. VehicleRegistrationNumber

Número de matrícula do veículo (VRN), atribuído pela autoridade responsável pela concessão da licença.

VehicleRegistrationNumber::= SEQUENCE {

codePage INTEGER (0..255),

vehicleRegNumber OCTET STRING (SIZE(13))

}

**codePage** especifica a parte da norma ISO/CEI 8859 utilizada para codificar o vehicleRegNumber.

**vehicleRegNumber** é um VRN codificado em conformidade com ISO/CEI 8859-codePage.

**Comprimento atribuído:** Específico do país.
