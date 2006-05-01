#### 2.153. VuTimeAdjustmentRecord

Informação memorizada numa VU e relativa a um ajustamento do tempo executado fora do âmbito de uma calibração regular (requisito 101).

VuTimeAdjustmentRecord::= SEQUENCE {

oldTimeValue TimeReal,

oldTimeValue TimeReal,

newTimeValue TimeReal,

workshopName Name,

workshopAddress Address,

workshopCardNumber FullCardNumber

}

**oldTimeValue, newTimeValue**, são os valores antigo e novo da data e da hora.

**workshopName, workshopAddress**, são o nome e o endereço do centro de ensaio.

**workshopCardNumber** identifica o cartão de centro de ensaio utilizado para efectuar o ajustamento do tempo.
