#### 2.47. Datef

Data expressa num formato numérico que pode ser impresso de imediato.

Datef::= SEQUENCE {

year BCDString(SIZE(2)),

month BCDString(SIZE(1)),

day BCDString(SIZE(1))

}

**Comprimento atribuído:**

yyyy Ano

mm Mês

dd Dia

′00000000′H não denota explicitamente qualquer data.
