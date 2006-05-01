#### 2.43. ControlCardHolderIdentification

Informação memorizada num cartão de controlo e relativa à identificação do titular do cartão (requisito 232).

ControlCardHolderIdentification::= SEQUENCE {

controlBodyName Name,

controlBodyAddress Address,

cardHolderName HolderName,

cardHolderPreferredLanguage Language

}

**controlBodyName** é o nome (a designação) do organismo de controlo do titular do cartão.

**controlBodyAddress** é o endereço do organismo de controlo do titular do cartão.

**cardHolderName** é o apelido e o nome próprio do titular do cartão de controlo.

**cardHolderPreferredLanguage** é o idioma preferencial do titular do cartão.
