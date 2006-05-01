#### 2.16. CardEventRecord

Informação memorizada num cartão de condutor ou de centro de ensaio e relativa a um incidente associado ao titular do cartão (requisitos 205 e 223).

CardEventRecord::= SEQUENCE {

eventType EventFaultType,

eventBeginTime TimeReal,

eventEndTime TimeReal,

eventVehicleRegistration VehicleRegistrationIdentification

}

**eventType** é o tipo do incidente.

**eventBeginTime** é a data e a hora do início do incidente.

**eventEndTime** é a data e a hora do final do incidente.

**eventVehicleRegistration** é o VRN (número de matrícula) e o Estado-Membro de registo do veículo no qual ocorreu o incidente.
