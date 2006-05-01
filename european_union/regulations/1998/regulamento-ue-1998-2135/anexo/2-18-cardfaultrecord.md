#### 2.18. CardFaultRecord

Informação memorizada num cartão de condutor ou de centro de ensaio e relativa a uma falha associada ao titular do cartão (requisitos 208 e 223).

CardFaultRecord::= SEQUENCE {

faultType EventFaultType,

faultBeginTime TimeReal,

faultEndTime TimeReal,

faultVehicleRegistration VehicleRegistrationIdentification

}

**faultType** é o tipo da falha.

**faultBeginTime** é a data e a hora do início da falha.

**faultEndTime** é a data e a hora do final da falha.

**faultVehicleRegistration** é o VRN (número de matrícula) e o Estado-Membro de registo do veículo no qual ocorreu a falha.
