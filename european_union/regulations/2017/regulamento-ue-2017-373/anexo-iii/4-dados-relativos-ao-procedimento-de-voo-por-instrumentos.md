#### 4. Dados relativos ao procedimento de voo por instrumentos

| Domínio | Propriedade | Subpropriedade | Tipo | Descrição | Nota | Exatidão | Integridade | Tipo de orig. | Pub. Res. | Res. da carta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Procedimento |  |  |  |  |  |  |  |  |  |  |
|  | Identificação |  |  |  |  |  |  |  |  |  |
|  |  | Orientações para o segmento de aproximação final (FAS) | Lista de códigos | O nome que descreve o tipo de ajuda rádio à navegação que fornece a orientação lateral da aproximação final, por exemplo, ILS, VOR, RNAV, etc. | APCH |  |  |  |  |  |
|  |  | RWY | Texto | Designador de pista da direção da aterragem e descolagem, por exemplo 27, 35L, 01R |  |  |  |  |  |  |
|  |  | Aproximação em circuito | Lista de códigos | Indicação sobre se um procedimento é/não é uma aproximação em circuito | APCH |  |  |  |  |  |
|  |  | Código múltiplo | Texto | Deve ser utilizado um sufixo de uma letra única, começando pela letra «z», de acordo com o tipo de ajuda rádio à navegação, se dois ou mais procedimentos para a mesma RWY não puderem ser distinguidos apenas pelo tipo de ajuda rádio à navegação, por exemplo, VOR RWY 20 ou VOR z RWY 20. | APCH |  |  |  |  |  |
|  |  | Limitador NS | Texto | Informações específicas do sensor no caso de limitação da utilização | Exclusivamente PBN |  |  |  |  |  |
|  |  | Designação | Texto | Nome do procedimento de voo por instrumentos |  |  |  |  |  |  |
|  | Designação em linguagem clara |  |  |  |  |  |  |  |  |  |
|  |  | Indicador de base | Texto | O indicador de base deve ser a designação ou as designações dos códigos do ponto significativo em que a rota-padrão de partida termina. | SID, STAR |  |  |  |  |  |
|  |  | Indicador de validade | Texto | O indicador de validade é um algarismo de 1 a 9. | SID, STAR |  |  |  |  |  |
|  |  | Indicador de rota | Texto | O indicador de rota deve ser uma letra do alfabeto. As letras «I» e «O» não devem ser utilizadas. | SID, STAR |  |  |  |  |  |
|  |  | Indicação visual | Texto | Indicação sobre se a rota foi estabelecida para aeronaves que operam em conformidade com regras de voo visual | Apenas VFR |  |  |  |  |  |
|  | Designação codificada |  |  |  |  |  |  |  |  |  |
|  |  | Ponto significativo | Texto | O designador codificado ou os nomes de código de um ponto significativo | SID, STAR |  |  |  |  |  |
|  |  | Indicador de validade | Texto | O indicador de validade do procedimento | SID, STAR |  |  |  |  |  |
|  |  | Indicador de rota | Texto | Indicador de rota do procedimento | SID, STAR |  |  |  |  |  |
|  | Tipo de procedimento |  | Lista de códigos | Indicação do tipo de procedimento (partida, chegada, aproximação, outros) |  |  |  |  |  |  |
|  | PBN ou convencional |  | Lista de códigos | Indicação sobre se o procedimento é PBN ou convencional | Apenas IFR |  |  |  |  |  |
|  | Tipo de precisão |  | Texto | O tipo de procedimento por instrumentos; os procedimentos de aproximação por instrumentos são classificados do seguinte modo: a) procedimento de aproximação de não precisão (NPA): um procedimento de aproximação por instrumentos que utiliza guiamento lateral, mas não vertical. b) Procedimento de aproximação com guiamento vertical (APV): um procedimento por instrumentos que utiliza guiamento lateral e vertical, mas que não cumpre os requisitos estabelecidos para as operações de aproximação e aterragem de precisão. c) Procedimento de aproximação de precisão (PA): um procedimento de aproximação por instrumentos que utiliza guiamento lateral e vertical de precisão com mínimos, em função da categoria de operação. | APCH |  |  |  |  |  |
|  | Categoria de aeronave |  | Lista de códigos | Indicação das categorias de aeronaves a que o procedimento se destina |  |  |  |  |  |  |
|  | Variação magnética |  | Valor | A variação magnética considerada para a conceção do procedimento |  |  |  |  |  |  |
|  | Altitude/altura livre de obstáculos (OCA/H) |  |  | OCA/H | APCH |  |  |  |  |  |
|  |  | Categoria de aeronave | Lista de códigos | Categoria de aeronave | APCH |  |  |  |  |  |
|  |  | Tipo de aproximação | Lista de códigos | Tipo de aproximação (p. ex., aproximação direta, categoria I, categoria II, LLZ, em circuito, etc.) ou ajuda específica à navegação (por exemplo, fixos step-down) ou uma especificação de navegação | APCH |  |  |  |  |  |
|  |  | Altitude | Altitude | A menor altitude utilizada para determinar a conformidade com os critérios adequados para a altura livre de obstáculos | APCH |  | Essencial |  |  |  |
|  |  | Altura | Altura | A altura mais baixa acima da elevação da soleira da pista pertinente ou a elevação do aeródromo, conforme aplicável, utilizada para determinar a conformidade com os critérios de zona livre de obstáculos | APCH |  | Essencial |  |  |  |
|  | Altitude/altura de decisão (DA/H) |  |  | DA/H | APCH |  |  |  |  |  |
|  |  | Categoria de aeronave | Lista de códigos | Categoria de aeronave | APCH |  |  |  |  |  |
|  |  | Tipo de aproximação | Lista de códigos | Tipo de aproximação (por exemplo, aproximação direta, em circuito, etc.) ou ajuda específica à navegação (por exemplo, fixos step-down) ou uma especificação de navegação | APCH |  |  |  |  |  |
|  |  | Altitude | Altitude | Uma altitude especificada numa operação de aproximação por instrumentos 3D em que deve ser iniciada uma aproximação falhada se a referência visual exigida para continuar a aproximação não estiver estabelecida | APCH |  |  |  |  |  |
|  |  | Altura | Altura | Uma altura especificada numa operação de aproximação por instrumentos 3D em que deve ser iniciada uma aproximação falhada se a referência visual exigida para continuar a aproximação não estiver estabelecida | APCH |  |  |  |  |  |
|  | Altitude/altura mínima de descida (MDA/H) |  |  | MDA/H | APCH |  |  |  |  |  |
|  |  | Categoria de aeronave | Lista de códigos | Categoria de aeronave | APCH |  |  |  |  |  |
|  |  | Tipo de aproximação | Lista de códigos | Tipo de aproximação (por exemplo, aproximação direta, em circuito, etc.) ou ajuda específica à navegação (por exemplo, fixos step-down) ou uma especificação de navegação | APCH |  |  |  |  |  |
|  |  | Altitude | Altitude | Uma altitude especificada numa operação de aproximação por instrumentos 2D ou numa operação de aproximação em circuito abaixo da qual a descida não deve ser iniciada sem a referência visual exigida | APCH |  |  |  |  |  |
|  |  | Altura | Altura | Uma altura especificada numa operação de aproximação por instrumentos 2D ou numa operação de aproximação em circuito abaixo da qual a descida não deve ser iniciada sem a necessária referência visual | APCH |  |  |  |  |  |
|  | Altitude mínima de setor (MSA) |  |  | A altitude mais baixa que pode ser utilizada e proporcionará uma distância mínima de 300 m (1 000 pés) acima de todos os objetos situados numa área incluída num setor de um raio de 46 km (25 nm) centrada numa ajuda rádio à navegação | Apenas IFR |  |  |  |  |  |
|  |  | Ângulo de início do setor | Ângulo | Ângulo de início de um setor |  |  |  |  |  |  |
|  |  | Ângulo de extremidade do setor | Ângulo | Ângulo de extremidade de um setor |  |  |  |  |  |  |
|  |  | Com base num ponto | Texto | Centro da MSA |  |  |  |  |  |  |
|  |  | Altitude | Altitude | A altitude mínima para cada setor |  |  |  |  |  |  |
|  |  | Restrições | Texto | MSA: A altitude mais baixa que pode ser utilizada e proporcionará uma distância mínima de 300 m (1 000 pés) acima de todos os objetos situados numa área incluída num setor de um raio de 46 km (25 nm) centrada numa ajuda rádio à navegação. |  |  |  |  |  |  |
|  |  | Raio | Valor | O raio de cada setor |  |  |  |  |  |  |
|  | Altitude de chegada ao terminal (TAA) |  |  | A altitude mais baixa que proporcionará uma distância mínima de 300 m (1 000 pés) acima de todos os objetos situados num arco de círculo definido por um raio de 46 km (25 nm) centrada no ponto da aproximação inicial (IAF) ou, na ausência deste, no ponto de aproximação intermédia (IF), delimitado por linhas retas que unem a extremidade do arco ao IF; as TAA combinadas, associadas a um procedimento de aproximação devem ter em conta uma área de 360 graus em torno do FI. | APH ou PBN apenas |  |  |  |  |  |
|  |  | Ponto de referência | Texto | Ponto de referência da TAA (IAF ou IF) |  |  |  |  |  |  |
|  |  | IAF | Texto | Ponto de referência TAA IAF |  |  |  |  |  |  |
|  |  | IF | Texto | Ponto de referência TAA IF |  |  |  |  |  |  |
|  |  | Distância em relação ao IAF | Distância | A distância da área de delimitação da TAA em relação ao IAF |  |  |  |  |  |  |
|  |  | Altitude | Altitude | O valor da altitude do terminal de chegada |  |  |  |  |  |  |
|  |  | Ângulo de início do setor | Ângulo | Ângulo de início de um setor (de acordo com o ponto de referência da TAA) |  |  |  |  |  |  |
|  |  | Ângulo de extremidade do setor | Ângulo | Ângulo de extremidade de um setor (de acordo com o ponto de referência do TAA) |  |  |  |  |  |  |
|  |  | Arco de desmultiplicação (Step-down) | Distância | Raio da zona interior a uma altitude inferior. |  |  |  |  |  |  |
|  | Designação da especificação de navegação |  | Texto | Conjunto de requisitos das aeronaves e da tripulação de voo necessários para apoiar operações PBN num espaço aéreo definido; existem dois tipos de especificações de navegação: a) especificações RNP: especificações de navegação baseadas na navegação de área (RNAV) que incluem o requisito de monitorização do desempenho e alerta, designado pelo prefixo RNP, nomeadamente RNP 4, RNP, APCH. b) especificações RNAV: especificações de navegação baseadas na navegação de área que incluem o requisito de monitorização do desempenho e alerta, designado pelo prefixo RNAV, nomeadamente RNAV 5, RNAV 1. | Apenas PBN |  |  |  |  |  |
|  | Mínimos de operação |  | Texto | Mínimos de operação dos aeródromos: limites de utilização de um aeródromo para: a) descolagem, expressa em termos de RVR e/ou visibilidade e, se necessário, condições de nebulosidade; b) aterragem em operações de aproximação e aterragem de precisão, expressa em termos de visibilidade e/ou de RVR e DA/H, em função da categoria da operação; c) aterragem em operações de aproximação e aterragem com guiamento vertical, expressa em termos de visibilidade e/ou RVR e DA/H; e d) aterragem em operações de aproximação e aterragem de não precisão, expressa em termos de visibilidade e/ou RVR, altitude/altura mínima de descida (MDA/H) e, se necessário, em condições de nebulosidade | APH, DEP |  |  |  |  |  |
|  | Temperatura |  |  |  |  |  |  |  |  |  |
|  |  | Temperatura mínima | Valor | Temperatura mínima de referência | APH ou PBN apenas |  |  |  |  |  |
|  |  | Temperatura máxima | Valor | Temperatura máxima de referência | APH ou PBN apenas |  |  |  |  |  |
|  | Fonte de altímetro remoto |  | Texto | Nota de advertência indicando a fonte de altimetria | APCH |  |  |  |  |  |
|  | Proc Ref datum |  | Texto | Soleira do aeródromo ou de aterragem | APCH |  |  |  |  |  |
|  | Requisitos de PBN |  |  | Requisitos específicos relacionados com um procedimento PBN | PBN |  |  |  |  |  |
|  |  |  | Lista de códigos | Identificação da especificação de navegação (RNAV 5, RNP 0.3, etc.) |  |  |  |  |  |  |
|  |  | Especificações de navegação | Texto | Limitações do sensor de navegação (sistema global de navegação por satélite (GNSS) requerido) |  |  |  |  |  |  |
|  |  | Requisitos funcionais | Texto | As funcionalidades necessárias descritas como opcionais na especificação de navegação, ou seja, não incluídas na especificação de navegação principal (radiofrequência (RF) exigida) |  |  |  |  |  |  |
| Segmento de procedimento |  |  |  |  | SID, STAR, APCH |  |  |  |  |  |
|  | Início |  | Texto | Identificação do ponto de início do segmento |  |  |  |  |  |  |
|  | Fim |  | Texto | Identificação do ponto final ou descrição do fim do segmento |  |  |  |  |  |  |
|  | Funcionalidade de ponto final |  | Lista de códigos | Indicação sobre se o ponto final é um ponto de voo na proximidade (fly-by) (um ponto de passagem que requer uma volta que permita uma interceção tangencial do segmento seguinte de uma rota ou procedimento) ou um ponto de sobrevoo (ponto de passagem a partir do qual se inicia uma volta, a fim de alcançar o segmento seguinte de uma rota ou procedimento) | PBN |  |  |  |  |  |
|  | Função do fixo final |  | Lista de códigos | Indicação da função do fixo final do ponto de aproximação falhada (MAPt), IF, IAF, do fixo de aproximação final (FAF), do fixo de espera da aproximação falhada (MAHF), etc. |  |  |  |  |  |  |
|  | Altitude do procedimento/altura |  | Altitude/altura | Uma altitude/altura de voo especificada acima da altitude/altura mínima, estabelecida para acomodar uma descida estabilizada com um declive/ângulo de descida previsto na aproximação intermédia/final | Apenas determinados segmentos do SID, STAR, APCH |  | Essencial |  |  |  |
|  | Altitude mínima livre de obstrução (MOCA) |  | Altitude | A altitude mínima de um segmento definido que proporciona a altura livre de obstáculos exigida | SID, STAR, APCH |  |  |  |  |  |
|  | Distância |  | Distância | Distância geodésica do décimo mais próximo de um quilómetro ou de uma milha marítima entre cada ponto significativo sucessivo designado |  | 100 km | Essencial | Calculado | 1/100 km ou1/100 nm | 1 km ou 1 nm |
|  | Marcação verdadeira |  | Azimute | Trajetória verdadeira para o décimo mais próximo de um grau entre cada ponto significativo sucessivo | SID, STAR, APCH | 1/10 graus | Rotina | Calculado | 1/10 graus |  |
|  | Marcação magnética |  | Azimute | Pista magnética para o décimo mais próximo de um grau entre cada ponto significativo sucessivo | SID, STAR, APCH | 1/10 graus | Rotina | Calculado | 1 grau | 1 grau |
|  | Declive |  | Valor |  | APH, DEP |  |  |  |  |  |
|  | Velocidade |  | Valor | Limite de velocidade num ponto significativo, expresso em unidades de 10 kt, conforme aplicável |  |  |  |  |  |  |
|  | Obstáculo ao controlo |  |  |  | APH, DEP |  |  |  |  |  |
|  |  | Tipo | Texto | Indicação sobre se o obstáculo é iluminado/não iluminado, tipo de obstáculo (igreja/turbina eólica, etc.) |  |  |  |  |  |  |
|  |  | Posição | Ponto | Coordenadas do obstáculo ao controlo |  | Ver secção 6 «Dados relativos aos obstáculos». |  |  |  |  |
|  |  | Elevação: | Elevação | Elevação do topo do obstáculo ao controlo |  | Ver secção 6 «Dados relativos aos obstáculos» |  |  |  |  |
| Segmento de aproximação final |  |  |  | Segmento de um procedimento de aproximação por instrumentos em que se efetua o alinhamento e a descida para a aterragem | SBAS APCH, GBAS APCH |  |  |  |  |  |
|  | Tipo de operação |  | Texto | Um algarismo que indica o tipo de segmento de aproximação final (por exemplo, «0» é codificado para um procedimento de aproximação direta, incluindo procedimentos de compensação (*offset*)). |  |  |  |  |  |  |
|  | Designador de desempenho da aproximação |  | Texto | Um algarismo que identifique o tipo de aproximação («0» é utilizado para identificar um desempenho de localizador com um procedimento de aproximação com guiamento vertical (LPV) e «1» indica um procedimento de aproximação de Categoria I.) |  |  |  |  |  |  |
|  | Prestador SBAS |  | Texto | Identificador de um prestador de serviços de um sistema de aproximação por satélite específico | Apenas SBAS |  |  |  |  |  |
|  | Seletor de dados do canal de transmissão de dados (DP) |  | Texto | Um identificador numérico, único numa frequência na região de radiodifusão e utilizado para selecionar o bloco de dados FAS | Apenas GBAS |  |  |  |  |  |
|  | Identificador do canal de referência (RPI) |  | Texto | Um identificador de quatro carateres utilizado para confirmar a seleção do procedimento de aproximação correto |  |  |  |  |  |  |
|  | Ponto da soleira da pista de aterragem (Landing threshold point - LTP) ou ponto fictício (fictitious threshold point - FTP) |  |  | LTP/FTP |  |  |  |  |  |  |
|  |  | Posição | Ponto | Latitude e longitude do LTP/FTP |  | 0,3 m 1 pé | Crítica |  | 0,0005” (0,01») |  |
|  |  | Altura elipsoidal | Elevação | Altura do LTP/FTP acima da elipsóide do WGS-84 |  | 0,25 m | Crítica |  | 0,1 m |  |
|  |  | Altura ortométrica | Elevação | A altura do LTP/FTP relacionada com o geóide e apresentada como elevação em relação ao MSL |  |  |  |  |  |  |
|  | Ponto de alinhamento da trajetória de voo (FPAP) |  |  | FPAP |  |  |  |  |  |  |
|  |  | Posição | Ponto | Latitude e longitude do FPAP |  | 0,3 m 1 pé | Crítica |  | 0,0005" (0,01") |  |
|  |  | Altura ortométrica | Elevação | A altura do FPAP, relacionada com o geóide, e apresentada como elevação em relação ao MSL |  |  |  |  |  |  |
|  | Altura de passagem da soleira da pista (TCH) |  | Altura | Altura de passagem do ângulo da trajetória de voo acima do LTP (ou do FTP) |  | 0,5 m | Crítica | Calculado | 0,05 m |  |
|  | Ângulo de ladeira (GPA) |  | Valor | O ângulo de ladeira em relação ao plano horizontal, definido em conformidade com o WGS-84 no LTP/FTP |  | 0,01°m | N/a |  | 0,01°m |  |
|  | Largura da pista na soleira |  | Valor | A semilargura da largura da trajetória lateral no LTP/FTP, que define a compensação lateral na qual o recetor atinge a deflexão completa. |  | N/a | Crítica |  | 0,25 m |  |
|  | Compensação de comprimento delta (Delta length offset) |  | Distância | A distância entre o ponto final da pista e o FPAP; define o local em que as alterações de sensibilidade lateral passam a constituir sensibilidade à aproximação falhada. |  | N/a | N/a |  | 8 m |  |
|  | Limite de alerta horizontal (HAL) |  | Valor | HAL | Apenas SBAS |  |  |  |  |  |
|  | Limite de alerta vertical (VAL) |  | Valor | VAL | Apenas SBAS |  |  |  |  |  |
|  | Bloco de dados FAS |  | Texto | Uma sequência binária que descreve o bloco de dados do FAS gerado com uma ferramenta informática adequada; o bloco de dados FAS é um conjunto de parâmetros para identificar uma única aproximação de precisão ou uma APV, definindo a sua aproximação correlata. |  |  |  |  |  |  |
|  | CRC remanescente |  | Texto | Uma representação hexadecimal de 8 carateres dos restantes bits calculados, utilizada para determinar a integridade do bloco de dados do FAS durante a transmissão e o armazenamento. |  |  |  |  |  |  |

| Domínio | Propriedade | Subpropriedade | Tipo | Descrição | Nota | Exatidão | Integridade | Tipo de orig. | Pub. Res. | Res. da carta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Fixo de procedimento |  |  |  |  |  |  |  |  |  |  |
|  | Identificação |  | Texto | Designações, designadores codificados ou nomes de código dados ao ponto significativo |  |  |  |  |  |  |
|  | Requisitos de informação do ATC |  | Texto | Indicação do requisito de apresentação de relatórios ATS/MET «a título obrigatório», «a pedido» ou «NIL» |  |  |  |  |  |  |
|  | Ponto de comunicação VFR |  | Texto | Nome da ponte ou igreja | VFR |  |  |  |  |  |
|  | Posição |  | Ponto | Localização geográfica do fixo |  | Ver Nota 1 |  |  |  |  |
|  | Tipo |  | Texto | Indicação do tipo de ponto, por exemplo, ajuda à navegação (navaid), Int, ponto de passagem (waypoint) |  |  |  |  |  |  |
|  | Formações |  |  |  |  |  |  |  |  |  |
|  |  | Ajuda à navegação | Texto | A identificação da estação da referência VOR/DME |  |  |  |  |  |  |
|  |  | Azimute | Azimute | O azimute da referência VOR/DME, se o waypoint não estiver colocalizado |  | Ver Nota 2 |  |  |  |  |
|  |  | Distância | Distância | Distância da referência VOR/DME se o waypoint não estiver colocalizado |  | 100 km | Essencial | Calculado | 1/100 km ou 1/100 nm | 2/10 km (1/10 nm) |
|  |  |  |  |  | Nota 1 | 100 m | Essencial | Vistoriada/calculada | 1 segundo | 1 segundo |
|  |  |  |  |  |  | 3 m | Essencial | Vistoriada/calculada | 1/10 segundos | 1 segundo |
|  |  |  |  |  | Nota 2 | 1/10 graus | Rotina | Calculado | 1/10 graus | 1/10 graus |
|  |  |  |  |  |  | 1/10 graus | Essencial | Calculado | 1/10 graus | 1/10 graus |

| Domínio | Propriedade | Subpropriedade | Tipo | Descrição | Nota | Exatidão | Integridade | Tipo de orig. | Pub. Res. | Res. da carta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Procedimento de espera |  |  |  | Uma manobra predeterminada que mantém a aeronave dentro de um espaço aéreo especificado, enquanto se aguarda uma autorização |  |  |  |  |  |  |
|  | Identificação |  | Texto | Identificação do procedimento de espera |  |  |  |  |  |  |
|  | Fixo |  | Ponto | Localização geográfica que serve de referência para o procedimento de espera |  | Equivalente ao ponto de procedimento |  |  |  |  |
|  | Trajetória de chegada |  | Trajetória | Trajetória de chegada verdadeira |  |  |  |  | 1/10 graus |  |
|  | Trajetória de saída |  | Trajetória | Trajetória de saída verdadeira |  |  |  |  | 1/10 graus |  |
|  | Distância do trajeto (leg distance) |  | Distância | Distância de saída do trajeto |  |  |  |  | 1/10 |  |
|  | Tempo de trajeto |  | Valor | Hora de saída do trajeto |  |  |  |  |  |  |
|  | Limitação radial |  | Ângulo | Limitação radial do VOR/DME em que se baseia a espera |  |  |  |  |  |  |
|  | Direção da viragem/volta |  | Valor | Direção da volta |  |  |  |  |  |  |
|  | Altitude mínima |  | Altitude | Nível mínimo de espera para o nível superior mais próximo (50 m ou 100 pés)/nível de voo |  | 50 m | Rotina | Calculado | 50 m ou 100 pés/nível de voo |  |
|  | Altitude máxima |  | Altitude | Nível máximo de espera para o nível superior mais próximo (50 m ou 100 pés)/nível de voo |  |  |  |  | 50 m ou 100 pés/nível de voo |  |
|  | Velocidade |  | Valor | Velocidade aérea máxima indicada |  |  |  |  | 10 kt |  |
|  | Variação magnética |  |  |  |  |  |  |  |  |  |
|  |  | Ângulo | Ângulo | A variação magnética das ajudas rádio à navegação do procedimento |  |  |  |  |  |  |
|  |  | Data | Data | A data em que a variação magnética registou o valor correspondente |  |  |  |  |  |  |
|  | Nome da especificação de navegação |  | Texto | Nome da especificação de navegação — conjunto dos requisitos no que respeita à aeronave e à tripulação, necessários para apoiar uma aplicação de navegação num determinado conceito de espaço aéreo | RNAV/RNP |  |  |  |  |  |

| Domínio | Propriedade | Subpropriedade | Tipo | Descrição | Nota | Exatidão | Integridade | Tipo de orig. | Pub. Res. | Res. da carta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Especificações sobre o procedimento para helicóptero |  |  |  |  |  |  |  |  |  |  |
|  | Título do procedimento para helicóptero (RNAV 263) |  | Texto | Identificação do procedimento para helicóptero |  |  |  |  |  |  |
|  | Altura da travessia do heliporto (HCH) |  | Altura | Altura da travessia do heliporto |  |  | Essencial |  | 1 m ou 1 pé | 1 m ou 1 pé |
|  | Ponto de partida inicial (IDF) |  | Ponto | Ponto de partida inicial | DEP |  |  |  |  |  |
|  | Ponto de aproximação falhada (MAPt) |  | Ponto | MAPt | APCH |  |  |  |  |  |
|  | Segmento visual direto |  |  | No caso de PinS APP: a parte do voo que liga diretamente o PinS ao local de aterragem: no caso do PinS DEP: a parte do voo que liga diretamente o local de aterragem ao IDF |  |  |  |  |  |  |
|  |  | Localização | Linha |  |  |  |  |  |  |  |
|  |  | Distância | Distância |  |  |  |  |  |  |  |
|  |  | Azimute | Ângulo |  |  |  |  |  |  |  |
|  |  | Altura de travessia | Altura |  |  |  |  |  |  |  |
|  | Segmento visual de manobra (VS) |  |  | PinS VS protegido para as seguintes manobras: a) no caso de aproximação PinS (PinS APCH): manobra visual do MAPt em torno do heliporto ou local de aterragem para aterrar numa direção diferente do MAPt; e b) no caso de descolagem PinS (PinS DEP): descolagem num sentido que não seja diretamente o IDF, seguida de uma manobra visual para alcançar o segmento do instrumento no IDF | APCH DEP(descolagem) |  |  |  |  |  |
|  |  | Linha central | Ângulo | Linha central da superfície de subida à descolagem | DEP |  |  |  |  |  |
|  |  | Área de manobra | Polígono | Área em que se prevê que o piloto manobre visualmente | APH DEP |  |  |  |  |  |
|  |  | Sem área de manobra | Polígono | Área de manobra proibida | APH DEP |  |  |  |  |  |
|  |  | Vias de entrada | Linha | PinS VS protegido para as seguintes manobras: a) no caso de aproximação PinS (PinS APCH): manobra visual do MAPt em torno do heliporto ou local de aterragem para aterrar numa direção diferente do MAPt; e b) no caso de descolagem PinS (PinS DEP): descolagem num sentido que não seja diretamente o IDF, seguida de uma manobra visual para alcançar o segmento do instrumento no IDF | APH DEP |  |  |  |  |  |
|  | HAS |  |  | Altura acima do diagrama da superfície | APCH |  |  |  |  |  |
|  |  | Raio | Distância |  |  |  |  |  |  |  |
|  |  | Altura acima da superfície | Altura |  |  |  |  |  |  |  |
|  | Texto «Proceed visually (Proceder visualmente)» |  | Texto | Texto que indica que o procedimento contém a instrução «Proceed visually» |  |  |  |  |  |  |
|  | Texto «Proceed VFR (Proceder VFR)» |  | Texto | Texto que indica que o procedimento segue a instrução «Proceed VFRR» |  |  |  |  |  |  |
|  | Ângulo de descida do segmento visual (VSDA) |  | Valor | VSDA |  |  |  |  |  |  |
|  | Vias de entrada |  |  |  |  |  |  |  |  |  |
|  |  | Comprimento | Distância |  |  |  |  |  |  |  |
|  |  | Largura | Distância |  |  |  |  |  |  |  |
|  |  | Azimute | Ângulo |  |  |  |  |  |  |  |

| Domínio | Propriedade | Subpropriedade | Tipo | Descrição | Nota | Exatidão | Integridade | Tipo de orig. | Pub. Res. | Res. da carta |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AITF |  |  |  | Notas relativas aos gráficos (informação aeronáutica em formato textual) |  |  |  |  |  |  |
|  | Não alinhamento entre as indicações de instrumento e de ângulo de aproximação |  | Texto |  |  |  |  |  |  |  |
|  | Descrição de aproximação falhada |  | Texto | Descrição do procedimento de aproximação falhada |  |  |  |  |  |  |
|  | Descrição de rota SID/STAR |  | Texto | Descrição textual do procedimento SID ou STAR |  |  |  |  |  |  |
|  | Gradiente de subida da aproximação falhada |  | Valor | O valor do gradiente de subida da aproximação no procedimento de aproximação |  |  |  |  |  |  |
|  | Nota CAT H |  | Texto |  |  |  |  |  |  |  |
|  | CAT D large |  | Texto |  |  |  |  |  |  |  |
|  | Autorização necessária (AR) |  | Texto | Indicação de RNP AR |  |  |  |  |  |  |
|  | Unidades de medição |  | Texto |  |  |  |  |  |  |  |
|  | GNSS, em vez de |  |  |  |  |  |  |  |  |  |
|  | Falha de comunicação |  | Texto | Descrição da falha de comunicação |  |  |  |  |  |  |
|  | Vigilância/radar necessário |  |  |  |  |  |  |  |  |  |
|  | Nota sobre a proximidade de obstáculos SID |  | Texto | Indicação, sempre que existam obstáculos na proximidade que não tenham sido tidos em conta na determinação do gradiente da conceção do procedimento publicado |  |  |  |  |  |  |
|  | Alinhamento de compensação |  |  |  |  |  |  |  |  |  |
|  | PDG superior a 3% |  |  |  |  |  |  |  |  |  |
