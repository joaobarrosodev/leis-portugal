#### Conjunto de parâmetros de entrada

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P200 | token | [-] |  |
| Model | P201 | token | [-] |  |
| CertificationNumber | P202 | token | [-] |  |
| Date | P203 | dateTime | [-] | Data e hora de criação do valor da dispersão do componente |
| AppVersion | P204 | token | [-] | Número da versão da ferramenta de pré-tratamento do motor |
| Displacement | P061 | int | [cm^3^] |  |
| IdlingSpeed | P063 | int | [1/min] |  |
| RatedSpeed | P249 | int | [1/min] |  |
| RatedPower | P250 | int | [W] |  |
| MaxEngineTorque | P259 | int | [Nm] |  |
| WHRTypeMechanicalOutputICE | P335 | boolean | [-] |  |
| WHRTypeMechanicalOutputDrivetrain | P336 | boolean | [-] |  |
| WHRTypeElectricalOutput | P337 | boolean | [-] |  |
| WHRElectricalCFUrban | P338 | double, 4 | [-] | Exigido se «WHRTypeElectricalOutput» = verdadeiro |
| WHRElectricalCFRural | P339 | double, 4 | [-] | Exigido se «WHRTypeElectricalOutput» = verdadeiro |
| WHRElectricalCFMotorway | P340 | double, 4 | [-] | Exigido se «WHRTypeElectricalOutput» = verdadeiro |
| WHRElectricalBFColdHot | P341 | double, 4 | [-] | Exigido se «WHRTypeElectricalOutput» = verdadeiro |
| WHRElectricalCFRegPer | P342 | double, 4 | [-] | Exigido se «WHRTypeElectricalOutput» = verdadeiro |
| WHRMechanicalCFUrban | P343 | double, 4 | [-] | Exigido se «WHRTypeMechanicalOutputDrivetrain» = verdadeiro |
| WHRMechanicalCFRural | P344 | double, 4 | [-] | Exigido se «WHRTypeMechanicalOutputDrivetrain» = verdadeiro |
| WHRMechanicalCFMotorway | P345 | double, 4 | [-] | Exigido se «WHRTypeMechanicalOutputDrivetrain» = verdadeiro |
| WHRMechanicalBFColdHot | P346 | double, 4 | [-] | Exigido se «WHRTypeMechanicalOutputDrivetrain» = verdadeiro |
| WHRMechanicalCFRegPer | P347 | double, 4 | [-] | Exigido se «WHRTypeMechanicalOutputDrivetrain» = verdadeiro |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| WHTCUrban | P109 | double, 4 | [-] |  |
| WHTCRural | P110 | double, 4 | [-] |  |
| WHTCMotorway | P111 | double, 4 | [-] |  |
| BFColdHot | P159 | double, 4 | [-] |  |
| CFRegPer | P192 | double, 4 | [-] |  |
| CFNCV | P260 | double, 4 | [-] |  |
| [▼M4](http://publications.europa.eu/resource/celex/32025R0258) |  |  |  |  |
| FuelType | P193 | string | [-] | Valores admitidos: «Diesel CI», «Ethanol CI», «Petrol PI», «Ethanol PI», «LPG PI», «NG PI», «NG CI», «H2 CI», «H2 PI», «Diesel B100 CI»; |

| Parameter name | Parameter ID | Type | Unit | Descrição/referência |
| --- | --- | --- | --- | --- |
| EngineSpeed | P068 | double, 2 | [1/min] |  |
| MaxTorque | P069 | double, 2 | [Nm] |  |
| DragTorque | P070 | double, 2 | [Nm] |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| EngineSpeed | P072 | double, 2 | [1/min] |  |
| Torque | P073 | double, 2 | [Nm] |  |
| FuelConsumption | P074 | double, 2 | [g/h] |  |
| WHRElectricPower | P348 | int | [W] | Exigido se «WHRTypeElectricalOutput» = verdadeiro |
| WHRMechanicalPower | P349 | int | [W] | Exigido se «WHRTypeMechanicalOutputDrivetrain» = verdadeiro |
