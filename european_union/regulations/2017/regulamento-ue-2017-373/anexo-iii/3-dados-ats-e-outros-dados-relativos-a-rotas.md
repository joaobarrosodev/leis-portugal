#### 3. Dados ATS e outros dados relativos a rotas

| Domínio | Propriedade | Subpropriedade | Tipo | Descrição | Nota | Exatidão | Integridade | Tipo de orig. | Pub. Res. | Res. da carta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Rota ATS |  |  |  | Rota especificada, concebida para encaminhar os fluxos de tráfego à medida das necessidades com vista à prestação de ATS |  |  |  |  |  |  |
|  | Designador |  | Texto | Designadores para as rotas ATS em conformidade com o anexo XI (Parte-FPD) do presente regulamento |  |  |  |  |  |  |
|  | Prefixo do designador |  | Texto | Prefixo do designador de rota indicado na nota 1 |  |  |  |  |  |  |
| Outra rota |  |  |  | Uma rota especificada, designada para encaminhar os fluxos de tráfego à medida das necessidades sem prestação de ATS |  |  |  |  |  |  |
|  | Designador |  | Texto | Designador da rota |  |  |  |  |  |  |
|  | Tipo |  | Texto | Tipo de rota (por exemplo, VFR em rotas de navegação não controladas) |  |  |  |  |  |  |
|  | Regras de voo |  | Lista de códigos | Informações sobre as regras de voo aplicáveis à rota (IFR/VFR) |  |  |  |  |  |  |
| Segmento de rota |  |  |  |  |  |  |  |  |  |  |
|  | Especificações de navegação |  | Texto | Designação das especificações de navegação aplicáveis a um segmento ou a segmentos especificados; existem dois tipos de especificações de navegação: a) desempenho de navegação obrigatório Especificações (RNP): especificações de navegação baseadas na navegação de área (RNAV) que incluem o requisito de monitorização do desempenho e alerta, designadas pelo prefixo RNP, nomeadamente RNP 4, RNP, APCH, etc.; e b) especificações RNAV: especificações de navegação baseadas na navegação de área (RNAV) que incluem o requisito de monitorização do desempenho e alerta, designadas pelos prefixos RNAV, RNAV 5, RNAV 1, etc. |  |  |  |  |  |  |
|  | Do ponto |  |  | de referência ao primeiro ponto de um segmento de rota |  |  |  |  |  |  |
|  |  | Designação | Texto | Os designadores codificados ou os nomes dos códigos de um ponto significativo |  |  |  |  |  |  |
|  |  | Relatório | Lista de códigos | Indicação do requisito de apresentação de relatórios ATS/MET «a título obrigatório» ou «a pedido» |  |  |  |  |  |  |
|  | Do ponto |  |  | de referência ao segundo ponto de um segmento de rota |  |  |  |  |  |  |
|  |  | Designação | Texto | Os designadores codificados ou os nomes dos códigos de um ponto significativo |  |  |  |  |  |  |
|  |  | Relatório | Lista de códigos | Indicação do requisito de apresentação de relatórios ATS/MET «a título obrigatório» ou «a pedido» |  |  |  |  |  |  |
|  | Localização |  | Azimute | Rota de voo, radial VOR ou azimute magnético de um segmento de rota |  | 1/10 graus (terminal chegada partida) | Rotina (terminal chegada partida) | Calculado (terminal chegada partida) | 1 grau (terminal chegada partida) | 1 grau (terminal chegada partida) |
|  | Ponto de transferência |  | Ponto | O ponto em que se prevê que uma aeronave que navega num segmento de rota ATS, definido por referência a radiofaróis de alinhamento omnidirecional VHF, transfira a sua referência de navegação principal da instalação que ficou na sua retaguarda para a instalação seguinte | No caso de um radial VOR |  |  |  |  |  |
|  | Comprimento |  | Distância | Distância geodésica «de um ponto» a «outro ponto» |  | Ver Nota 2 |  |  |  |  |
|  | Limite superior |  | Altitude | Limite superior do segmento de rota |  |  |  |  |  |  |
|  | Limite inferior |  | Altitude | Limite inferior do segmento de rota |  |  |  |  |  |  |
|  | Altitude mínima em rota (MEA) |  | Altitude | É a altitude de um segmento de rota que proporciona a receção adequada das instalações de navegação e das comunicações ATS, está em conformidade com a estrutura do espaço aéreo e proporciona a zona livre de obstáculos requerida | Rotas inferiores de ATS | 50 m | Rotina | Calculado | 50 m ou 100 pés | 50 m ou 100 pés |
|  | Altitude mínima livre de obstáculos (MOCA) |  | Altitude | É a altitude mínima de um segmento definido que proporciona a altura livre de obstáculos requerida |  | 50 m | Rotina | Calculado | 50 m ou 100 pés | 50 m ou 100 pés |
|  | Altitude mínima de voo |  | Altitude | Altitude mínima de voo | Rota do helicóptero | 50 m | Rotina | Calculado | 50 m ou 100 pés | 50 m ou 100 pés |
|  | Limites laterais |  | Distância | Limites laterais da rota |  |  |  |  |  |  |
|  | Altitude mínima da área (AMA) |  | Altitude | A altitude mínima a utilizar em condições meteorológicas de voo por instrumentos (IMC), que proporciona um gabarito de segurança mínimo numa determinada área, constituída normalmente por paralelos e meridianos. |  |  |  |  |  |  |
|  | Altitude mínima vetorial (MVA) |  | Altitude | MVA |  |  |  |  |  |  |
|  | Restrições |  | Texto | Indicação sobre as restrições de velocidade e de nível/altitude em qualquer área, caso existam |  |  |  |  |  |  |
|  | Direção dos níveis de cruzeiro |  |  | Indicação da direção das altitudes de cruzeiro (par, ímpar, nenhuma (NIL)) |  |  |  |  |  |  |
|  |  | Para a frente | Lista de códigos | Indicação da direção da altitude de cruzeiro (par, ímpar, NIL) do primeiro ponto ao segundo ponto do segmento de rota |  |  |  |  |  |  |
|  |  | Para trás | Lista de códigos | Indicação da direção da altitude de cruzeiro (par, ímpar, NIL) do segundo ponto ao primeiro ponto do segmento de rota |  |  |  |  |  |  |
|  | Disponibilidade |  | Texto | Informações sobre a disponibilidade de rotas |  |  |  |  |  |  |
|  | Classe de espaço aéreo |  | Texto | Classificação do espaço aéreo que determina as regras de exploração, os requisitos de voo e os serviços prestados |  |  |  |  |  |  |
|  | Requisitos de navegação baseada no desempenho (PBN) |  |  | Área de navegação com base em requisitos PBN para as aeronaves que operam numa rota ATS, com base num procedimento de aproximação por instrumentos, ou num espaço aéreo designado | Exclusivamente PBN |  |  |  |  |  |
|  |  | Requisitos de desempenho da navegação | Texto | O requisito de precisão de navegação para cada segmento de rota PBN (RNAV ou RNP) |  |  |  |  |  |  |
|  |  | Requisitos do sensor | Texto | Indicação dos requisitos do sensor, incluindo eventuais limitações das especificações de navegação |  |  |  |  |  |  |
|  | Órgão de controlo |  |  |  |  |  |  |  |  |  |
|  |  | Designação | Texto | Nome do órgão que presta os serviços |  |  |  |  |  |  |
|  |  | Canal | Texto | Canal de operação/frequência do órgão de controlo |  |  |  |  |  |  |
|  |  | Endereço da ligação | Texto | Código especificado utilizado para as ligações de dados ao órgão de controlo ATS | Se aplicável |  |  |  |  |  |
|  |  |  | Nota 1 | U = upper (superior) | Nota 2 | 10 km | Rotina | Calculado | 1/10 km ou 1/10 nm | 1 km ou 1 nm |
|  |  |  |  | H = helicóptero |  | 100 km | Essencial | Calculado | 1/100 km ou 1/100 nm | 1 km ou 1 nm |
|  |  |  |  | S = supersónico |  |  |  |  |  |  |
|  |  |  |  | T = tacan |  |  |  |  |  |  |
|  |  |  |  | Outras |  |  |  |  |  |  |

| Domínio | Propriedade | Subpropriedade | Tipo | Descrição | Nota | Exatidão | Integridade | Tipo de orig. | Pub. Res. | Res. da carta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Waypoint |  |  |  |  |  |  |  |  |  |  |
|  | Identificação |  | Texto | Designações, designadores codificados ou nomes dos códigos atribuídos a um ponto significativo. |  |  |  |  |  |  |
|  | Posição |  | Ponto | Localização geográfica do waypoint |  | 100 m | Essencial | Vistoriados/calculados | 1 segundo | 1 segundo |
|  | Formação |  |  |  |  |  |  |  |  |  |
|  |  | Ajuda à navegação (*navaid*) | Texto | A identificação da estação da referência VOR/DME |  |  |  |  |  |  |
|  |  | Azimute | Azimute | O azimute da referência VOR/DME, se o waypoint não estiver colocalizado |  | Ver nota 1 infra |  |  |  |  |
|  |  | Distância | Distância | Distância da referência VOR/DME se o waypoint não estiver colocalizado |  | Ver nota 2 infra |  |  |  |  |
|  |  |  |  |  | Nota 1 | 1/10 graus | Rotina | Calculado | 1/10 graus | 1/10 graus |
|  |  |  |  |  |  | 1/100 graus | Essencial | Calculado | 1/100 graus | 1/10 graus |
|  |  |  |  |  |  |  |  | Calculado |  |  |
|  |  |  |  |  | Nota 2 | 10 km | Rotina | Calculado | 10 km ou 1/10 nm | 2/10 km (1/10 nm) |
|  |  |  |  |  |  | 100 km | Essencial | Calculado | 100 km ou 1/100 nm | 2/10 km (1/10 nm) |

| Domínio | Propriedade | Subpropriedade | Tipo | Descrição | Nota | Exatidão | Integridade | Tipo de orig. | Pub. Res. | Res. da carta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Espera em rota |  |  |  | Uma manobra predeterminada que mantém a aeronave dentro de um espaço aéreo especificado, enquanto se aguarda uma autorização |  |  |  |  |  |  |
|  | Identificação |  | Texto | Identificação do procedimento de espera |  |  |  |  |  |  |
|  | Fixo |  | Texto | Identificação do fixo do procedimento de espera |  | 100 m | Essencial | Vistoriado/calculado | 1 segundo | 1 segundo |
|  | Waypoint |  | Ponto | Localização geográfica do waypoint de espera |  |  |  |  |  |  |
|  | Via de chegada |  | Azimute | A via de chegada do procedimento de espera |  |  |  |  |  |  |
|  | Direção da viragem/volta |  | Texto | Direção da volta |  |  |  |  |  |  |
|  | Velocidade |  | Valor | Velocidade máxima de voo indicada |  |  |  |  |  |  |
|  | Nível |  |  |  |  |  |  |  |  |  |
|  |  | Nível mínimo de espera | Altitude | Nível mínimo de espera do procedimento de espera |  |  |  |  |  |  |
|  |  | Nível máximo de espera | Altitude | Nível máximo de espera do procedimento de espera |  |  |  |  |  |  |
|  | Hora/distância de partida |  | Valor | Valor do tempo/distância do procedimento de espera |  |  |  |  |  |  |
|  | Órgão de controlo |  |  |  |  |  |  |  |  |  |
|  |  | Designação | Texto | Indicação do órgão de controlo |  |  |  |  |  |  |
|  |  | Frequência | Valor | Frequência/canal de funcionamento do órgão de controlo |  |  |  |  |  |  |
|  | Procedimento especial de espera |  | Texto | Descrição textual do procedimento especial de entrada VOR/DME | No caso de ter sido estabelecida uma entrada radial para um fixo secundário na soleira do troço de partida para um padrão de espera VOR/DME |  |  |  |  |  |
