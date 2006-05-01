#### 2.36. CertificationAuthorityKID

Identificador da chave pública de uma autoridade certificadora nacional ou da autoridade certificadora europeia.

CertificationAuthorityKID::= SEQUENCE {

nationNumeric NationNumeric

nationAlpha NationAlpha

keySerialNumber INTEGER(0..255)

additionalInfo OCTET STRING(SIZE(2))

caIdentifier OCTET STRING(SIZE(1))

}

**nationNumeric** é o código numérico da autoridade certificadora nacional.

**keySerialNumber** é um número de série que distingue as diferentes chaves da autoridade certificadora caso sejam alteradas.

**additionalInfo** additionalInfo é um campo de dois bytes para codificações adicionais (específico da autoridade certificadora).

**caIdentifier** caIdentifier é um identificador que estabelece a distinção entre o identificador da chave de uma autoridade certificadora e outros identificadores de chave.

**Comprimento atribuído:** ′01h′.
