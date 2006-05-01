#### 2.85. PreviousVehicleInfo

Informação relativa ao veículo previamente utilizado por um condutor no momento em que insere o seu cartão numa unidade-veículo (requisito 081).

PreviousVehicleInfo::= SEQUENCE {

vehicleRegistrationIdentification VehicleRegistrationIdentification,

cardWithdrawalTime TimeReal

}

**vehicleRegistrationIdentification** é o VRN (número de matrícula) e o Estado-Membro de registo do veículo.

**cardWithdrawalTime** é a data e a hora de retirada do cartão.
