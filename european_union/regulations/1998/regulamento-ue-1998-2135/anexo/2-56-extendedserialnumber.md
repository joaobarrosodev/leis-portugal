#### 2.56. ExtendedSerialNumber

Identificação, única, de um equipamento. Pode também ser utilizado como identificador da chave pública do equipamento.

ExtendedSerialNumber::= SEQUENCE {

serialNumber INTEGER(0..2^32^-1)

monthYear BCDString(SIZE(2))

type OCTET STRING(SIZE(1))

manufacturerCode ManufacturerCode

}

**serialNumber** é um número de série do equipamento, único para o fabricante, para o tipo do equipamento e para o mês infra.

**monthYear** é a identificação do mês e do ano de fabrico (ou de atribuição do número de série).

**Comprimento atribuído:** codificação BCD de Month (mês, com dois algarismos) e de Year (ano, com os dois últimos algarismos).

**type** é um identificador do tipo do equipamento.

**Comprimento atribuído:** específico do fabricante, com valor reservado ′FFh′.

**manufacturerCode** é o código numérico do fabricante do equipamento.
