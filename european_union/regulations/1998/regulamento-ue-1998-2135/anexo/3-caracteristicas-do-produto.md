#### 3. Características do produto

O sensor de movimentos destina-se a ser instalado em veículos de transporte rodoviário. A sua finalidade é proporcionar uma VU (unidade-veículo, ou seja, tacógrafo montado no veículo) com dados securizados representativos da velocidade de circulação do veículo e da distância por ele percorrida.

O sensor de movimentos está ligado por interface mecânica a uma parte do veículo cuja deslocação possa ser representativa da velocidade deste ou da distância que ele percorre. Pode localizar-se na caixa de velocidades ou em qualquer outra parte do veículo.

Em modo de funcionamento, o sensor de movimentos está ligado a uma VU.

Pode ser igualmente ligado a equipamento específico para objectivos de gestão (TBD pelo fabricante).

O típico sensor de movimentos é ilustrado pelo esquema seguinte:

*Figura 1* **Sensor de movimentos típico**

O típico ciclo de vida do sensor de movimentos é ilustrado pelo esquema seguinte:

*Figura 2* **Ciclo de vida típico de um sensor de movimentos**

Nesta secção, referem-se as ameaças susceptíveis de se apresentarem ao sensor de movimentos.

T.AccessPossibilidade de o utilizador tentar acesso a funções que lhe são defesas

T.Faults Falhas no equipamento informático, no suporte informático (suporte lógico) ou nos procedimentos de comunicação podem colocar o sensor de movimentos em condições imprevistas, comprometendo a sua segurança

T.Tests O recurso a modos de ensaio não validados ou a estratagemas pode comprometer a segurança do sensor de movimentos

T.Design Possibilidade de o utilizador tentar obter conhecimento ilícito de elementos conceptuais, através quer do material do fabricante (por furto, suborno, etc.) quer de desmontagem do sensor

T.Environment Possibilidade de o utilizador comprometer a segurança do sensor de movimentos através de ataques ambientais (térmicos, electromagnéticos, ópticos, químicos, mecânicos, etc.)

T.Hardware Possibilidade de o utilizador tentar modificar o equipamento informático do sensor de movimentos

T.Mechanical_Origin Possibilidade de o utilizador tentar manipular a instalação do sensor de movimentos (por exemplo, desaparafusando-o da caixa de velocidades)

T.Motion_Data Possibilidade de o utilizador tentar modificar os dados relativos ao movimento do veículo (adição, alteração, eliminação ou apagamento, reprodução do sinal)

T.Power_Supply Possibilidade de o utilizador tentar anular os objectivos de segurança do sensor de movimentos mediante a modificação (por corte, redução ou acréscimo) da sua alimentação energética

T.Security_Data Possibilidade de o utilizador tentar obter conhecimento ilícito dos dados de segurança durante a geração, o transporte ou a memorização deles no equipamento

T.Software Possibilidade de o utilizador tentar modificar o suporte lógico instalado no sensor de movimentos

T.Stored_Data Possibilidade de o utilizador tentar modificar os dados memorizados (dados de segurança ou dados de utilização)

É o seguinte o principal objectivo de segurança do sistema tacográfico digital:

O.MainOs dados a verificar pelas autoridades responsáveis pelo controlo devem estar disponíveis e reflectir plenamente e com rigor as actividades dos condutores e dos veículos sujeitos a controlo, no atinente a condução, trabalho, disponibilidade, períodos de repouso e velocidade do veículo

Portanto, o objectivo de segurança do sensor de movimentos que contribui para o objectivo de segurança genérico, é o seguinte:

O.Sensor_MainOs dados transmitidos pelo sensor de movimentos devem ser disponibilizados à VU para que esta determine plenamente e com rigor o movimento do veículo, em termos de velocidade e de distância percorrida

São os seguintes os objectivos de segurança do sensor de movimentos, próprios das IT, que contribuem para o objectivo de segurança genérico:

O.Access O sensor de movimentos deve controlar o acesso que as entidades conectadas têm a funções e dados

O.Audit O sensor de movimentos deve inspeccionar tentativas de ataque à sua segurança e detectar a correspondente relação com entidades associadas

O.Authentication O sensor de movimentos deve autenticar as entidades conectadas

O.Processing O sensor de movimentos deve garantir o rigor do processo de entrada de dados relativos ao movimento

O.Reliability O sensor de movimentos deve proporcionar um serviço fiável

O.Secured_Data_Exchange O sensor de movimentos deve garantir segurança no intercâmbio de dados com a VU

Nesta secção, referem-se os requisitos físicos, humanos e processuais que contribuem para a segurança do sensor de movimentos.

M.Development No decurso do processo de criação, os criadores de sensores de movimentos devem assegurar a atribuição de responsabilidades numa perspectiva de manutenção da segurança IT

M.Manufacturing No decurso do processo de fabrico, os fabricantes de sensores de movimentos devem assegurar a atribuição de responsabilidades numa perspectiva de manutenção da segurança IT, bem como a protecção dos sensores contra ataques físicos susceptíveis de comprometer a segurança IT

M.DeliveryOs fabricantes de sensores de movimentos, os fabricantes e adaptadores de veículos e os centros de ensaio devem assegurar o manuseamento dos sensores de modo a não comprometer a segurança IT

M.Sec_Data_Generation Os algoritmos de geração dos dados de segurança devem ser acessíveis exclusivamente a pessoal autorizado

M.Sec_Data_Transport Os dados de segurança devem ser gerados, transportados e inseridos no sensor de movimentos de um modo que preserve as suas confidencialidade e integridade

M.Approved_Workshops A instalação, a calibração e a reparação do aparelho de controlo devem ser efectuadas por agentes adaptadores ou centros de ensaio providos da devida autorização

M.Mechanical_Interface Devem ser fornecidos meios (por exemplo, selagem) para detectar interferências físicas com a interface mecânica

M.Regular_Inspections O aparelho de controlo deve ser sujeito a inspecção e calibração periódicas

M.ControlsDevem ser efectuados, com regularidade e aleatoriamente, controlos que incluam auditorias relativas à aplicação da legislação

M.Software_UpgradeAntes de executadas nos sensores de movimentos, as revisões do suporte lógico devem ser sujeitas a uma certificação de segurança
