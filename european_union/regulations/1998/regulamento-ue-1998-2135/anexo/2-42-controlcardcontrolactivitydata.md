#### 2.42. ControlCardControlActivityData

Informação memorizada num cartão de controlo e relativa à actividade de controlo executada com o cartão (requisito 233).

ControlCardControlActivityData::= SEQUENCE {

controlPointerNewestRecord INTEGER(0..NoOfControlActivityRecords-1),

controlActivityRecords SET SIZE(NoOfControlActivityRecords) OF

controlActivityRecord SEQUENCE {

controlType ControlType,

controlTime TimeReal,

controlledCardNumber FullCardNumber,

controlledVehicleRegistration VehicleRegistrationIdentification,

controlDownloadPeriodBegin TimeReal,

controlDownloadPeriodEnd TimeReal

}

}

**controlPointerNewestRecord** é o índice do último registo actualizado da actividade de controlo.

**Comprimento atribuído:** Número correspondente ao numerador do registo da actividade de controlo, começando por ′0′ à primeira ocorrência de registos da actividade de controlo na estrutura.

**controlActivityRecords** é o conjunto de todos os registos de actividade de controlo.

**controlActivityRecord** é a sequência de informação relativa a um controlo.

**controlType** é o tipo em que se integra o controlo.

**controlTime** é a data e a hora do controlo.

**controlledCardNumber** é o número e o Estado-Membro emissor do cartão controlado.

**controlledVehicleRegistration** é o VRN (número de matrícula) e o Estado-Membro de registo do veículo no qual o controlo foi efectuado.

**controlDownloadPeriodBegin** e **controlDownloadPeriodEnd** é o período eventualmente descarregado.
