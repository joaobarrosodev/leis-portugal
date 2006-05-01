#### 2.57. FullCardNumber

Código que identifica plenamente um cartão tacográfico.

FullCardNumber::= SEQUENCE {

cardType EquipmentType,

cardIssuingMemberState NationNumeric,

cardNumber CardNumber

}

**cardType** é o tipo do cartão tacográfico.

**cardIssuingMemberState** é o código do Estado-Membro que emitiu o cartão.

**cardNumber** é o número do cartão.
