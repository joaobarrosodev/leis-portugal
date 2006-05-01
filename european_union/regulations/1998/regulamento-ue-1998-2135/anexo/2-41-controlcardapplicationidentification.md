#### 2.41. ControlCardApplicationIdentification

Informação memorizada num cartão de controlo e relativa à identificação da aplicação do cartão (requisito 190).

ControlCardApplicationIdentification::= SEQUENCE {

typeOfTachographCardId EquipmentType,

cardStructureVersion CardStructureVersion,

noOfControlActivityRecords NoOfControlActivityRecords

}

**typeOfTachographCardId** especifica o tipo de cartão aplicado.

**cardStructureVersion** especifica a versão da estrutura que é aplicada no cartão.

**noOfControlActivityRecords** é o número de registos de actividade de controlo que o cartão pode memorizar.
