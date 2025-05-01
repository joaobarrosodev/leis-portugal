#### Matriz para METAR e SPECI

*Legenda:*

| M | = | inclusão obrigatória; |
| --- | --- | --- |

| C | = | inclusão condicional, dependente das condições meteorológicas ou método de observação; |
| --- | --- | --- |

| O | = | inclusão opcional. |
| --- | --- | --- |

*Nota 1:* Os alcances e as resoluções para os elementos numéricos incluídos nos METAR e SPECI são apresentados num quadro separado a seguir à presente matriz.

*Nota 2:* As explicações das abreviaturas constam do documento 8400 da ICAO *Procedures for Air Navigation Services — Abbreviations and Codes (PANS-ABC) [Procedimentos para serviços de navegação aérea — abreviaturas e códigos (PANS-ABC)]*.

*Nota 3:* Os números das linhas na coluna «Ref.ª» são incluídos apenas por razões de clareza e facilidade de referência mas não fazem parte dos METAR ou dos SPECI.

| Ref.ª | Elemento | Conteúdo detalhado | Matriz(es) |  |  |
| --- | --- | --- | --- | --- | --- |
| 1 | Identificação do tipo de reporte (M) | Tipo de reporte (M) | METAR, METAR COR, SPECI ou SPECI COR |  |  |
| 2 | Indicador de localização (M) | Indicador de localização ICAO (M) | nnnn |  |  |
| 3 | Hora da observação (M) | Dia e hora real da observação em UTC (M) | nnnnnnZ |  |  |
| 4 | Identificação de reporte automático ou em falta (C) | Identificador de reporte automático *ou* em falta (C) | AUTO *ou* NIL |  |  |
| 5 | FIM DE METAR SE O COMUNICADO ESTIVER EM FALTA. |  |  |  |  |
| 6 | Vento à superfície (M) | Direção do vento (M) | nnn *ou*/// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) | VRB |  |
|  |  | Velocidade do vento (M) | [P]nn[n] *ou*// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) |  |  |
|  |  | Variações significativas da velocidade (C) | G[P]nn[n] |  |  |
|  |  | Unidades de medida (M) | KT |  |  |
|  |  | Variações significativas da direção (C) | nnnVnnn | — |  |
| 7 | Visibilidade (M) | Visibilidade prevalecente *ou* mínima (M) | nnnn *ou*//// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) | C A V O K |  |
|  |  | Visibilidade mínima e direção da visibilidade mínima (C) | nnnn[N] *ou* nnnn[NE] *ou* nnnn[E] *ou* nnnn[SE] *ou* nnnn[S] *ou* nnnn[SW] *ou* nnnn[W] *ou* nnnn[NW] |  |  |
| 8 | Alcance visual da pista (C) [(^2^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0016) | Nome do elemento (M) | R |  |  |
| Pista (M) | nn[L]/*ou* nn[C]/*ou* nn[R]/ |  |  |  |  |
| Alcance visual da pista (M) | [P *ou* M]nnnn *ou*//// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) |  |  |  |  |
| Tendência passada do RVR (C) | U, D *ou* N |  |  |  |  |
| 9 | Tempo presente (C) | Intensidade *ou* proximidade do tempo presente (C) | – *ou* + | — | VC |
| Características e tipo de tempo presente (M) | DZ *ou* RA *ou* SN *ou* SG *ou* PL *ou* DS *ou* SS *ou* FZDZ *ou* FZRA *ou* FZUP [(^4^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0018) *ou* FC [(^3^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0017) *ou* SHGR *ou* SHGS *ou* SHRA *ou* SHSN *ou* SHUP [(^4^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0018) *ou* TSGR *ou* TSGS *ou* TSRA *ou* TSSN *ou* TSUP [(^4^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0018) *ou* UP [(^4^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0018) | FG *ou* BR *ou* SA *ou* DU *ou* HZ *ou* FU *ou* VA *ou* SQ *ou* PO *ou* TS *ou* BCFG *ou* BLDU *ou* BLSA *ou* BLSN *ou* DRDU *ou* DRSA *ou* DRSN *ou* FZFG *ou* MIFG *ou* PRFG *ou* // [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) | FG *ou* PO *ou* FC *ou* DS *ou* SS *ou* TS *ou* SH *ou* BLSN *ou* BLSA *ou* BLDU *ou* VA |  |  |
| 10 | Nuvens (M) | Quantidade de nuvens e altura da base das nuvens *ou* visibilidade vertical (M) | FEWnnn *ou* SCTnnn *ou* BKNnnn *ou* OVCnnn *ou* FEW/// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) *ou* SCT/// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) *ou* BKN/// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) *ou* OVC/// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) *ou* ///nnn [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) *ou* ////// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) | VVnnn *ou* VV/// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) | NSC *ou* NCD [(^4^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0018) |
|  | Tipo de nuvens (C) | CB *ou* TCU *ou*/// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015), [(^5^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0019) | — |  |  |
| 11 | Temperatura do ar e do ponto de orvalho (M) | Temperatura do ar e do ponto de orvalho (M) | [M]nn/[M]nn ou///[M]nn [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) ou [M]nn/// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) ou///// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) |  |  |
| 12 | Valores da pressão (M) | Nome do elemento (M) | Q |  |  |
| QNH (M) | nnnn *ou*//// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) |  |  |  |  |
| 13 | Informação suplementar (C) | Tempo recente (C) | RERASN *ou* REFZDZ *ou* REFZRA *ou* REDZ *ou* RE[SH]RA *ou* RE[SH]SN *ou* RESG *ou* RESHGR *ou* RESHGS *ou* REBLSN *ou* RESS *ou* REDS *ou* RETSRA *ou* RETSSN *ou* RETSGR *ou* RETSGS *ou* RETS *ou*r REFC *ou* REVA *ou* REPL *ou* REUP [(^4^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0018) *ou* REFZUP [(^4^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0018) *ou* RETSUP [(^4^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0018) *ou* RESHUP [(^4^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0018) *ou* RE// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) |  |  |
| Cisalhamento de vento (C) | WS Rnn[L] *ou* WS Rnn[C] *ou* WS Rnn[R] *ou* WS ALL RWY |  |  |  |  |
| Temperatura da superfície do mar e estado do mar ou altura significativa da onda (C) | W[M]nn/Sn ou W///Sn [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) ou W[M]nn/S/ [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) ou W[M]nn/Hn[n][n] ou W///Hn[n][n] [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) ou W[M]nn/H/// [(^1^)](http://publications.europa.eu/resource/cellar/7aec839c-569d-11f0-a9d0-01aa75ed71a1.0020.02/DOC_1#E0015) |  |  |  |  |
| 14 | Previsão da tendência (O) | Indicador de mudança (M) | NOSIG | BECMG *ou* TEMPO |  |
| Período de mudança (C) | FMnnnn *e/ou* TLnnnn *ou* ATnnnn |  |  |  |  |
| Vento (C) | nnn[P]nn[G[P]nn]KT |  |  |  |  |
| Visibilidade prevalecente (C) | nnnn | C A V O K |  |  |  |
| Fenómeno meteorológico: intensidade (C) | – ou + | — | N S W |  |  |
| Fenómeno meteorológico: características e tipo (C) | DZ *ou* RA *ou* SN *ou* SG *ou* PL *ou* DS *ou* SS *ou* FZDZ *ou* FZRA *ou* SHGR *ou* SHGS *ou* SHRA *ou* SHSN *ou* TSGR *ou* TSGS *ou* TSRA *ou* TSSN | FG *ou* BR *ou* SA *ou* DU *ou* HZ *ou* FU *ou* VA *ou* SQ *ou* PO *ou* FC *ou* TS *ou* BCFG *ou* BLDU *ou* BLSA *ou* BLSN *ou* DRDU *ou* DRSA *ou* DRSN *ou* FZFG *ou* MIFG *ou* PRFG |  |  |  |
| Quantidade de nuvens e altura da base das nuvens ou visibilidade vertical (C) | FEWnnn *ou* SCTnnn *ou* BKNnnn *ou* OVCnnn | VVnnn *ou* VV/// | N S C |  |  |
| Tipo de nuvens (C) | CB *ou* TCU | — |  |  |  |
| (^1^) Se um elemento meteorológico não estiver disponível, ou se o seu valor for considerado temporariamente incorreto, será substituído por uma barra oblíqua («/») para cada dígito da abreviatura da mensagem de texto e indicado como estando em falta para assegurar uma tradução fiável noutros formulários de código. (^2^) Incluir se a visibilidade ou o alcance visual da pista for < 1 500 m, até um máximo de quatro pistas. (^3^) O termo «Forte» é usado para indicar um «tornado» ou uma «tromba-d’água»; «Moderado» (sem qualificador) é usado para indicar uma «nuvem em funil que não atinge o solo». (^4^) Apenas para os relatórios automatizados. (^5^) No caso dos relatórios automatizados, a barra oblíqua («///») pode substituir o tipo de nuvens pertinente, consoante o caso, em função da capacidade do sistema de observação automático. Além disso, a barra oblíqua pode substituir a quantidade de nuvens e/ou a altura das nuvens da camada de CB ou TCU comunicada. |  |  |  |  |  |

| **Alcances e resoluções para os elementos numéricos incluídos nos METAR e nos SPECI** |  |  |  |  |
| --- | --- | --- | --- | --- |
| Ref.ª | Elementos | Alcance | Resolução |  |
| 1 | Pista: | (sem unidades) | 01-36 | 1 |
| 2 | Direção do vento: | °verdadeiro | 000-360 | 10 |
| 3 | Velocidade do vento: | KT | 00-99 P99 | 1 N/A (100 ou superior) |
| 4 | Visibilidade: | M | 0000-0750 | 50 |
|  |  | M | 0800-4 900 | 100 |
|  |  | M | 5 000 -9 000 | 1 000 |
|  |  | M | 10 000 ou superior | 0 (valor fixo: 9 999 ) |
| 5 | Alcance visual da pista: | M | 0000-0375 | 25 |
|  |  | M | 0400-0750 | 50 |
|  |  | M | 0800-2 000 | 100 |
| 6 | Visibilidade vertical: | 100 pés | 000-020 | 1 |
| 7 | Nuvens: altura da base das nuvens: | 100 pés | 000-099 100-200 | 1 10 |
| 8 | Temperatura do ar: Temperatura do ponto de orvalho: | °C | –80 – +60 | 1 |
| 9 | QNH: | hPa | 0850–1 100 | 1 |
| 10 | Temperatura da superfície do mar: | °C | -10 - +40 | 1 |
| 11 | Estado do mar: | (sem unidades) | 0-9 | 1 |
| 12 | Altura significativa da onda: | M | 0-999 | 0,1 |
