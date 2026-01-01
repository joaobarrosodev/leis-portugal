#### Conjunto de parâmetros de entrada

| Parameter name | Parameter ID | Type | Unit | Descrição/Referência |
| --- | --- | --- | --- | --- |
| Manufacturer | P240 | token |  |  |
| Model | P241 | token |  |  |
| CertificationNumber | P242 | token |  | Identificador do componente utilizado no processo de certificação |
| Date | P243 | data |  | Data e hora de criação do valor da dispersão do componente |
| AppVersion | P244 | token |  | Número de identificação da versão da ferramenta de pré-tratamento da resistência aerodinâmica |
| CdxA_0 | P245 | double, 2 | [m^2^] | Resultado final da ferramenta de pré-tratamento da resistência aerodinâmica |
| [▼M4](http://publications.europa.eu/resource/celex/32025R0258) |  |  |  |  |
| DeltaCdxA_CFD | P561 | double, 2 | [m^2^] | Diferença incremental ΔCd·Acr, (0) CFD obtida por meio de CFD conforme determinada com base no ponto 3.0.2 Relevante apenas se for aplicada a opção CFD |
| Número da licença do método CFD | P562 | token | [-] | Relevante apenas se for aplicada a opção CFD |
| DeltaCdxA_declared | P563 | double, 2 | [m^2^] | Diferença entre Cd·Adeclared em conformidade com o ponto 3.0.3 e ΔCd·Acr(0) em conformidade com o ponto 3.0.1 ou o ponto 3.0.2, consoante o caso. |
| [▼M4](http://publications.europa.eu/resource/celex/32025R0258) |  |  |  |  |
| DeltaTransferredCdxA | P564 | double, 2 | [m^2^] | Variação de CdxA resultante da transferência para as famílias respetivas de outros grupos de veículos em conformidade com o quadro 16 do apêndice 5 para camiões pesados, o quadro 16-A do apêndice 5 para camiões médios e o quadro 16-B do apêndice 5 para os autocarros pesados. Caso tenha sido aplicada a regra da não transferência, deve ser indicado CdxA_0. No caso de transferências por cópia dos valores CdxA de outros grupos de veículos, indicar «0». Se não tiver sido aplicada qualquer regra de transferência, deixar em branco. |
| [▼M4](http://publications.europa.eu/resource/celex/32025R0258) ————— |  |  |  |  |
| [▼M1](http://publications.europa.eu/resource/celex/32019R0318) |  |  |  |  |

Se forem utilizados valores normalizados na ferramenta de simulação, de acordo com o apêndice 7, não devem ser facultados dados de entrada para a componente da resistência aerodinâmica. Os valores normalizados são atribuídos automaticamente em função do regime do grupo de veículos.
