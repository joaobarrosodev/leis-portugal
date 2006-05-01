#### 2.39. CompanyCardApplicationIdentification

Informação memorizada num cartão de empresa e relativa à identificação da aplicação do cartão (requisito 190).

CompanyCardApplicationIdentification::= SEQUENCE {

typeOfTachographCardId EquipmentType,

cardStructureVersion CardStructureVersion,

noOfCompanyActivityRecords NoOfCompanyActivityRecords

}

**typeOfTachographCardId** especifica o tipo de cartão aplicado.

**cardStructureVersion** especifica a versão da estrutura que é aplicada no cartão.

**noOfCompanyActivityRecords** é o número de registos de actividade da empresa que o cartão pode memorizar.
