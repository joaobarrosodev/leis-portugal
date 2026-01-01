#### Conjunto de parâmetros de entrada para IEPC

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P478 | token | [-] |  |
| Model | P479 | token | [-] |  |
| CertificationNumber | P480 | token | [-] |  |
| Date | P481 | dateTime | [-] | Data e hora de criação do valor da dispersão do componente |
| AppVersion | P482 | token | [-] | Entrada específica do fabricante relativamente às ferramentas utilizadas para a avaliação e o tratamento dos dados dos componentes medidos |
| ElectricMachineType | P483 | string | [-] | Determinado de acordo com o ponto 2, subponto 21, do presente anexo. Valores admitidos: «ASM», «ESM», «PSM», «RM» |
| CertificationMethod | P484 | string | [-] | Valores admitidos: «Measured for complete component», «Measured for EM and standard values for other components», «Standard values for all components» |
| R85RatedPower | P485 | integer | [W] | Determinado em conformidade com o anexo 2, ponto 1.9, do Regulamento n.º 85 da ONU. |
| RotationalInertia | P486 | double, 2 | [kgm^2^] | Determinado de acordo com o apêndice 8, ponto 8, do presente anexo. |
| DifferentialIncluded | P493 | boolean | [-] | Definir como «true» (verdadeiro) no caso de um diferencial fazer parte do IEPC |
| DesignTypeWheelMotor | P494 | boolean | [-] | Definir como «true» no caso de um motor de roda com tipo de conceção IEPC |
| NrOf DesignTypeWheelMotorMeasured | P495 | integer | [-] | Entrada relevante apenas no caso de um motor de roda com tipo de conceção IEPC, em conformidade com o ponto 4.1.1.2 do presente anexo. Valores admitidos: «1», «2» |
| [▼M4](http://publications.europa.eu/resource/celex/32025R0258) |  |  |  |  |
| DisengagementClutch | P565 | boolean | [-] | Se o IEPC estiver equipado com uma funcionalidade que, de forma ativa, em determinadas condições de funcionamento, permita desligar mecanicamente todas as ME no interior do componente do resto do grupo motopropulsor do veículo em direção às rodas, esta entrada deve ser definida como «true». A localização exata da desconexão pode também ser a jusante dos veios de saída das ME e incluir o desengate de algumas das partes de engrenagem do IEPC. |
| [▼M3](http://publications.europa.eu/resource/celex/32022R1379) |  |  |  |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| GearNumber | P496 | integer | [-] |  |
| Ratio | P497 | double, 3 | [-] | Relação entre a velocidade do rotor da máquina elétrica e a velocidade do veio de saída IEPC |
| MaxOutputShaftTorque | P498 | integer | [Nm] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Facultativo. No caso de um motor de roda com tipo de conceção IEPC, o valor declarado para o binário máximo no veio de saída do componente deve corresponder à configuração medida em conformidade com o ponto 4.1.1.2 do presente anexo (ou seja, se dois desses componentes tiverem sido medidos, o valor declarado deve ser duas vezes mais elevado do que se fosse medido um único componente). **◄** |
| MaxOutputShaftSpeed | P499 | integer | [1/min] | Facultativo |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| VoltageLevel | P500 | integer | [V] | Se o parâmetro «CertificationMethod» (método de certificação) for «Standard values for all components» (valores normalizados para todos os componentes), não é necessário fornecer dados. |
| ContinuousTorque | P487 | double, 2 | [Nm] |  |
| TestSpeedContinuousTorque | P488 | double, 2 | [1/min] |  |
| OverloadTorque | P489 | double, 2 | [Nm] |  |
| TestSpeedOverloadTorque | P490 | double, 2 | [1/min] |  |
| OverloadDuration | P491 | double, 2 | [s] |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| OutputShaftSpeed | P501 | double, 2 | [1/min] |  |
| MaxTorque | P502 | double, 2 | [Nm] |  |
| MinTorque | P503 | double, 2 | [Nm] |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| OutputShaftSpeed | P504 | double, 2 | [1/min] |  |
| DragTorque | P505 | double, 2 | [Nm] |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| OutputShaftSpeed | P506 | double, 2 | [1/min] |  |
| Torque | P507 | double, 2 | [Nm] |  |
| ElectricPower | P508 | double, 2 | [W] |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| CoolantTempInlet | P509 | integer | [°C] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Determinado em conformidade com os pontos 4.1.5.1 e 4.3.6 do presente anexo. A entrada deve ser especificada como valor médio em ambos os níveis de tensão. **◄** |
| CoolingPower | P510 | integer | [W] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Determinado em conformidade com os pontos 4.1.5.1 e 4.3.6 do presente anexo. A entrada deve ser especificada como valor médio em ambos os níveis de tensão. **◄** |
