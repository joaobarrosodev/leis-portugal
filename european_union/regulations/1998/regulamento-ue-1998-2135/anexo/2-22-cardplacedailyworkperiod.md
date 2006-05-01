#### 2.22. CardPlaceDailyWorkPeriod

Informação memorizada num cartão de condutor ou de centro de ensaio e relativa aos locais onde se iniciam e/ou terminam os períodos de trabalho diário (requisitos 202 e 221).

CardPlaceDailyWorkPeriod::= SEQUENCE {

placePointerNewestRecord INTEGER(0..NoOfCardPlaceRecords-1),

placeRecords SET SIZE(NoOfCardPlaceRecords) OF PlaceRecord

}

**placePointerNewestRecord** é o índice do último registo actualizado do local.

**Comprimento atribuído:** número correspondente ao numerador do registo do local, começando por ′0′ à primeira ocorrência de registos de local na estrutura.

**placeRecords** é o conjunto dos registos que contêm informação acerca dos locais introduzidos.
