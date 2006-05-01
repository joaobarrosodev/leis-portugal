#### 2.110. TimeReal

Código para um campo combinado de data e hora, em que a data e a hora são expressas como segundos depois das 00h00m 00s TMG de 1.1.1970.

TimeReal{INTEGER:TimeRealRange}::= INTEGER(0..TimeRealRange)

**Comprimento atribuído — Alinhamento de octetos**: Número de segundos a partir da meia-noite TMG de 1.1.1970.

O valor máximo de data/hora situa-se no ano de 2106.
