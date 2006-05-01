#### 2.130. VuDownloadActivityData

Informação memorizada numa VU e relativa ao seu último descarregamento (requisito 105).

VuDownloadActivityData::= SEQUENCE {

downloadingTime TimeReal,

fullCardNumber FullCardNumber,

companyOrWorkshopName Name

}

**downloadingTime** é a data e a hora do descarregamento.

**fullCardNumber** identifica o cartão utilizado para autorizar o descarregamento.

**companyOrWorkshopName** é o nome da empresa ou do centro de ensaio.
