#### 2.134. VuFaultRecord

Informação memorizada numa VU e relativa a uma falha (requisito 096).

VuFaultRecord::= SEQUENCE {

faultType EventFaultType,

faultRecordPurpose EventFaultRecordPurpose,

faultBeginTime TimeReal,

faultEndTime TimeReal,

cardNumberDriverSlotBegin FullCardNumber,

cardNumberCodriverSlotBegin FullCardNumber,

cardNumberDriverSlotEnd FullCardNumber,

cardNumberCodriverSlotEnd FullCardNumber

}

**faultType** é o tipo de falha no aparelho de controlo.

**faultRecordPurpose** é o objectivo (motivo, finalidade) pelo qual esta falha foi registada.

**faultBeginTime** é a data e a hora de início da falha.

**faultEndTime** é a data e a hora de cessação da falha.

**cardNumberDriverSlotBegin** identifica o cartão que se encontrava inserido na ranhura do condutor principal no momento em que se iniciou a falha.

**cardNumberCodriverSlotBegin** identifica o cartão que se encontrava inserido na ranhura do ajudante no momento em que se iniciou a falha.

**cardNumberDriverSlotEnd** identifica o cartão que se encontrava inserido na ranhura do condutor principal no momento em que terminou a falha.

**cardNumberCodriverSlotEnd** identifica o cartão que se encontrava inserido na ranhura do ajudante no momento em que terminou a falha.
