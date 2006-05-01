#### 2.5. CardActivityDailyRecord

Informação memorizada num cartão e relativa às actividades de condutor num determinado dia de calendário. Este tipo de dado está relacionado com os requisitos 199 e 219.

CardActivityDailyRecord::= SEQUENCE {

activityPreviousRecordLength INTEGER(0..CardActivityLengthRange),

activityRecordDate TimeReal,

activityDailyPresenceCounter DailyPresenceCounter,

activityDayDistance Distance,

activityChangeInfo SET SIZE(1..1 440 ) OF ActivityChangeInfo

}

**activityPreviousRecordLength** é o comprimento total, em bytes, do anterior registo diário. O valor máximo é dado pelo comprimento do OCTET STRING que contém estes registos (ver CardActivityLengthRange na secção 3). Se este registo for o registo diário mais antigo, o valor de activityPreviousRecordLength deve ser fixado em 0.

**activityRecordLength** é o comprimento total, em bytes, deste registo. O valor máximo é dado pelo comprimento do OCTET STRING que contém estes registos.

**activityRecordDate** é a data do registo.

**activityDailyPresenceCounter** é o contador de presenças diárias relativo ao cartão neste dia.

**activityDayDistance** é a distância total percorrida pelo veículo neste dia.

**activityChangeInfo** é o conjunto de dados ActivityChangeInfo relativos ao condutor neste dia. Pode conter, no máximo, 1 440 valores (uma mudança de actividade por minuto). Este conjunto inclui sempre a ActivityChangeInfo que codifica a situação do condutor às 00h00.
