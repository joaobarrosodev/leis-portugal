#### Matriz de aviso de cinzas vulcânicas.

*Legenda:*

| M | = | inclusão obrigatória; |
| --- | --- | --- |

| O | = | inclusão opcional; |
| --- | --- | --- |

| C | = | inclusão condicional, consoante aplicável; |
| --- | --- | --- |

*Nota 1:* Os alcances e as resoluções para os elementos numéricos incluídos nos reportes aéreos especiais são apresentados no apêndice 8.

*Nota 2:* As explicações das abreviaturas constam do documento 8400 da ICAO *Procedures for Air Navigation Services — Abbreviations and Codes (PANS-ABC) [Procedimentos para serviços de navegação aérea — abreviaturas e códigos (PANS-ABC)]*

*Nota 3:* É obrigatória a inclusão do sinal de pontuação «dois pontos» («:») após cada elemento do cabeçalho.

*Nota 4:* Os números das linhas na coluna «Ref.ª» são incluídos apenas por razões de clareza e facilidade de referência mas não fazem parte do aviso relativo a cinzas vulcânicas.

| Ref.ª | Elemento | Conteúdo detalhado | Matriz(es) |  |
| --- | --- | --- | --- | --- |
| 1 | Identificação do tipo de mensagem (M) | Tipo de mensagem | VA ADVISORY |  |
| 2 | Linhas novas |  |  |  |
| 3 | Indicador de estatuto (C) [(^1^)](http://publications.europa.eu/resource/cellar/fefc0a58-1cfd-11f1-8c3a-01aa75ed71a1.0002.02/DOC_1#E0043) | Indicador de teste ou exercício | ESTATUTO: | TEST *ou* EXER |
| 4 | Linhas novas |  |  |  |
| 5 | Hora de origem (M) | Ano, mês, dia, hora em UTC | DTG: | nnnnnnnn/nnnnZ |
| 6 | Linhas novas |  |  |  |
| 7 | Nome do VAAC (M) | Nome do VAAC | VAAC: | nnnnnnnnnnnn |
| 8 | Linhas novas |  |  |  |
| 9 | Nome do vulcão (M) | Nome e número do vulcão de acordo com a *International Association of Volcanology and Chemistry of the Earth’s Interior* | VOLCANO: | nnnnnnnnnnnnnnnnnnnnnn [nnnnnn] *ou* UNKNOWN *ou* UNNAMED |
| 10 | Linhas novas |  |  |  |
| 11 | Localização do vulcão (M) | Localização do vulcão em graus e minutos | PSN: | Nnnnn *ou* Snnnn Wnnnnn *ou* Ennnnn *ou* UNKNOWN |
| 12 | Linhas novas |  |  |  |
| 13 | Estado *ou* região (M) | Estado *ou* região se não forem comunicadas cinzas sobre um Estado | AREA: | nnnnnnnnnnnnnnnn *ou* UNKNOWN |
| 14 | Linhas novas |  |  |  |
| 15 | Elevação de topo (M) | Elevação de topo em m (*ou* pés) | SUMMIT ELEV: | nnnnM (*ou* nnnnnFT) *ou* SFC *ou* UNKNOWN |
| 16 | Linhas novas |  |  |  |
| 17 | Número do aviso (M) | Número do aviso: ano por extenso e número da mensagem (sequência em separado para cada vulcão) | ADVISORY NR: | nnnn/nnnn |
| 18 | Linhas novas |  |  |  |
| 19 | Fonte de informação (M) | Fonte de informação, utilizando texto livre | INFO SOURCE: | Texto livre até 32 carateres |
| 20 | Linhas novas |  |  |  |
| 21 | Código de cor (O) | Código de cor da aviação | AVIATION COLOUR CODE (CÓDIGO DE COR DA AVIAÇÃO): | RED *ou* ORANGE *ou* YELLOW *ou* GREEN *ou* UNKNOWN *ou* NOT GIVEN *ou* NIL |
| 22 | Linhas novas |  |  |  |
| 23 | Detalhes da erupção [(^2^)](http://publications.europa.eu/resource/cellar/fefc0a58-1cfd-11f1-8c3a-01aa75ed71a1.0002.02/DOC_1#E0044) | Detalhes da erupção (incluindo data/hora da(s) erupção(ões)) | ERUPTION DETAILS: | Texto livre até 64 carateres *ou* UNKNOWN |
| 24 | Linhas novas |  |  |  |
| 25 | Hora de observação (*ou* estimativa) das nuvens de cinzas vulcânicas (M) | Dia e hora (em UTC) de observação (*ou* estimativa) das nuvens de cinzas vulcânicas | OBS (*ou* EST) VA DTG: | nn/nnnnZ |
| 26 | Linhas novas |  |  |  |
| 27 | Nuvens de cinzas vulcânicas observadas *ou* estimadas (M) | Extensão horizontal (em graus e minutos) e vertical à hora de observação das nuvens de cinzas observadas *ou* estimadas *ou*, se a base for desconhecida, do topo das nuvens de cinzas observadas *ou* estimadas; Movimento das nuvens de cinzas observadas *ou* estimadas | OBS VA CLD *ou* EST VA CLD: | TOP FLnnn *ou* SFC/FLnnn *ou* FLnnn/nnn [nnKM WID LINE BTN (nnNM WID LINE BTN)] Nnn[nn] ou Snn[nn] Wnnn[nn] *ou* Ennn[nn] – Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn][– Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] – Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] – Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn]] MOV N nnKMH (*ou* KT) *ou* MOV NE nnKMH (*ou* KT) *ou* MOV E nnKMH (*ou* KT) *ou* MOV SE nnKMH (*ou* KT) *ou* MOV S nnKMH (*ou* KT) *ou* MOV SW nnKMH (*ou* KT) *ou* MOV W nnKMH (*ou* KT) *ou* MOV NW nnKMH (*ou* KT) *ou* VA NOT IDENTIFIABLE FM SATELLITE DATA WIND FLnnn/nnn nnn/nn[n]KT [(^3^)](http://publications.europa.eu/resource/cellar/fefc0a58-1cfd-11f1-8c3a-01aa75ed71a1.0002.02/DOC_1#E0045) *ou* WIND FLnnn/nnn VRBnnKT *ou* WIND SFC/FLnnn nnn/nn[n]KT *ou* WIND SFC/FLnnn VRBnnKT |
| 28 | Linhas novas |  |  |  |
| 29 | Previsão da altura e posição das nuvens de cinzas vulcânicas (+ 6 HR) (M) | Dia e hora (em UTC) [6 horas a partir da «Hora de observação (ou estimativa) das nuvens de cinzas vulcânicas» indicada na linha 12] Previsão da altura e posição (em graus e minutos) de cada massa de nuvens de cinzas vulcânicas para esse período de validade fixo | FCST VA CLD +6 HR: | nn/nnnnZ SFC *ou* FLnnn/[FL]nnn [nnKM WID LINE BTN (nnNM WID LINE BTN)]Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] – Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn][– Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] – Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] – Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn]] [(^4^)](http://publications.europa.eu/resource/cellar/fefc0a58-1cfd-11f1-8c3a-01aa75ed71a1.0002.02/DOC_1#E0046), [(^5^)](http://publications.europa.eu/resource/cellar/fefc0a58-1cfd-11f1-8c3a-01aa75ed71a1.0002.02/DOC_1#E0047) *ou* NO VA EXP *ou* NOT AVBL *ou* NOT PROVIDED |
| 30 | Linhas novas |  |  |  |
| 31 | Previsão da altura e posição das nuvens de cinzas vulcânicas (+ 12 HR) (M) | Dia e hora (em UTC) [12 horas a partir da «Hora de observação (ou estimativa) das nuvens de cinzas vulcânicas» indicada na linha 12] Previsão da altura e posição (em graus e minutos) de cada massa de nuvens de cinzas vulcânicas para esse período de validade fixo | FCST VA CLD +12 HR: | nn/nnnnZ SFC *ou* FLnnn/[FL]nnn [nnKM WID LINE BTN (nnNM WID LINE BTN)] Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] – Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn][– Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] – Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] – Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn]] [(^4^)](http://publications.europa.eu/resource/cellar/fefc0a58-1cfd-11f1-8c3a-01aa75ed71a1.0002.02/DOC_1#E0046), [(^5^)](http://publications.europa.eu/resource/cellar/fefc0a58-1cfd-11f1-8c3a-01aa75ed71a1.0002.02/DOC_1#E0047) *ou* NO VA EXP *ou* NOT AVBL *ou* NOT PROVIDED |
| 32 | Linhas novas |  |  |  |
| 33 | Previsão da altura e posição das nuvens de cinzas vulcânicas (+ 18 HR) (M) | Dia e hora (em UTC) [18 horas a partir da «Hora de observação (ou estimativa) das nuvens de cinzas vulcânicas» indicada na linha 12] Previsão da altura e posição (em graus e minutos) de cada massa de nuvens de cinzas vulcânicas para esse período de validade fixo | FCST VA CLD +18 HR: | nn/nnnnZ SFC *ou* FLnnn/[FL]nnn [nnKM WID LINE BTN (nnNM WID LINE BTN)] Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] – Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn][– Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] – Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] – Nnn[nn] *ou* Snn[nn] Wnnn[nn] *ou* Ennn[nn] [(^4^)](http://publications.europa.eu/resource/cellar/fefc0a58-1cfd-11f1-8c3a-01aa75ed71a1.0002.02/DOC_1#E0046), [(^5^)](http://publications.europa.eu/resource/cellar/fefc0a58-1cfd-11f1-8c3a-01aa75ed71a1.0002.02/DOC_1#E0047) *ou* NO VA EXP *ou* NOT AVBL *ou* NOT PROVIDED |
| 34 | Linhas novas |  |  |  |
| 35 | Observações (M) [(^2^)](http://publications.europa.eu/resource/cellar/fefc0a58-1cfd-11f1-8c3a-01aa75ed71a1.0002.02/DOC_1#E0044) | Observações, se for caso disso | RMK: | Texto livre até 256 carateres *ou* NIL |
| 36 | Linhas novas |  |  |  |
| 37 | Próximo aviso (M) | Ano, mês, dia e hora em UTC | NXT ADVISORY: | nnnnnnnn/nnnnZ *ou* NO LATER THAN nnnnnnnn/nnnnZ *ou* NO FURTHER ADVISORIES *ou* WILL BE ISSUED BY nnnnnnnn/nnnnZ |
| (^1^) Utilizado apenas quando a mensagem é emitida para indicar que está a decorrer um teste ou um exercício. Quando for incluída a palavra «TEST» ou a abreviatura «EXER», a mensagem pode conter informações que não devem ser utilizadas em termos operacionais ou que, de outro modo, terminarão imediatamente após a palavra «TEST». (^2^) O termo «ressuspenso» deve ser utilizado para as jazidas de cinzas vulcânicas geradas pelo vento. (^3^) Se for comunicada uma nuvem de cinzas vulcânicas (por ex., AIREP) mas não for identificável a partir dos dados de satélite. (^4^) Linha reta entre dois pontos traçados num mapa da projeção Mercator ou uma linha reta entre dois pontos que cruza linhas de longitude num ângulo constante. (^5^) Até quatro camadas selecionadas. |  |  |  |  |
