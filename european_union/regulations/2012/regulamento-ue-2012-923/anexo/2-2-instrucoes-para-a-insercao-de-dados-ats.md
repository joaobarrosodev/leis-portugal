#### 2.2. Instruções para a inserção de dados ATS

Preencher os elementos 7 a 18 e, quando solicitado pela autoridade competente ou considerado necessário, o elemento 19, conforme indicado *infra*.

| Elemento 7: IDENTIFICAÇÃO DA AERONAVE (sete caracteres no máximo) |
| --- |

*INSERIR* uma das seguintes identificações da aeronave, não superior a sete caracteres alfanuméricos e sem hífenes nem símbolos:

a) O designador OACI para o operador da aeronave, seguido da identificação do voo (por exemplo, KLM511, NGA213, JTR25) quando nas comunicações radiotelefónicas o indicativo de chamada a utilizar pela aeronave consista no designador telefónico da OACI para o operador seguido da identificação do voo (por exemplo, KLM511, NIGERIA 213, JESTER 25); ou

b) A nacionalidade ou a marca comum e o número de matrícula da aeronave (por exemplo, EIAKO, 4XBCD, N2567GA), quando:

1) Nas comunicações radiotelefónicas o indicativo de chamada a utilizar pela aeronave consista unicamente nesta identificação (por exemplo, CGAJS) ou seja precedido do designador telefónico da OACI para o operador da aeronave (por exemplo, BLIZZARD CGAJS),

2) A aeronave não esteja equipada com rádio.

| Elemento 8: REGRAS DE VOO E TIPO DE VOO (UM OU DOIS CARACTERES) |
| --- |

| Regras de voo |
| --- |

*INSERIR* uma das seguintes letras para indicar a categoria de regras de voo que o piloto tenciona cumprir:

| **I** | – | se estiver previsto que todo o voo seja operado segundo as IFR; ou |
| --- | --- | --- |

| **V** | – | se estiver previsto que todo o voo seja operado segundo as VFR; ou |
| --- | --- | --- |

| **Y** | – | se o voo for inicialmente operado segundo as IFR, seguido de uma ou mais alterações subsequentes das regras de voo; ou |
| --- | --- | --- |

| **Z** | – | se o voo for inicialmente operado segundo as VFR, seguido de uma ou mais alterações subsequentes das regras de voo. |
| --- | --- | --- |

Especificar no elemento 15 em que ponto(s) está prevista uma alteração das regras de voo.

| Tipo de voo |
| --- |

*INSERIR* uma das seguintes letras para indicar o tipo de voo, quando solicitado pela autoridade competente:

| **S** | – | se for um serviço aéreo regular; |
| --- | --- | --- |

| **N** | – | se for uma operação de transporte aéreo não regular; |
| --- | --- | --- |

| **G** | – | se for aviação geral; |
| --- | --- | --- |

| **M** | – | se for militar; |
| --- | --- | --- |

| **X** | – | se não for nenhuma das categorias definidas anteriormente. |
| --- | --- | --- |

Especificar o estado de um voo após a notação STS no elemento 18 ou, se necessário para indicar outros motivos para um tratamento específico pelo ATS, indicar o motivo após a notação RMK no elemento 18.

| Elemento 9: NÚMERO E TIPO DE AERONAVE E CATEGORIA DO RASTO DE TURBULÊNCIA |
| --- |

| Número de aeronaves («Number») (um ou dois caracteres) |
| --- |

*INSERIR* o número de aeronaves, se houver mais do que uma.

| Tipo de aeronave («Type of aircraft») (dois a quatro caracteres) |
| --- |

*INSERIR* o designador adequado, conforme especificado no Doc. 8643, Descritores do tipo de aeronave,

*OU,* se não tiver sido atribuído tal descritor ou no caso de voos em formação que incluam mais de um tipo, *INSERIR* ZZZZ e ESPECIFICAR no elemento 18 o(s) (números e) tipo(s) de aeronave(s) precedido(s) de TYP/.

| Categoria do rasto de turbulência («Wake turbulence cat.») (um carácter) |
| --- |

*INSERIR* um traço oblíquo seguido de uma das seguintes letras para indicar a categoria do rasto de turbulência da aeronave:

| **J** | – | «SUPER», para indicar um tipo de aeronave especificado como tal no Doc. 8643 da OACI, Descritores do tipo de aeronave, última edição; |
| --- | --- | --- |

| **H** | – | «HEAVY», para indicar um tipo de aeronave com uma massa máxima certificada à descolagem igual ou superior a 136 000 kg, com exceção dos tipos de aeronaves enumerados na categoria SUPER (J) no Doc. 8643 da OACI; |
| --- | --- | --- |

| **M** | – | «MEDIUM», para indicar um tipo de aeronave com uma massa máxima certificada à descolagem inferior a 136 000 kg mas superior a 7 000 kg; |
| --- | --- | --- |

| **L** | – | «LIGHT», para indicar um tipo de aeronave com uma massa máxima certificada à descolagem igual ou inferior a 7 000 kg. |
| --- | --- | --- |

| Elemento 10: EQUIPAMENTO E CAPACIDADES |
| --- |

As capacidades incluem os seguintes elementos:

a) Presença de equipamento operacional relevante a bordo da aeronave;

b) Equipamento e capacidades proporcionais às qualificações da tripulação de voo; e

c) Se for caso disso, autorização da autoridade competente.

| Equipamento e capacidades de radiocomunicações, navegação e ajuda de aproximação |
| --- |

INSERIR uma letra de acordo com o seguinte:

| **N** | – | se não for transportado nenhum equipamento de COM/NAV/ajuda de aproximação para a rota a efetuar, ou se o equipamento estiver fora de serviço; ou |
| --- | --- | --- |

| **S** | – | se for transportado equipamento de COM/NAV/ajuda de aproximação para a rota a efetuar e o mesmo estiver operacional; e/ou |
| --- | --- | --- |

*INSERIR* uma ou mais das seguintes letras para indicar o equipamento e as capacidades de COM/NAV/ajuda de aproximação operacionais disponíveis:

| **A** | Sistema de aterragem GBAS | **J7** | CPDLC FANS 1/A SATCOM (Iridium) |
| --- | --- | --- | --- |
| **B** | LPV (APV com SBAS) | **K** | MLS |
| **C** | Loran C | **L** | ILS |
| **D** | DME | **M1** | ATC SATVOICE (INMARSAT) |
| **E1** | FMC WPR ACARS | **M2** | ATC SATVOICE (MTSAT) |
| **E2** | D-FIS ACARS | **M3** | ATC SATVOICE (Iridium) |
| **E3** **F** | PDC ACARS ADF | **O** | VOR |
| **G** | GNSS. Se estiver prevista a realização de uma parte do voo segundo as IFR, refere-se a recetores GNSS conformes com o anexo 10, volume I, da OACI. | **P1** | CPDLC RCP 400 |
| **P2** | CPDLC RCP240 |  |  |
| **P3** | SATVOICE RCP 400 |  |  |
| **H** | HF RTF | **P4-P9** | Reservado para RCP |
| **I** | Navegação por inércia | **R** | PBN aprovada |
| **J1** | CPDLC ATN VDL Modo 2 | **T** | TACAN |
| **J2** | CPDLC FANS 1/A HFDL | **U** | UHF RTF |
| **J3** | CPDLC FANS 1/A VDL Modo A | **V** | VHF RTF |
| **J4** | CPDLC FANS 1/A VDL Modo 2 | **W** | RVSM aprovada |
| **J5** | CPDLC FANS 1/A SATCOM (INMARSAT) | **X** | MNPS aprovadas |
| **J6** | CPDLC FANS 1/A SATCOM (MTSAT) | **Y** | VHF com capacidade de espaçamento de canais de 8,33 kHz |
| **Z** | Outro equipamento transportado ou outras capacidades |  |  |

São reservados os caracteres alfanuméricos não indicados anteriormente.

| Equipamento e capacidades de vigilância («Equipment») |
| --- |

*INSERIR* **N** se não for transportado nenhum equipamento de vigilância para a rota a efetuar ou se o equipamento estiver fora de serviço;

*INSERIR* um ou mais dos seguintes descritores, com um máximo de 20 caracteres, para descrever o equipamento e/ou as capacidades de vigilância operacionais a bordo:

| **A** | – | Transponder — Modo A (quatro dígitos — 4 096 códigos) |
| --- | --- | --- |

| **C** | – | Transponder — Modo A (quatro dígitos — 4 096 códigos) e Modo C |
| --- | --- | --- |

| **E** | – | Transponder — Modo S, incluindo a capacidade de identificação da aeronave, de altitude de pressão e de emissão não solicitada alargada (ADS-B) |
| --- | --- | --- |

| **H** | – | Transponder — Modo S, incluindo a capacidade de identificação da aeronave, de altitude de pressão e de vigilância reforçada |
| --- | --- | --- |

| **I** | – | Transponder — Modo S, incluindo a capacidade de identificação da aeronave, mas sem capacidade de altitude de pressão |
| --- | --- | --- |

| **L** | – | Transponder — Modo S, incluindo a capacidade de identificação da aeronave, de altitude de pressão, de emissão não solicitada alargada (ADS-B) e de vigilância reforçada |
| --- | --- | --- |

| **P** | – | Transponder — Modo S, incluindo a capacidade de altitude de pressão, mas sem capacidade de identificação da aeronave |
| --- | --- | --- |

| **S** | – | Transponder — Modo S, incluindo a capacidade de altitude de pressão e de identificação da aeronave |
| --- | --- | --- |

| **X** | – | Transponder — Modo S sem capacidade de identificação da aeronave nem de altitude de pressão |
| --- | --- | --- |

| **B1** | – | ADS-B com capacidade ADS-B «out» específica de 1 090 MHz |
| --- | --- | --- |

| **B2** | – | ADS-B com capacidade ADS-B «out» e «in» específica de 1 090 MHz |
| --- | --- | --- |

| **U1** | – | Capacidade ADS-B «out» utilizando UAT |
| --- | --- | --- |

| **U2** | – | Capacidade ADS-B «out» e «in» utilizando UAT |
| --- | --- | --- |

| **V1** | – | Capacidade ADS-B «out» utilizando VDL em Modo 4 |
| --- | --- | --- |

| **V2** | – | Capacidade ADS-B «out» e «in» utilizando VDL em Modo 4 |
| --- | --- | --- |

| **D1** | – | ADS-C com capacidades FANS 1/A |
| --- | --- | --- |

| **G1** | – | ADS-C com capacidades ATN |
| --- | --- | --- |

| Elemento 13: AERÓDROMO DE DESTINO E TEMPO (OITO CARACTERES) |
| --- |

*INSERIR* o indicador de localização de quatro letras da OACI do aeródromo de partida («Departure Aerodrome»), conforme especificado no Doc. 7910, *Indicadores de localização*;

*OU*, se não tiver sido atribuído um indicador de localização,

— o nome e a localização do aeródromo precedido de «DEP/», ou

— o primeiro ponto da rota ou o marcador de radiobaliza precedido de «DEP/…», se a aeronave não tiver saído de um aeródromo,

*OU* se o plano de voo for recebido de uma aeronave em voo,

*INSERIR* «AFIL» e ESPECIFICAR, no elemento 18, o indicador de localização de quatro letras da OACI da localização do órgão ATS a partir do qual podem ser obtidos dados suplementares sobre o plano de voo, precedido de «DEP/».

*INSERIR* para um plano de voo submetido antes da partida, a hora estimada de remoção dos calços (EOBT);

*OU* para um plano de voo recebido de uma aeronave em voo, a hora real ou estimada de sobrevoo do primeiro ponto da rota a que o plano de voo se aplica.

| Elemento 15: ROTA |
| --- |

*INSERIR* a *primeira velocidade de cruzeiro* referida na alínea a) e o *primeiro nível de cruzeiro* referido na alínea b), sem espaço entre si.

*EM SEGUIDA*, após a seta, *INSERIR* a descrição da rota de acordo com a alínea c).

| a) *Velocidade de cruzeiro («Cruising speed») (máximo cinco caracteres)* |
| --- |

*INSERIR* a *Velocidade-ar verdadeira* para toda ou a primeira parte de cruzeiro do voo, em termos de:

| b) *Nível de cruzeiro («Level») (máximo cinco caracteres)* |
| --- |

*INSERIR* o nível de cruzeiro planeado para toda ou a primeira parte da rota a efetuar, em termos de:

| c) *Rota («Route») (incluindo alterações do nível de velocidade e/ou das regras de voo)* |
| --- |

*INSERIR*, se o aeródromo de partida estiver localizado na rota ATS ou ligado à mesma, o designador da primeira rota ATS,

*OU*, se o aeródromo de partida não estiver localizado na rota ATS nem ligado à mesma, as letras DCT seguidas do ponto de reunião com a primeira rota ATS, seguido do designador da rota ATS.

*INSERIR* cada ponto em que se preveja o início de uma mudança de velocidade e/ou de nível, ou uma mudança de rota ATS, e/ou uma alteração das regras de voo,

*OU*, de «DCT», se o voo para o ponto seguinte estiver fora de uma rota designada, a menos que ambos os pontos sejam definidos por coordenadas geográficas.

*INSERIR* pontos normalmente não superiores a 30 minutos de tempo de voo ou separados por 370 km (200 NM), incluindo cada ponto em que esteja prevista uma mudança de velocidade ou de nível, uma mudança de rota ou uma alteração das regras de voo,

*OU,* quando exigido pela(s) autoridade(s) competente(s),

*DEFINIR* a rota dos voos que operam predominantemente no sentido este-oeste entre 70° N e 70° S por referência a pontos significativos formados pelas intersecções de metade ou de todos os graus de latitude, com meridianos espaçados a intervalos de 10 graus de longitude. Para os voos operados em zonas fora dessas latitudes, as rotas são definidas por pontos significativos formados pela intersecção de paralelos de latitude com meridianos normalmente espaçados a 20 graus de longitude. A distância entre pontos significativos não deve, na medida do possível, exceder uma hora de voo. Se necessário, devem ser estabelecidos pontos significativos adicionais.

*INSERIR* «DCT» entre pontos sucessivos, a menos que ambos os pontos sejam definidos por coordenadas geográficas ou por azimute e distância.

| (1) Rota ATS (dois a sete caracteres) |
| --- |

| (2) Ponto significativo (dois a 11 caracteres) |
| --- |

— Apenas graus (sete caracteres):

— *Graus e minutos* (11 caracteres):

— *Azimute e distância em relação a um ponto de referência:*

| (3) Mudança de velocidade ou de nível (máximo 21 caracteres) |
| --- |

Exemplos: LN/N0284A045

| (4) Mudança de regras de voo (máximo três caracteres) |
| --- |

O ponto em que está planeada a alteração das regras de voo, expresso exatamente nos termos dos pontos 2) ou 3) anteriores, consoante o caso, seguido de um espaço e de um dos seguintes elementos:

Exemplos: LN VFR

| (5) Subida em cruzeiro (máximo 28 caracteres) |
| --- |

A letra C, seguida de um traço oblíquo; EM SEGUIDA, o ponto em que está planeado o início da subida de cruzeiro, expresso exatamente conforme referido no ponto 2) anteriores, seguido de um traço oblíquo; EM SEGUIDA, a velocidade a manter durante a subida de cruzeiro, expressa exatamente conforme referido na alínea a), seguida dos dois níveis que definem a camada a ocupar durante a subida de cruzeiro, cada nível expresso exatamente conforme referido na alínea b), ou o nível acima do qual está planeada a subida de cruzeiro, seguido das letras PLUS, sem espaço entre si.

Exemplos: C/48N050W/M082F290F350

| Elemento 16: AERÓDROMO DE DESTINO E TEMPO DECORRIDO TOTAL ESTIMADO, AERÓDROMO(S) ALTERNATIVO(S) DE DESTINO |
| --- |

| Aeródromo de destino («Destination aerodrome») e tempo total decorrido (oito caracteres) |
| --- |

*INSERIR* o indicador de localização de quatro letras da OACI do aeródromo de destino, conforme especificado no Doc. 7910, *Indicadores de localização*,

*OU*, se não tiver sido atribuído um indicador de localização,

*EM SEGUIDA, SEM ESPAÇO,*

*INSERIR* o tempo decorrido total estimado.

| Aeródromo alternativo de destino |
| --- |

*INSERIR* o(s) indicador(es) de localização de quatro letras da OACI de não mais do que dois aeródromos alternativos de destino, conforme especificado no Doc. 7910, *Indicadores de localização*, separados por um espaço,

*OU*, se não tiver sido atribuído um indicador de localização ao(s) aeródromo(s) alternativo(s) de destino,

*INSERIR* ZZZZ e *ESPECIFICAR*, no item 18, o nome e a localização do(s) aeródromo(s) alternativo(s) de destino, precedido de «ALTN/».

| Elemento 18: OUTRAS INFORMAÇÕES |
| --- |

Os hífenes ou traços oblíquos só devem ser utilizados conforme prescrito a seguir.

*INSERIR* **0** (zero) se não houver outras informações («Other information»),

*OU*, quaisquer outras informações necessárias na sequência a seguir apresentada, sob a forma do indicador adequado selecionado de entre os definidos a seguir, seguido de um traço oblíquo e das informações a registar:

**STS/** Razão para um tratamento especial por parte do ATS, por exemplo, uma missão de busca e salvamento, como se segue:

ALTRV: para um voo operado de acordo com uma altitude reservada;

ATFMX: para um voo aprovado para isenção das medidas ATFM pela autoridade competente;

FFR: combate a incêndios;

FLTCK: verificação de voo para calibração de ajudas à navegação;

HAZMAT: para um voo que transporte matérias perigosas;

HEAD: voo com estatuto de Chefe de Estado;

HOSP: para um voo médico declarado pelas autoridades médicas;

HUM: para um voo que efetue uma missão humanitária;

MARSA: para um voo relativamente ao qual uma entidade militar assume a responsabilidade pela separação das aeronaves militares;

MEDEVAC: para uma evacuação de emergência médica de importância crítica;

NONRVSM: para um voo sem capacidade RVSM que pretenda operar no espaço aéreo RVSM;

SAR: para um voo afeto a uma missão de busca e salvamento; e

STATE: para um voo afeto a serviços militares, aduaneiros ou policiais.

**PBN/** Indicação das capacidades RNAV e/ou RNP. Incluir o máximo de descritores indicados a seguir, conforme aplicável ao voo, até um máximo de oito entradas, ou seja, um total não superior a 16 caracteres.

| **ESPECIFICAÇÕES RNAV** |  |  |  |
| --- | --- | --- | --- |
| **A1** | RNAV 10 (RNP 10) | **C1** | RNAV 2 todos os sensores permitidos |
|  |  | **C2** | RNAV 2 GNSS |
| **B1** | RNAV 5 todos os sensores permitidos | **C3** | RNAV 2 DME/DME |
| **B2** | RNAV 5 GNSS | **C4** | RNAV 2 DME/DME/IRU |
| **B3** | RNAV 5 DME/DME |  |  |
| **B4** | RNAV 5 VOR/DME | **D1** | RNAV 1 todos os sensores permitidos |
| **B5** | RNAV 5 INS ou IRS | **D2** | RNAV 1 GNSS |
| **B6** | RNAV 5 LORANC | **D3** | RNAV 1 DME/DME |
|  |  | **D4** | RNAV 1 DME/DME/IRU |

| **ESPECIFICAÇÕES RNP** |  |  |  |
| --- | --- | --- | --- |
| **L1** | RNP 4 | **S1** | RNP APCH |
|  |  | **S2** | RNP APCH com BARO-VNAV |
| **O1** | RNP 1 básico todos os sensores permitidos |  |  |
| **O2** | RNP 1 básico GNSS | **T1** | RNP AR APCH com RF (autorização especial necessária) |
| **O3** | RNP 1 básico DME/DME | **T2** | RNP AR APCH sem RF (autorização especial necessária) |
| **O4** | RNP 1 básico DME/DME/IRU |  |  |

**NAV/** Dados significativos relacionados com equipamentos de navegação, não especificados em PBN/, conforme exigido pela autoridade competente.

**COM/** Indicar o equipamento e as capacidades de comunicação não especificados no elemento 10, alínea a).

**DAT/** Indicar o equipamento e as capacidades de comunicação de dados não especificados no elemento 10, alínea a), ou «CPDLCX», para indicar a isenção concedida ao requisito de estar equipado com CPDLC-ATN-B1.

**SUR/** Indicar o equipamento e as capacidades de vigilância não especificados no elemento 10, alínea b). Indicar todas as especificações RSP aplicáveis ao voo, utilizando designador(es) sem espaço. Várias especificações RSP são separadas por um espaço. Exemplo: RSP180 RSP400.

**DEP/** Nome e localização do aeródromo de partida, se ZZZZ tiver sido inserido no elemento 13, ou órgão ATS a partir do qual podem ser obtidos dados suplementares do plano de voo, se o AFIL tiver sido inserido no elemento 13. Para os aeródromos não enumerados na publicação de informação aeronáutica pertinente, indicar a localização do seguinte modo:

*OU* Azimute e distância a partir do ponto significativo mais próximo, como se segue:

*OU*, O primeiro ponto da rota (nome ou LAT/LONG) ou o marcador de radiobaliza, se a aeronave não tiver descolado de um aeródromo.

**DEST/** Nome e localização do aeródromo de destino, se ZZZZ tiver sido inserido no elemento 16. Para os aeródromos não enumerados na publicação de informação aeronáutica pertinente, indicar a localização em LAT/LONG ou azimute e distância em relação ao ponto significativo mais próximo, conforme descrito no ponto DEP/anterior.

**DOF/** A data de partida do voo num formato de seis algarismos (AAMMDD, em que AA corresponde ao ano, MM corresponde ao mês e DD corresponde ao dia).

**REG/** A nacionalidade ou marca comum e o número de matrícula da aeronave, se diferente da identificação da aeronave indicada no elemento 7.

**EET/** Pontos significativos ou designadores de fronteiras FIR e tempos decorridos estimados acumulados desde a descolagem até esses pontos ou fronteiras FIR, quando tal for prescrito com base em acordos regionais de navegação aérea ou pela autoridade competente.

Exemplos: EET/CAP0745 XYZ0830

**SEL/** Código SELCAL, para aeronaves assim equipadas.

**TYP/** Tipo(s) de aeronave, precedido(s), se necessário, sem espaço, pelo(s) número(s) de aeronaves e separado(s) por um espaço, se ZZZZ tiver sido inserido no elemento 9.

Exemplo: TYP/2F15 5F5 3B2

**CODE/** Endereço da aeronave (expresso sob a forma de um código alfanumérico de seis caracteres hexadecimais), quando exigido pela autoridade competente. Exemplo: «F00001» é o endereço de aeronave mais baixo contido no bloco específico administrado pela OACI.

**DLE/** Atraso ou espera em rota, inserir o(s) ponto(s) significativo(s) na rota em que se prevê a ocorrência de um atraso, seguido da duração do atraso, utilizando quatro algarismos para expressar o tempo em horas e minutos (hhmm).

Exemplo: DLE/MDG0030

**OPR/** Designador OACI ou nome do operador da aeronave, se diferente da identificação da aeronave indicada no elemento 7.

**ORGN/** O endereço AFTN de 8 letras da entidade de origem ou outros dados de contacto adequados, nos casos em que a entidade de origem do plano de voo possa não ser facilmente identificada, conforme exigido pela autoridade competente.

**PER/** Dados de desempenho da aeronave, indicados por uma única letra, conforme especificado nos Procedimentos para os Serviços de Navegação Aérea — Operações de Aeronaves (PANS-OPS, Doc. 8168), volume I — Procedimentos de voo, se tal for prescrito pela autoridade competente.

**ALTN/** Nome do(s) aeródromo(s) alternativo(s) de destino, se ZZZZ tiver sido inserido no elemento 16. Para os aeródromos não enumerados na publicação de informação aeronáutica pertinente, indicar a localização em LAT/LONG ou azimute e distância em relação ao ponto significativo mais próximo, conforme descrito no ponto DEP/anterior.

**RALT/** Indicador(es) de 4 letras da OACI para aeródromo(s) alternativo(s) em rota, conforme especificado no Doc. 7910, Indicadores de localização, ou nome(s) do(s) aeródromo(s) alternativo(s) em rota, se não for atribuído qualquer indicador. Para os aeródromos não enumerados na publicação de informação aeronáutica pertinente, indicar a localização em LAT/LONG ou azimute e distância em relação ao ponto significativo mais próximo, conforme descrito no ponto DEP/anterior.

**TALT/** Indicador(es) de 4 letras da OACI para o aeródromo de descolagem alternativo, conforme especificado no Doc. 7910, Indicadores de localização, ou nome do aeródromo de descolagem alternativo, se não for atribuído um indicador. Para os aeródromos não enumerados na publicação de informação aeronáutica pertinente, indicar a localização em LAT/LONG ou azimute e distância em relação ao ponto significativo mais próximo, conforme descrito no ponto DEP/anterior.

**RIF/** Os dados da rota para o novo aeródromo de destino, seguidos do indicador de localização de 4 letras da OACI do aeródromo. A nova rota está sujeita a uma nova autorização de voo.

Exemplos: RIF/DTA HEC KLAX

**RVR/** Requisito de alcance visual mínimo da pista para o voo, expresso em três algarismos.

**RFP/** Indicação do número de planos de voo de substituição apresentados no formato «Q», seguida de um algarismo a indicar a iteração de substituição.

Exemplos: RFP/Q2

**RMK/** Quaisquer outras observações em linguagem corrente, quando solicitadas pela autoridade competente ou consideradas necessárias.

| Elemento 19: INFORMAÇÕES SUPLEMENTARES |
| --- |

| Autonomia («Endurance») |
| --- |

Após **E/** *INSERIR* um conjunto de quatro algarismos expressando a autonomia do combustível em horas e minutos.

| Pessoas a bordo («Persons on board») |
| --- |

Após **P/** *INSERIR* o número total de pessoas (passageiros e tripulação) a bordo, quando exigido pela autoridade competente. INSERIR «TBN» («to be notified», a notificar) se o número total de pessoas não for conhecido aquando do preenchimento.

| Equipamento de emergência e salva-vidas |
| --- |

**R/** (RÁDIO) RISCAR U se não estiver disponível UHF na frequência de 243,0 MHz. RISCAR V se não estiver disponível VHF na frequência de 121,5 MHz. RISCAR E se o transmissor localizador de emergência (ELT) não estiver disponível.

**S/**(EQUIPAMENTO SALVA-VIDAS — «SURVIVAL EQUIPMENT») RISCAR todos os indicadores se não for transportado equipamento salva-vidas. RISCAR P se não for transportado equipamento salva-vidas polar. RISCAR D se não for transportado equipamento salva-vidas para o deserto. RISCAR M se não for transportado equipamento salva-vidas marítimo. RISCAR J se não for transportado equipamento salva-vidas para a selva.

**J/**(COLETES — «JACKETS») RISCAR todos os indicadores se não forem transportados coletes salva-vidas. RISCAR L se os coletes salva-vidas não estiverem equipados com luzes. RISCAR F se os coletes salva-vidas não estiverem equipados com fluoresceína. RISCAR U ou V, ou ambos, como no ponto R/anterior, para indicar a capacidade de radiocomunicação dos coletes, se for caso disso.

**D/**(BOTES — «DINGHIES») (NÚMERO — «NUMBER») *RISCAR* os indicadores D e C se não forem transportados botes; ou *INSERIR* o número de botes transportados; e (CAPACIDADE — «CAPACITY») — *INSERIR* a capacidade total, em pessoas, de todos os botes transportados; e (COBERTURA — «COVER») — *RISCAR* o indicador C se os botes não tiverem cobertura; e (COR — «COLOUR») — INSERIR a cor dos botes, se forem transportados.

**A/**(COR E MARCAÇÕES DA AERONAVE — «AIRCRAFT COLOUR AND MARKINGS») INSERIR a cor e as marcações significativas da aeronave.

**N/**(OBSERVAÇÕES) RISCAR o indicador N em caso de ausência de observações, ou INDICAR qualquer outro equipamento salva-vidas transportado e quaisquer outras observações relativas ao equipamento salva-vidas.

**C/**(PILOTO) INSERIR o nome do piloto-comandante.
