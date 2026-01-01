#### Conjunto de parâmetros de entrada para o sistema de máquina elétrica

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P511 | token | [-] |  |
| Model | P512 | token | [-] |  |
| CertificationNumber | P513 | token | [-] |  |
| Date | P514 | dateTime | [-] | Data e hora de criação do valor da dispersão do componente |
| AppVersion | P515 | token | [-] | Entrada específica do fabricante relativamente às ferramentas utilizadas para a avaliação e o tratamento dos dados dos componentes medidos |
| CertificationMethod | P517 | string | [-] | Valores admitidos: «Measured», «Standard values» |
| BatteryType | P518 | string | [-] | Valores admitidos: «HPBS», «HEBS» |
| RatedCapacity | P519 | double, 2 | [Ah] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Se o parâmetro «CertificationMethod» for «Standard values», esses valores devem ser determinados em conformidade com o ponto 1, alínea b), do apêndice 10**◄** |
| ConnectorsSubsystemsIncluded | P520 | boolean | [-] | Relevante apenas se o subsistema representativo de bateria for ensaiado: definir como «true» (verdadeiro) se o chicote de fios representativo para ligar subsistemas de bateria tiver sido incluído no ensaio. Definir sempre como «true» se o sistema completo de baterias tiver sido ensaiado. |
| JunctionboxIncluded | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) P516**◄** | boolean | [-] | Relevante apenas se o subsistema representativo de bateria for ensaiado: Definir como «true» se tiver sido incluída no ensaio uma caixa de junção representativa com dispositivo de corte e fusíveis. Definir sempre como «true» se o sistema completo de baterias tiver sido ensaiado. |
| TestingTemperature | P521 | integer | [°C] | Determinado em conformidade com o pontos 5.1.4 do presente anexo. Se o parâmetro «CertificationMethod» (método de certificação) for «Standard values» (valores normalizados), não é necessário fornecer dados. |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| SOC | P522 | integer | [%] |  |
| OCV | P523 | double, 2 | [V] |  |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| SOC | P524 | integer | [%] | Se o parâmetro «CertificationMethod» (método de certificação) for «Standard values» (valores normalizados), devem ser fornecidos os mesmos valores de RICC para dois valores de estado de carga diferentes, 0 % e 100 %. |
| DCIR RI2 | P525 | double, 2 | [mOhm] | Se o parâmetro «CertificationMethod» for «Standard values», deve ser fornecido o valor de RICC determinado em conformidade com o ponto 1, alínea d) do apêndice 10. |
| DCIR RI10 | P526 | double, 2 | [mOhm] | Se o parâmetro «CertificationMethod» for «Standard values», deve ser fornecido o valor de RICC determinado em conformidade com o ponto 1, alínea d) do apêndice 10. |
| DCIR RI20 | P527 | double, 2 | [mOhm] | Se o parâmetro «CertificationMethod» for «Standard values», deve ser fornecido o valor de RICC determinado em conformidade com o ponto 1, alínea d) do apêndice 10. |
| DCIR RI120 | P528 | double, 2 | [mOhm] | Facultativo, apenas exigido para as baterias do tipo HEBS. Se o parâmetro «CertificationMethod» for «Standard values», deve ser fornecido o valor de RICC determinado em conformidade com o ponto 1, alínea d) do apêndice 10. |

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| SOC | P529 | integer | [%] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) —**◄** |
| MaxChargingCurrent | P530 | double, 2 | [A] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Se o parâmetro «CertificationMethod» for «Standard values», esses valores devem ser determinados em conformidade com o ponto 1, alínea e), do apêndice 10 e todos os valores devem ter um sinal prévio positivo.**◄** |
| MaxDischargingCurrent | P531 | double, 2 | [A] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Se o parâmetro «CertificationMethod» for «Standard values», esses valores devem ser determinados em conformidade com o ponto 1, alínea e), do apêndice 10 e todos os valores devem ter um sinal prévio positivo.**◄** |
