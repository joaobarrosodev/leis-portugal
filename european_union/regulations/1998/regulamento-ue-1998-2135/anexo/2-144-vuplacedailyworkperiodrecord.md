#### 2.144. VuPlaceDailyWorkPeriodRecord

Informação memorizada numa VU e relativa a um local onde um condutor inicia ou termina um período de trabalho diário (requisito 087).

VuPlaceDailyWorkPeriodRecord::= SEQUENCE {

fullCardNumber FullCardNumber,

placeRecord PlaceRecord

}

**fullCardNumber** é o tipo, o Estado-Membro emissor e o número do cartão do condutor.

**placeRecord** contém a informação relativa ao local.
