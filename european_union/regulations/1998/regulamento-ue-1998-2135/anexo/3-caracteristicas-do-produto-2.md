#### 3. Características do produto

A VU está ligada a um sensor de movimentos com o qual intercambia dados relativos à deslocação do veículo.

Os utilizadores identificam-se perante a VU por intermédio de cartões tacográficos.

A VU regista e armazena na sua memória (ou seja, memoriza) os dados relativos às actividades dos utilizadores, registando-os também nos cartões tacográficos.

A VU transmite (output) dados para um visor (display), uma impressora e outros dispositivos externos.

O ambiente (cenário) operacional da VU instalada num veículo é ilustrado pelo esquema seguinte:

*Figura 2* **Ambiente ou cenário operacional da VU**

As características gerais, funções e modos de funcionamento (ou de operação) da VU constam do anexo I B, secção II.

Os requisitos de funcionamento da VU são especificados no anexo I B, secção III.

A típica unidade-veículo é ilustrada pelo esquema seguinte:

*Figura 3* **Unidade-veículo típica (…) opcional**

De notar que, embora o mecanismo da impressora faça parte do TOE (objectivo de avaliação), o mesmo não acontece com o documento produzido em papel.

O típico ciclo de vida da VU é ilustrado pelo esquema seguinte:

*Figura 4* **Ciclo de vida típico de uma unidade-veículo**

Nesta secção, referem-se as ameaças susceptíveis de se apresentarem à VU.

T.Access Possibilidade de o utilizador tentar acesso a funções que lhe são defesas (por exemplo, obter acesso à função de calibração)

T.Identification Possibilidade de o utilizador tentar utilizar diversas identificações ou nenhuma identificação

T.Faults Falhas no equipamento informático, no suporte informático (suporte lógico) ou no processo de comunicação podem colocar a VU em condições imprevistas, comprometendo a sua segurança

T.Tests O recurso a modos de ensaio não validados ou a estratagemas pode comprometer a segurança da VU

T.Design Possibilidade de o utilizador tentar obter conhecimento ilícito de elementos conceptuais, através quer do material do fabricante (por furto, suborno, etc.) quer de desmontagem da unidade-veículo

T.Calibration_Parameters Possibilidade de o utilizador tentar utilizar equipamento mal calibrado (por modificação dos dados de calibração ou falhas de organização)

T.Card_Data_Exchange Possibilidade de o utilizador tentar modificar dados durante o seu intercâmbio entre a VU e os cartões tacográficos (adição, modificação, apagamento ou reprodução de sinal)

T.Clock Possibilidade de o utilizador tentar modificar o relógio interno

T.Environment Possibilidade de o utilizador comprometer a segurança da VU através de ataques ambientais (térmicos, electromagnéticos, ópticos, químicos, mecânicos, etc.)

T.Fake_Devices Possibilidade de o utilizador tentar conectar (ou seja, ligar) dispositivos falsificados (sensor de movimentos, cartões inteligentes) à VU

T.Hardware Possibilidade de o utilizador tentar modificar o equipamento informático da VU

T.Motion_Data Possibilidade de o utilizador tentar modificar os dados relativos ao movimento do veículo (adição, alteração, eliminação ou apagamento, reprodução do sinal)

T.Non_Activated Possibilidade de o utilizador utilizar equipamento não activado

T.Output_Data Possibilidade de o utilizador tentar modificar os dados saídos (para impressão, visualização ou descarregamento)

T.Power_Supply Possibilidade de o utilizador tentar anular os objectivos de segurança da VU mediante a modificação (por corte, redução ou acréscimo) da sua alimentação energética

T.Saturation Possibilidade de o utilizador tentar saturar a memória de dados (ainda que em utilização lícita), com o objectivo de apagar dados

T.Security_Data Possibilidade de o utilizador tentar obter conhecimento ilícito dos dados de segurança durante a geração, o transporte ou a memorização deles no equipamento

T.Software Possibilidade de o utilizador tentar modificar o suporte lógico instalado na VU

T.Stored_Data Possibilidade de o utilizador tentar modificar os dados memorizados (dados de segurança ou dados de utilização)

É o seguinte o principal objectivo de segurança do sistema tacográfico digital:

O.MainOs dados a verificar pelas autoridades responsáveis pelo controlo devem estar disponíveis e reflectir plenamente e com rigor as actividades dos condutores e dos veículos sujeitos a controlo, no atinente a condução, trabalho, disponibilidade, períodos de repouso e velocidade do veículo

Portanto, o objectivo de segurança da VU, que contribui para o objectivo de segurança genérico, é o seguinte:

O.VU_Main Os dados a medir e registar e posteriormente a verificar pelas autoridades responsáveis pelo controlo devem estar disponíveis e reflectir plenamente e com rigor as actividades dos condutores e dos veículos sujeitos a controlo, no atinente a condução, trabalho, disponibilidade, períodos de repouso e velocidade do veículo

O.VU_Export A VU deve poder exportar dados para meios externos de memorização de modo a possibilitar a verificação das suas integridade e autenticidade

São os seguintes os objectivos de segurança da VU, próprios das IT, que contribuem para os seus objectivos principais de segurança:

O.Access VU deve controlar o acesso dos utilizadores a funções e dados

O.Accountability VU deve recolher dados de responsabilização rigorosos

O.Audit A VU deve inspeccionar tentativas de sabotagem da sua segurança e detectar a correspondente relação com utilizadores associados

O.Authentication A VU deve autenticar os utilizadores e as entidades conectadas (se tiver de ser estabelecida uma via de confiança entre entidades)

O.Integrity A VU deve manter a integridade dos dados memorizados

O.Output A VU deve garantir que a transmissão ou saída (output) de dados reflicta com rigor os dados medidos ou memorizados

O.Processing A VU deve garantir o rigor do processo de entrada de dados de utilização

O.Reliability A VU deve proporcionar um serviço fiável

O.Secured_Data_Exchange A VU deve garantir segurança no intercâmbio de dados com os cartões tacográficos

Nesta secção, referem-se os requisitos físicos, humanos e processuais que contribuem para a segurança da VU.

M.Development No decurso do processo de criação, os criadores de unidades-veículo devem assegurar a atribuição de responsabilidades numa perspectiva de manutenção da segurança IT

M.Manufacturing No decurso do processo de fabrico, os fabricantes de unidades-veículo devem assegurar a atribuição de responsabilidades numa perspectiva de manutenção da segurança IT, bem como a protecção das VU contra ataques físicos susceptíveis de comprometer a segurança IT

M.Delivery Os fabricantes de unidades-veículo, os fabricantes e adaptadores de veículos e os centros de ensaio devem assegurar o manuseamento das VU não activadas de modo a não comprometer a segurança IT

M.Activation Uma vez instalada, a VU deve ser activada pelos fabricantes e adaptadores de veículos ou pelos centros de ensaio, antes de o veículo deixar a oficina onde foi efectuada a instalação

M.Sec_Data_Generation Os algoritmos de geração dos dados de segurança devem ser acessíveis exclusivamente a pessoal autorizado

M.Sec_Data_Transport Os dados de segurança devem ser gerados, transportados e inseridos na VU de um modo que preserve as suas confidencialidade e integridade

M.Card_Availability Os cartões tacográficos devem ser disponibilizados e entregues exclusivamente a pessoal autorizado

M.Driver_Card_Uniqueness Um condutor nunca pode ter em sua posse mais de um cartão válido de condutor

M.Card_Traceability A entrega de cartões deve ser rastreável (listas brancas, listas negras), com utilização de listas negras durante auditorias de segurança

M.Approved_Workshops A instalação, a calibração e a reparação do aparelho de controlo devem ser efectuadas por agentes adaptadores ou centros de ensaio providos da devida autorização

M.Regular_Inspections O aparelho de controlo deve ser sujeito a inspecção e calibração periódicas

M.Faithful_Calibration Os parâmetros pertinentes do veículo devem ser introduzidos no aparelho de controlo, durante a calibração, por agentes adaptadores ou centros de ensaio providos da devida autorização

M.Faithful_DriversOs condutores devem cumprir a regulamentação e agir responsavelmente (por exemplo, utilizar os respectivos cartões, seleccionar correctamente as actividades em caso de selecção manual, etc.)

M.ControlsDevem ser efectuados, com regularidade e aleatoriamente, controlos que incluam auditorias relativas à aplicação da legislação

M.Software_UpgradeAntes de executadas nas VU, as revisões do suporte lógico devem ser sujeitas a uma certificação de segurança
