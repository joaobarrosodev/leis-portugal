### Matriz de TAF

*Legenda:*

| M | = | inclusão obrigatória; |
| --- | --- | --- |

| C | = | inclusão condicional, dependente das condições meteorológicas ou método de observação; |
| --- | --- | --- |

| O | = | inclusão opcional. |
| --- | --- | --- |

Nota 1: os alcances e resoluções para os elementos numéricos incluídos nos TAF são apresentados num quadro separado a seguir à presente matriz.

Nota 2: as explicações das abreviaturas constam do documento 8400 da ICAO Procedures for Air Navigation Services — Abbreviations and Codes (PANS-ABC) «Procedimentos para serviços de navegação aérea — abreviaturas e códigos (PANS-ABC)».

| Elemento | Conteúdo detalhado | Matriz(es) | Exemplos |  |  |
| --- | --- | --- | --- | --- | --- |
| Identificação do tipo de previsão (M) | Tipo de previsão (M) | TAF ou TAF AMD ou TAF COR | TAF TAF AMD TAF COR |  |  |
| Indicador de localização (M) | Indicador de localização ICAO (M) | nnnn | YUDO |  |  |
| Hora de emissão da previsão (M) | Dia e hora de emissão da previsão em UTC (M) | nnnnnnZ | 160000Z |  |  |
| Identificação de previsão omissa (C) | Identificador de previsão omissa (C) | NIL | NIL |  |  |
| FIM DO TAF SE HOUVE OMISSÃO DE PREVISÃO |  |  |  |  |  |
| Dias e período de validade da previsão (M) | Dias e período de validade da previsão em UTC (M) | nnnn/nnnn | 0812/0918 |  |  |
| Identificação de previsão cancelada (C) | Identificador de previsão cancelada (C) | CNL | CNL |  |  |
| FIM DE TAF SE A PREVISÃO TIVER SIDO CANCELADA |  |  |  |  |  |
| Vento à superfície (M) | Direção do vento (M) | nnn ou VRB | 24004MPS; VRB01MPS (24008KT); (VRB02KT) 19005 MPS (19010KT) |  |  |
| Velocidade do vento (M) | [P]nn[n] | 00000MPS (00000KT) 140P49MPS (140P99KT) |  |  |  |
| Variações significativas da velocidade (C) | G[P]nn[n] | 12003G09MPS (12006G18KT) 24008G14MPS (24016G28KT) |  |  |  |
| Unidades de medida (M) | MPS (ou KT) |  |  |  |  |
| Visibilidade (M) | Visibilidade prevalecente (M) | nnnn | C A V O K | 0350 CAVOK 7000 9000 9999 |  |
| Tempo (C) | Intensidade do fenómeno meteorológico (C) [(^1^)](http://publications.europa.eu/resource/cellar/d97fe7f6-185f-11eb-b57e-01aa75ed71a1.0019.02/DOC_1#E0012) | – ou + | — |  |  |
| Características e tipo do fenómeno meteorológico (C) | DZ ou RA ou SN ou SG ou PL ou DS ou SS ou FZDZ ou FZRA ou SHGR ou SHGS ou SHRA ou SHSN ou TSGR ou TSGS ou TSRA ou TSSN | FG ou BR ou SA ou DU ou HZ ou FU ou VA ou SQ ou PO ou FC ou TS ou BCFG ou BLDU ou BLSA ou BLSN ou DRDU ou DRSA ou DRSN ou FZFG ou MIFG ou PRFG | RA HZ + TSRA FG –FZDZ PRFG + TSRASN SNRA FG |  |  |
| Nuvens (M) [(^2^)](http://publications.europa.eu/resource/cellar/d97fe7f6-185f-11eb-b57e-01aa75ed71a1.0019.02/DOC_1#E0013) | Quantidade de nuvens e altura da base ou visibilidade vertical (M) | FEWnnn ou SCTnnn ou BKNnnn ou OVCnnn | VVnnn ou VV/// | NSC | FEW010 VV005 OVC020 VV/// NSC SCT005 BKN012 |
| Tipo de nuvens (C) | CB ou TCU | — |  | SCT008 BKN025CB |  |
| Temperatura (O) [(^3^)](http://publications.europa.eu/resource/cellar/d97fe7f6-185f-11eb-b57e-01aa75ed71a1.0019.02/DOC_1#E0014) | Nome do elemento (M) | TX | TX25/1013Z TN09/1005Z TX05/2112Z TNM02/2103Z |  |  |
| Temperatura máxima (M) | [M]nn/ |  |  |  |  |
| Dia e hora de ocorrência da temperatura máxima (M) | nnnnZ |  |  |  |  |
| Nome do elemento (M) | TN |  |  |  |  |
| Temperatura mínima (M) | [M]nn/ |  |  |  |  |
| Dia e hora de ocorrência da temperatura mínima (M) | nnnnZ |  |  |  |  |
| Alterações significativas esperadas para um ou mais dos elementos acima mencionados durante o período de validade (C) | Indicador de mudança ou de probabilidade (M) | PROB30 [TEMPO] ou PROB40 [TEMPO] ou BECMG ou TEMPO ou FM |  |  |  |
| Período de ocorrência ou de mudança (M) | nnnn/nnnn ou nnnnnn |  |  |  |  |
| Vento (C) | nnn[P]nn[n][G[P]nn[n]]MPS ou VRBnnMPS (ou nnn[P]nn[G[P]nn]KT ou VRBnnKT) | TEMPO 0815/0818 25017G25MPS (TEMPO 0815/0818 25034G50KT) TEMPO 2212/2214 17006G13MPS 1000 TSRA SCT010CB BKN020 (TEMPO 2212/2214 17012G26KT 1000 TSRA SCT010CB BKN020) |  |  |  |
| Visibilidade prevalecente (C) | nnnn | C A V O K | BECMG 3010/3011 00000MPS 2400 OVC010 (BECMG 3010/3011 00000KT 2400 OVC010) PROB30 1412/1414 0800 FG |  |  |
| Fenómeno meteorológico: intensidade (C) | – ou + | — | NSW | BECMG 1412/1414 RA TEMPO 2503/2504 FZRA TEMPO 0612/0615 BLSN PROB40 TEMPO 2923/3001 0500 FG |  |
| Fenómeno meteorológico: características e tipo (C) | DZ ou RA ou SN ou SG ou PL ou DS ou SS ou FZDZ ou FZRA ou SHGR ou SHGS ou SHRA ou SHSN ou TSGR ou TSGS ou TSRA ou TSSN | FG ou BR ou SA ou DU ou HZ ou FU ou VA ou SQ ou PO ou FC ou TS ou BCFG ou BLDU ou BLSA ou BLSN ou DRDU ou DRSA ou DRSN ou FZFG ou MIFG ou PRFG |  |  |  |
| Quantidade de nuvens e altura da base ou visibilidade vertical (C) | FEWnnn ou SCTnnn ou BKNnnn ou OVCnnn | VVnnn ou VV/// | NSC |  | FM051230 15004MPS 9999 BKN020 (FM051230 15008KT 9999 BKN020) BECMG 1618/1620 8000 NSW NSC |
| Tipo de nuvens (C) | CB ou TCU | — |  | BECMG 2306/2308 SCT015CB BKN020 |  |
| (^1^) Para ser incluído sempre que aplicável. Nenhum qualificador para a intensidade moderada. (^2^) Até quatro camadas de nuvens. (^3^) Consistindo até um máximo de quatro temperaturas (duas temperaturas máximas e duas mínimas). |  |  |  |  |  |
