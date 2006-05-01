#### 2.125. VuControlActivityRecord

Informação memorizada numa VU e relativa a um controlo executado por meio da mesma (requisito 102).

VuControlActivityRecord::= SEQUENCE {

controlType ControlType,

controlTime TimeReal,

controlCardNumber FullCardNumber,

downloadPeriodBeginTime TimeReal,

downloadPeriodEndTime TimeReal

}

**controlType** é o tipo do controlo.

**controlTime** é a data e a hora do controlo.

**ControlCardNumber** identifica o cartão de controlo utilizado para o controlo.

**downloadPeriodBeginTime** é a hora de início do período de eventual descarregamento.

**downloadPeriodEndTime** é a hora de finalização do período de eventual descarregamento.
