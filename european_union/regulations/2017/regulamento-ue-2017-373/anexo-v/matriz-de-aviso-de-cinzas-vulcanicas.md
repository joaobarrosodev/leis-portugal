### Matriz de aviso de cinzas vulcânicas.

*Legenda:*

| M | = | inclusão obrigatória; |
| --- | --- | --- |

| O | = | inclusão opcional; |
| --- | --- | --- |

| = | = | uma linha dupla indica que o texto seguinte deve ser colocado sobre a linha subsequente. |
| --- | --- | --- |

Nota 1: os alcances e resoluções para os elementos numéricos incluídos nos reportes aéreos especiais são apresentados no apêndice 8.

Nota 2: as explicações das abreviaturas constam do documento 8400 da ICAO Procedures for Air Navigation Services — Abbreviations and Codes (PANS-ABC) «Procedimentos para serviços de navegação aérea — abreviaturas e códigos (PANS-ABC)».

Nota 3: é obrigatória a inclusão do sinal de pontuação «dois pontos» após cada elemento do cabeçalho.

Nota 4: os números 1 a 18 são incluídos apenas por razões de clareza e não fazem parte do aviso, como mostra o exemplo.

| Elemento | Conteúdo detalhado | Matriz(es) | Exemplos |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Identificação do tipo de mensagem (M) | Tipo de mensagem | VA ADVISORY | VA ADVISORY |  |  |
| 2 | Hora de origem (M) | Ano, mês, dia, hora em UTC | DTG: | nnnnnnnn/nnnnZ | DTG: | 20080923/0130Z |
| 3 | Nome do VAAC (M) | Nome do VAAC | VAAC: | nnnnnnnnnnnn | VAAC: | TOKYO |
| 4 | Nome do vulcão (M) | Nome e número do vulcão de acordo com a IAVCEI (International Association of Volcanology and Chemistry of the Earth’s Interior) | VOLCANO: | nnnnnnnnnnnnnnnnnnnnnn [nnnnnn] ou UNKNOWN ou UNNAMED | VOLCANO: VOLCANO: | KARYMSKY 1000-13 UNNAMED |
| 5 | Localização do vulcão (M) | Localização do vulcão em graus e minutos | PSN: | Nnnnn ou Snnnn Wnnnnn ou Ennnnn ou UNKNOWN | PSN: PSN: | N5403 E15927 UNKNOWN |
| 6 | Estado ou região (M) | Estado ou região se não forem comunicadas cinzas sobre um Estado | AREA: | nnnnnnnnnnnnnnnn | AREA: | RÚSSIA |
| 7 | Elevação de topo (M) | Elevação de topo em m (ou ft) | SUMMIT ELEV: | nnnnM (ou nnnnnFT) | SUMMIT ELEV: | 1536M |
| 8 | Número do aviso (M) | Número do aviso: ano por extenso e número da mensagem (sequência em separado para cada vulcão) | ADVISORY NR: | nnnn/nnnn | ADVISORY NR: | 2008/4 |
| 9 | Fonte de informação (M) | Fonte de informação, utilizando texto livre | INFO SOURCE: | Texto livre até 32 carateres | INFO SOURCE: | MTSAT-1R KVERT KEMSD |
| 10 | Código de cor (O) | Código de cor da aviação | AVIATION COLOUR CODE: | RED ou ORANGE ou YELLOW ou GREEN ou UNKNOWN ou NOT GIVEN ou NIL | AVIATION COLOUR CODE: | RED |
| 11 | Detalhes da erupção (M) | Detalhes da erupção (incluindo data/hora da(s) erupção(ões)) | ERUPTION DETAILS: | Texto livre até 64 carateres ou UNKNOWN | ERUPTION DETAILS: | ERUPTION AT 20080923/0000Z FL300 REPORTED |
| 12 | Hora de observação (ou estimativa) das nuvens de cinzas vulcânicas (M) | Dia e hora (em UTC) de observação (ou estimativa) das nuvens de cinzas vulcânicas | OBS (ou EST) VA DTG: | nn/nnnnZ | OBS VA DTG: | 23/0100Z |
| 13 | Nuvens de cinzas vulcânicas observadas ou estimadas (M) | Extensão horizontal (em graus e minutos) e vertical à hora de observação das nuvens de cinzas observadas ou estimadas ou, se a base for desconhecida, do topo das nuvens de cinzas observadas ou estimadas; Movimento das nuvens de cinzas observadas ou estimadas | OBS VA CLD ou EST VA CLD: | TOP FLnnn ou SFC/FLnnn ou FLnnn/nnn [nnKM WID LINE BTN (nnNM WID LINE BTN)] Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn][– Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn]] MOV N nnKMH (ou KT) ou MOV NE nnKMH (ou KT) ou MOV E nnKMH (ou KT) ou MOV SE nnKMH (ou KT) ou MOV S nnKMH (ou KT) ou MOV SW nnKMH (ou KT) ou MOV W nnKMH (ou KT) ou MOV NW nnKMH (ou KT) ou VA NOT IDENTIFIABLE FM SATELLITE DATA WIND FLnnn/nnn nnn/nn[n]MPS (ou KT) [(^1^)](http://publications.europa.eu/resource/cellar/d97fe7f6-185f-11eb-b57e-01aa75ed71a1.0019.02/DOC_1#E0027) ou WIND FLnnn/nnn VRBnnMPS (ou KT) ou WIND SFC/FLnnn nnn/nn[n]MPS (ou KT) ou WIND SFC/FLnnn VRBnnMPS (ou KT) | OBS VA CLD: | FL250/300 N5400 E15930 – N5400 E16100 – N5300 E15945 MOV SE 20KT SFC/FL200 N5130 E16130 – N5130 E16230 – N5230 E16230 – N5230 E16130 MOV SE 15KT TOP FL240 MOV W 40KMH VA NOT IDENTIFIABLE FM SATELLITE DATA WIND FL050/070 180/12MPS |
| 14 | Previsão da altura e posição das nuvens de cinzas vulcânicas (+ 6 HR) (M) | Dia e hora (em UTC) [6 horas a partir da «Hora de observação (ou estimativa) das nuvens de cinzas vulcânicas» indicada na linha 12]; Previsão da altura e posição (em graus e minutos) de cada massa de nuvens de cinzas vulcânicas para esse período de validade fixo | FCST VA CLD + 6 HR: | nn/nnnnZ SFC ou FLnnn/[FL]nnn [nnKM WID LINE BTN (nnNM WID LINE BTN)] Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn][– Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn]– Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn]] [(^2^)](http://publications.europa.eu/resource/cellar/d97fe7f6-185f-11eb-b57e-01aa75ed71a1.0019.02/DOC_1#E0028) ou NO VA EXP ou NOT AVBL ou NOT PROVIDED | FCST VA CLD + 6 HR: | 23/0700Z FL250/350 N5130 E16030 – N5130 E16230 – N5330 E16230 – N5330 E16030 SFC/FL180 N4830 E16330 – N4830 E16630 – N5130 E16630 – N5130 E16330 NO VA EXP NOT AVBL NOT PROVIDED |
| 15 | Previsão da altura e posição das nuvens de cinzas vulcânicas (+ 12 HR) (M) | Dia e hora (em UTC) [12 horas a partir da «Hora de observação (ou estimativa) das nuvens de cinzas vulcânicas» indicada na linha 12]; Previsão da altura e posição (em graus e minutos) de cada massa de nuvens de cinzas vulcânicas para esse período de validade fixo | FCST VA CLD + 12 HR: | nn/nnnnZ SFC ou FLnnn/[FL]nnn [nnKM WID LINE BTN (nnNM WID LINE BTN)] Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn]– Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn]– Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn]– Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn]] ou NO VA EXP ou NOT AVBL ou NOT PROVIDED | FCST VA CLD + 12 HR: | 23/1300Z SFC/FL270 N4830 E16130 – N4830 E16600 – N5300 E16600 – N5300 E16130 NO VA EXP NOT AVBL NOT PROVIDED |
| 16 | Previsão da altura e posição das nuvens de cinzas vulcânicas (+ 18 HR) (M) | Dia e hora (em UTC) [18 horas a partir da «Hora de observação (ou estimativa) das nuvens de cinzas vulcânicas» indicada na linha 12]; Previsão da altura e posição (em graus e minutos) de cada massa de nuvens de cinzas vulcânicas para esse período de validade fixo | FCST VA CLD + 18 HR: | nn/nnnnZ SFC ou FLnnn/[FL]nnn [nnKM WID LINE BTN (nnNM WID LINE BTN)] Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn] – Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn]– Nnn[nn] ou Snn[nn] Wnnn[nn] ou Ennn[nn]– ou NO VA EXP ou NOT AVBL ou NOT PROVIDED | FCST VA CLD + 18 HR: | 23/1900Z NO VA EXP NOT AVBL NOT PROVIDED |
| 17 | Observações (M) | Observações, se for caso disso | RMK: | Texto livre até 256 carateres ou NIL | RMK: | LATEST REP FM KVERT (0120Z) INDICATES ERUPTION HAS CEASED. TWO DISPERSING VA CLD ARE EVIDENT ON SATELLITE IMAGERY NIL |
| 18 | Próximo aviso (M) | Ano, mês, dia e hora em UTC | NXT ADVISORY: | nnnnnnnn/nnnnZ ou NO LATER THAN nnnnnnnn/nnnnZ ou NO FURTHER ADVISORIES ou WILL BE ISSUED BY nnnnnnnn/nnnnZ | NXT ADVISORY: | 20080923/0730Z NO LATER THAN nnnnnnnn/nnnnZ NO FURTHER ADVISORIES WILL BE ISSUED BY nnnnnnnn/nnnnZ |
| (^1^) Até 4 camadas selecionadas. (^2^) Se for comunicada uma nuvem de cinzas vulcânicas (por ex., AIREP) mas não for identificável a partir dos dados de satélite. |  |  |  |  |  |  |
