#### 2.128. VuDetailedSpeedData

Informação memorizada numa VU e relativa à velocidade detalhada do veículo.

VuDetailedSpeedData::= SEQUENCE

noOfSpeedBlocks INTEGER(0.2^16^-1),

vuDetailedSpeedBlocks SET SIZE(noOfSpeedBlocks) OF VuDetailedSpeedBlock

}

**noOfSpeedBlocks** é o número de blocos de velocidade no conjunto vuDetailedSpeedBlocks.

**vuDetailedSpeedBlocks** é o conjunto de blocos de velocidade detalhada.
