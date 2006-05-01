#### 2.11. CardControlActivityDataRecord

Informação memorizada num cartão de condutor ou de centro de ensaio e relativa ao último controlo a que o condutor tiver sido sujeito (requisitos 210 e 225).

CardControlActivityDataRecord::= SEQUENCE {

controlType controlType,

controlTime TimeReal,

controlCardNumber FullCardNumber,

controlVehicleRegistration VehicleRegistrationIdentification,

controlDownloadPeriodBegin TimeReal,

controlDownloadPeriodEnd TimeReal,

}

**controlType** é o tipo do controlo.

**controlTime** é a data e a hora do controlo.

**controlCardNumber** é o FullCardNumber (número integral de cartão) do técnico que efectuou o controlo.

**controlVehicleRegistration** é o VRN (número de matrícula) e o Estado-Membro de registo do veículo no qual ocorreu o controlo.

**controlDownloadPeriodBegin** e **controlDownloadPeriodEnd** é o período descarregado (na eventualidade de descarregamento).
