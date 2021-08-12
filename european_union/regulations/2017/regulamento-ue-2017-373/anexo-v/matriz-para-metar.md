### Matriz para METAR

*Legenda:*

| M | = | inclusão obrigatória; |
| --- | --- | --- |

| C | = | inclusão condicional, dependente das condições meteorológicas ou método de observação; |
| --- | --- | --- |

| O | = | inclusão opcional. |
| --- | --- | --- |

Nota 1: os alcances e resoluções para os elementos numéricos incluídos nos METAR são apresentados num quadro separado a seguir à presente matriz.

Nota 2: as explicações das abreviaturas constam do documento 8400 da ICAO Procedures for Air Navigation Services — Abbreviations and Codes (PANS-ABC) «Procedimentos para serviços de navegação aérea — abreviaturas e códigos (PANS-ABC)»

| Elemento | Conteúdo detalhado | Matriz(es) | Exemplos |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Identificação do tipo de reporte (M) | Tipo de reporte (M) | METAR, METAR COR, | METAR METAR COR |  |  |  |  |
| Indicador de localização (M) | Indicador de localização ICAO (M) | nnnn | YUDO |  |  |  |  |
| Hora da observação (M) | Dia e hora real da observação em UTC (M) | nnnnnnZ | 221630Z |  |  |  |  |
| Identificação de reporte automático ou em falta (C) | Identificador de reporte automático ou em falta (C) | AUTO ou NIL | AUTO NIL |  |  |  |  |
| FIM DE METAR SE O REPORTE ESTIVER EM FALTA. |  |  |  |  |  |  |  |
| Vento à superfície (M) | Direção do vento (M) | nnn | VRB | 24004MPS VRB01MPS (24008KT) (VRB02KT) 19006MPS (19012KT) 00000MPS (00000KT) 140P49MPS (140P99KT) |  |  |  |
|  | Velocidade do vento (M) | [P]nn[n] |  |  |  |  |  |
|  | Variações significativas da velocidade (C) | G[P]nn[n] | 12003G09MPS (12006G18KT) 24008G14MPS (24016G28KT) |  |  |  |  |
|  | Unidades de medida (M) | MPS (ou KT) |  |  |  |  |  |
|  | Variações significativasda direção (C) | nnnVnnn | — | 02005MPS 350V070 (02010KT 350V070) |  |  |  |
| Visibilidade (M) | Visibilidade prevalecente ou mínima (M) | nnnn | C A V O K | 0350 CAVOK 7000 9999 0800 |  |  |  |
|  | Visibilidade mínima edireção da visibilidade mínima (C) | nnnn[N] ou nnnn[NE] ou nnnn[E] ou nnnn[SE] ou nnnn[S] ou nnnn[SW] ou nnnn[W] ou nnnn[NW] | 2000 1200NW 6000 2800E 6000 2800 |  |  |  |  |
| Alcance visual da pista (C) [(^1^)](http://publications.europa.eu/resource/cellar/94b257e9-f9fd-11eb-b520-01aa75ed71a1.0019.02/DOC_1#E0010) | Nome do elemento (M) | R | R32/0400 R12R/1700 R16L/0650 R16C/0500 R16R/0450 R17L/0450 |  |  |  |  |
|  | Pista (M) | nn[L]/ou nn[C]/ou nn[R]/ |  |  |  |  |  |
|  | Alcance visual da pista (M) | [P ou M]nnnn | R14L/P2000 R10/M0050 |  |  |  |  |
|  | Tendência passada do RVR (C) | U, D ou N | R12/1100U R26/0550N R20/0800D R12/0700 |  |  |  |  |
| Tempo presente (C) | Intensidade ou proximidade do tempo presente (C) | – ou + | — | VC |  |  |  |
| Características e tipo de tempo presente (M) | DZ ou RA ou SN ou SG ou PL ou DS ou SS ou FZDZ ou FZRA ou FZUP ou FC [(^2^)](http://publications.europa.eu/resource/cellar/94b257e9-f9fd-11eb-b520-01aa75ed71a1.0019.02/DOC_1#E0011) ou SHGR ou SHGS ou SHRA ou SHSN ou SHUP ou TSGR ou TSGS ou TSRA ou TSSN ou TSUP ou UP | FG ou BR ou SA ou DU ou HZ ou FU ou VA ou SQ ou PO ou TS ou BCFG ou BLDU ou BLSA ou BLSN ou DRDU ou DRSA ou DRSN ou FZFG ou MIFG ou PRFG ou// | FG ou PO ou FC ou DS ou SS ou TS ou SH ou BLSN ou BLSA ou BLDU ou VA | RA HZ VCFG + TSRA FG VCSH + DZ VA VCTS –SN MIFG VCBLSA + TSRASN –SNRA DZ FG + SHSN BLSN UP FZUP TSUP FZUP // |  |  |  |
| Nuvens (M) | Quantidade de nuvens e altura da base das nuvens ou visibilidade vertical (M) | FEWnnn ou SCTnnn ou BKNnnn ou OVCnnn ou FEW///ou SCT///ou BKN///ou OVC///ou ///nnn ou ////// | VVnnn ou VV/// | NSC ou NCD | FEW015 VV005 OVC030 VV/// NSC SCT010 OVC020 BKN/// ///015 |  |  |
|  | Tipo de nuvens (C) | CB ou TCU ou/// | — |  | BKN009TCU NCD SCT008 BKN025CB BKN025/// |  |  |
| Temperatura do ar e do ponto de orvalho (M) | Temperatura do ar e do ponto de orvalho (M) | [M]nn/[M]nn | 17/10 02/M08 M01/M10 |  |  |  |  |
| Valores da pressão (M) | Nome do elemento (M) | Q | Q0995 Q1009 Q1022 Q0987 |  |  |  |  |
| QNH (M) | nnnn |  |  |  |  |  |  |
| Informação suplementar (C) | Tempo recente (C) | REFZDZ ou REFZRA ou REDZ ou RE[SH]RA ou RERASN ou RE[SH]SN ou RESG ou RESHGR ou RESHGS ou REBLSN ou RESS ou REDS ou RETSRA ou RETSSN ou RETSGR ou RETSGS ou RETS ou REFC ou REVA ou REPL ou REUP ou REFZUP ou RETSUP ou RESHUP | REFZRA RETSRA |  |  |  |  |
|  | Cisalhamento de vento (C) | WS Rnn[L] ou WS Rnn[C] ou WS Rnn[R] ou WS ALL RWY | WS R03 WS ALL RWY WS R18C |  |  |  |  |
|  | Temperatura da superfície do mar e estado do mar ou altura significativa da onda (C) | W[M]nn/Sn ou W[M]nn/Hn[n][n] | W15/S2 W12/H75 |  |  |  |  |
| Previsão da tendência (O) | Indicador de mudança (M) | NOSIG | BECMG ouTEMPO | NOSIG BECMG FEW020 TEMPO 25018G25MPS (TEMPO 25036G50KT) BECMG FM1030 TL1130 CAVOK BECMG TL1700 0800 FG BECMG AT1800 9000 NSW BECMG FM1900 0500 +SNRA BECMG FM1100 SN TEMPO FM1130 BLSN TEMPO FM0330 TL0430 FZRA |  |  |  |
|  | Período de mudança (C) |  | FMnnnn e/ou TLnnnn ou ATnnnn |  |  |  |  |
|  | Vento (C) |  | nnn[P]nn[n][G[P]nn[n]]MPS (ou nnn[P]nn[G[P]nn]KT) |  |  |  |  |
|  | Visibilidade prevalecente (C) |  | nnnn | C A V O K |  |  |  |
|  | Fenómeno meteorológico: intensidade (C) |  | – ou + | — | N S W |  | TEMPO TL1200 0600 BECMG AT1200 8000 NSW NSC |
|  | Fenómeno meteorológico: características etipo (C) |  | DZ ou RA ou SN ou SG ou PL ou DS ou SS ou FZDZ ou FZRA ou SHGR ou SHGS ou SHRA ou SHSN ou TSGR ou TSGS ou TSRA ou TSSN | FG ou BR ou SA ou DU ou HZ ou FU ou VA ou SQ ou PO ou FC ou TS ou BCFG ou BLDU ou BLSA ou BLSN ou DRDU ou DRSA ou DRSN ou FZFG ou MIFG ou PRFG |  |  | BECMG AT1130 OVC010 TEMPO TL1530 +SHRA BKN012CB |
|  | Quantidade de nuvens e altura da base das nuvens ou visibilidade vertical (C) |  | FEWnnn ou SCTnnn ou BKNnnn ou OVCnnn | VVnnn ou VV/// | N S C |  |  |
|  | Tipo de nuvens (C) |  | CB ou TCU | — |  |  |  |
| (^1^) Para ser incluído se a visibilidade ou o alcance visual da pista for < 1 500 m; até um máximo de quatro pistas. (^2^) «Forte» usado para indicar «tornado» ou «tromba-d’água», «moderado» (sem qualificador) usado para indicar «nuvem em funil que não atinge o solo». |  |  |  |  |  |  |  |
