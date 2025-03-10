#### Matriz de aviso de ciclones tropicais

*Legenda:*

| M | = | inclusão obrigatória; |
| --- | --- | --- |

| C | = | inclusão condicional, consoante aplicável; |
| --- | --- | --- |

| O | = | inclusão opcional; |
| --- | --- | --- |

| = | = | uma linha dupla indica que o texto seguinte deve ser colocado sobre a linha subsequente. |
| --- | --- | --- |

*Nota 1:* Os alcances e as resoluções para os elementos numéricos incluídos no aviso de ciclone tropical são apresentados no apêndice 8.

*Nota 2:* As explicações das abreviaturas constam do documento 8400 da ICAO *Procedures for Air Navigation Services — Abbreviations and Codes (PANS-ABC) [Procedimentos para serviços de navegação aérea — abreviaturas e códigos (PANS-ABC)]*.

*Nota 3:* É obrigatória a inclusão do sinal de pontuação «dois pontos» («:») após cada elemento do cabeçalho.

*Nota 4:* Os números das linhas na coluna «Ref.ª» são incluídos apenas por razões de clareza e facilidade de referência mas não fazem parte do aviso relativo a ciclones tropicais.

| Ref.ª | Elemento | Conteúdo detalhado | Matriz(es) |  |
| --- | --- | --- | --- | --- |
| 1 | Identificação do tipo de mensagem (M) | Tipo de mensagem | TC ADVISORY |  |
| 2 | Linhas novas |  |  |  |
| 3 | Indicador de estatuto (C) [(^1^)](http://publications.europa.eu/resource/cellar/70e450f1-0449-11f0-9503-01aa75ed71a1.0020.02/DOC_1#E0048) | Indicador de teste ou exercício | ESTATUTO: | TEST *ou* EXER |
| 4 | Linhas novas |  |  |  |
| 5 | Hora de origem (M) | Ano, mês, dia e hora em UTC da emissão | DTG: | nnnnnnnn/nnnnZ |
| 6 | Linhas novas |  |  |  |
| 7 | Nome do VAAC (M) | Nome do TCAC (indicador de localização *ou* nome completo) | TCAC: | nnnn *ou* nnnnnnnnnn |
| 8 | Linhas novas |  |  |  |
| 9 | Nome do ciclone tropical | Nome do ciclone tropical *ou*«“NN» para ciclones tropicais sem nome | TC: | nnnnnnnnnnnn *ou* NN |
| 10 | Linhas novas |  |  |  |
| 11 | Número do aviso (M) | Aviso: ano por extenso e número da mensagem (sequência em separado para cada ciclone tropical) | ADVISORY NR: | nnnn/[n][n][n]n |
| 12 | Linhas novas |  |  |  |
| 13 | Posição observada do centro (M) | Dia e hora (em UTC) e posição do centro do ciclone tropical (em graus e minutos) | OBS PSN: | nn/nnnnZ Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] |
| 14 | Linhas novas |  |  |  |
| 15 | CB observados (O) [(^2^)](http://publications.europa.eu/resource/cellar/70e450f1-0449-11f0-9503-01aa75ed71a1.0020.02/DOC_1#E0049) | Localização de CB (em termos de latitude e longitude (em graus e minutos)) e extensão vertical (nível de voo) | CB: | WI nnnKM (ou nnnNM) OF TC CENTRE *ou* WI [(^3^)](http://publications.europa.eu/resource/cellar/70e450f1-0449-11f0-9503-01aa75ed71a1.0020.02/DOC_1#E0050) Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – [Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn]] TOP [ABV ou BLW] FLnnn NIL |
| 16 | Linhas novas |  |  |  |
| 17 | Direção e velocidade de movimento (M) | Direção e velocidade de movimento indicadas em dezasseis pontos cardeais e km/h (*ou* kt), respetivamente, *ou* estacionário (< 2 km/h (1 kt)) | MOV: | N nnKMH (*ou* KT) *ou* NNE nnKMH (*ou* KT) *ou* NE nnKMH (*ou* KT) *ou* ENE nnKMH (*ou* KT) *ou* E nnKMH (*ou* KT) *ou* ESE nnKMH (*ou* KT) *ou* SE nnKMH (*ou* KT) *ou* SSE nnKMH (*ou* KT) *ou* S nnKMH (*ou* KT) *ou* SSW nnKMH (*ou* KT) *ou* SW nnKMH (*ou* KT) *ou* WSW nnKMH (*ou* KT) *ou* W nnKMH (*ou* KT) *ou* WNW nnKMH (*ou* KT) *ou* NW nnKMH (*ou* KT) *ou* NNW nnKMH (*ou* KT) *ou* STNR |
| 18 | Linhas novas |  |  |  |
| 19 | Mudanças na intensidade (M) | Alterações da velocidade máxima do vento à superfície no momento da observação | INTST CHANGE: | INTSF *ou* WKN *ou* NC |
| 20 | Linhas novas |  |  |  |
| 21 | Pressão no centro (M) | Pressão no centro (em hPa) | C: | nnnHPA |
| 22 | Linhas novas |  |  |  |
| 23 | Vento máximo à superfície (M) | Vento máximo à superfície perto do centro (média de vento à superfície durante 10 minutos, em kt) | MAX WIND: | nn[n]KT |
| 24 | Linhas novas |  |  |  |
| 25 | Previsão da posição central (+6 HR) (M) | Dia e hora (em UTC) (6 horas a partir da «DTG» indicada na linha 5); Previsão da posição (em graus e minutos) do centro do ciclone tropical | FCST PSN +6 HR: | nn/nnnnZ Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] |
| 26 | Linhas novas |  |  |  |
| 27 | Previsão de vento máximo à superfície (+6 HR) (M) | Previsão de vento máximo à superfície (6 horas a partir da «DTG» indicada na linha 5) | FCST MAX WIND +6 HR: | nn[n]KT |
| 28 | Linhas novas |  |  |  |
| 29 | Previsão da posição central (+12 HR) (M) | Dia e hora (em UTC) (12 horas a partir da «DTG» indicada na linha 5); Previsão da posição (em graus e minutos) do centro do ciclone tropical | FCST PSN +12 HR: | nn/nnnnZ Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] |
| 30 | Linhas novas |  |  |  |
| 31 | Previsão de vento máximo à superfície (+12 HR) | Previsão de vento máximo à superfície (12 horas a partir da «DTG» indicada na linha 5) | FCST MAX WIND +12 HR: | nn[n]KT |
| 32 | Linhas novas |  |  |  |
| 33 | Previsão da posição central (+18 HR) (M) | Dia e hora (em UTC) (18 horas a partir da «DTG» indicada na linha 5) Previsão da posição (em graus e minutos) do centro do ciclone tropical | FCST PSN +18 HR: | nn/nnnnZ Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] |
| 34 | Linhas novas |  |  |  |
| 35 | Previsão de vento máximo à superfície (+18 HR) | Previsão de vento máximo à superfície (18 horas a partir da «DTG» indicada na linha 5) | FCST MAX WIND +18 HR: | nn[n]KT |
| 36 | Linhas novas |  |  |  |
| 37 | Previsão da posição central (+24 HR) (M) | Dia e hora (em UTC) (24 horas a partir da «DTG» indicada na linha 5); Previsão da posição (em graus e minutos) do centro do ciclone tropical | FCST PSN +24 HR: | nn/nnnnZ Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] |
| 38 | Linhas novas |  |  |  |
| 39 | Previsão de vento máximo à superfície (+24 HR) (M) | Previsão de vento máximo à superfície (24 horas a partir da «DTG» indicada na linha 5) | FCST MAX WIND +24 HR: | nn[n]KT |
| 40 | Linhas novas |  |  |  |
| 41 | Observações (M) | Observações, se for caso disso | RMK: | Texto livre até 256 carateres *ou* NIL |
| 42 | Linhas novas |  |  |  |
| 43 | Hora prevista de emissão do próximo aviso (M) | Ano, mês, dia e hora (em UTC) previstos da emissão do próximo aviso | NXT MSG: | [BFR] nnnnnnnn/nnnnZ *ou* NO MSG EXP |
| (^1^) Utilizado apenas quando a mensagem é emitida para indicar que está a decorrer um teste ou um exercício. Quando for incluída a palavra «TEST» ou a abreviatura «EXER», a mensagem pode conter informações que não devem ser utilizadas em termos operacionais ou que, de outro modo, terminarão imediatamente após a palavra «TEST». (^2^) No caso de CB associados a um ciclone tropical que cubram mais do que uma área dentro da área de competência, este elemento pode ser repetido conforme necessário. (^3^) O número de coordenadas deve ser mantido num mínimo e não deverá normalmente exceder sete. |  |  |  |  |
