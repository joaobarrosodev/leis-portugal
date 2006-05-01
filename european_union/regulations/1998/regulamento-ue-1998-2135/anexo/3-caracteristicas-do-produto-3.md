#### 3. Características do produto

Um cartão tacográfico é um cartão inteligente (ver referências IC PP e ES PP) que comporta uma aplicação destinada à sua utilização com o aparelho de controlo.

Funções básicas do cartão tacográfico:

— Memorizar os dados de identificação do cartão e do seu titular. Estes dados são utilizados pela unidade-veículo (VU) para identificar o titular do cartão, facultar correspondentemente funções e direitos de acesso a dados e assegurar a responsabilização do titular do cartão pelas suas actividades.

— Memorizar os dados relativos às actividades do titular do cartão, a incidentes e falhas e às actividades de controlo relacionadas com o titular.

Por conseguinte, um cartão tacográfico destina-se a ser utilizado por um dispositivo de interface na VU. Pode também ser utilizado por qualquer leitor de cartões (por exemplo, um computador pessoal), o qual deve dispor de direitos plenos de acesso à leitura de dados de utilização.

Na fase de utilizador final do ciclo de vida de um cartão tacográfico (fase 7 do ciclo, ver referência ES PP), as unidades-veículo podem somente escrever dados de utilização no cartão.

Os requisitos de funcionamento de um cartão tacográfico são especificados no anexo I B e no apêndice 2.

O ciclo de vida de um cartão tacográfico corresponde ao descrito na referência ES PP.

Para além das ameaças gerais aos cartões inteligentes enunciadas nas referências IC PP e ES PP, o cartão tacográfico pode enfrentar as seguintes:

A intenção última de um ataque consistirá em modificar os dados de utilização memorizados no TOE.

T.Ident_Data Uma modificação bem sucedida nos dados de identificação guardados pelo TOE (por exemplo, dados sobre o tipo e o prazo de validade do cartão ou sobre a identificação do seu titular) permitiria a utilização fraudulenta do TOE e constituiria uma ameaça drástica ao objectivo global de segurança do sistema.

T.Activity_Data Uma modificação bem sucedida nos dados de actividade memorizados no TOE constituiria uma ameaça à segurança do TOE.

T.Data_Exchange Uma modificação bem sucedida (adição, apagamento, alteração) nos dados relativos à actividade, durante as suas importação ou exportação, constituiria uma ameaça à segurança do TOE.

Os activos do TOE podem ser atacados através das seguintes vias:

— tentativa de obtenção de conhecimento ilícito sobre o equipamento informático e o suporte lógico do TOE e, em especial, sobre os seus dados ou funções de segurança. O conhecimento ilícito pode ser obtido por meio de ataques ao material de projecto ou de fabrico (furto, suborno, etc.) ou por meio do exame directo do TOE (ensaio físico, análise de inferência, etc.);

— aproveitamento de fragilidades na concepção ou na construção do TOE (erros no equipamento informático e no suporte lógico, falhas de transmissão, erros induzidos no TOE por pressões ambientais, vulnerabilidades nas funções de segurança, como procedimentos de autenticação, controlo do acesso a dados, operações criptográficas, etc.);

— modificação do TOE ou das suas funções de segurança por meio de ataques físicos, eléctricos ou lógicos ou combinações deles.

É o seguinte o principal objectivo de segurança do sistema tacográfico digital:

O.MainOs dados a verificar pelas autoridades responsáveis pelo controlo devem estar disponíveis e reflectir plenamente e com rigor as actividades dos condutores e dos veículos sujeitos a controlo, no atinente a condução, trabalho, disponibilidade, períodos de repouso e velocidade do veículo.

Portanto, o objectivo de segurança do TOE, que contribui para aquele objectivo de segurança genérico, é o seguinte:

O.Card_Identification_Data O TOE deve preservar os dados de identificação do cartão e do titular do cartão, memorizados durante o processo de personalização do cartão.

O.Card_Activity_Storage O TOE deve preservar os dados de utilização memorizados no cartão pelas unidades-veículo.

Para além dos objectivos genéricos de segurança dos cartões inteligentes, enunciados nas referências IC PP e ES PP, são os seguintes os objectivos de segurança do TOE, próprios das IT, que contribuem para os objectivos genéricos de segurança do TOE durante a fase de utilizador final do seu ciclo de vida:

O.Data_Access O TOE deve limitar a unidades-veículo autenticadas os direitos de acesso à escrita de dados de utilização.

O.Secure_Communications Sempre que a aplicação o exija, o TOE deve poder apoiar protocolos e procedimentos de comunicação segura entre o cartão e o dispositivo de interface.

Os requisitos físicos, humanos e processuais que contribuem para a segurança do TOE constam das referências IC PP e ES PP (capítulos relativos aos objectivos de segurança para o ambiente).
