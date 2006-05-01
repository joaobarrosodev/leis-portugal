#### 2.49. DriverCardApplicationIdentification

Informação memorizada num cartão de condutor e relativa à identificação da aplicação do cartão (requisito 190).

DriverCardApplicationIdentification::= SEQUENCE {

typeOfTachographCardId EquipmentType,

cardStructureVersion CardStructureVersion,

noOfEventsPerType NoOfEventsPerType,

noOfFaultsPerType NoOfFaultsPerType,

activityStructureLength CardActivityLengthRange,

noOfCardVehicleRecords NoOfCardVehicleRecords,

noOfCardPlaceRecords NoOfCardPlaceRecords

}

**typeOfTachographCardId** especifica o tipo de cartão aplicado.

**cardStructureVersion** especifica a versão da estrutura que é aplicada no cartão.

**noOfEventsPerType** é o número de incidentes, por tipo de incidente, que o cartão pode registar.

**noOfFaultsPerType** é o número de falhas, por tipo de falha, que o cartão pode registar.

**activityStructureLength** indica o número de bytes disponíveis para memorizar registos de actividade.

**noOfCardVehicleRecords** é o número de registos de veículos que o cartão pode conter.

**noOfCardPlaceRecords** é o número de registos de locais que o cartão pode registar.
