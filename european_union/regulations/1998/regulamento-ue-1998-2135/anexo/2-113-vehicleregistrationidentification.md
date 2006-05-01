#### 2.113. VehicleRegistrationIdentification

Identificação de um veículo, única para a Europa (VRN e Estado-Membro).

VehicleRegistrationIdentification::= SEQUENCE {

vehicleRegistrationNation NationNumeric,

vehicleRegistrationNumber VehicleRegistrationNumber

}

**vehicleRegistrationNation** é o país no qual o veículo está registado.

**vehicleRegistrationNumber** é o número de matrícula do veículo (VRN).
