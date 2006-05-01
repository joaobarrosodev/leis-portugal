#### 2.35. CertificateRequestID

Identificação, única, de um pedido de certificado. Pode também ser utilizada como identificador da chave pública de uma unidade-veículo se o número de série da VU à qual a chave se destina não for conhecido no momento da geração do certificado.

CertificateRequestID::= SEQUENCE {

requestSerialNumber INTEGER(0..2^32^-1)

requestMonthYear BCDString(SIZE(2))

crIdentifier OCTET STRING(SIZE(1))

manufacturerCode ManufacturerCode

}

**requestSerialNumber** é um número de série do pedido de certificado, único para o fabricante e para o mês **infra**.

**requestMonthYear** é a identificação do mês e do ano do pedido de certificado.

**Comprimento atribuído:** codificação BCD do mês (dois algarismos) e do ano (os dois últimos algarismos).

**crIdentifier** é um identificador que estabelece a distinção entre um pedido de certificado e um número de série alargado.

**Comprimento atribuído:** ′FFh′.

**manufacturerCode** é o código numérico do fabricante que pede o certificado.
