#### 2.46. DailyPresenceCounter

Contador, memorizado num cartão de condutor ou de centro de ensaio, que vai sofrendo acréscimos unitários por cada dia de calendário em que o cartão tenha estado inserido numa VU. Este tipo de dado tem a ver com os requisitos 199 e 219.

DailyPresenceCounter::= BCDString(SIZE(2))

**Comprimento atribuído**: Número consecutivo com o valor máximo de 9 999, recomeçando por 0. No momento da primeira emissão do cartão, o número é fixado em 0.
