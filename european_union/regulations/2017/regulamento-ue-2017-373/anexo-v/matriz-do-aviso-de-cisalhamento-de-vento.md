### Matriz do aviso de cisalhamento de vento

*Legenda:*

| M | = | inclusão obrigatória; |
| --- | --- | --- |

| C | = | inclusão condicional, consoante aplicável; |
| --- | --- | --- |

Nota 1: os alcances e resoluções para os elementos numéricos incluídos nos avisos de cisalhamento de vento são apresentados no apêndice 8.

Nota 2: as explicações das abreviaturas constam do documento 8400 da ICAO Procedures for Air Navigation Services — Abbreviations and Codes (PANS-ABC) «Procedimentos para serviços de navegação aérea — abreviaturas e códigos (PANS-ABC)».

| Elemento | Conteúdo detalhado | Matriz(es) | Exemplo |
| --- | --- | --- | --- |
| Indicador de localização do aeródromo (M) | Indicador de localização do aeródromo | nnnn | YUCC |
| Identificação do tipo de mensagem (M) | Tipo de mensagem e número de ordem | WS WRNG [n]n | WS WRNG 1 |
| Hora de origem e período de validade (M) | Dia e hora de emissão e, quando aplicável, o período de validade em UTC | nnnnnn [VALID TL nnnnnn] ou [VALID nnnnnn/nnnnnn] | 211230 VALID TL 211330 221200 VALID 221215/221315 |
| SE O AVISO DE CISALHAMENTO DE VENTO FOR CANCELADO, VER PORMENORES NO FIM DESTA MATRIZ |  |  |  |
| Fenómeno (M) | Identificação do fenómeno e a sua localização | [MOD] ou [SEV] WS IN APCH ou [MOD] ou [SEV] WS [APCH] RWYnnn ou [MOD] ou [SEV] WS IN CLIMB-OUT ou [MOD] ou [SEV] WS CLIMB-OUT RWYnnn ou MBST IN APCH ou MBST [APCH] RWYnnn ou MBST IN CLIMB-OUT ou MBST CLIMB-OUT RWYnnn | WS APCH RWY12 MOD WS RWY34 WS IN CLIMB-OUT MBST APCH RWY26 MBST IN CLIMB-OUT |
| Fenómeno observado, comunicado ou previsto (M) | Identificação sobre se o fenómeno é observado ou comunicado e se se espera que continue ou se é previsto | REP AT nnnn nnnnnnnn ou OBS [AT nnnn] ou FCST | REP AT 1510 B747 OBS AT 1205 FCST |
| Detalhes do fenómeno (C) | Descrição do fenómeno que causa a emissão do aviso de cisalhamento de vento | SFC WIND: nnn/nnMPS (ou nnn/nnKT) nnnM (nnnFT)-WIND: nnn/nnMPS (ou nnn/nnKT) ou nnKMH (ou nnKT) LOSS nnKM (ou nnNM) FNA RWYnn ou nnKMH (ou nnKT) GAIN nnKM (ou nnNM) FNA RWYnn | SFC WIND: 320/5MPS 60M-WIND: 360/13MPS (SFC WIND: 320/10KT 200FT-WIND: 360/26KT) 60KMH LOSS 4KM FNA RWY13 (30KT LOSS 2NM FNA RWY13) |
| OU |  |  |  |
| Cancelamento do aviso de cisalhamento de vento | Cancelamento do aviso de cisalhamento de vento referindo-se à sua identificação | CNL WS WRNG [n]n nnnnnn/nnnnnn | CNL WS WRNG 1 211230/211330 |
