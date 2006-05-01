#### 2.17. CardFaultData

Informação memorizada num cartão de condutor ou de centro de ensaio e relativa às falhas associadas ao titular do cartão (requisitos 207 e 223).

CardFaultData::= SEQUENCE SIZE(2) OF {

cardFaultRecords SET SIZE(NoOfFaultsPerType) OF CardFaultRecord

}

**CardFaultData** é uma sequência formada pelo conjunto de registos de falhas do aparelho de controlo ao qual se segue o conjunto de registos de falhas do cartão.

**cardFaultRecords** é um conjunto de registos de falhas de determinada categoria (falhas do aparelho de controlo ou do cartão).
