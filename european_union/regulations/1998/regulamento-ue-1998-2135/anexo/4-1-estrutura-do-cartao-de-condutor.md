#### 4.1. Estrutura do cartão de condutor

Uma vez personalizado, o cartão de condutor deve ter permanentemente as seguintes estrutura de ficheiro e condições de acesso:

Todas as estruturas de EF devem ser transparentes.

A leitura com envio seguro de mensagens deve ser possível para todos os ficheiros no âmbito de tacógrafos com DF.

O cartão de condutor deve ter a seguinte estrutura de dados:

Os valores seguintes, que servem para fornecer as dimensões no quadro anterior, são os valores mínimos e máximos do número de registos que a estrutura de dados do cartão de condutor deve utilizar:

|  |  | Mín. | Máx. |
| --- | --- | --- | --- |
| n1 | NoOfEventsPerType | 6 | 12 |
| n2 | NoOfFaultsPerType | 12 | 24 |
| n3 | NoOfCardVehicleRecords | 84 | 200 |
| n4 | NoOfCardPlaceRecords | 84 | 112 |
| n6 | CardActivityLengthRange | 5 544 bytes (28 dias * 93 mudanças de actividade) | 13 776 bytes (28 dias * 240 mudanças de actividade) |
