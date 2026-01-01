#### Conjunto de parâmetros de entrada para o sistema de condensador

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P532 | token | [-] |  |
| Model | P533 | token | [-] |  |
| CertificationNumber | P534 | token | [-] |  |
| Date | P535 | dateTime | [-] | Data e hora de criação do valor da dispersão do componente |
| AppVersion | P536 | token | [-] | Entrada específica do fabricante relativamente às ferramentas utilizadas para a avaliação e o tratamento dos dados dos componentes medidos |
| CertificationMethod | P538 | string | [-] | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Valores admitidos: «Measured», «Standard values».**◄** |
| Capacidade elétrica | P539 | double, 2 | [F] |  |
| InternalResistance | P540 | double, 2 | [Ohm] [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) [mOhm] **◄** |  |
| MinVoltage | P541 | double, 2 | [V] |  |
| MaxVoltage | P542 | double, 2 | [V] |  |
| MaxChargingCurrent | P543 | double, 2 | [A] |  |
| MaxDischargingCurrent | P544 | double, 2 | [A] |  |
| TestingTemperature | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) P537**◄** | integer | [°C] | Determinado em conformidade com o pontos 6.1.3 do presente anexo. Se o parâmetro «CertificationMethod» (método de certificação) for «Standard values» (valores normalizados), não é necessário fornecer dados. |
