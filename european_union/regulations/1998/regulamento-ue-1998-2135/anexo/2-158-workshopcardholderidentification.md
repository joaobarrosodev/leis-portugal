#### 2.158. WorkshopCardHolderIdentification

Informação memorizada num cartão de centro de ensaio e relativa à identificação do seu titular (requisito 216).

WorkshopCardHolderIdentification::= SEQUENCE {

workshopName Name,

workshopAddress Address,

cardHolderName HolderName,

cardHolderPreferredLanguage Language

}

**workshopName** é o nome do centro de ensaio do titular do cartão.

**workshopAddress** é o endereço do centro de ensaio do titular do cartão.

**cardHolderName** é o apelido e o nome próprio do titular (p. ex., o nome do mecânico).

**cardHolderPreferredLanguage** é o idioma preferencial do titular do cartão.
