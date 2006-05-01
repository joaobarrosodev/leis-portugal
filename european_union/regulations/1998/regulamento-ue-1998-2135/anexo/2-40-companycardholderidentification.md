#### 2.40. CompanyCardHolderIdentification

Informação memorizada num cartão de empresa e relativa à identificação do seu titular (requisito 236).

CompanyCardHolderIdentification::= SEQUENCE {

companyName Name,

companyAddress Address,

cardHolderPreferredLanguage Language

}

**companyName** é o nome da empresa titular.

**companyAddress** é o endereço da empresa titular.

**cardHolderPreferredLanguage** é o idioma preferencial do titular do cartão.
