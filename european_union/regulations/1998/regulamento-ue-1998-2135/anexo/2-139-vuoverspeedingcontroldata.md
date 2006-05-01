#### 2.139. VuOverSpeedingControlData

Informação memorizada numa VU e relativa a incidentes de excesso de velocidade desde o último controlo desse excesso (requisito 095).

VuOverSpeedingControlData::= SEQUENCE {

lastOverspeedControlTime TimeReal,

firstOverspeedSince TimeReal,

numberOfOverspeedSince OverspeedNumber

}

**lastOverspeedControlTime** é a data e a hora do último controlo do excesso de velocidade.

**firstOverspeedSince** é a data e a hora do primeiro excesso de velocidade desde aquele controlo.

**numberOfOverspeedSince** é o número de incidentes de excesso de velocidade desde o último controlo do excesso de velocidade.
