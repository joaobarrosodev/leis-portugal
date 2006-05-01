#### 8.2. Formatos dos dataRecords

Os quadros que se seguem (39 a 42) referem os formatos a utilizar pelos serviços ReadDataByIdentifier e WriteDataByIdentifier.

O quadro 39 indica o comprimento, a resolução e a gama de funcionamento de cada parâmetro identificado pelo seu recordDataIdentifier:

| Nome do parâmetro | Comprimento (bytes) | Resolução | Gama de funcionamento |
| --- | --- | --- | --- |
| TimeDate | 8 | V. quadro 40 |  |
| HighResolutionTotalVehicleDistance | 4 | ganho 5 m/bit, deslocamento 0 m | 0 a + 21 055 406 km |
| Kfactor | 2 | ganho 0,001 imp./m/bit, deslocamento 0 | 0 a 64,255 imp./m |
| LfactorTyreCircumference | 2 | ganho 0,125 10^-3^ m/bit, deslocamento 0 | 0 a 8 031 m |
| WvehicleCharacteristicFactor | 2 | ganho 0,001 imp./m/bit, deslocamento 0 | 0 a 64,255 imp./m |
| TyreSize | 15 | ASCII | ASCII |
| NextCalibrationDate | 3 | V. quadro 41 |  |
| SpeedAuthorised | 2 | ganho 1/256 km/h/bit, deslocamento 0 | 0 a 250 996 km/h |
| RegisteringMemberState | 3 | ASCII | ASCII |
| VehicleRegistrationNumber | 14 | V. quadro 42 |  |
| VIN | 17 | ASCII | ASCII |

O quadro 40 indica os formatos dos diversos bytes do parâmetro TimeDate:

| Byte | Definição do parâmetro | Resolução | Gama de funcionamento |
| --- | --- | --- | --- |
| 1 | Segundos | ganho 0,25 s/bit, deslocamento 0 s | 0 a 59,75 s |
| 2 | Minutos | ganho 1 min/bit, deslocamento 0 min | 0 a 59 min |
| 3 | Horas | ganho 1 h/bit, deslocamento 0 h | 0 a 23 h |
| 4 | Mês | ganho 1 mês/bit, deslocamento 0 meses | 1 a 12 meses |
| 5 | Dia | ganho 0,25 dias/bit, deslocamento 0 dias (v. Nota quadro 41) | 0,25 a 31,75 dias |
| 6 | Ano | ganho 1 ano/bit, deslocamento +1985 anos (v. Nota quadro 41) | 1985 a 2235 anos |
| 7 | Deslocamento local em minutos | ganho 1 min/bit, deslocamento - 125 min | - 59 a 59 min |
| 8 | Deslocamento local em horas | ganho 1 h/bit, deslocamento - 125 h | - 23 a + 23 h |

O quadro 41 indica os formatos dos diversos bytes do parâmetro NextCalibrationDate:

| Byte | Definição do parâmetro | Resolução | Gama de funcionamento |
| --- | --- | --- | --- |
| 1 | Mês | ganho 1 mês/bit, deslocamento 0 meses | 1 a 12 meses |
| 2 | Dia | ganho 0,25 dia/bit, deslocamento 0 dias (v. Nota infra) | 0,25 a 31,75 dias |
| 3 | Ano | ganho 1 ano/bit, deslocamento +1985 anos (v. Nota infra) | 1985 a 2235 anos |
| Nota relativa à utilização do parâmetro «Dia»: 1. O valor 0 para a data é nulo. Os valores 1, 2, 3 e 4 são utilizados para identificar o primeiro dia do mês; os valores 5, 6, 7 e 8 identificam o segundo dia do mês; e assim sucessivamente. 2. Este parâmetro não influi no parâmetro «Horas» nem o altera. Nota relativa à utilização do parâmetro «Ano»: O valor 0 identifica o ano de 1985; o valor 1 identifica o ano de 1986; e assim sucessivamente. |  |  |  |

O quadro 42 indica os formatos dos diversos bytes do parâmetro VehicleRegistrationNumber:

| Byte | Definição do parâmetro | Resolução | Gama de funcionamento |
| --- | --- | --- | --- |
| 1 | Code Page (cf. definição Apêndice 1) | ASCII | 01 a 0A |
| 2 a 14 | VehicleRegistrationNumber VRN (cf. definição Apêndice 1) | ASCII | ASCII |
