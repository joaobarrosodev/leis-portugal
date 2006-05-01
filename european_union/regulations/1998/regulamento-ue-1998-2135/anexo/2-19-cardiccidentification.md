#### 2.19. CardIccIdentification

Informação memorizada num cartão e relativa à identificação do circuito integrado (CI) (requisito 192).

CardIccIdentification::= SEQUENCE {

clockStop OCTET STRING (SIZE(1)),

cardExtendedSerialNumber ExtendedSerialNumber,

cardApprovalNumber CardApprovalNumber

cardPersonaliserID OCTET STRING (SIZE(1)),

embedderIcAssemblerId OCTET STRING (SIZE(5)),

icIdentifier OCTET STRING (SIZE(2))

}

**clockStop** é o modo Clockstop (relógio parado), cf. definição na norma EN 726-3.

**cardExtendedSerialNumber** é o número de série do cartão de CI e a sua referência de fabrico, cf. definição na norma EN 726-3 e especificação através do tipo de dado ExtendedSerialNumber.

**cardApprovalNumber** é o número de homologação de tipo do cartão.

**cardPersonaliserID** é a ID personalizadora do cartão, cf. definição na norma EN 726-3.

**embedderIcAssemblerId** é o identificador do fabricante ou montador do CI, cf. definição na norma EN 726-3.

**icIdentifier** é o identificador do CI no cartão e do seu fabricante, cf. definição na norma EN 726-3.
