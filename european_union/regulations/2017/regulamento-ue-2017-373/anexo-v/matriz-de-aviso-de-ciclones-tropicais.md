### Matriz de aviso de ciclones tropicais

*Legenda:*

| = | = | uma linha dupla indica que o texto seguinte deve ser colocado sobre a linha subsequente. |
| --- | --- | --- |

Nota 1: os alcances e resoluções para os elementos numéricos incluídos no aviso de ciclone tropical são apresentados no apêndice 8.

Nota 2: as explicações das abreviaturas constam do documento 8400 da ICAO Procedures for Air Navigation Services — Abbreviations and Codes (PANS-ABC) «Procedimentos para serviços de navegação aérea — abreviaturas e códigos (PANS-ABC)».

Nota 3: todos os elementos são obrigatórios.

Nota 4: é obrigatória a inclusão do sinal de pontuação «dois pontos» após cada elemento do cabeçalho.

Nota 5: os números 1 a 19 são incluídos apenas por razões de clareza e não fazem parte do aviso, como mostra o exemplo.

| Elemento | Conteúdo detalhado | Matriz(es) | Exemplos |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Identificação do tipo de mensagem | Tipo de mensagem | TC ADVISORY |  | TC ADVISORY |  |
| 2 | Hora de origem | Ano, mês, dia e hora em UTC da emissão | DTG: | nnnnnnnn/nnnnZ | DTG: | 20040925/1600Z |
| 3 | Nome do TCAC | Nome do TCAC (indicador de localização ou nome completo) | TCAC: | nnnn ou nnnnnnnnnn | TCAC: TCAC: | YUFO MIAMI |
| 4 | Nome do ciclone tropical | Nome do ciclone tropical ou ««NN» para ciclones tropicais sem nome | TC: | nnnnnnnnnnnn ou NN | TC: | GLORIA |
| 5 | Número do aviso | Número do aviso (a começar por «01» para cada ciclone tropical) | NR: | nn | NR: | 01 |
| 6 | Posição do centro | Posição do centro do ciclone tropical (em graus e minutos) | PSN: | Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] | PSN: | N2706 W07306 |
| 7 | Direção e velocidade de movimento | Direção e velocidade de movimento indicadas em dezasseis pontos cardeais e km/h (ou kt), respetivamente, ou em movimento lento (< 6 km/h (3 kt)) ou estacionário (< 2 km/h (1 kt)) | MOV: | N nnKMH (ou KT) ou NNE nnKMH (ou KT) ou NE nnKMH (ou KT) ou ENE nnKMH (ou KT) ou E nnKMH (ou KT) ou ESE nnKMH (ou KT) ou SE nnKMH (ou KT) ou SSE nnKMH (ou KT) ou S nnKMH (ou KT) ou SSW nnKMH (ou KT) ou SW nnKMH (ou KT) ou WSW nnKMH (ou KT) ou W nnKMH (ou KT) ou WNW nnKMH (ou KT) ou NW nnKMH (ou KT) ou NNW nnKMH (ou KT) ou SLW ou STNR | MOV: | NW 20KMH |
| 8 | Pressão no centro | Pressão no centro (em hPa) | C: | nnnHPA | C: | 965HPA |
| 9 | Vento máximo à superfície | Vento máximo à superfície perto do centro (média de vento à superfície durante 10 minutos, em m/s (ou kt)) | MAX WIND: | nn[n]MPS (ou nn[n]KT) | MAX WIND: | 22 MPS |
| 10 | Previsão da posição central (+ 6 HR) | Dia e hora (em UTC) (6 horas a partir da «DTG» indicada na linha 2); previsão da posição (em graus e minutos) do centro do ciclone tropical | FCST PSN +6 HR: | nn/nnnnZ Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] | FCST PSN +6 HR: | 25/2200Z N2748 W07350 |
| 11 | Previsão de vento máximo à superfície (+ 6 HR) | Previsão de vento máximo à superfície (6 horas a partir da «DTG» indicada na linha 2) | FCST MAX WIND +6 HR: | nn[n]MPS (ou nn[n]KT) | FCST MAX WIND +6 HR: | 22 MPS |
| 12 | Previsão da posição central (+ 12 HR) | Dia e hora (em UTC) (12 horas a partir da «DTG» indicada na linha 2); previsão da posição (em graus e minutos) do centro do ciclone tropical | FCST PSN +12 HR: | nn/nnnnZ Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] | FCST PSN +12 HR: | 26/0400Z N2830 W07430 |
| 13 | Previsão de vento máximo à superfície (+ 12 HR) | Previsão de vento máximo à superfície (12 horas a partir da «DTG» indicada na linha 2) | FCST MAX WIND + 12 HR: | nn[n]MPS (ou nn[n]KT) | FCST MAX WIND + 12 HR: | 22 MPS |
| 14 | Previsão da posição central (+ 18 HR) | Dia e hora (em UTC) (18 horas a partir da «DTG» indicada na linha 2); previsão da posição (em graus e minutos) do centro do ciclone tropical | FCST PSN +18 HR: | nn/nnnnZ Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] | FCST PSN +18 HR: | 26/1000Z N2852 W07500 |
| 15 | Previsão de vento máximo à superfície (+ 18 HR) | Previsão de vento máximo à superfície (18 horas a partir da «DTG» indicada na linha 2) | FCST MAX WIND + 18 HR: | nn[n]MPS (ou nn[n]KT) | FCST MAX WIND + 18 HR: | 21 MPS |
| 16 | Previsão da posição central (+ 24 HR) | Dia e hora (em UTC) (24 horas ao dia e sete dias por semana a partir da «DTG» indicada na linha 2); previsão da posição (em graus e minutos) do centro do ciclone tropical | FCST PSN +24 HR: | nn/nnnnZ Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] | FCST PSN +24 HR: | 26/1600Z N2912 W07530 |
| 17 | Previsão de vento máximo à superfície (+ 24 HR) | Previsão de vento máximo à superfície (24 horas ao dia e sete dias por semana a partir da «DTG» indicada na linha 2) | FCST MAX WIND + 24 HR: | nn[n]MPS (ou nn[n]KT) | FCST MAX WIND + 24 HR: | 20 MPS |
| 18 | Observações | Observações, se for caso disso | RMK: | Texto livre até 256 carateres ou NIL | RMK: | NIL |
| 19 | Hora prevista de emissão do próximo aviso | Ano, mês, dia e hora (em UTC) previstos da emissão do próximo aviso | NXT MSG: | [BFR] nnnnnnnn/nnnnZ ou NO MSG EXP | NXT MSG: | 20040925/2000Z |
