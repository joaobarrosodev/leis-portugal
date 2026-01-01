#### Conjunto de parâmetros de entrada para o sistema de máquina elétrica

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P450 | token | [-] |  |
| Model | P451 | token | [-] |  |
| CertificationNumber | P452 | token | [-] |  |
| Date | P453 | dateTime | [-] | Data e hora de criação do valor da dispersão do componente |
| AppVersion | P454 | token | [-] | Entrada específica do fabricante relativamente às ferramentas utilizadas para a avaliação e o tratamento dos dados dos componentes medidos |
| ElectricMachineType | P455 | string | [-] | Determinado de acordo com o ponto 2, subponto 21, do presente anexo. Valores admitidos: «ASM», «ESM», «PSM», «RM» |
| CertificationMethod | P456 | string | [-] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Valores admitidos: «Measured», «Standard values»**◄** |
| R85RatedPower | P457 | integer | [W] | Determinado em conformidade com o anexo 2, ponto 1.9, do Regulamento n.º 85 da ONU, Rev. 1. |
| RotationalInertia | P458 | double, 2 | [kgm^2^] | Determinado de acordo com o apêndice 8, ponto 8, do presente anexo. |
| DcDcConverterIncluded | P465 | boolean | [-] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Definir como «true» (verdadeiro) se o conversor CC/CC fizer parte do sistema de máquina elétrica em conformidade com o ponto 4.1 do presente anexo. Se o parâmetro «CertificationMethod» for «Standard values», o parâmetro deve ser sempre definido como «true»**◄** |
| IHPCType | P466 | string | [-] | Valores admitidos: «None», «IHPC Type 1» |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| VoltageLevel | P467 | integer | [V] | Se o parâmetro «CertificationMethod» (método de certificação) for «Standard values» (valores normalizados), não é necessário fornecer dados. |
| ContinuousTorque | P459 | double, 2 | [Nm] |  |
| TestSpeedContinuousTorque | P460 | double, 2 | [1/min] |  |
| OverloadTorque | P461 | double, 2 | [Nm] |  |
| TestSpeedOverloadTorque | P462 | double, 2 | [1/min] |  |
| OverloadDuration | P463 | double, 2 | [s] |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| OutputShaftSpeed | P468 | double, 2 | [1/min] |  |
| MaxTorque | P469 | double, 2 | [Nm] |  |
| MinTorque | P470 | double, 2 | [Nm] |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| OutputShaftSpeed | P471 | double, 2 | [1/min] |  |
| DragTorque | P472 | double, 2 | [Nm] |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| OutputShaftSpeed | P473 | double, 2 | [1/min] |  |
| Binário | P474 | double, 2 | [Nm] |  |
| ElectricPower | P475 | double, 2 | [W] |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| CoolantTempInlet | P476 | integer | [°C] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Determinado em conformidade com os pontos 4.1.5.1 e 4.3.6 do presente anexo. A entrada deve ser especificada como valor médio em ambos os níveis de tensão. **◄** |
| CoolingPower | P477 | integer | [W] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Determinado em conformidade com os pontos 4.1.5.1 e 4.3.6 do presente anexo. A entrada deve ser especificada como valor médio em ambos os níveis de tensão. **◄** |
