#### 3. Conjunto de parâmetros de entrada

Nos quadros 1 a 11, são especificados os conjuntos de parâmetros de entrada a fornecer relativamente às características do veículo. São definidos diferentes conjuntos consoante o caso de aplicação (camiões médios, camiões pesados e autocarros pesados).

No caso dos autocarros pesados, é feita uma distinção entre os parâmetros de entrada a fornecer para as simulações no veículo primário e para as simulações no veículo completo ou completado. Aplicam-se as seguintes disposições:

— Os fabricantes de veículos primários devem fornecer todos os parâmetros enumerados na coluna do veículo primário.

— Os fabricantes de veículos primários podem, além disso, fornecer parâmetros de entrada adicionais relacionados com o veículo completo ou completado, que podem ser determinados já nesta fase inicial. Neste caso, devem ser fornecidas informações sobre o fabricante (P235), o endereço do fabricante (P252), o NIV (P238) e a data (P239), tanto para o conjunto de parâmetros de entrada primários como para o conjunto de parâmetros de entrada adicionais.

— Os fabricantes intermédios devem fornecer parâmetros de entrada relativos ao veículo completo ou completado que possam ser determinados nesta fase e que estejam sob a sua responsabilidade. Se um parâmetro já fornecido numa fase de fabrico anterior for atualizado, deve ser especificado todo o estado do parâmetro (por exemplo, se for adicionada uma segunda bomba de calor ao veículo, deve ser fornecida a tecnologia de ambos os sistemas). Informações sobre o fabricante (P235), endereço do fabricante (P252), NIV (P238) e data (P239) devem ser fornecidas pelos fabricantes intermédios em todos os casos;

— Os fabricantes do veículo completado devem fornecer parâmetros de entrada que possam ser determinados nesta fase e que estejam sob a sua responsabilidade. Para as atualizações necessárias de parâmetros já fornecidos em fases de fabrico anteriores, aplicam-se as mesmas disposições que para os fabricantes intermédios. As informações sobre o fabricante (P235), endereço do fabricante (P252), NIV (P238), data (P239) e massa efetiva corrigida (P038) devem ser fornecidas em todos os casos. Para poder efetuar as simulações necessárias, o conjunto de dados consolidados de todas as fases de fabrico deve conter todas as informações enumeradas na coluna relativa ao veículo completo ou completado;

— Os fabricantes relacionados com a fase completa devem fornecer todos os parâmetros de entrada. Devem ser fornecidas informações sobre o fabricante (P235), o endereço do fabricante (P252), o NIV (P238) e a data (P239), tanto para os parâmetros primários de entrada como para os parâmetros de entrada do veículo completo;

— O parâmetro «VehicleDeclarationType» (P293) deve ser fornecido por todas as fases de fabrico que forneçam qualquer um dos parâmetros enumerados para o veículo completo ou completado.

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência | Camiões pesados | Camiões médios | Autocarros pesados (veículo primário) | Autocarros pesados (veículos completos e completados) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Manufacturer | P235 | Token | [-] |  | X | X | X | X |
| Manufacturer Address | P252 | Token | [-] |  | X | X | X | X |
| Model_CommercialName | P236 | Token | [-] |  | X | X | X | X |
| VIN | P238 | Token | [-] |  | X | X | X | X |
| Date | P239 | Date Time | [-] | Data e hora de criação dos dados e informações de entrada | X | X | X | X |
| Legislative Category | P251 | String | [-] | Valores admitidos: «N2», «N3», «M3» | X | X | X | X |
| ChassisConfiguration | P036 | String | [-] | Valores admitidos: «Rigid Lorry», «Tractor», «Van», «Bus» | X | X | X |  |
| AxleConfiguration | P037 | String | [-] | Valores admitidos: «4 × 2», «4 × 2F», «6 × 2», «6 × 4», «8 × 2», «8 × 4» em que «4 × 2F» se refere a veículos 4 × 2 com um eixo motor dianteiro | X | X | X |  |
| Articulated | P281 | boolean |  | Em conformidade com o artigo 3.º, ponto 37 |  |  | X |  |
| CorrectedActualMass | P038 | Int | [kg] | De acordo com a «massa efetiva do veículo corrigida» conforme especificada no ponto 2, subponto 4 | X | X |  | X |
| TechnicalPermissibleMaximum LadenMass | P041 | int | [kg] | Em conformidade com o artigo 2.º, ponto 7, do Regulamento (UE) n.º 1230/2012 | X | X | X | X |
| IdlingSpeed | P198 | int | [1/min] | Em conformidade com o ponto 7.1 Para VEE, não é necessário introduzir dados. | X | X | X |  |
| RetarderType | P052 | string | [-] | Valores admitidos: «None», «Losses included in Gearbox», «Engine Retarder», «Transmission Input Retarder», «Transmission Output Retarder», «Axlegear Input Retarder» «Axlegear Input Retarder» é aplicável apenas às arquiteturas do grupo motopropulsor «E3», «S3», «S-IEPC» e «E-IEPC» | X | X | X |  |
| RetarderRatio | P053 | double, 3 | [-] | Razão de multiplicação nos termos do quadro 2 do anexo VI | X | X | X |  |
| AngledriveType | P180 | string | [-] | Valores admitidos: «None», «Losses included in Gearbox», «Separate Angledrive» | X | X | X |  |
| PTOShafts GearWheels [(^1^)](http://publications.europa.eu/resource/cellar/26501331-1470-11f0-b1a3-01aa75ed71a1.0019.02/DOC_1#E0025) | P247 | string | [-] | Valores admitidos: «none», «only the drive shaft of the PTO», «drive shaft and/or up to 2 gear wheels», «drive shaft and/or more than 2 gear wheels», «only one engaged gearwheel above oil level», «PTO which includes 1 or more additional gearmesh(es), without disconnect clutch» | X |  |  |  |
| PTOOther Elements [(^1^)](http://publications.europa.eu/resource/cellar/26501331-1470-11f0-b1a3-01aa75ed71a1.0019.02/DOC_1#E0025) | P248 | string | [-] | Valores admitidos: «none», «shift claw, synchroniser, sliding gearwheel», «multi-disc clutch», «multi-disc clutch, oil pump» | X |  |  |  |
| CertificationNumberEngine | P261 | token | [-] | Aplicável apenas se o componente estiver presente no veículo | X | X | X |  |
| CertificationNumberGearbox | P262 | token | [-] | Aplicável apenas se o componente estiver presente no veículo e forem fornecidos dados de entrada certificados | X | X | X |  |
| CertificationNumberTorqueconverter | P263 | token | [-] | Aplicável apenas se o componente estiver presente no veículo e forem fornecidos dados de entrada certificados | X | X | X |  |
| CertificationNumberAxlegear | P264 | token | [-] | Aplicável apenas se o componente estiver presente no veículo e forem fornecidos dados de entrada certificados | X | X | X |  |
| CertificationNumberAngledrive | P265 | token | [-] | Refere-se ao componente adicional da transmissão (ADC) certificado, instalado na posição de transmissão angular. Aplicável apenas se o componente estiver presente no veículo e forem fornecidos dados de entrada certificados | X | X | X |  |
| CertificationNumberRetarder | P266 | token | [-] | Aplicável apenas se o componente estiver presente no veículo e forem fornecidos dados de entrada certificados | X | X | X |  |
| Certification NumberAirdrag | P268 | token | [-] | Aplicável apenas se forem fornecidos dados de entrada certificados | X | X |  | X |
| AirdragModifiedMultistage | P334 | boolean | [-] | Entrada necessária para todas as fases de fabrico subsequentes a uma primeira entrada para a componente de resistência aerodinâmica. Se o parâmetro for definido como «true» (verdadeiro) sem que seja fornecida uma componente certificada de resistência aerodinâmica, a ferramenta de simulação aplica valores normalizados em conformidade com o anexo VIII. |  |  |  | X |
| Certification NumberIEPC | P351 | token | [-] | Aplicável apenas se o componente estiver presente no veículo e forem fornecidos dados de entrada certificados | X | X | X |  |
| ZeroEmissionVehicle | P269 | boolean | [-] | Conforme definido no artigo 3.º, ponto 15. | X | X | X |  |
| VocationalVehicle | P270 | boolean | [-] | Em conformidade com o artigo 3.º, ponto 9, do Regulamento (UE) 2019/1242 | X |  |  |  |
| NgTankSystem | P275 | string | [-] | Valores admitidos: «Compressed», «Liquefied» Apenas relevante para veículos com motores do tipo de combustível «NG CI» (P193) Se ambos os sistemas de reservatório estiverem presentes num veículo, o sistema capaz de conter a maior quantidade de energia combustível deve ser declarado como dado de entrada da ferramenta de simulação. | X | X |  | X |
| Sleepercab | P276 | boolean | [-] |  | X |  |  |  |
| ClassBus | P282 | string | [-] | Valores admitidos: «I», «I+II», «A», «II», «II+III», «III», «B» em conformidade com o ponto 2 do Regulamento n.º 107 da ONU |  |  |  | X |
| NumberPassengersSeatsLowerDeck | P283 | int | [-] | Número de assentos para passageiros — excluindo os assentos do condutor e da tripulação. No caso de um veículo de dois andares, este parâmetro deve ser utilizado para declarar os assentos para passageiros do andar inferior. No caso de um veículo de um andar, este parâmetro deve ser utilizado para declarar o número total de assentos para passageiros. |  |  |  | X |
| NumberPassengersStandingLowerDeck | P354 | int | [-] | Número de passageiros de pé registados No caso de um veículo de dois andares, este parâmetro deve ser utilizado para declarar os passageiros de pé registados do andar inferior. No caso de um veículo de um andar, este parâmetro deve ser utilizado para declarar o número total de passageiros de pé registados. |  |  |  | X |
| NumberPassengersSeatsUpperDeck | P284 | int | [-] | Número de assentos para passageiros — excluindo os assentos do condutor e da tripulação do andar superior num veículo de dois andares. Para os veículos de um andar, deve ser fornecido «0» como entrada. |  |  |  | X |
| NumberPassengersStandingUpperDeck | P355 | int | [-] | Número de passageiros de pé registados do andar superior num veículo de dois andares. Para os veículos de um andar, deve ser fornecido «0» como entrada. |  |  |  | X |
| BodyworkCode | P285 | int | [-] | Valores admitidos: «CA», «CB», «CC», «CD», «CE», «CF», «CG», «CH», «CI», «CJ» em conformidade com o anexo I, parte C, ponto 3, do Regulamento (UE) 2018/585. No caso de chassis de autocarros com o código de veículo CX, não deve ser fornecida qualquer entrada. |  |  |  | X |
| LowEntry | P286 | boolean | [-] | «Entrada baixa» em conformidade com o anexo I, ponto 1.2.2.3 |  |  |  | X |
| HeightIntegratedBody | P287 | int | [mm] | Em conformidade com o ponto 2, subponto 5 |  |  |  | X |
| VehicleLength | P288 | int | [mm] | Em conformidade com o ponto 2, subponto 8 |  |  |  | X |
| VehicleWidth | P289 | int | [mm] | Em conformidade com o ponto 2, subponto 9 |  |  |  | X |
| EntranceHeight | P290 | int | [mm] | Em conformidade com o ponto 2, subponto 10 |  |  |  | X |
| DoorDriveTechnology | P291 | string | [-] | Valores admitidos: «pneumatic», «electric», «mixed» |  |  |  | X |
| Cargo volume | P292 | double, 3 | [m^3^] | Aplicável apenas aos veículos com configuração de quadro «furgão» |  | X |  |  |
| VehicleDeclarationType | P293 | string | [-] | Valores admitidos: «interim», «final» |  |  |  | X |
| VehicleTypeApprovalNumber | P352 | token | [-] | Número de homologação do veículo completo No caso de homologações de veículos individuais, o número de homologação do veículo individual | X | X |  | X |
| (^1^) Se existirem várias tomadas de força (PTO) instaladas na transmissão, apenas deve ser declarado o componente com as perdas mais elevadas de acordo com o anexo IX, ponto 3.6, para a combinação dos critérios «PTOShaftsGearWheels» e «PTOShaftsOtherElements». |  |  |  |  |  |  |  |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência | Camiões pesados | Camiões médios | Autocarros pesados (veículo primário) | Autocarros pesados (veículo completo ou completado) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Twin Tyres | P045 | boolean | [-] |  | X | X | X |  |
| Axle Type | P154 | string | [-] | Valores admitidos: «VehicleNonDriven», «VehicleDriven» | X | X | X |  |
| Steered | P195 | boolean |  | Apenas os eixos direcionais ativos devem ser declarados como «direcionais» | X | X | X |  |
| Certification NumberTyre | P267 | token | [-] |  | X | X | X |  |

Os quadros 3 e 3-A fornecem as listas dos parâmetros de entrada relativos às unidades auxiliares. As definições técnicas para a determinação destes parâmetros constam do anexo IX. O ID do parâmetro é utilizado para fornecer uma referência clara entre os parâmetros dos anexos III e IX.

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| EngineCoolingFan/Technology | P181 | string | [-] | Valores admitidos: «Crankshaft mounted - Electronically controlled visco clutch», «Crankshaft mounted - Bimetallic controlled visco clutch», «Crankshaft mounted - Discrete step clutch», «Crankshaft mounted - On/off clutch», «Belt driven or driven via transmission - Electronically controlled visco clutch», «Belt driven or driven via transmission - Bimetallic controlled visco clutch», «Belt driven or driven via transmission - Discrete step clutch», «Belt driven or driven via transmission - On/off clutch», «Hydraulic driven - Variable displacement pump», «Hydraulic driven - Constant displacement pump», «Electrically driven - Electronically controlled» |
| SteeringPump/Technology | P182 | string | [-] | Valores admitidos: «Fixed displacement», «Fixed displacement with elec. control», «Dual displacement», «Dual displacement with elec. control»«Variable displacement mech. controlled», «Variable displacement elec. controlled», «Electric driven pump», «Full electric steering gear» Para VEE ou VHE com uma configuração do grupo motopropulsor «S» ou «S-IEPC» em conformidade com o ponto 10.1.1, «Electric driven pump» ou «Full electric steering gear» são os únicos valores admitidos. Entrada separada para cada eixo direcional exigido, |
| ElectricSystem/Technology | P183 | string | [-] | Valores admitidos: «Standard technology», «Standard technology - LED headlights, all»; |
| PneumaticSystem/Technology | P184 | string | [-] | Valores admitidos: «Small», «Small + ESS», «Small + visco clutch », «Small + mech. clutch», «Small + ESS + AMS», «Small + visco clutch + AMS», «Small + mech. clutch + AMS», «Medium Supply 1-stage», «Medium Supply 1-stage + ESS», «Medium Supply 1-stage + visco clutch», «Medium Supply 1-stage + mech. clutch», «Medium Supply 1-stage + ESS + AMS», «Medium Supply 1-stage + visco clutch + AMS», «Medium Supply 1-stage + mech. clutch + AMS», «Medium Supply 2-stage», «Medium Supply 2-stage + ESS», «Medium Supply 2-stage + visco clutch », «Medium Supply 2-stage + mech. clutch», «Medium Supply 2-stage + ESS + AMS», «Medium Supply 2-stage + visco clutch + AMS», «Medium Supply 2-stage + mech. clutch + AMS», «Large Supply», «Large Supply + ESS», «Large Supply + visco clutch », «Large Supply + mech. clutch», «Large Supply + ESS + AMS», «Large Supply + visco clutch + AMS», «Large Supply + mech. clutch + AMS», «Vacuum pump», «Small + elec. driven», «Small + ESS + elec. driven », «Medium Supply 1-stage + elec. driven», «Medium Supply 1-stage + AMS + elec. driven», «Medium Supply 2-stage + elec. driven», «Medium Supply 2-stage + AMS + elec. driven», «Large Supply + elec. driven», «Large Supply + AMS + elec. driven», «Vacuum pump + elec. driven»; Para os VEE, os únicos valores admitidos são as tecnologias «elec. driven». |
| HVAC/Technology | P185 | string | [-] | Valores admitidos: «None», «Default» |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência | Autocarros pesados (veículo primário) | Autocarros pesados (veículo completo ou completado) |
| --- | --- | --- | --- | --- | --- | --- |
| EngineCoolingFan/Technology | P181 | string | [-] | Valores admitidos: «Crankshaft mounted - Electronically controlled visco clutch», «Crankshaft mounted - Bimetallic controlled visco clutch», «Crankshaft mounted - Discrete step clutch 2 stages», «Crankshaft mounted - Discrete step clutch 3 stages», «Crankshaft mounted - On/off clutch», «Belt driven or driven via transmission - Electronically controlled visco clutch», «Belt driven or driven via transmission - Bimetallic controlled visco clutch», «Belt driven or driven via transmission - Discrete step clutch 2 stages», «Belt driven or driven via transmission - Discrete step clutch 3 stages», «Belt driven or driven via transmission - On/off clutch», «Hydraulic driven - Variable displacement pump», «Hydraulic driven - Constant displacement pump», «Electrically driven - Electronically controlled» | X |  |
| SteeringPump/Technology | P182 | string | [-] | Valores admitidos: «Fixed displacement», «Fixed displacement with elec. control», «Dual displacement», «Dual displacement with elec. control», «Variable displacement mech. controlled», «Variable displacement elec. controlled», «Electric driven pump», «Full electric steering gear» Para VEE ou VHE com uma configuração do grupo motopropulsor «S» ou «S-IEPC» em conformidade com o ponto 10.1.1, «Electric driven pump» ou «Full electric steering gear» são valores admitidos. Entrada separada para cada eixo direcional exigido ativo | X |  |
| ElectricSystem/AlternatorTechnology | P294 | string | [-] | Valores admitidos: «conventional», «smart», «no alternator» Entrada única por veículo Para veículos MCI puros, os únicos valores admitidos são «conventional» ou «smart» Para VHE com uma configuração do grupo motopropulsor «S» ou «S-IEPC» em conformidade com o ponto 10.1.1, os únicos valores admitidos são «no alternator» ou «conventional». | X |  |
| ElectricSystem/SmartAlternatorRatedCurrent | P295 | integer | [A] | Entrada separada por alternador inteligente | X |  |
| ElectricSystem/SmartAlternatorRatedVoltage | P296 | Integer | [V] | Valores admitidos: «12», «24», «48» Entrada separada por alternador inteligente | X |  |
| ElectricSystem/SmartAlternatorBatteryTechnology | P297 | string | [-] | Valores admitidos: «lead-acid battery – conventional», «lead-acid battery –AGM», «lead-acid battery – gel», «li-ion battery - high power», «li-ion battery - high energy» Entrada separada por bateria carregada por sistema de alternador inteligente | X |  |
| ElectricSystem/SmartAlternatorBatteryNominalVoltage | P298 | Integer | [V] | Valores admitidos: «12», «24», «48» Se as baterias estiverem configuradas em série (p. ex., duas unidades de 12 V para um sistema de 24 V), deve ser fornecida a tensão nominal real das unidades de bateria individuais (12 V neste exemplo). Entrada separada por bateria carregada por sistema de alternador inteligente | X |  |
| ElectricSystem/SmartAlternatorBatteryRatedCapacity | P299 | Integer | [Ah] | Entrada separada por bateria carregada por sistema de alternador inteligente | X |  |
| ElectricSystem/SmartAlternatorCapacitorTechnology | P300 | string | [-] | Valores admitidos: «with DCDC converter» Entrada separada por condensador carregado por sistema de alternador inteligente | X |  |
| ElectricSystem/SmartAlternatorCapacitorRatedCapacitance | P301 | integer | [F] | Entrada separada por condensador carregado por sistema de alternador inteligente | X |  |
| ElectricSystem/SmartAlternatorCapacitorRatedVoltage | P302 | Integer | [V] | Entrada separada por condensador carregado por sistema de alternador inteligente | X |  |
| ElectricSystem/SupplyFromHEVPossible | P303 | boolean | [-] |  | X |  |
| ElectricSystem/InteriorlightsLED | P304 | boolean | [-] |  |  | X |
| ElectricSystem/DayrunninglightsLED | P305 | boolean | [-] |  |  | X |
| ElectricSystem/PositionlightsLED | P306 | boolean | [-] |  |  | X |
| ElectricSystem/BrakelightsLED | P307 | boolean | [-] |  |  | X |
| ElectricSystem/HeadlightsLED | P308 | boolean | [-] |  |  | X |
| PneumaticSystem/SizeOfAirSupply | P309 | string | [-] | Valores admitidos: «Small», «Medium Supply 1-stage», «Medium Supply 2-stage», «Large Supply 1-stage», «Large Supply 2-stage», «not applicable» Para a transmissão do compressor *eletricamente*, deve ser indicado «not applicable». Para VEE, não é necessário introduzir dados. | X |  |
| PneumaticSystem/CompressorDrive | P310 | string | [-] | Valores admitidos: «mechanically», «electrically» Para VEE, o único valor admitido é «electrically». | X |  |
| PneumaticSystem/Clutch | P311 | string | [-] | Valores admitidos: «none», «visco», «mechanically» Para VEE, não é necessário introduzir dados. | X |  |
| PneumaticSystem/SmartRegenerationSystem | P312 | boolean | [-] |  | X |  |
| PneumaticSystem/SmartCompressionSystem | P313 | boolean | [-] | Para VEE ou VHE com uma configuração do grupo motopropulsor «S» ou «S-IEPC» de acordo com o ponto 10.1.1, não é necessário introduzir dados. | X |  |
| PneumaticSystem/Ratio Compressor ToEngine | P314 | double, 3 | [-] | Para a transmissão do compressor *eletricamente*, deve ser indicado «0.000». Para VEE, não é necessário introduzir dados. | X |  |
| PneumaticSystem/Air suspension control | P315 | string | [-] | Valores admitidos: «mechanically», «electronically» | X |  |
| PneumaticSystem/SCRReagentDosing | P316 | boolean | [-] |  | X |  |
| HVAC/SystemConfiguration | P317 | int | [-] | Valores admitidos: «0» a «10» No caso de um sistema AVAC incompleto, deve ser indicado «0». «0» não é aplicável a veículos completos ou completados. |  | X |
| HVAC/ HeatPumpTypeDriverCompartmentCooling | P318 | string | [-] | Valores admitidos: «none», «not applicable», «R-744», «non R-744 2-stage», «non R-744 3-stage», «non R-744 4-stage», «non R-744 continuous» «não aplicável» deve ser declarado para as configurações 6 e 10 do sistema de AVAC devido à alimentação a partir da bomba de calor de passageiros. |  | X |
| HVAC/ HeatPumpTypeDriverCompartmentHeating | P319 | string | [-] | Valores admitidos: «none», «not applicable», «R-744», «non R-744 2-stage», «non R-744 3-stage», «non R-744 4-stage», «non R-744 continuous» «não aplicável» deve ser declarado para as configurações 6 e 10 do sistema de AVAC devido à alimentação a partir da bomba de calor de passageiros. |  | X |
| HVAC/ HeatPumpTypePassengerCompartmentCooling | P320 | string | [-] | Valores admitidos: «none», «R-744», «non R-744 2-stage», «non R-744 3-stage», non R-744 4-stage», «non R-744 continuous» No caso de bombas de calor múltiplas com diferentes tecnologias para arrefecer o compartimento dos passageiros, deve ser declarada a tecnologia dominante (p. ex., de acordo com a potência disponível ou a utilização preferida em funcionamento). |  | X |
| HVAC/ HeatPumpTypePassengerCompartmentHeating | P321 | string | [-] | Valores admitidos: «none», «R-744», «non R-744 2-stage», «non R-744 3-stage», non R-744 4-stage», «non R-744 continuous» No caso de bombas de calor múltiplas com diferentes tecnologias para arrefecer o compartimento dos passageiros, deve ser declarada a tecnologia dominante (p. ex., de acordo com a potência disponível ou a utilização preferida em funcionamento). |  | X |
| HVAC/AuxiliaryHeaterPower | P322 | integer | [W] | Introduzir «0» se não estiver instalado nenhum aquecedor auxiliar. |  | X |
| HVAC/Double glazing | P323 | boolean | [-] |  |  | X |
| HVAC/AdjustableCoolantThermostat | P324 | boolean | [-] |  | X |  |
| HVAC/AdjustableAuxiliaryHeater | P325 | boolean | [-] |  |  | X |
| HVAC/EngineWasteGasHeatExchanger | P326 | boolean | [-] | Para VEE, não é necessário introduzir dados. | X |  |
| HVAC/SeparateAirDistributionDucts | P327 | boolean | [-] |  |  | X |
| HVAC/WaterElectricHeater | P328 | boolean | [-] | Introduzir dados apenas para VHE e VEE |  | X |
| HVAC/AirElectricHeater | P329 | boolean | [-] | Introduzir dados apenas para VHE e VEE |  | X |
| HVAC/OtherHeating Technology | P330 | boolean | [-] | Introduzir dados apenas para VHE e VEE |  | X |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência | Camiões pesados | Camiões médios | Autocarros pesados (veículo primário) | Autocarros pesados (veículo completo ou completado) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Velocidade engrenada | P196 | integer | [-] | Apenas têm de ser especificados números de velocidades nos casos em que são aplicáveis os limites do binário do motor relativos ao veículo em conformidade com o ponto 6 | X | X | X |  |
| MaxTorque | P197 | integer | [Nm] |  | X | X | X |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência | Camiões pesados | Camiões médios | Autocarros pesados (veículo primário) | Autocarros pesados (veículo completo e completado) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Manufacturer | P235 | token | [-] |  | X | X | X | X |
| ManufacturerAddress | P252 | token | [-] |  | X | X | X | X |
| Model_CommercialName | P236 | token | [-] |  | X | X | X | X |
| VIN | P238 | token | [-] |  | X | X | X | X |
| Date | P239 | dateTime | [-] | Data e hora de criação dos dados e informações de entrada | X | X | X | X |
| LegislativeCategory | P251 | string | [-] | Valores admitidos: «N2», «N3», «M3» | X | X | X | X |
| ChassisConfiguration | P036 | string | [-] | Valores admitidos: «Rigid Lorry», «Tractor», «Van», «Bus» | X | X | X |  |
| AxleConfiguration | P037 | string | [-] | Valores admitidos: «4 × 2», «4 × 2F», «6 × 2», «6 × 4», «8 × 2», «8 × 4» em que «4 × 2F» se refere a veículos 4 × 2 com um eixo motor dianteiro | X | X | X |  |
| Articulated | P281 | boolean |  | Em conformidade com a definição estabelecida no anexo I do presente regulamento. |  |  | X |  |
| CorrectedActualMass | P038 | int | [kg] | De acordo com a «massa efetiva do veículo corrigida» conforme especificada no ponto 2, subponto 4 | X | X |  | X |
| TechnicalPermissibleMaximumLadenMass | P041 | int | [kg] | Em conformidade com o artigo 2.º, ponto 7, do Regulamento (UE) n.º 1230/2012 | X | X | X | X |
| ZeroEmissionVehicle | P269 | boolean | [-] | Conforme definido no artigo 3.º, ponto 15. | X | X | X |  |
| Sleepercab | P276 | boolean | [-] |  | X |  |  |  |
| ClassBus | P282 | string | [-] | Valores admitidos: «I», «I+II», «A», «II», «II+III», «III», «B» em conformidade com o ponto 2 do Regulamento n.º 107 da ONU |  |  |  | X |
| NumberPassengersSeatsLowerDeck | P283 | int | [-] | Número de assentos para passageiros — excluindo os assentos do condutor e da tripulação. No caso de um veículo de dois andares, este parâmetro deve ser utilizado para declarar os assentos para passageiros do andar inferior. No caso de um veículo de um andar, este parâmetro deve ser utilizado para declarar o número total de assentos para passageiros. |  |  |  | X |
| NumberPassengersStandingLowerDeck | P354 | int | [-] | Número de passageiros de pé registados No caso de um veículo de dois andares, este parâmetro deve ser utilizado para declarar os passageiros de pé registados do andar inferior. No caso de um veículo de um andar, este parâmetro deve ser utilizado para declarar o número total de passageiros de pé registados. |  |  |  | X |
| NumberPassengersSeatsUpperDeck | P284 | int | [-] | Número de assentos para passageiros — excluindo os assentos do condutor e da tripulação do andar superior num veículo de dois andares. Para os veículos de um andar, deve ser fornecido «0» como entrada. |  |  |  | X |
| NumberPassengersStandingUpperDeck | P355 | int | [-] | Número de passageiros de pé registados do andar superior num veículo de dois andares. Para os veículos de um andar, deve ser fornecido «0» como entrada. |  |  |  | X |
| BodyworkCode | P285 | int | [-] | Valores admitidos: «CA», «CB», «CC», «CD», «CE», «CF», «CG», «CH», «CI», «CJ» em conformidade com o anexo I, parte C, ponto 3, do Regulamento (UE) 2018/585 |  |  |  | X |
| LowEntry | P286 | boolean | [-] | «Entrada baixa» em conformidade com o anexo I, ponto 1.2.2.3 |  |  |  | X |
| HeightIntegratedBody | P287 | int | [mm] | Em conformidade com o ponto 2, subponto 5 |  |  |  | X |
| SumNetPower | P331 | int | [W] | Soma máxima possível da potência de propulsão positiva de todos os conversores de energia ligados ao sistema de tração do veículo ou às rodas | X | X | X |  |
| Technology | P332 | string | [-] | Em conformidade com o quadro 1 do apêndice 1. Valores admitidos: «Dual-fuel vehicle Article 9 exempted», «In-motion charging Article 9 exempted», «Multiple powertrains Article 9 exempted», «FCV Article 9 exempted», «H2 ICE Article 9 exempted», «HEV Article 9 exempted», «PEV Article 9 exempted», «HV Article 9 exempted» | X | X | X |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência | Camiões pesados | Camiões médios | Autocarros pesados (veículo primário) | Autocarros pesados (veículo completo e completado) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EngineStopStart | P271 | boolean | [-] | Em conformidade com o ponto 8.1.1 Só devem ser introduzidos dados para veículos MCI puros e VHE. | X | X | X | X |
| EcoRollWithoutEngineStop | P272 | boolean | [-] | Em conformidade com o ponto 8.1.2 Só devem ser introduzidos dados para veículos MCI puros. | X | X | X | X |
| EcoRollWithEngineStop | P273 | boolean | [-] | Em conformidade com o ponto 8.1.3 Só devem ser introduzidos dados para veículos MCI puros. | X | X | X | X |
| PredictiveCruiseControl | P274 | string | [-] | Em conformidade com o ponto 8.1.4, valores admitidos: «1,2», «1,2,3» | X | X | X | X |
| APTEcoRollReleaseLockupClutch | P333 | boolean | [-] | Relevante apenas no caso de transmissões APT-S e APT-P em combinação com qualquer função de «eco-rol». Definir como «true» (verdadeiro) se a funcionalidade 2, tal como definida no ponto 8.1.2, for o modo de «eco-rol» predominante. Só devem ser introduzidos dados para veículos MCI puros. | X | X | X | X |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência | Camiões pesados | Camiões médios | Autocarros pesados (veículo primário) | Autocarros pesados (veículo completo ou completado) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ArchitectureID | P400 | string | [-] | Em conformidade com o ponto 10.1.3, são admitidos os seguintes valores: «E2», «E3», «E4», «E-IEPC», «P1», «P2», «P2.5», «P3», «P4», «S2», «S3», «S4», «S-IEPC» | X | X | X |  |
| OvcHev | P401 | boolean | [-] | Em conformidade com o ponto 2, subponto 31 | X | X | X |  |
| MaxChargingPower | P402 | Integer | [W] | A potência máxima de carga permitida pelo veículo para o carregamento do exterior deve ser declarada como dado de entrada da ferramenta de simulação. Relevante apenas quando o parâmetro «OvcHev» for definido como «true» (verdadeiro). | X | X | X |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| PowertrainPosition | P403 | string | [-] | Posição da ME no grupo motopropulsor do veículo em conformidade com os pontos 10.1.2 e 10.1.3. Valores admitidos: «1», «2», «2.5», «3», «4», «GEN». Só é permitida uma posição de ME por grupo motopropulsor, exceto para a arquitetura «S». A arquitetura «S» exige a posição de ME «GEN» e, adicionalmente, que uma outra posição de ME seja «2», «3» ou «4». A posição «1» não é admitida para arquiteturas «S» e «E» A posição «GEN» é apenas admitida para a arquitetura «S» |
| Count | P404 | integer | [-] | Número de máquinas elétricas idênticas na posição de ME especificada. No caso de o parâmetro «PowertrainPosition» ser «4», a contagem deve ser composta por múltiplos de 2(p. ex., 2, 4, 6). |
| CertificationNumberEM | P405 | token | [-] |  |
| CertificationNumberADC | P406 | token | [-] | Entrada facultativa no caso de uma relação de transmissão única adicional (componente adicional da transmissão) entre o veio da ME e o ponto de ligação ao grupo motopropulsor do veículo, em conformidade com o ponto 10.1.2. Não é permitido se o parâmetro «IHPCType» for definido como «IHPC Type 1». |
| P2.5GearRatios | P407 | double, 3 | [-] | Aplicável apenas no caso de o parâmetro «PowertrainPosition» ser fixado em «P2.5» Declarado para cada relação de transmissão para a marcha à frente. Valor declarado para a relação de transmissão definido por «nGBX_in / nEM» no caso de ME sem componente adicional da transmissão ou «nGBX_in / nADC» no caso de ME com componente adicional da transmissão. nGBX_in = velocidade de rotação no veio de entrada da transmissão nEM = velocidade de rotação no veio de saída da ME nADC = velocidade de rotação no veio de saída do componente adicional da transmissão |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| OutputShaftSpeed | P408 | double, 2 | [1/min] | As mesmas entradas para a velocidade de rotação a declarar em «CertificationNumberEM» para o parâmetro «P468» constante do anexo X-B, apêndice 15. |
| MaxTorque | P409 | double, 2 | [Nm] | Binário máximo da ME (referente ao veio de saída) como função dos pontos de velocidade de rotação declarados no parâmetro «P469» constante do anexo X-B, apêndice 15. Cada valor do binário máximo declarado deve ser inferior a 0,9 vezes o valor original à respetiva velocidade de rotação ou corresponder exatamente ao valor original à respetiva velocidade de rotação. Os valores do binário máximo declarado não podem ser inferiores a zero. Se o parâmetro «Count» (P404) for superior a um, o binário máximo deve ser declarado para uma única ME (tal como está presente no ensaio de componente para a ME em «CertificationNumberEM»). |
| MinTorque | P410 | double, 2 | [Nm] | Binário mínimo da ME (referente ao veio de saída) como função dos pontos de velocidade de rotação declarados no parâmetro «P470» constante do anexo X-B, apêndice 15. Cada valor do binário mínimo declarado deve ser superior a 0,9 vezes o valor original à respetiva velocidade de rotação ou corresponder exatamente ao valor original à respetiva velocidade de rotação. Os valores do binário mínimo declarado não podem ser superiores a zero. Se o parâmetro «Count» (P404) for superior a um, o binário mínimo deve ser declarado para uma única ME (tal como está presente no ensaio de componente para a ME em «CertificationNumberEM»). |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| StringID | P411 | integer | [-] | A disposição dos subsistemas representativos de bateria em conformidade com o anexo X-B a nível do veículo é declarada atribuindo a cada subsistema de bateria uma cadeia (*string*) específica definida por este parâmetro. Todas as cadeias específicas estão ligadas em paralelo, todos os subsistemas de bateria localizados numa cadeia paralela específica estão ligados em série. Valores admitidos: «1», «2», «3»,... |
| CertificationNumberREESS | P412 | token | [-] |  |
| SOCmin | P413 | integer | [%] | Introdução facultativa. Relevante apenas no caso de tipo de SRAEE «bateria». Parâmetro apenas eficaz na ferramenta de simulação quando o valor introduzido é superior ao valor genérico, tal como documentado no manual do utilizador. |
| SOCmax | P414 | integer | [%] | Introdução facultativa. Relevante apenas no caso de tipo de SRAEE «bateria». Parâmetro apenas eficaz na ferramenta de simulação quando o valor introduzido é inferior ao valor genérico, tal como documentado no manual do utilizador. |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| RotationalSpeed | P415 | double, 2 | [1/min] | Referente à velocidade do veio de entrada da transmissão |
| BoostingTorque | P416 | double, 2 | [Nm] | De acordo com o ponto 10.2 |
