#### Conjunto de parâmetros de entrada para o sistema de condensador

| Nome do parâmetro | ID do parâmetro | Tipo | Unidade | Descrição/referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P532 | token | [-] |  |
| Model | P533 | token | [-] |  |
| CertificationNumber | P534 | token | [-] |  |
| Date | P535 | dateTime | [-] | Data e hora de criação do valor da dispersão do componente |
| AppVersion | P536 | token | [-] | Entrada específica do fabricante relativamente às ferramentas utilizadas para a avaliação e o tratamento dos dados dos componentes medidos |
| CertificationMethod | P538 | string | [-] | Valores admitidos: «Measurement», «Standard values» |
| Capacidade elétrica | P539 | double, 2 | [F] |  |
| InternalResistance | P540 | double, 2 | [Ohm] |  |
| MinVoltage | P541 | double, 2 | [V] |  |
| MaxVoltage | P542 | double, 2 | [V] |  |
| MaxChargingCurrent | P543 | double, 2 | [A] |  |
| MaxDischargingCurrent | P544 | double, 2 | [A] |  |
| TestingTemperature | P532 | integer | [°C] | Determinado em conformidade com o pontos 6.1.3 do presente anexo. Se o parâmetro «CertificationMethod» (método de certificação) for «Standard values» (valores normalizados), não é necessário fornecer dados. |

(*) Determinado em conformidade com os pontos 4.3.5 e 4.3.6 do presente anexo.

(**) Determinado em conformidade com o ponto 5.4.1.4 do presente anexo.

(***) Regulamento n.º 100 da Comissão Económica das Nações Unidas para a Europa (UNECE) — Prescrições uniformes relativas à homologação de veículos no que diz respeito a requisitos específicos relativos ao grupo motopropulsor elétrico (JO L 449 de 15.12.2021, p. 1).
