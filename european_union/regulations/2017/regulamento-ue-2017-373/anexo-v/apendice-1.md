## Apêndice 1

| **Matriz para METAR** *Legenda:* M = inclusão obrigatória, faz parte de todas as mensagens; C = Inclusão condicional, dependente das condições meteorológicas ou método de observação; O = Inclusão opcional *Nota 1:* Os alcances e resoluções para os elementos numéricos incluídos nas METAR são apresentados a seguir a esta matriz. *Nota 2:* As explicações das abreviaturas constam dos *Procedimentos para os serviços de navegação aérea* — *Abreviaturas e Códigos ICAO (Procedures for Air Navigation Services — ICAO Abbreviations and Codes (PANS-ABC, Doc 8400)*. |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Elemento | Conteúdo detalhado | Matriz(es) | Exemplos |  |  |  |
| Identificação do tipo de comunicado (M) | Tipo de comunicado (M) | METAR, METAR COR, | METAR METAR COR |  |  |  |
| Indicador de localização (M) | Indicador de localização ICAO (M) | Nnnn | YUDO |  |  |  |
| Hora da observação (M) | Dia e hora real da observação em UTC (M) | nnnnnnz | 221630Z |  |  |  |
| Identificação de comunicado automático ou em falta (C) | Identificador de comunicado automático *ou* em falta (C) | AUTO *ou* NIL | AUTO NIL |  |  |  |
| FIM DE METAR SE O COMUNICADO ESTIVER EM FALTA. |  |  |  |  |  |  |
| Vento à superfície (M) | Direção do vento (M) | Nnn | VRB | 24004 MPS VRB01MPS (24008KT) (VRB02KT) 19006 MPS (19012KT) 00000 MPS (00000KT) 140P149MPS (140P99KT) |  |  |
| Velocidade do vento (M) | [P]nn[n] |  |  |  |  |  |
| Variações significativas da velocidade (C) | G[P]nn[n] | 12003G09MPS (12006G18KT) 24008G14MPS (24016G28KT) |  |  |  |  |
| Unidades de medida (M) | MPS (*ou* KT) |  |  |  |  |  |
| Variações significativas da direção (C) | nnnVnnn | — | 02005MPS 350V070 (02010KT 350V070) |  |  |  |
| Visibilidade (M) | Visibilidade prevalecente *ou* mínima (M) | Nnnn | CAVOK | 0350 CAVOK 7000 9999 0800 |  |  |
| Visibilidade mínima e direção da visibilidade mínima (C) | nnnn[N] *ou* nnnn[NE] *ou* nnnn[E] *ou* nnnn[SE] *ou* nnnn[S] *ou* nnnn[SW] *ou* nnnn[W] *ou* nnnn[NW] | 2000 1200NW 6000 2800E 6000 2800 |  |  |  |  |
| Alcance visual da pista (C) [(^1^)](http://publications.europa.eu/resource/cellar/d97fe7f6-185f-11eb-b57e-01aa75ed71a1.0019.02/DOC_1#E0010) | Nome do elemento (M) | R | R32/0400 R12R/1700 R10/M0050 R14L/P2000 |  |  |  |
|  | Pista (M) | nn[L]/*ou* nn[C]/*ou* nn[R]/ |  |  |  |  |
|  | Alcance visual da pista (M) | [P *ou* M]nnnn | R16L/0650 R16C/0500 R16R/0450 R17L/0450 |  |  |  |
|  | Tendência passada do RVR (C) | U, D *ou* N | R12/1100U R26/0550N R20/0800D R12/0700 |  |  |  |
| Tempo presente (C) | Intensidade *ou* proximidade do tempo presente (C) | – *ou* + | — | VC |  |  |
| Características e tipo de tempo presente (M) | DZ *ou* RA *ou* SN *ou* SG *ou* PL *ou* DS *ou* SS *ou* FZDZ *ou* FZRA *ou* FZUP *ou* FC [(^2^)](http://publications.europa.eu/resource/cellar/d97fe7f6-185f-11eb-b57e-01aa75ed71a1.0019.02/DOC_1#E0011) *ou* SHGR *ou* SHGS *ou* SHRA *ou* SHSN *ou* SHUP *ou* TSGR *ou* TSGS *ou* TSRA *ou* TSSN *ou* TSUP *ou* UP | FG *ou* BR *ou* SA *ou* DU *ou* HZ *ou* FU *ou* VA *ou* SQ *ou* PO *ou* TS *ou* BCFG *ou* BLDU *ou* BLSA *ou* BLSN *ou* DRDU *ou* DRSA *ou* DRSN *ou* FZFG *ou* MIFG *ou* PRFG *ou* // | FG *ou* PO *ou* FC *ou* DS *ou* SS *ou* TS *ou* SH *ou* BLSN *ou* BLSA ou BLDU *ou* VA | RA HZ VCFG +TSRA FG VCSH +DZ VA VCTS –SN MIFG VCBLSA +TSRASN –SNRA DZ FG +SHSN BLSN UP FZUP TSUP FZUP // |  |  |
| Nuvens (M) | Quantidade de nuvens e altura da base das nuvens *ou* visibilidade vertical (M) | FEWnnn *ou* SCTnnn *ou* BKNnnn *ou* OVCnnn *ou* FEW/// *ou* SCT/// *ou* BKN/// *ou* OVC/// *ou* ///nnn *ou* ////// | VVnnn *ou* VV/// | NSC *ou* NCD | FEW015 VV005 OVC030 VV/// NSC SCT010 OVC020 BKN/// ///015 |  |
| Tipo de nuvens (C) | CB *ou* TCU *ou* /// | — | BKN009TCU NCD SCT008 BKN025CB BKN025/// //////CB |  |  |  |
| Temperatura do ar e do ponto de orvalho (M) | Temperatura do ar e do ponto de orvalho (M) | [M]nn/[M]nn | 17/10 02/M08 M01/M10 |  |  |  |
| Valores da pressão (M) | Nome do elemento (M) | Q | Q0995 Q1009 Q1022 Q0987 |  |  |  |
| QNH (M) | Nnnn |  |  |  |  |  |
| Informação suplementar (C) | Tempo recente (C) | REFZDZ *ou* REFZRA *ou* REDZ *ou* RE[SH]RA *ou* RERASN *ou* RE[SH]SN *ou* RESG *ou* RESHGR *ou* RESHGS *ou* REBLSN *ou* RESS *ou* REDS *ou* RETSRA *ou* RETSSN *ou* RETSGR *ou* RETSGS *ou* RETS *ou* REFC *ou* REVA *ou* REPL *ou* REUP *ou* REFZUP *ou* RETSUP *ou* RESHUP | REFZRA RETSRA |  |  |  |
| Cisalhamento de vento (C) | WS Rnn[L] *ou* WS Rnn[C] *ou* WS Rnn[R] *ou* WS ALL RWY | WS R03 WS ALL RWY WS R18C |  |  |  |  |
|  | Temperatura da superfície do mar e estado do mar ou altura significativa da onda (C) | W[M]nn/Sn *ou* W[M]nn/Hn[n][n] | W15/S2 W12/H75 |  |  |  |
|  | Estado da pista (C) | Designador da pista (M) | R nn[L]/ *ou* Rnn[C]/ *ou* Rnn[R]/ | R/SNOCLO | R99/421594 R/SNOCLO R14L/CLRD// |  |
| Depósitos na pista (M) | n *ou* / | CLRD// |  |  |  |  |
| Extensão da contaminação da pista (M) | n *ou* / |  |  |  |  |  |
| Profundidade do depósito (M) | nn *ou* // |  |  |  |  |  |
| Coeficiente de fricção ou ação de travagem (M) | nn *ou* // |  |  |  |  |  |
| Previsão da tendência (O) | Indicador de mudança (M) | NOSIG | BECMG *ou* TEMPO | NOSIG BECMG FEW020 TEMPO 25018G25MPS (TEMPO 25036G50KT) BECMG FM1030 TL1130 CAVOK BECMG TL1700 0800 FG BECMG AT1800 9000 NSW BECMG FM1900 0500 +SNRA BECMG FM1100 SN TEMPO FM1130 BLSN TEMPO FM0330 TL0430 FZRA |  |  |
| Período de mudança (C) | FMnnnn *e/ou* TLnnnn ou ATnnnn |  |  |  |  |  |
| Vento (C) | nnn[P]nn[n][G[P]nn[n]]MPS (*ou* nnn[P]nn[G[P]nn]KT) |  |  |  |  |  |
| Visibilidade prevalecente (C) | nnnn | CAVOK |  |  |  |  |
| Fenómeno meteorológico: intensidade (C) | – *ou* + | — | NSW |  |  |  |
| Fenómeno meteorológico: tipo e características (C) | DZ *ou* RA *ou* SN *ou* SG *ou* PL *ou* DS *ou* SS *ou* FZDZ *ou* FZRA *ou* SHGR *ou* SHGS *ou* SHRA *ou* SHSN *ou* TSGR *ou* TSGS *ou* TSRA *ou* TSSN | FG *ou* BR *ou* SA *ou* DU *ou* HZ *ou* FU *ou* VA *ou* SQ *ou* PO *ou* FC *ou* TS *ou* BCFG *ou* BLDU *ou* BLSA *ou* BLSN *ou* DRDU *ou* DRSA *ou* DRSN *ou* FZFG *ou* MIFG *ou* PRFG |  |  |  |  |
| Quantidade de nuvens e altura da base das nuvens *ou* visibilidade vertical (C) | FEWnnn *ou* SCTnnn ou BKNnnn ou OVCnnn | VVnnn *ou* VV/// | NSC | TEMPO TL1200 0600 BECMG AT1200 8000 NSW NSC BECMG AT1130 OVC010 |  |  |
| Tipo de nuvens (C) | CB *ou* TCU | — | TEMPO TL1530 +SHRA BKN012CB |  |  |  |
| (^1^) Para ser incluído se a visibilidade ou o alcance visual da pista for < 1 500 m; até um máximo de quatro pistas. (^2^) Forte usado para indicar tornado ou tromba de água; moderado (sem qualificador) usado para indicar nuvem em funil que não atinge o solo. |  |  |  |  |  |  |

| **Alcances e resoluções dos elementos numéricos incluídos nas METAR** |  |  |  |  |
| --- | --- | --- | --- | --- |
|  | Elemento | Alcance | Resolução |  |
| Pista: | (sem unidades) | 01-36 | 1 |  |
| Direção do vento: | geográficos | 000-360 | 10 |  |
| Velocidade do vento: | MPS | 00-99 | 1 |  |
|  | KT | 00-199 | 1 |  |
| Visibilidade: | M | 0000-0750 | 50 |  |
|  | M | 0800-4 900 | 100 |  |
|  | M | 5 000 -9 000 | 1 000 |  |
|  | M | 10 000 – | 0 (valor fixo: 9 999 ) |  |
| Alcance visual da pista: | M | 0000-0375 | 25 |  |
|  | M | 0400-0750 | 50 |  |
|  | M | 0800-2 000 | 100 |  |
| Visibilidade vertical: | 30's M (100's FT) |  | 000-020 | 1 |
| Nuvens: altura da base das nuvens: | 30's M (100's FT) |  | 000-100 | 1 |
| Temperatura do ar; |  | – 80 – + 60 | 1 |  |
| Temperatura do ponto de orvalho: | °C |  |  |  |
| QNH: | hPa | 0850-1 100 | 1 |  |
| Temperatura da superfície do mar: | °C | – 10 – + 40 | 1 |  |
| Estado do mar: | (sem unidades) | 0-9 | 1 |  |
| Altura significativa da onda: | M | 0-999 | 0,1 |  |
| Estado da pista | Designador da pista: | (sem unidades) | 01–36; 88; 99 | 1 |
| Depósitos na pista: | (sem unidades) | 0-9 | 1 |  |
| Extensão da contaminação da pista: | (sem unidades) | 1; 2; 5; 9 | — |  |
| Profundidade do depósito: | (sem unidades) | 00-90; 92-99 | 1 |  |
| Coeficiente de fricção/ação de travagem: | (sem unidades) | 00-95; 99 | 1 |  |
| * Não existe qualquer requisito aeronáutico para comunicar velocidades do vento à superfície de 50 m/s (100 kt) ou mais; contudo, está previsto comunicar velocidades do vento até 99 m/s (199 kt) para fins não aeronáuticos, se necessário. |  |  |  |  |
