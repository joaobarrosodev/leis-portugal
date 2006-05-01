#### 2.13. CardDriverActivity

Informação memorizada num cartão de condutor ou de centro de ensaio e relativa às actividades do condutor (requisitos 199 e 219).

CardDriverActivity::= SEQUENCE {

activityPointerOldestDayRecord INTEGER(0..CardActivityLengthRange-1),

activityPointerNewestRecord INTEGER(0..CardActivityLengthRange-1),

activityDailyRecords OCTET STRING (SIZE(CardActivityLengthRange))

}

**activityPointerOldestDayRecord** é a especificação do início do local de memorização (número de bytes desde o princípio da cadeia) do mais antigo registo diário completo na cadeia activityDailyRecords. O valor máximo é dado pelo comprimento da cadeia.

**activityPointerNewestRecord** é a especificação do início do local de memorização (número de bytes desde o princípio da cadeia) do mais recente registo diário na cadeia activityDailyRecords. O valor máximo é dado pelo comprimento da cadeia.

**activityDailyRecords** é o espaço disponível para memorizar os dados relativos à actividade de condutor (estrutura dos dados: CardActivityDailyRecord) por cada dia de calendário em que o cartão tenha sido utilizado.

**Comprimento atribuído:** esta cadeia de octetos é ciclicamente preenchida com registos de CardActivityDailyRecord. Na primeira utilização, a memorização é iniciada no primeiro byte da cadeia. Cada novo registo é apenso ao final do precedente. Quando a cadeia está preenchida, a memorização prossegue no primeiro byte da cadeia, independentemente de haver uma descontinuidade dentro de um elemento de dado. Antes de se colocarem novos dados de actividade na cadeia (aumentando o actual activityDailyRecord ou colocando um novo activityDailyRecord) em substituição dos dados de actividade mais antigos, o activityPointerOldestDayRecord tem de ser actualizado, em reflexo da nova localização do mais antigo registo diário completo, e a activityPreviousRecordLength deste (novo) registo diário completo mais antigo deve ser fixada em 0.
