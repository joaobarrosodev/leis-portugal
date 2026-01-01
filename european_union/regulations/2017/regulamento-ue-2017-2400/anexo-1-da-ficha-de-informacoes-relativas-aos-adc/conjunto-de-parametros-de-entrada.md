#### Conjunto de parâmetros de entrada

| Parameter name | Parameter ID | Type | Unit | Descrição/Referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P205 | token | [-] |  |
| Model | P206 | token | [-] |  |
| CertificationNumber | P207 | token | [-] |  |
| Date | P208 | dateTime | [-] | Data e hora de criação do valor da dispersão do componente |
| AppVersion | P209 | token | [-] |  |
| TransmissionType | P076 | string | [-] | [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Valores admitidos [(^1^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0042): «SMT», «AMT», «APT-S», «APT-P», «APT-N», «IHPC Type 1»**◄** |
| MainCertificationMethod | P254 | string | [-] | Valores admitidos: «Option 1», «Option 2», «Option 3», «Standard values» |
| [▼M3](http://publications.europa.eu/resource/celex/32022R1379) |  |  |  |  |
| DifferentialIncluded | P353 | boolean | [-] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Este parâmetro de entrada só é exigido para os veículos com tração dianteira.**◄** |
| AxlegearRatio | P150 | double, 3 | [-] | Facultativo, apenas exigido no caso de «DifferentialIncluded» ser verdadeiro. |
| (^1^) O DCT deve ser declarado como tipo de transmissão AMT. |  |  |  |  |

| Parameter name | Param ID | Type | Unit | Descrição/referência |
| --- | --- | --- | --- | --- |
| GearNumber | P199 | número inteiro | [-] |  |
| Ratio | P078 | double, 3 | [-] | [**►M3**](http://publications.europa.eu/resource/celex/32022R1379) Em caso de transmissão com diferencial incluído, a relação de transmissão só deve ser indicada sem considerar a relação de transmissão do eixo.**◄** |
| MaxTorque | P157 | número inteiro | [Nm] | facultativo |
| MaxSpeed | P194 | número inteiro | [1/min] | facultativo |

| Parameter name | Param ID | Type | Unit | Descrição/referência |
| --- | --- | --- | --- | --- |
| InputSpeed | P096 | double, 2 | [1/min] |  |
| InputTorque | P097 | double, 2 | [Nm] |  |
| TorqueLoss | P098 | double, 2 | [Nm] |  |

| Parameter name | Param ID | Type | Unit | Descrição/referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P210 | token | [-] |  |
| Model | P211 | token | [-] |  |
| [▼M1](http://publications.europa.eu/resource/celex/32019R0318) |  |  |  |  |
| CertificationNumber | P212 | token | [-] |  |
| [▼B](http://publications.europa.eu/resource/celex/32017R2400) |  |  |  |  |
| Date | P213 | dateTime | [-] | Data e hora de criação do valor da dispersão do componente |
| AppVersion | P214 | string | [-] |  |
| CertificationMethod | P257 | string | [-] | Valores autorizados: «Measured», «Standard values» |

| Parameter name | Param ID | Type | Unit | Descrição/referência |
| --- | --- | --- | --- | --- |
| SpeedRatio | P099 | double, 4 | [-] |  |
| TorqueRatio | P100 | double, 4 | [-] |  |
| InputTorqueRef | P101 | double, 2 | [Nm] |  |

| Parameter name | Param ID | Type | Unit | Descrição/referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P220 | token | [-] |  |
| Model | P221 | token | [-] |  |
| [▼M1](http://publications.europa.eu/resource/celex/32019R0318) |  |  |  |  |
| CertificationNumber | P222 | token | [-] |  |
| [▼B](http://publications.europa.eu/resource/celex/32017R2400) |  |  |  |  |
| Date | P223 | dateTime | [-] | Data e hora de criação do valor da dispersão do componente |
| AppVersion | P224 | string | [-] |  |
| Ratio | P176 | double, 3 | [-] |  |
| CertificationMethod | P258 | string | [-] | Valores autorizados: «Option 1», «Option 2», «Option 3», «Standard values» |

| Parameter name | Param ID | Type | Unit | Descrição/referência |
| --- | --- | --- | --- | --- |
| InputSpeed | P173 | double, 2 | [1/min] |  |
| InputTorque | P174 | double, 2 | [Nm] |  |
| TorqueLoss | P175 | double, 2 | [Nm] |  |

| Parameter name | Param ID | Type | Unit | Descrição/referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P225 | token | [-] |  |
| Model | P226 | token | [-] |  |
| [▼M1](http://publications.europa.eu/resource/celex/32019R0318) |  |  |  |  |
| CertificationNumber | P227 | token | [-] |  |
| [▼B](http://publications.europa.eu/resource/celex/32017R2400) |  |  |  |  |
| Date | P228 | dateTime | [-] | Data e hora de criação do valor da dispersão do componente |
| AppVersion | P229 | string | [-] |  |
| CertificationMethod | P255 | string | [-] | Valores autorizados: «Measured», «Standard values» |

| Parameter name | Param ID | Type | Unit | Descrição/referência |
| --- | --- | --- | --- | --- |
| RetarderSpeed | P057 | double, 2 | [1/min] |  |
| TorqueLoss | P058 | double, 2 | [Nm] |  |
