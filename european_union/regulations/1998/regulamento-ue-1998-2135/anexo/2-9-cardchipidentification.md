#### 2.9. CardChipIdentification

Informação memorizada num cartão e relativa à identificação do circuito integrado (CI) desse cartão (requisito 191).

CardChipIdentification::= SEQUENCE {

icSerialNumber OCTET STRING (SIZE(4)),

icManufacturingReferences OCTET STRING (SIZE(4))

}

**icSerialNumber** é o número de série do CI (circuito integrado), conforme definição na norma EN 726-3.

**icManufacturingReferences** é o identificador do fabricante e os elementos de fabrico do CI, conforme definição na norma EN 726-3.
