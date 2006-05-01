#### 4.2. Estrutura do cartão de centro de ensaio

Uma vez personalizado, o cartão de centro de ensaio deve ter permanentemente as seguintes estrutura de ficheiro e condições de acesso:

Todas as estruturas de EF devem ser transparentes.

A leitura com envio seguro de mensagens deve ser possível para todos os ficheiros no âmbito de tacógrafos com DF.

O cartão de centro de ensaio deve ter a seguinte estrutura de dados:

Os valores seguintes, que servem para fornecer as dimensões no quadro anterior, são os valores mínimos e máximos do número de registos que a estrutura de dados do cartão de centro de ensaio deve utilizar:

|  |  | Mín. | Máx. |
| --- | --- | --- | --- |
| n1 | NoOfEventsPerType | 3 | 3 |
| n2 | NoOfFaultsPerType | 6 | 6 |
| n3 | NoOfCardVehicleRecords | 4 | 8 |
| n4 | NoOfCardPlaceRecords | 6 | 8 |
| n5 | NoOfCalibrationRecords | 88 | 255 |
| n6 | CardActivityLengthRange | 198 bytes (1 dia * 93 mudanças de actividade) | 492 bytes (1 dia * 240 mudanças de actividade) |
