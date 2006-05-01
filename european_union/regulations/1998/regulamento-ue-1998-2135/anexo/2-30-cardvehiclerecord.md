#### 2.30. CardVehicleRecord

Informação memorizada num cartão de condutor ou de centro de ensaio e relativa a um período de utilização de um veículo durante um dia de calendário (requisitos 197 e 217).

CardVehicleRecord::= SEQUENCE {

vehicleOdometerBegin OdometerShort,

vehicleOdometerEnd OdometerShort,

vehicleFirstUse TimeReal,

vehicleLastUse TimeReal,

vehicleRegistration VehicleRegistrationIdentification,

vuDataBlockCounter VuDataBlockCounter

}

**vehicleOdometerBegin** é o valor odométrico do veículo no início do período da sua utilização.

**vehicleOdometerEnd** é o valor odométrico do veículo no final do período da sua utilização.

**vehicleFirstUse** é a data e a hora do início do período de utilização do veículo.

**vehicleLastUse** é a data e a hora do final do período de utilização do veículo.

**vehicleRegistration** é o VRN (número de matrícula) e o Estado-Membro de registo do veículo.

**vuDataBlockCounter** é o valor exibido pelo vuDataBlockCounter (contador do bloco de dados da VU) aquando da última extracção do período de utilização do veículo.
