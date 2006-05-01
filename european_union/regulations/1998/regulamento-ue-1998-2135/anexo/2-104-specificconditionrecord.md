#### 2.104. SpecificConditionRecord

Informação memorizada num cartão de condutor ou de centro de ensaio ou numa unidade-veículo e relativa a uma condição especial (requisitos 105a, 212a e 230a).

SpecificConditionRecord::= SEQUENCE {

entryTime TimeReal,

specificConditionType SpecificConditionType

}

**entryTime** é a data e a hora da entrada.

**specificConditionType** é o código que identifica a condição especial.
