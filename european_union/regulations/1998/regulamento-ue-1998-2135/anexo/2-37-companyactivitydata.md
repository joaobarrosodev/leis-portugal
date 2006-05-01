#### 2.37. CompanyActivityData

Informação memorizada num cartão de empresa e relativa às actividades executadas com o cartão (requisito 237).

CompanyActivityData::= SEQUENCE {

companyPointerNewestRecord INTEGER(0..NoOfCompanyActivityRecords-1),

companyActivityRecords SET SIZE(NoOfCompanyActivityRecords) OF

companyActivityRecord SEQUENCE {

companyActivityType CompanyActivityType,

companyActivityTime TimeReal,

cardNumberInformation FullCardNumber,

vehicleRegistrationInformation VehicleRegistrationIdentification,

downloadPeriodBegin TimeReal,

downloadPeriodEnd TimeReal

}

}

**companyPointerNewestRecord** é o índice do último companyActivityRecord («registo da actividade da empresa») actualizado.

**Comprimento atribuído:** número correspondente ao numerador do registo da actividade da empresa, começando por ′0′ à primeira ocorrência de registos da actividade da empresa na estrutura.

**companyActivityRecords** é o conjunto de todos os registos de actividade da empresa.

**companyActivityRecord** é a sequência de informação relativa à actividade da empresa.

**companyActivityType** é o tipo em que se integra a actividade da empresa.

**companyActivityTime** é a data e a hora da actividade da empresa.

**cardNumberInformation** é o número e o Estado-Membro emissor do cartão eventualmente descarregado.

**vehicleRegistrationInformation** é o VRN (número de matrícula) e o Estado-Membro de registo do veículo descarregado, bloqueado ou desbloqueado.

**downloadPeriodBegin** e **downloadPeriodEnd** é o período eventualmente descarregado da VU.
