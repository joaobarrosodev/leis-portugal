#### 2.84. PlaceRecord

Informação relativa a um local onde se inicia ou termina um período de trabalho diário (requisitos 087, 202 e 221).

PlaceRecord::= SEQUENCE {

>entryTime TimeReal,

entryTypeDailyWorkPeriod EntryTypeDailyWorkPeriod,

dailyWorkPeriodCountry NationNumeric,

dailyWorkPeriodRegion RegionNumeric,

vehicleOdometerValue OdometerShort

}

**entryTime** é uma data e hora relativa à entrada.

**entryTypeDailyWorkPeriod** é o tipo de entrada.

**dailyWorkPeriodCountry** é o país introduzido.

**dailyWorkPeriodRegion** é a região introduzida.

**vehicleOdometerValue** é o valor odométrico no momento da introdução do local.
