#### Conjunto de parâmetros de entrada

| Parameter name | Parameter ID | Type | Unit | Descrição/Referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P240 | token |  |  |
| Model | P241 | token |  |  |
| CertificationNumber | P242 | token |  | Identificador do componente utilizado no processo de certificação |
| Date | P243 | data |  | Data e hora de criação do valor da dispersão do componente |
| AppVersion | P244 | token |  | Número de identificação da versão da ferramenta de pré-tratamento da resistência aerodinâmica |
| CdxA_0 | P245 | double, 2 | [m^2^] | Resultado final da ferramenta de pré-tratamento da resistência aerodinâmica |
| [▼M3](http://publications.europa.eu/resource/celex/32022R1379) |  |  |  |  |
| TransferredCdxA | P246 | double, 2 | [m^2^] | CdxA_0 transferido para as famílias respetivas de outros grupos de veículos em conformidade com o quadro 16 do apêndice 5 para camiões pesados, o quadro 16-A do apêndice 5 para camiões médios e o quadro 16-B do apêndice 5 para os autocarros pesados. Se tiver sido aplicada a regra da não transferência, deve ser indicado CdxA_0. |
| [▼M1](http://publications.europa.eu/resource/celex/32019R0318) |  |  |  |  |
| DeclaredCdxA | P146 | double, 2 | [m^2^] | Valor declarado para a família de resistência aerodinâmica |

Se forem utilizados valores normalizados na ferramenta de simulação, de acordo com o apêndice 7, não devem ser facultados dados de entrada para a componente da resistência aerodinâmica. Os valores normalizados são atribuídos automaticamente em função do regime do grupo de veículos.
