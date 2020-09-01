### 3. Conjunto de parâmetros de entrada

| Parameter name | Parameter ID | Type | Unit | Descrição/Referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P235 | token | [-] |  |
| ManufacturerAddress | P252 | token | [-] |  |
| Model | P236 | token | [-] |  |
| VIN | P238 | token | [-] |  |
| Date | P239 | dateTime | [-] | Data e hora de criação do valor da dispersão do componente |
| LegislativeClass | P251 | string | [-] | Valores admitidos: «N2», «N3» |
| VehicleCategory | P036 | string | [-] | Valores admitidos: «Rigid Lorry», «Tractor» |
| AxleConfiguration | P037 | string | [-] | Valores admitidos: «4 × 2», «6 × 2», «6 × 4», «8 × 4» |
| CurbMassChassis | P038 | int | [kg] |  |
| GrossVehicleMass | P041 | int | [kg] |  |
| IdlingSpeed | P198 | int | [1/min] |  |
| RetarderType | P052 | string | [-] | Valores admitidos: «None», «Losses included in Gearbox», «Engine Retarder», «Transmission Input Retarder», «Transmission Output Retarder» |
| RetarderRatio | P053 | double, 3 | [-] |  |
| AngledriveType | P180 | string | [-] | Valores admitidos: «None», «Losses included in Gearbox», «Separate Angledrive» |
| PTOShaftsGearWheels [(^1^)](http://publications.europa.eu/resource/cellar/6dd4bd95-fcda-11ea-b44f-01aa75ed71a1.0019.02/DOC_1#E0007) | P247 | string | [-] | Valores admitidos: «none», «only the drive shaft of the PTO», «drive shaft and/or up to 2 gear wheels», «drive shaft and/or more than 2 gear wheels», «only one engaged gearwheel above oil level» |
| PTOOtherElements [(^1^)](http://publications.europa.eu/resource/cellar/6dd4bd95-fcda-11ea-b44f-01aa75ed71a1.0019.02/DOC_1#E0007) | P248 | string | [-] | Valores admitidos: «none», «shift claw, synchronizer, sliding gearwheel», «multi-disc clutch», «multi-disc clutch, oil pump» |
| CertificationNumberEngine | P261 | token | [-] |  |
| CertificationNumberGearbox | P262 | token | [-] |  |
| CertificationNumberTorqueconverter | P263 | token | [-] |  |
| CertificationNumberAxlegear | P264 | token | [-] |  |
| CertificationNumberAngledrive | P265 | token | [-] |  |
| CertificationNumberRetarder | P266 | token | [-] |  |
| CertificationNumberTyre | P267 | token | [-] |  |
| CertificationNumberAirdrag | P268 | token | [-] |  |
| ZeroEmissionVehicle | P269 | boolean | [-] |  |
| VocationalVehicle | P270 | boolean | [-] |  |
| NgTankSystem | P275 | string | [-] | Valores admitidos: «Compressed», «Liquefied» Apenas relevante para veículos com motores de combustível de tipo «NG PI» (P193) |
| Sleeper cab | P276 | boolean | [-] |  |
| (^1^)No caso de várias tomadas de força («power take off», PTO) instalados na transmissão, apenas deve ser declarado o componente com as perdas mais elevadas de acordo com o ponto 3.6 do anexo IX, para a combinação dos critérios «PTOShaftsGearWheels» e «PTOShaftsOtherElements». |  |  |  |  |

| Parameter name | Parameter ID | Type | Unit | Descrição/referência |
| --- | --- | --- | --- | --- |
| TwinTyres | P045 | booleano | [-] |  |
| AxleType | P154 | string | [-] | Valores admitidos: «VehicleNonDriven», «VehicleDriven» |
| Steered | P195 | booleano |  |  |

| Parameter name | Parameter ID | Type | Unit | Descrição/referência |
| --- | --- | --- | --- | --- |
| Fan/Technology | P181 | string | [-] | Valores admitidos: «Crankshaft mounted - Electronically controlled visco clutch», «Crankshaft mounted - Bimetallic controlled visco clutch», «Crankshaft mounted - Discrete step clutch», «Crankshaft mounted - On/off clutch», «Belt driven or driven via transm. - Electronically controlled visco clutch», «Belt driven or driven via transm. - Bimetallic controlled visco clutch», «Belt driven or driven via transm. - Discrete step clutch», «Belt driven or driven via transm. - On/off clutch», «Hydraulic driven - Variable displacement pump», «Hydraulic driven - Constant displacement pump», «Electrically driven - Electronically controlled» |
| SteeringPump/Technology | P182 | string | [-] | Valores admitidos: «Fixed displacement», «Fixed displacement with elec. control», «Dual displacement», «Variable displacement mech. controlled», «Variable displacement elec. controlled», «Electric» **Entrada separada para cada eixo de rodas de direção exigido** |
| ElectricSystem/Technology | P183 | string | [-] | Valores admitidos: «Standard technology», «Standard technology - LED headlights, all» |
| PneumaticSystem/Technology | P184 | string | [-] | Valores admitidos: «Small», «Small + ESS», «Small + visco clutch», «Small + mech. clutch», «Small + ESS + AMS», «Small + visco clutch + AMS», «Small + mech. clutch + AMS», «Medium Supply 1-stage», «Medium Supply 1-stage + ESS», «Medium Supply 1-stage + visco clutch», «Medium Supply 1-stage + mech. clutch», «Medium Supply 1-stage + ESS + AMS», «Medium Supply 1-stage + visco clutch + AMS», «Medium Supply 1-stage + mech. clutch + AMS», «Medium Supply 2-stage», «Medium Supply 2-stage + ESS», «Medium Supply 2-stage + visco clutch», «Medium Supply 2-stage + mech. clutch», «Medium Supply 2-stage + ESS + AMS», «Medium Supply 2-stage + visco clutch + AMS», «Medium Supply 2-stage + mech. clutch + AMS», «Large Supply», «Large Supply + ESS», «Large Supply + visco clutch», «Large Supply + mech. clutch», «Large Supply + ESS + AMS», «Large Supply + visco clutch + AMS», «Large Supply + mech. clutch + AMS»; «Vacuum pump» |
| [▼M1](http://publications.europa.eu/resource/celex/32019R0318) |  |  |  |  |
| HVAC/Technology | P185 | string | [-] | Valores admitidos: «None», «Default» |
| [▼B](http://publications.europa.eu/resource/celex/32017R2400) |  |  |  |  |

| Parameter name | Parameter ID | Type | Unit | Descrição/referência |
| --- | --- | --- | --- | --- |
| Gear | P196 | número inteiro | [-] | apenas têm de ser especificadas números de velocidades nos casos em que são aplicáveis os limites do binário do motor relativos ao veículo em conformidade com o ponto 6 |
| MaxTorque | P197 | número inteiro | [Nm] |  |

| Parameter name | Parameter ID | Type | Unit | Descrição/Referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P235 | token | [-] |  |
| ManufacturerAddress | P252 | token | [-] |  |
| Model | P236 | token | [-] |  |
| VIN | P238 | token | [-] |  |
| Date | P239 | dateTime | [-] | Data e hora de criação do valor da dispersão do componente |
| LegislativeClass | P251 | string | [-] | Valores admitidos: «N2», «N3» |
| VehicleCategory | P036 | string | [-] | Valores admitidos: «Rigid Lorry», «Tractor» |
| CurbMassChassis | P038 | int | [kg] |  |
| GrossVehicleMass | P041 | int | [kg] |  |
| MaxNetPower1 | P277 | int | [W] | Se He-HDV = Y: valor mais elevado da potência útil máxima de todos os conversores de energia ligados à transmissão ou às rodas do veículo |
| MaxNetPower2 | P278 | int | [W] | Se He-HDV = Y: segundo valor mais elevado da potência útil máxima de todos os conversores de energia ligados à transmissão ou às rodas do veículo |
| ZE-HDV | P269 | boolean | [-] |  |
| He-HDV | P279 | boolean | [-] |  |
| DualFuelVehicle | P280 | boolean | [-] |  |

| Parameter name | Parameter ID | Type | Unit | Descrição/Referência |
| --- | --- | --- | --- | --- |
| EngineStopStart | P271 | boolean | [-] | Em conformidade com o ponto 8.1.1 |
| EcoRollWithoutEngineStop | P272 | boolean | [-] | Em conformidade com o ponto 8.1.2 |
| EcoRollWithEngineStop | P273 | boolean | [-] | Em conformidade com o ponto 8.1.3 |
| PredictiveCruiseControl | P274 | string | [-] | Em conformidade com o ponto 8.1.4, valores admitidos: «1,2», «1,2,3» |
