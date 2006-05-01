#### 2.50. DriverCardHolderIdentification

Informação memorizada num cartão de condutor e relativa à identificação do titular do cartão (requisito 195).

DriverCardHolderIdentification::= SEQUENCE {

cardHolderName HolderName,

cardHolderBirthDate Datef,

cardHolderPreferredLanguage Language

}

**cardHolderName** é o apelido e o nome próprio do titular do cartão de condutor.

**cardHolderBirthDate** é a data de nascimento do titular do cartão de condutor.

**cardHolderPreferredLanguage** é o idioma preferencial do titular do cartão.
