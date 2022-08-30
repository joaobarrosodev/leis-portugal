#### 5. Dados relativos às ajudas/aos sistemas rádio de navegação

| Domínio | Propriedade | Subpropriedade | Tipo | Descrição | Nota | Exatidão | Integridade | Tipo de orig. | Pub. Res. | Res. da carta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ajuda rádio à navegação |  |  |  |  |  |  |  |  |  |  |
|  | Tipo |  | Texto | Tipo de ajuda rádio à navegação |  |  |  |  |  |  |
|  | Identificação |  | Texto | Código atribuído exclusivamente para identificar a ajuda à navegação |  |  |  |  |  |  |
|  | Nome |  | Texto | A designação textual que foi atribuída à ajuda à navegação |  |  |  |  |  |  |
|  | Classificação do equipamento ILS |  | Lista de códigos | Classificação baseada nas capacidades funcionais e de desempenho de um ILS | ILS |  |  |  |  |  |
|  | Classificação do equipamento GBAS |  | Lista de códigos | Classificação baseada nas capacidades funcionais e de desempenho do subsistema de melhoramento de sinal GBAS | GBAS |  |  |  |  |  |
|  | Designação do equipamento de aproximação GBAS |  | Lista de códigos | Classificação baseada no volume de serviço GBAS e nos requisitos de desempenho para cada aproximação apoiada | GBAS |  |  |  |  |  |
|  | Área operacional |  | Texto | Indicação sobre se a ajuda à navegação serve objetivos em rota (E), para os aeródromos (A) ou duplos (AE) |  |  |  |  |  |  |
|  | Aeródromo/heliporto servido |  | Texto | O indicador de localização da ICAO ou o nome dos aeródromos/heliportos servidos |  |  |  |  |  |  |
|  | Pista servida |  | Texto | Designador da pista servida |  |  |  |  |  |  |
|  | Explorador da estação |  | Texto | Nome do explorador da estação |  |  |  |  |  |  |
|  | Tipo de operações apoiadas |  | Lista de códigos | Indicação do tipo de operação apoiada para os sistemas ILS/MLS e GNSS de base, para o sistema de melhoramento de sinal baseado em satélite (SBAS) e para o sistema de melhoramento de sinal do sistema GNSS (GBAS) |  |  |  |  |  |  |
|  | Coinstalação |  | Texto | Informação segundo a qual uma ajuda à navegação é coinstalada em conjunto com outra ajuda à navegação |  |  |  |  |  |  |
|  | Período de funcionamento |  | Horário | O horário de funcionamento da ajuda rádio à navegação |  |  |  |  |  |  |
|  | Variação magnética |  |  | Diferença angular entre o norte geográfico e o norte magnético |  |  |  |  |  |  |
|  |  | Ângulo | Ângulo | Variação magnética na ajuda rádio à navegação | ILS/NDB | Ver nota 1 infra |  |  |  |  |
|  |  | Data | Data | A data em que a variação magnética registou o valor correspondente |  |  |  |  |  |  |
|  | Declinação da estação |  | Ângulo | Uma variação do alinhamento da ajuda à navegação entre o grau zero radial e o norte geográfico, determinada no momento em que a estação é calibrada | VOR/ILS/ MLS |  |  |  |  |  |
|  | Direção de azimute zero |  | Texto | A direção de «azimute zero» fornecida pela estação, por exemplo, o norte magnético, o norte geográfico, etc. | VOR |  |  |  |  |  |
|  | Frequência |  | Valor | Frequência ou frequência de sintonização da ajuda rádio à navegação |  |  |  |  |  |  |
|  | Canal |  | Texto | Número do canal da ajuda rádio à navegação | DME ou GBAS |  |  |  |  |  |
|  | Posição |  | Ponto | Localização geográfica da ajuda rádio à navegação |  | Ver nota 2 infra |  |  |  |  |
|  | Elevação |  | Elevação | A elevação da antena de transmissão do DME ou a elevação do ponto de referência GBAS | DME ou GBAS | Ver nota 3 infra |  |  |  |  |
|  | Altura elipsoidal |  | Altura | Altura elipsoidal do ponto de referência GBAS | GBAS |  |  |  |  |  |
|  | Alinhamento do radiofarol de alinhamento |  |  |  |  |  |  |  |  |  |
|  |  | Azimute | Azimute | O radiofarol de alinhamento de pista | Radiofarol de alinhamento do ILS | 1/100 graus | Essencial | Vistoriada | 1/100 graus (se verdadeiro) | 1 grau |
|  |  | Tipo | Texto | Tipo de alinhamento do radiofarol de alinhamento, verdadeiro ou magnético | Radiofarol de alinhamento do ILS |  |  |  |  |  |
|  | Alinhamento de azimute correspondente a zero |  | Azimute | Alinhamento de azimute do MLS (sistema de aterragem por micro-ondas) correspondente a zero | BIL | 1/100 graus | Essencial | Vistoriada | 1/100 graus (se verdadeiro) | 1 grau |
|  | Ângulo |  | Ângulo | O ângulo da trajetória de descida de um ILS ou da trajetória normal de descida de um sistema MLS | ILS GP/ MLS |  |  |  |  |  |
|  | RDH |  | Valor | Valor da altura do plano de referência do ILS (ILS LEH) | ILS GP | 0,5 m | Crítica | Calculado |  |  |
|  | Distância entre a antena do radiofarol de alinhamento e a soleira da pista |  | Distância | Radiofarol de alinhamento ILS — distância da soleira da pista/FATO | Radiofarol de alinhamento do ILS | 3 m | Rotina | Calculado | 1 m ou 1 pés | Tal como na carta |
|  | Distância entre a antena da trajetória de descida do ILS e TRSH |  | Distância | Antena da trajetória de descida do ILS — distância à soleira ao longo da linha central | ILS GP | 3 m | Rotina | Calculado | 1 m ou 1 pés | Tal como na carta |
|  | Distância entre a baliza do ILS e TRSH |  | Distância | Baliza do ILS — distância à soleira | ILS | 3 m | Essencial | Calculado | 1 m ou 1 pés | 2/10 km (1/10 nm) |
|  | Distância da antena DME ILS a TRSH |  | Distância | Antena DME do ILS — distância à soleira ao longo da linha central | ILS | 3 m | Essencial | Calculado | 1 m ou 1 pés | Tal como na carta |
|  | Distância da antena de azimute do MLS à soleira da RWY |  | Distância | Antena de azimute do MLS — distância à soleira da RWY/FATO | MLS | 3 m | Rotina | Calculado | 1 m ou 1 pés | Tal como na carta |
|  | Distância da antena altimétrica do MLS à TRHS |  | Distância | Antena altimétrica MLS — distância à soleira ao longo da linha central | MLS | 3 m | Rotina | Calculado | 1 m ou 1 pés | Tal como na carta |
|  | Distância entre a antena DME do MLS à TRHS |  | Distância | Antena DME/P do MLS — distância à soleira ao longo da linha central | MLS | 3 m | Essencial | Calculado | 1 m ou 1 pés | Tal como na carta |
|  | Sinal polarizado |  | Lista de códigos | Sinal polarizado GBAS (GBAS/H ou GBAS/E) | GBAS |  |  |  |  |  |
|  | Cobertura operacional designada (DOC) |  | Texto | Volume DOC ou volume de serviço normalizado (SSV) na gama ou no raio do volume de serviço a partir do ponto de referência da ajuda à navegação/GBAS, altura e setores, se necessário |  |  |  |  |  |  |
|  |  |  | Nota 1 |  | Radiofarol de alinhamento ILS | 1 grau | Essencial | Vistoriada | 1 grau |  |
|  |  |  |  |  | NDB | 1 grau | Rotina | Vistoriada | 1 grau |  |
|  |  |  |  |  |  |  |  | Vistoriada |  |  |
|  |  |  | Nota 2 |  | Ajuda à navegação do aeródromo | 3 m | Essencial | Vistoriada | 1/10 segundos | Tal como na carta |
|  |  |  |  |  | Ponto de referência do GBAS | 1 m |  | Vistoriada |  |  |
|  |  |  |  |  | Em rota | 100 m | Essencial | Vistoriada | 1 seg. |  |
|  |  |  |  |  |  |  |  | Vistoriada |  |  |
|  |  |  | Nota 3 |  | DME (equipamento de medição de distância) | 30 m (100 pés) | Essencial | Vistoriada | 30 m (100 pés) | 30 m (100 pés) |
|  |  |  |  |  | DME/P | 3 m | Essencial | Vistoriada | 3 m (10 pés) |  |
|  |  |  |  |  | Ponto de referência do GBAS | 0,25 m | Essencial |  | 1 m ou 1 pés |  |

| Domínio | Propriedade | Subpropriedade | Tipo | Descrição | Nota | Exatidão | Integridade | Tipo de orig. | Pub. Res. | Res. da carta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GNSS |  |  |  | Um sistema de determinação da posição e da hora a nível mundial que inclua uma ou mais constelações de satélites, recetores de aeronaves e monitorização da integridade do sistema, reforçada conforme necessário para apoiar o desempenho de navegação necessário para a operação pretendida |  |  |  |  |  |  |
|  | Nome |  | Texto | O nome do elemento GNSS (GPS, GBAS, GLONASS, EGNOS, MSAS, WAAS, etc.) |  |  |  |  |  |  |
|  | Frequência |  | Valor | Frequência do GNSS | Conforme adequado |  |  |  |  |  |
|  | Área de serviço |  | Polígono | Localização geográfica da área de serviço GNSS |  |  |  |  |  |  |
|  | Área de cobertura |  | Polígono | Localização geográfica da área de cobertura do serviço GNSS |  |  |  |  |  |  |
|  | Explorador da estação |  | Texto | Nome do explorador da estação |  |  |  |  |  |  |
| Domínio | Propriedade | Subpropriedade | Tipo | Descrição | Nota | Exatidão | Integridade | Tipo de orig. | Pub. Res. | Res. da carta |
| Luzes aeronáuticas no solo |  |  |  | Luzes no solo e outras faróis luminosos que designem posições geográficas consideradas significativas pelo Estado-Membro |  |  |  |  |  |  |
|  | Tipo |  | Texto | Tipo de farol |  |  |  |  |  |  |
|  | Designador |  | Texto | O código atribuído para identificar o farol de forma inequívoca |  |  |  |  |  |  |
|  | Nome |  | Texto | Nome da cidade ou município ou outra identificação do farol |  |  |  |  |  |  |
|  | Intensidade |  | Valor | Intensidade da luz do farol |  |  |  |  | 1000 cd |  |
|  | Características |  | Texto | Informações sobre as características do farol |  |  |  |  |  |  |
|  | Horário de funcionamento |  | Horário | Horário de funcionamento do farol |  |  |  |  |  |  |
|  | Posição |  | Ponto | Localização geográfica do farol |  |  |  |  |  |  |
| Luzes marítimas |  |  |  |  |  |  |  |  |  |  |
|  | Posição |  | Ponto | Localização geográfica do farol |  |  |  |  |  |  |
|  | Alcance de visibilidade |  | Distância | Alcance de visibilidade do farol |  |  |  |  |  |  |
|  | Características |  | Texto | Informações sobre as características do farol |  |  |  |  |  |  |

| Domínio | Propriedade | Subpropriedade | Tipo | Descrição | Nota | Exatidão | Integridade | Tipo de orig. | Pub. Res. | Res. da carta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sistema especial de navegação |  |  |  | Estações associadas a sistemas especiais de navegação (DECCA, LORAN, etc.) |  |  |  |  |  |  |
|  | Tipo |  | Texto | Tipo de serviço disponível (sinal principal, sinal secundário, cor) |  |  |  |  |  |  |
|  | Designador |  | Texto | Código atribuído para a identificação inequívoca do sistema especial de navegação |  |  |  |  |  |  |
|  | Nome |  | Texto | A designação textual atribuída ao sistema especial de navegação |  |  |  |  |  |  |
|  | Frequência |  | Valor | Frequência (número do canal, taxa de impulso de base, taxa de recorrência, conforme aplicável) do sistema especial de navegação |  |  |  |  |  |  |
|  | Horário de funcionamento |  | Horário | O horário de funcionamento do sistema especial de navegação |  |  |  |  |  |  |
|  | Posição |  | Ponto | Localização geográfica do sistema especial de navegação |  | 100 m | Essencial | Vistoriado/calculado |  |  |
|  | Explorador da estação |  | Texto | Nome do explorador da estação |  |  |  |  |  |  |
|  | Cobertura da estação |  | Texto | Descrição da cobertura da estação do sistema especial de navegação |  |  |  |  |  |  |
