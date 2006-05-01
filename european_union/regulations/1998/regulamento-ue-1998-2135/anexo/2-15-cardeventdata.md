#### 2.15. CardEventData

Informação memorizada num cartão de condutor ou de centro de ensaio e relativa aos incidentes associados ao titular do cartão (requisitos 204 e 223).

CardEventData::= SEQUENCE SIZE(6) OF {

cardEventRecords SET SIZE(NoOfEventsPerType) OF CardEventRecord

}

**CardEventData** é uma sequência de registos cardEventRecords (com excepção dos registos relacionados com tentativas de violação da segurança, os quais são reunidos no último conjunto da sequência), por ordem crescente do valor de EventFaultType.

**cardEventRecords** é um conjunto de registos de incidentes de determinado tipo (ou categoria, no caso de incidentes relativos a tentativas de violação da segurança).
