#### Matriz para TAF

*Legenda:*

| M | = | inclusão obrigatória; |
| --- | --- | --- |

| C | = | inclusão condicional, dependente das condições meteorológicas ou método de observação; |
| --- | --- | --- |

| O | = | inclusão opcional. |
| --- | --- | --- |

*Nota 1:* Os alcances e as resoluções dos elementos numéricos incluídos nas TAF são apresentados num quadro separado a seguir a esta matriz.

*Nota 2:* As explicações das abreviaturas constam do documento 8400 da ICAO *Procedures for Air Navigation Services — Abbreviations and Codes (PANS-ABC) [Procedimentos para serviços de navegação aérea — abreviaturas e códigos (PANS-ABC)]*.

*Nota 3:* Os números das linhas na coluna «Ref.ª» são incluídos apenas por razões de clareza e facilidade de referência mas não fazem parte da TAF.

| Ref.ª | Elemento | Conteúdo detalhado | Matriz(es) |  |  |
| --- | --- | --- | --- | --- | --- |
| 1 | Identificação do tipo de previsão (M) | Tipo de previsão (M) | TAF *ou* TAF AMD *ou* TAF COR |  |  |
| 2 | Indicador de localização (M) | Indicador de localização ICAO (M) | nnnn |  |  |
| 3 | Hora de emissão da previsão (M) | Dia e hora de emissão da previsão em UTC (M) | nnnnnnZ |  |  |
| 4 | Identificação de previsão omissa (C) | Identificador de previsão omissa (C) | NIL |  |  |
| 5 | FIM DA TAF SE HOUVE OMISSÃO DE PREVISÃO. |  |  |  |  |
| 6 | Dias e período de validade da previsão (M) | Dias e período de validade da previsão em UTC (M) | nnnn/nnnn |  |  |
| 7 | Identificação do cancelamento da previsão (C) | Identificador de previsão cancelada (C) | CNL |  |  |
| 8 | FIM DE TAF SE A PREVISÃO TIVER SIDO CANCELADA. |  |  |  |  |
| 9 | Vento à superfície (M) | Direção do vento (M) | nnn *ou* VRB |  |  |
| Velocidade do vento (M) | [P]nn[n] |  |  |  |  |
| Variações significativas da velocidade (C) | G[P]nn[n] |  |  |  |  |
| Unidades de medida (M) | KT |  |  |  |  |
| 10 | Visibilidade (M) | Visibilidade prevalecente (M) | nnnn | C A V O K |  |
| 11 | Tempo (C) | Intensidade do fenómeno meteorológico (C) [(^1^)](http://publications.europa.eu/resource/cellar/70e450f1-0449-11f0-9503-01aa75ed71a1.0020.02/DOC_1#E0020) | – *ou* + | — |  |
| Características e tipo do fenómeno meteorológico (C) | DZ *ou* RA *ou* SN *ou* SG *ou* PL *ou* DS *ou* SS *ou* FZDZ *ou* FZRA *ou* SHGR *ou* SHGS *ou* SHRA *ou* SHSN *ou* TSGR *ou* TSGS *ou* TSRA *ou* TSSN | FG *ou* BR *ou* SA *ou* DU *ou* HZ *ou* FU *ou* VA *ou* SQ *ou* PO *ou* FC *ou* TS *ou* BCFG *ou* BLDU *ou* BLSA *ou* BLSN *ou* DRDU *ou* DRSA *ou* DRSN *ou* FZFG *ou* MIFG *ou* PRFG |  |  |  |
| 12 | Nuvens (M) [(^2^)](http://publications.europa.eu/resource/cellar/70e450f1-0449-11f0-9503-01aa75ed71a1.0020.02/DOC_1#E0021) | Quantidade de nuvens e altura da base ou visibilidade vertical (M) | FEWnnn *ou* SCTnnn *ou* BKNnnn *ou* OVCnnn | VVnnn *ou* VV/// | N S C |
| Tipo de nuvens (C) | CB *ou* TCU | — |  |  |  |
| 13 | Temperatura (O) [(^3^)](http://publications.europa.eu/resource/cellar/70e450f1-0449-11f0-9503-01aa75ed71a1.0020.02/DOC_1#E0022) | Nome do elemento (M) | TX |  |  |
| Temperatura máxima (M) | [M]nn/ |  |  |  |  |
| Dia e hora de ocorrência da temperatura máxima (M) | nnnnZ |  |  |  |  |
| Nome do elemento (M) | TN |  |  |  |  |
| Temperatura mínima (M) | [M]nn/ |  |  |  |  |
| Dia e hora de ocorrência da temperatura mínima (M) | nnnnZ |  |  |  |  |
| 14 | Alterações significativas esperadas para um ou mais dos elementos acima mencionados durante o período de validade (C) | Indicador de mudança ou de probabilidade (M) | PROB30 [TEMPO] *ou* PROB40 [TEMPO] *ou* BECMG *ou* TEMPO *ou* FM |  |  |
| Período de ocorrência ou de mudança (M) | nnnn/nnnn*ou* nnnnnn |  |  |  |  |
| Vento (C) | nnn[P]nn[G[P]nn]KT ou VRBnnKT |  |  |  |  |
| Visibilidade prevalecente (C) | nnnn | C A V O K |  |  |  |
| Fenómeno meteorológico: intensidade (C) | - ou + | — | N S W |  |  |
| Fenómeno meteorológico: características e tipo (C) | DZ *ou* RA *ou* SN *ou* SG *ou* PL *ou* DS *ou* SS *ou* FZDZ *ou* FZRA *ou* SHGR *ou* SHGS *ou* SHRA *ou* SHSN *ou* TSGR *ou* TSGS *ou* TSRA *ou* TSSN | FG *ou* BR *ou* SA *ou* DU *ou* HZ *ou* FU *ou* VA *ou* SQ *ou* PO *ou* FC *ou* TS *ou* BCFG *ou* BLDU *ou* BLSA *ou* BLSN *ou* DRDU *ou* DRSA *ou* DRSN *ou* FZFG *ou* MIFG *ou* PRFG |  |  |  |
| 15 |  | Quantidade de nuvens e altura da base ou visibilidade vertical (C) | FEWnnn *ou* SCTnnn *ou* BKNnnn *ou* OVCnnn | VVnnn *ou* VV/// | N S C |
| Tipo de nuvens (C) | CB *ou* TCU | — |  |  |  |
| (^1^) Para ser incluído sempre que aplicável. Nenhum qualificador para a intensidade moderada. (^2^) Até quatro camadas de nuvens. (^3^) Consistindo até um máximo de quatro temperaturas (duas temperaturas máximas e duas mínimas). |  |  |  |  |  |

| **Alcances e resoluções dos elementos numéricos incluídos nas TAF** |  |  |  |  |
| --- | --- | --- | --- | --- |
| Ref.ª | Elementos | Alcance | Resolução |  |
| 1 | Direção do vento: | ° geográficos | 000-360 | 10 |
| 2 | Velocidade do vento: | KT | 00-99 | 1 |
| 3 | Visibilidade: | M | 0000-0750 | 50 |
|  |  | M | 0800-4 900 | 100 |
|  |  | M | 5 000 –9 000 | 1 000 |
|  |  | M | 10 000 ou superior | 0 (valor fixo: 9 999 ) |
| 4 | Visibilidade vertical: | 100 pés | 000-020 | 1 |
| 5 | Nuvens: altura da base das nuvens: | 100 pés | 000-099 100-200 | 1 10 |
| 6 | Temperatura do ar (máxima e mínima): | °C | -80 - +60 | 1 |
