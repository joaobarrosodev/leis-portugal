#### 2.155. WorkshopCardApplicationIdentification

Informação memorizada num cartão de centro de ensaio e relativa à identificação da aplicação desse cartão (requisito 190).

WorkshopCardApplicationIdentification::= SEQUENCE {

typeOfTachographCardId EquipmentType,

cardStructureVersion CardStructureVersion,

noOfEventsPerType NoOfEventsPerType,

noOfFaultsPerType NoOfFaultsPerType,

activityStructureLength CardActivityLengthRange,

noOfCardVehicleRecords NoOfCardVehicleRecords,

noOfCardPlaceRecords NoOfCardPlaceRecords,

noOfCalibrationRecords NoOfCalibrationRecords

}

**typeOfTachographCardId** especifica o tipo de cartão aplicado.

**cardStructureVersion** especifica a versão da estrutura aplicada no cartão.

**noOfEventsPerType** é o número de incidentes, por tipo de incidente, que o cartão pode registar.

**noOfFaultsPerType** é o número de falhas, por tipo de falha, que o cartão pode registar.

**activityStructureLength** indica o número de bytes disponíveis para memorizar registos de actividade.

**noOfCardVehicleRecords** é o número de registos de veículo que o cartão pode conter.

**noOfCardPlaceRecords** é o número de locais que o cartão pode registar.

**noOfCalibrationRecords** é o número de registos de calibração que o cartão pode memorizar.
