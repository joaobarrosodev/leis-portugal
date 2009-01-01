### Exigências para cada processo

1. A sequência das mensagens para processos relativos a uma conta ou a emissões verificadas será a seguinte: a) o representante autorizado de uma conta apresentará um pedido ao administrador do registo em causa; b) o administrador do registo atribuirá ao pedido um código de identificação de correlação único que incluirá os elementos constantes do anexo VI; [▼M1](http://publications.europa.eu/resource/celex/32007R0916) c) Se os processos forem concluídos através do intercâmbio de dados passando pelo diário independente de operações da CQNUAC, a partir do qual são transmitidos ao diário independente de operações da Comunidade, o administrador de registo activará a operação adequada no serviço web de gestão de conta do diário independente de operações da CQNUAC. Nos restantes casos, o administrador de registo activará a operação adequada no serviço web de gestão de conta do diário independente de operações da Comunidade; [▼B](http://publications.europa.eu/resource/celex/32004R2216) d) o diário independente de operações da Comunidade validará o pedido através da activação da função adequada de validação no diário independente de operações da Comunidade; e) se a validação do pedido for bem sucedida e, consequentemente, este for aceite, o diário independente de operações da Comunidade corrigirá as informações que possui em conformidade com o pedido; f) o diário independente de operações da Comunidade activará a função «receber resultado de operação de conta» (*receiveAccountOperationOutcome*) no serviço Web de gestão de conta do registo que enviou o pedido, notificando o registo do êxito da validação do pedido e da sua consequente aceitação ou do facto de ter sido encontrada uma discrepância no pedido e da sua consequente recusa; g) se a validação do pedido for bem sucedida e, consequentemente, o pedido for aceite, o administrador de registo que enviou o pedido corrigirá as informações contidas no registo, em conformidade com o pedido validado; caso contrário, se tiver sido encontrada uma discrepância no pedido e, consequentemente, este for rejeitado, o administrador do registo que enviou o pedido não corrigirá as informações inscritas no registo em conformidade com o pedido rejeitado. Quadro VIII-1: Gráfico da sequência das mensagens para processos relativos a uma conta ou a emissões verificadas

2. Se os processos forem concluídos através do intercâmbio de dados passando pelo diário independente de operações da Comunidade, a partir do qual são transmitidos ao diário independente de operações da CQNUAC, o administrador de registo que envia o pedido deve receber do diário independente de operações da CQNUAC um aviso de recepção no prazo de 60 segundos e do diário independente de operações da Comunidade uma notificação da validação no prazo de 24 horas. Nos restantes casos, o administrador de registo que envia o pedido deve receber do diário independente de operações da Comunidade um aviso de recepção no prazo de 60 segundos e uma notificação da validação no prazo de 24 horas.

3. O estado do processo durante a sequência das mensagens será o seguinte: Quadro VIII-2: Gráfico do estado para processos relativos a uma conta ou a emissões verificadas

| 4. | As componentes e funções utilizadas durante a sequência das mensagens são apresentadas nos gráficos VIII-3 a VIII-18. As funções de âmbito público serão executadas conforme especificado. As funções de âmbito privado têm fins meramente informativos. As entradas de todas as funções foram estruturadas de forma a corresponder aos requisitos de forma e conteúdo, descritos usando uma linguagem para descrições de serviços Web e estabelecidos nas especificações funcionais e técnicas para as normas de intercâmbio de dados entre sistemas de registo no âmbito do Protocolo de Quioto, elaboradas em conformidade com a Decisão 24/CP.8 da Conferência das Partes na CQNUAC. Foi utilizado um asterisco «(*)» para indicar o facto de um elemento poder aparecer várias vezes como entrada. Quadro VIII-3: Componentes e funções para processos relativos a uma conta ou a emissões verificadas Componente Função Âmbito MgmtOfAccountWS CreateAccount() Público UpdateAccount() Público CloseAccount() Público UpdateVerifiedEmissions() Público ReceiveAccountOperationOutcome() Público AccountManagement ValidateAccountCreation() Privado CreateAccount() Privado ValidateAccountUpdate() Privado UpdateAccount() Privado ValidateAccountClosure() Privado CloseAccount() Privado ValidateVerifiedEmissionsUpdate() Privado UpdateVerifiedEmissions() Privado Data Validation AuthenticateMessage() Privado CheckVersion() Privado DataFormatsChecks() Privado Quadro VIII-4: Componente MgmtOfAccountWS Objectivo Esta componente destina-se a tratar pedidos de gestão de contas e emissões verificadas do serviço Web Funções disponibilizadas pelos serviços Web CreateAccount() Tratamento dos pedidos de criação de conta UpdateAccount() Tratamento dos pedidos de actualização de conta CloseAccount() Tratamento dos pedidos de encerramento de conta UpdateVerifiedEmissions() Tratamento dos pedidos de actualização de emissões verificadas ReceiveAccountOperationOutcome() Recepção do resultado (aceite ou rejeitado — «*accepted*» ou «*rejected*») de uma operação de conta (criação, actualização…) Outras funções Não aplicável Funcionalidades Diário independente de operações da Comunidade (para todas as funções) e registo (exclusivamente para a função «ReceiveAccountOperationOutcome» (receber resultado de operação de conta) Quadro VIII-5: Função MgmtOfAccountWS.CreateAccount() Objectivo Esta função recebe um pedido de criação de conta. O diário independente de operações da Comunidade autentica o registo iniciador (Originating Registry) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta, indicando a causa do erro. Se a pessoa (People) não for uma pessoa singular, o seu nome deve ser inscrito no parâmetro «LastName» (apelido). O parâmetro «PersonIdentifier» indica o código de identificação do titular da conta, que inclui os elementos constantes do anexo VI. O parâmetro «IdentifierInRegistry» indica o identificador alfanumérico da conta especificado pelo titular da conta, em conformidade com os anexos III e IV. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório *Account* (*) Obrigatório AccountType Obrigatório AccountIdentifier Obrigatório IdentifierInReg Obrigatório CommitmentPeriod *Facultativo* *Installation* Facultativo InstallationIdentifier Obrigatório PermitIdentifier Obrigatório Name Obrigatório MainActivityType Obrigatório Country Obrigatório PostalCode Obrigatório City Obrigatório Address1 Obrigatório Address2 Facultativo ParentCompany Facultativo SubsidiaryCompany Facultativo EPERIdentification Facultativo Latitude Facultativo Longitude Facultativo ContactPeople (see People) Obrigatório *People* (*) Obrigatório RelationshipCode Obrigatório PersonIdentifier Obrigatório FirstName Facultativo LastName Obrigatório Country Obrigatório PostalCode Obrigatório City Obrigatório Address1 Obrigatório Address2 Facultativo PhoneNumber1 Obrigatório PhoneNumber2 Obrigatório [▼M1](http://publications.europa.eu/resource/celex/32007R0916) FaxNumber Facultativo [▼B](http://publications.europa.eu/resource/celex/32004R2216) Email Obrigatório Parâmetros de saída Result Identifier Obrigatório Response Code Facultativo Utilizações — AuthenticateMessage — WriteToFile — CheckVersion Utilizado por Não aplicável (activado como um serviço Web) Quadro VIII-6: Função MgmtOfAccountWS.UpdateAccount() Objectivo Esta função recebe um pedido de actualização de conta. O diário independente de operações da Comunidade autentica o registo iniciador (Originating Registry) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta, indicando a causa do erro. Se a pessoa (People) não for uma pessoa singular, o seu nome deve ser inscrito no parâmetro «LastName» (apelido). O parâmetro «PersonIdentifier» indica o código de identificação do titular da conta, que inclui os elementos constantes do anexo VI. O parâmetro «IdentifierInRegistry» indica o identificador alfanumérico da conta especificado pelo titular da conta, em conformidade com os anexos III e IV. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório *Account* (*) Obrigatório AccountIdentifier Obrigatório IdentifierInReg Facultativo *Installation* Facultativo PermitIdentifier Facultativo Name Facultativo MainActivityType Facultativo Country Facultativo PostalCode Facultativo City Facultativo Address1 Facultativo Address2 Facultativo ParentCompany Facultativo SubsidiaryCompany Facultativo EPERIdentification Facultativo Latitude Facultativo Longitude Facultativo ContactPeople (see People) Facultativo *People* (*) Facultativo Action Obrigatório RelationshipCode Obrigatório PersonIdentifier Obrigatório FirstName Facultativo LastName Facultativo Country Facultativo PostalCode Facultativo City Facultativo Address1 Facultativo Address2 Facultativo PhoneNumber1 Facultativo PhoneNumber2 Facultativo FaxNumber Facultativo Email Facultativo Parâmetros de saída Result Identifier Obrigatório Response Code Facultativo Utilizações — AuthenticateMessage — WriteToFile — CheckVersion Utilizado por Não aplicável (activado como um serviço Web) Quadro VIII-7: Função MgmtOfAccountWS.CloseAccount() Objectivo Esta função recebe um pedido de encerramento de conta. O diário independente de operações da Comunidade autentica o registo iniciador (Originating Registry) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta, indicando a causa do erro. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório Account (*) Obrigatório AccountIdentifier Obrigatório Parâmetros de saída Result Identifier Obrigatório Response Code Facultativo Utilizações — AuthenticateMessage — WriteToFile — CheckVersion Utilizado por Não aplicável (activado como um serviço Web) Quadro VIII-8: Função MgmtOfAccountWS.UpdateVerifiedEmissions() Objectivo Esta função recebe um pedido de actualização de emissões verificadas. O diário independente de operações da Comunidade autentica o registo iniciador (Originating Registry) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta, indicando a causa do erro. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório *VerifiedEmissions* (*) Obrigatório Year Obrigatório *Installations* (*) Obrigatório InstallationIdentifier Obrigatório VerifiedEmission Obrigatório Parâmetros de saída Result Identifier Obrigatório Response Code Facultativo Utilizações — AuthenticateMessage — WriteToFile — CheckVersion Utilizado por Não aplicável (activado como um serviço Web) Quadro VIII-9: Função MgmtOfAccountWS.ReceiveAccountOperationOutcome() Objectivo Esta função recebe um resultado de uma operação de gestão de conta. [**►M1**](http://publications.europa.eu/resource/celex/32007R0916) O registo iniciador (Originating Registry) autentica o diário independente de operações da CQNUAD (ou o diário independente de operações da Comunidade, se todos os processos referidos no anexo VIII forem concluídos através do intercâmbio de dados passando pelo diário independente de operações da Comunidade) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão do diário de operações através da activação da função CheckVersion() (controlar versão).**◄** Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta, indicando a causa do erro. A lista de códigos de resposta só é formada por pares (o identificador da conta ou da instalação com um código de resposta conexo) se o resultado for «0» para qualquer outra causa de erro. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório Outcome Obrigatório Response List Facultativo Parâmetros de saída Result Identifier Obrigatório Response Code Facultativo Utilizações — AuthenticateMessage — WriteToFile — CheckVersion Utilizado por Não aplicável (activado como um serviço Web) Quadro VIII-10: Componente AccountManagement Objectivo Esta componente destina-se a proporcionar as funções de validação e actualização para a gestão de contas e emissões verificadas. Funções disponibilizadas pelos serviços Web Não aplicável Outras funções ValidateAccountCreation() Valida a abertura de uma conta ValidateAccountUpdate() Valida a actualização de uma conta ValidateAccountClosure() Valida o encerramento de uma conta ValidateVerifiedEmissionsUpdate() Valida uma actualização de emissões verificadas CreateAccount() Cria contas UpdateAccount() Actualiza contas CloseAccount() Encerra contas UpdateVerifiedEmissions() Actualiza emissões verificadas para instalações Funcionalidades Diário de operações (todas as funções), registo (com fins meramente informativos) Quadro VIII-11: Função ManagementOfAccount.ValidateAccountCreation() Objectivo Esta função valida um pedido de criação de conta. Se um teste de validação falhar, o identificador de conta e o código de resposta serão juntos à lista dos códigos de resposta. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório *Account* (*) Obrigatório AccountType Obrigatório AccountIdentifier Obrigatório IdentifierInReg Obrigatório CommitmentPeriod Facultativo *Installation* Facultativo InstallationIdentifier Obrigatório PermitIdentifier Obrigatório Name Obrigatório MainActivityType Obrigatório Country Obrigatório PostalCode Obrigatório City Obrigatório Address1 Obrigatório Address2 Facultativo ParentCompany Facultativo SubsidiaryCompany Facultativo EPERIdentification Facultativo Latitude Facultativo Longitude Facultativo ContactPeople (see People) Obrigatório *People* (*) Obrigatório RelationshipCode Obrigatório PersonIdentifier Obrigatório FirstName Facultativo LastName Obrigatório Country Obrigatório PostalCode Obrigatório City Obrigatório Address1 Obrigatório Address2 Facultativo PhoneNumber1 Obrigatório PhoneNumber2 Facultativo [▼M1](http://publications.europa.eu/resource/celex/32007R0916) FaxNumber Facultativo [▼B](http://publications.europa.eu/resource/celex/32004R2216) Email Facultativo Parâmetros de saída Result Identifier Obrigatório Response List Facultativo Mensagens De 7101 a 7110; de 7122 a 7160; [**►M1**](http://publications.europa.eu/resource/celex/32007R0916) 7162.**◄** Quadro VIII-12: Função ManagementOfAccount.CreateAccount() Objectivo Esta função cria contas. Para cada conta: cria a conta e os dados pormenorizados a ela relativos; cria todas as pessoas (People) ligadas à conta e os dados pormenorizados, caso ainda não existam, ligando-os à conta; actualiza todas as informações relativas às pessoas (People) existentes ligadas à conta; cria a instalação e os dados pormenorizados a ela relativos, caso uma instalação esteja ligada à conta; cria todas as pessoas (People) ligadas à instalação (a pessoa de contacto), caso ainda não existam; actualiza todas as informações relativas às pessoas (People) que já existam e estejam ligadas à conta. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório *Account* (*) Obrigatório AccountType Obrigatório AccountIdentifier Obrigatório IdentifierInReg Obrigatório CommitmentPeriod Facultativo *Installation* Facultativo InstallationIdentifier Obrigatório PermitIdentifier Obrigatório [▼M1](http://publications.europa.eu/resource/celex/32007R0916) PermitDate Obrigatório [▼B](http://publications.europa.eu/resource/celex/32004R2216) Name Obrigatório MainActivityType Obrigatório Country Obrigatório PostalCode Obrigatório City Obrigatório Address1 Obrigatório Address2 Facultativo ParentCompany Facultativo SubsidiaryCompany Facultativo EPERIdentification Facultativo Latitude Facultativo Longitude Facultativo ContactPeople (see People) Obrigatório *People* (*) Obrigatório RelationshipCode Obrigatório PersonIdentifier Obrigatório FirstName Facultativo LastName Obrigatório Country Obrigatório PostalCode Obrigatório City Obrigatório Address1 Obrigatório Address2 Facultativo PhoneNumber1 Obrigatório PhoneNumber2 Facultativo [▼M1](http://publications.europa.eu/resource/celex/32007R0916) FaxNumber Facultativo [▼B](http://publications.europa.eu/resource/celex/32004R2216) Email Facultativo Parâmetros de saída Result Identifier Obrigatório Utilizações Não aplicável. Utilizado por Não aplicável (activado como um serviço Web) Quadro VIII-13: Função AccountManagement.ValidateAccountUpdate() Objectivo Esta função valida um pedido de actualização de conta. Se um teste de validação falhar, o identificador de conta e o código de resposta serão juntos à lista dos códigos de resposta. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório *Account* (*) Obrigatório AccountIdentifier Obrigatório IdentifierInReg Facultativo *Installation* Facultativo PermitIdentifier Facultativo [▼M1](http://publications.europa.eu/resource/celex/32007R0916) PermitDate Facultativo [▼B](http://publications.europa.eu/resource/celex/32004R2216) Name Facultativo MainActivityType Facultativo Country Facultativo PostalCode Facultativo City Facultativo Address1 Facultativo Address2 Facultativo ParentCompany Facultativo SubsidiaryCompany Facultativo EPERIdentification Facultativo Latitude Facultativo Longitude Facultativo ContactPeople (see People) Facultativo *People* (*) Facultativo Action Obrigatório RelationshipCode Obrigatório PersonIdentifier Obrigatório FirstName Facultativo LastName Facultativo Country Facultativo PostalCode Facultativo City Facultativo Address1 Facultativo Address2 Facultativo PhoneNumber1 Facultativo PhoneNumber2 Facultativo FaxNumber Facultativo Email Facultativo Parâmetros de saída Result Identifier Obrigatório Response List Facultativo Mensagens De 7102 a 7107; de 7111 a 7113; 7120; 7122; 7124; de 7126 a 7158. Quadro VIII-14: Função ManagementOfAccount.UpdateAccount() Objectivo Esta função actualiza os dados pormenorizados relativos às contas. Se a acção for «Add» (acrescentar) para cada ligação a acrescentar: se a pessoa (People) já existia, e se necessário, a função actualiza os dados pormenorizados a ela relativos; caso contrário, cria a pessoa (People) e liga-a à conta. Se a acção for «Update» (actualizar) actualiza os dados pormenorizados relativos a todas as pessoas (People) a actualizar ligadas à conta. Se a acção for «Delete» (suprimir) apaga a ligação entre a pessoa (People) e a conta (por exemplo, a eliminação de um representante autorizado adicional). Caso exista uma instalação ligada à conta, e se necessário, actualiza os dados pormenorizados relativos à instalação. Caso tenham sido apresentados, actualiza os dados pormenorizados relativos às pessoas (People) ligadas à instalação (através das mesmas acções «Add», «Update» e «Delete»). Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório *Account* (*) Obrigatório AccountType Obrigatório AccountIdentifier Obrigatório IdentifierInReg Obrigatório *Installation* Facultativo InstallationIdentifier Obrigatório PermitIdentifier Obrigatório [▼M1](http://publications.europa.eu/resource/celex/32007R0916) PermitDate Facultativo [▼B](http://publications.europa.eu/resource/celex/32004R2216) Name Obrigatório MainActivityType Obrigatório Country Obrigatório PostalCode Obrigatório City Obrigatório Address1 Obrigatório Address2 Facultativo ParentCompany Facultativo SubsidiaryCompany Facultativo EPERIdentification Facultativo Latitude Facultativo Longitude Facultativo ContactPeople (see People) Obrigatório *People* (*) Obrigatório RelationshipCode Obrigatório PersonIdentifier Obrigatório FirstName Facultativo LastName Obrigatório Country Obrigatório PostalCode Obrigatório City Obrigatório Address1 Obrigatório Address2 Facultativo PhoneNumber1 Facultativo PhoneNumber2 Facultativo FaxNumber Facultativo Email Facultativo Parâmetros de saída Result Identifier Obrigatório Utilizações Não aplicável Utilizado por Não aplicável (activado como um serviço Web) Quadro VIII-15: Função ManagementOfAccount.ValidateAccountClosure() Objectivo Esta função valida uma operação de encerramento de conta. Se um teste de validação falhar, o identificador de conta e o código de resposta serão juntos à lista dos códigos de resposta. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório Account (*) Obrigatório Objectivo AccountIdentifier Obrigatório Parâmetros de saída Result Identifier Obrigatório Response List Facultativo Mensagens 7111; de 7114 a 7115; 7117; de 7153 a 7156; 7158; [**►M1**](http://publications.europa.eu/resource/celex/32007R0916) 7161.**◄** Quadro VIII-16: Função ManagementOfAccount.CloseAccount() Objectivo Esta função encerra uma ou mais contas fixando o termo do prazo de validade da(s) conta(s) a encerrar na data corrente. Parâmetros de entrada Registry Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório *Account* (*) Obrigatório AccountIdentifier Obrigatório Parâmetros de saída Result Identifier Obrigatório Quadro VIII-17: Função ManagementOfAccount.ValidateVerifiedEmissionsUpdate() Objectivo Esta função valida uma actualização de emissões verificadas. Se um teste de validação falhar, o identificador da instalação e o código de resposta serão juntos à lista dos códigos de resposta. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório *VerifiedEmissions* (*) Obrigatório Year Obrigatório *Installations* (*) Obrigatório InstallationIdentifier Obrigatório VerifiedEmission Obrigatório Parâmetros de saída Result Identifier Obrigatório Response List Facultativo Mensagens De 7118 a 7119; de 7152 to 7156; 7159; [**►M1**](http://publications.europa.eu/resource/celex/32007R0916) 7525.**◄** Quadro VIII-18: Função ManagementOfAccount.UpdateVerifiedEmissions Objectivo Actualiza as emissões verificadas relativamente ao ano e às instalações especificadas. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório *VerifiedEmissions* (*) Obrigatório Year Obrigatório *Installations* (*) Obrigatório InstallationIdentifier Obrigatório VerifiedEmission Obrigatório Parâmetros de saída Result Identifier Obrigatório |  |
| --- | --- | --- |
| Componente | Função | Âmbito |
| MgmtOfAccountWS | CreateAccount() | Público |
| UpdateAccount() | Público |  |
| CloseAccount() | Público |  |
| UpdateVerifiedEmissions() | Público |  |
| ReceiveAccountOperationOutcome() | Público |  |
| AccountManagement | ValidateAccountCreation() | Privado |
| CreateAccount() | Privado |  |
| ValidateAccountUpdate() | Privado |  |
| UpdateAccount() | Privado |  |
| ValidateAccountClosure() | Privado |  |
| CloseAccount() | Privado |  |
| ValidateVerifiedEmissionsUpdate() | Privado |  |
| UpdateVerifiedEmissions() | Privado |  |
| Data Validation | AuthenticateMessage() | Privado |
| CheckVersion() | Privado |  |
| DataFormatsChecks() | Privado |  |
| Objectivo |  |  |
| Esta componente destina-se a tratar pedidos de gestão de contas e emissões verificadas do serviço Web |  |  |
| Funções disponibilizadas pelos serviços Web |  |  |
| CreateAccount() | Tratamento dos pedidos de criação de conta |  |
| UpdateAccount() | Tratamento dos pedidos de actualização de conta |  |
| CloseAccount() | Tratamento dos pedidos de encerramento de conta |  |
| UpdateVerifiedEmissions() | Tratamento dos pedidos de actualização de emissões verificadas |  |
| ReceiveAccountOperationOutcome() | Recepção do resultado (aceite ou rejeitado — «*accepted*» ou «*rejected*») de uma operação de conta (criação, actualização…) |  |
| Outras funções |  |  |
| Não aplicável |  |  |
| Funcionalidades |  |  |
| Diário independente de operações da Comunidade (para todas as funções) e registo (exclusivamente para a função «ReceiveAccountOperationOutcome» (receber resultado de operação de conta) |  |  |
| Objectivo |  |  |
| Esta função recebe um pedido de criação de conta. O diário independente de operações da Comunidade autentica o registo iniciador (Originating Registry) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta, indicando a causa do erro. Se a pessoa (People) não for uma pessoa singular, o seu nome deve ser inscrito no parâmetro «LastName» (apelido). O parâmetro «PersonIdentifier» indica o código de identificação do titular da conta, que inclui os elementos constantes do anexo VI. O parâmetro «IdentifierInRegistry» indica o identificador alfanumérico da conta especificado pelo titular da conta, em conformidade com os anexos III e IV. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| *Account* (*) | Obrigatório |  |
| AccountType | Obrigatório |  |
| AccountIdentifier | Obrigatório |  |
| IdentifierInReg | Obrigatório |  |
| CommitmentPeriod | *Facultativo* |  |
| *Installation* | Facultativo |  |
| InstallationIdentifier | Obrigatório |  |
| PermitIdentifier | Obrigatório |  |
| Name | Obrigatório |  |
| MainActivityType | Obrigatório |  |
| Country | Obrigatório |  |
| PostalCode | Obrigatório |  |
| City | Obrigatório |  |
| Address1 | Obrigatório |  |
| Address2 | Facultativo |  |
| ParentCompany | Facultativo |  |
| SubsidiaryCompany | Facultativo |  |
| EPERIdentification | Facultativo |  |
| Latitude | Facultativo |  |
| Longitude | Facultativo |  |
| ContactPeople (see People) | Obrigatório |  |
| *People* (*) | Obrigatório |  |
| RelationshipCode | Obrigatório |  |
| PersonIdentifier | Obrigatório |  |
| FirstName | Facultativo |  |
| LastName | Obrigatório |  |
| Country | Obrigatório |  |
| PostalCode | Obrigatório |  |
| City | Obrigatório |  |
| Address1 | Obrigatório |  |
| Address2 | Facultativo |  |
| PhoneNumber1 | Obrigatório |  |
| PhoneNumber2 | Obrigatório |  |
| [▼M1](http://publications.europa.eu/resource/celex/32007R0916) |  |  |
| FaxNumber | Facultativo |  |
| [▼B](http://publications.europa.eu/resource/celex/32004R2216) |  |  |
| Email | Obrigatório |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response Code | Facultativo |  |
| Utilizações |  |  |
| — AuthenticateMessage — WriteToFile — CheckVersion |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço Web) |  |  |
| Objectivo |  |  |
| Esta função recebe um pedido de actualização de conta. O diário independente de operações da Comunidade autentica o registo iniciador (Originating Registry) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta, indicando a causa do erro. Se a pessoa (People) não for uma pessoa singular, o seu nome deve ser inscrito no parâmetro «LastName» (apelido). O parâmetro «PersonIdentifier» indica o código de identificação do titular da conta, que inclui os elementos constantes do anexo VI. O parâmetro «IdentifierInRegistry» indica o identificador alfanumérico da conta especificado pelo titular da conta, em conformidade com os anexos III e IV. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| *Account* (*) | Obrigatório |  |
| AccountIdentifier | Obrigatório |  |
| IdentifierInReg | Facultativo |  |
| *Installation* | Facultativo |  |
| PermitIdentifier | Facultativo |  |
| Name | Facultativo |  |
| MainActivityType | Facultativo |  |
| Country | Facultativo |  |
| PostalCode | Facultativo |  |
| City | Facultativo |  |
| Address1 | Facultativo |  |
| Address2 | Facultativo |  |
| ParentCompany | Facultativo |  |
| SubsidiaryCompany | Facultativo |  |
| EPERIdentification | Facultativo |  |
| Latitude | Facultativo |  |
| Longitude | Facultativo |  |
| ContactPeople (see People) | Facultativo |  |
| *People* (*) | Facultativo |  |
| Action | Obrigatório |  |
| RelationshipCode | Obrigatório |  |
| PersonIdentifier | Obrigatório |  |
| FirstName | Facultativo |  |
| LastName | Facultativo |  |
| Country | Facultativo |  |
| PostalCode | Facultativo |  |
| City | Facultativo |  |
| Address1 | Facultativo |  |
| Address2 | Facultativo |  |
| PhoneNumber1 | Facultativo |  |
| PhoneNumber2 | Facultativo |  |
| FaxNumber | Facultativo |  |
| Email | Facultativo |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response Code | Facultativo |  |
| Utilizações |  |  |
| — AuthenticateMessage — WriteToFile — CheckVersion |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço Web) |  |  |
| Objectivo |  |  |
| Esta função recebe um pedido de encerramento de conta. O diário independente de operações da Comunidade autentica o registo iniciador (Originating Registry) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta, indicando a causa do erro. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| Account (*) | Obrigatório |  |
| AccountIdentifier | Obrigatório |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response Code | Facultativo |  |
| Utilizações |  |  |
| — AuthenticateMessage — WriteToFile — CheckVersion |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço Web) |  |  |
| Objectivo |  |  |
| Esta função recebe um pedido de actualização de emissões verificadas. O diário independente de operações da Comunidade autentica o registo iniciador (Originating Registry) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta, indicando a causa do erro. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| *VerifiedEmissions* (*) | Obrigatório |  |
| Year | Obrigatório |  |
| *Installations* (*) | Obrigatório |  |
| InstallationIdentifier | Obrigatório |  |
| VerifiedEmission | Obrigatório |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response Code | Facultativo |  |
| Utilizações |  |  |
| — AuthenticateMessage — WriteToFile — CheckVersion |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço Web) |  |  |
| Objectivo |  |  |
| Esta função recebe um resultado de uma operação de gestão de conta. [**►M1**](http://publications.europa.eu/resource/celex/32007R0916) O registo iniciador (Originating Registry) autentica o diário independente de operações da CQNUAD (ou o diário independente de operações da Comunidade, se todos os processos referidos no anexo VIII forem concluídos através do intercâmbio de dados passando pelo diário independente de operações da Comunidade) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão do diário de operações através da activação da função CheckVersion() (controlar versão).**◄** Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta, indicando a causa do erro. A lista de códigos de resposta só é formada por pares (o identificador da conta ou da instalação com um código de resposta conexo) se o resultado for «0» para qualquer outra causa de erro. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| Outcome | Obrigatório |  |
| Response List | Facultativo |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response Code | Facultativo |  |
| Utilizações |  |  |
| — AuthenticateMessage — WriteToFile — CheckVersion |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço Web) |  |  |
| Objectivo |  |  |
| Esta componente destina-se a proporcionar as funções de validação e actualização para a gestão de contas e emissões verificadas. |  |  |
| Funções disponibilizadas pelos serviços Web |  |  |
| Não aplicável |  |  |
| Outras funções |  |  |
| ValidateAccountCreation() | Valida a abertura de uma conta |  |
| ValidateAccountUpdate() | Valida a actualização de uma conta |  |
| ValidateAccountClosure() | Valida o encerramento de uma conta |  |
| ValidateVerifiedEmissionsUpdate() | Valida uma actualização de emissões verificadas |  |
| CreateAccount() | Cria contas |  |
| UpdateAccount() | Actualiza contas |  |
| CloseAccount() | Encerra contas |  |
| UpdateVerifiedEmissions() | Actualiza emissões verificadas para instalações |  |
| Funcionalidades |  |  |
| Diário de operações (todas as funções), registo (com fins meramente informativos) |  |  |
| Objectivo |  |  |
| Esta função valida um pedido de criação de conta. Se um teste de validação falhar, o identificador de conta e o código de resposta serão juntos à lista dos códigos de resposta. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| *Account* (*) | Obrigatório |  |
| AccountType | Obrigatório |  |
| AccountIdentifier | Obrigatório |  |
| IdentifierInReg | Obrigatório |  |
| CommitmentPeriod | Facultativo |  |
| *Installation* | Facultativo |  |
| InstallationIdentifier | Obrigatório |  |
| PermitIdentifier | Obrigatório |  |
| Name | Obrigatório |  |
| MainActivityType | Obrigatório |  |
| Country | Obrigatório |  |
| PostalCode | Obrigatório |  |
| City | Obrigatório |  |
| Address1 | Obrigatório |  |
| Address2 | Facultativo |  |
| ParentCompany | Facultativo |  |
| SubsidiaryCompany | Facultativo |  |
| EPERIdentification | Facultativo |  |
| Latitude | Facultativo |  |
| Longitude | Facultativo |  |
| ContactPeople (see People) | Obrigatório |  |
| *People* (*) | Obrigatório |  |
| RelationshipCode | Obrigatório |  |
| PersonIdentifier | Obrigatório |  |
| FirstName | Facultativo |  |
| LastName | Obrigatório |  |
| Country | Obrigatório |  |
| PostalCode | Obrigatório |  |
| City | Obrigatório |  |
| Address1 | Obrigatório |  |
| Address2 | Facultativo |  |
| PhoneNumber1 | Obrigatório |  |
| PhoneNumber2 | Facultativo |  |
| [▼M1](http://publications.europa.eu/resource/celex/32007R0916) |  |  |
| FaxNumber | Facultativo |  |
| [▼B](http://publications.europa.eu/resource/celex/32004R2216) |  |  |
| Email | Facultativo |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response List | Facultativo |  |
| Mensagens |  |  |
| De 7101 a 7110; de 7122 a 7160; [**►M1**](http://publications.europa.eu/resource/celex/32007R0916) 7162.**◄** |  |  |
| Objectivo |  |  |
| Esta função cria contas. Para cada conta: cria a conta e os dados pormenorizados a ela relativos; cria todas as pessoas (People) ligadas à conta e os dados pormenorizados, caso ainda não existam, ligando-os à conta; actualiza todas as informações relativas às pessoas (People) existentes ligadas à conta; cria a instalação e os dados pormenorizados a ela relativos, caso uma instalação esteja ligada à conta; cria todas as pessoas (People) ligadas à instalação (a pessoa de contacto), caso ainda não existam; actualiza todas as informações relativas às pessoas (People) que já existam e estejam ligadas à conta. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| *Account* (*) | Obrigatório |  |
| AccountType | Obrigatório |  |
| AccountIdentifier | Obrigatório |  |
| IdentifierInReg | Obrigatório |  |
| CommitmentPeriod | Facultativo |  |
| *Installation* | Facultativo |  |
| InstallationIdentifier | Obrigatório |  |
| PermitIdentifier | Obrigatório |  |
| [▼M1](http://publications.europa.eu/resource/celex/32007R0916) |  |  |
| PermitDate | Obrigatório |  |
| [▼B](http://publications.europa.eu/resource/celex/32004R2216) |  |  |
| Name | Obrigatório |  |
| MainActivityType | Obrigatório |  |
| Country | Obrigatório |  |
| PostalCode | Obrigatório |  |
| City | Obrigatório |  |
| Address1 | Obrigatório |  |
| Address2 | Facultativo |  |
| ParentCompany | Facultativo |  |
| SubsidiaryCompany | Facultativo |  |
| EPERIdentification | Facultativo |  |
| Latitude | Facultativo |  |
| Longitude | Facultativo |  |
| ContactPeople (see People) | Obrigatório |  |
| *People* (*) | Obrigatório |  |
| RelationshipCode | Obrigatório |  |
| PersonIdentifier | Obrigatório |  |
| FirstName | Facultativo |  |
| LastName | Obrigatório |  |
| Country | Obrigatório |  |
| PostalCode | Obrigatório |  |
| City | Obrigatório |  |
| Address1 | Obrigatório |  |
| Address2 | Facultativo |  |
| PhoneNumber1 | Obrigatório |  |
| PhoneNumber2 | Facultativo |  |
| [▼M1](http://publications.europa.eu/resource/celex/32007R0916) |  |  |
| FaxNumber | Facultativo |  |
| [▼B](http://publications.europa.eu/resource/celex/32004R2216) |  |  |
| Email | Facultativo |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Utilizações |  |  |
| Não aplicável. |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço Web) |  |  |
| Objectivo |  |  |
| Esta função valida um pedido de actualização de conta. Se um teste de validação falhar, o identificador de conta e o código de resposta serão juntos à lista dos códigos de resposta. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| *Account* (*) | Obrigatório |  |
| AccountIdentifier | Obrigatório |  |
| IdentifierInReg | Facultativo |  |
| *Installation* | Facultativo |  |
| PermitIdentifier | Facultativo |  |
| [▼M1](http://publications.europa.eu/resource/celex/32007R0916) |  |  |
| PermitDate | Facultativo |  |
| [▼B](http://publications.europa.eu/resource/celex/32004R2216) |  |  |
| Name | Facultativo |  |
| MainActivityType | Facultativo |  |
| Country | Facultativo |  |
| PostalCode | Facultativo |  |
| City | Facultativo |  |
| Address1 | Facultativo |  |
| Address2 | Facultativo |  |
| ParentCompany | Facultativo |  |
| SubsidiaryCompany | Facultativo |  |
| EPERIdentification | Facultativo |  |
| Latitude | Facultativo |  |
| Longitude | Facultativo |  |
| ContactPeople (see People) | Facultativo |  |
| *People* (*) | Facultativo |  |
| Action | Obrigatório |  |
| RelationshipCode | Obrigatório |  |
| PersonIdentifier | Obrigatório |  |
| FirstName | Facultativo |  |
| LastName | Facultativo |  |
| Country | Facultativo |  |
| PostalCode | Facultativo |  |
| City | Facultativo |  |
| Address1 | Facultativo |  |
| Address2 | Facultativo |  |
| PhoneNumber1 | Facultativo |  |
| PhoneNumber2 | Facultativo |  |
| FaxNumber | Facultativo |  |
| Email | Facultativo |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response List | Facultativo |  |
| Mensagens |  |  |
| De 7102 a 7107; de 7111 a 7113; 7120; 7122; 7124; de 7126 a 7158. |  |  |
| Objectivo |  |  |
| Esta função actualiza os dados pormenorizados relativos às contas. Se a acção for «Add» (acrescentar) para cada ligação a acrescentar: se a pessoa (People) já existia, e se necessário, a função actualiza os dados pormenorizados a ela relativos; caso contrário, cria a pessoa (People) e liga-a à conta. Se a acção for «Update» (actualizar) actualiza os dados pormenorizados relativos a todas as pessoas (People) a actualizar ligadas à conta. Se a acção for «Delete» (suprimir) apaga a ligação entre a pessoa (People) e a conta (por exemplo, a eliminação de um representante autorizado adicional). Caso exista uma instalação ligada à conta, e se necessário, actualiza os dados pormenorizados relativos à instalação. Caso tenham sido apresentados, actualiza os dados pormenorizados relativos às pessoas (People) ligadas à instalação (através das mesmas acções «Add», «Update» e «Delete»). |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| *Account* (*) | Obrigatório |  |
| AccountType | Obrigatório |  |
| AccountIdentifier | Obrigatório |  |
| IdentifierInReg | Obrigatório |  |
| *Installation* | Facultativo |  |
| InstallationIdentifier | Obrigatório |  |
| PermitIdentifier | Obrigatório |  |
| [▼M1](http://publications.europa.eu/resource/celex/32007R0916) |  |  |
| PermitDate | Facultativo |  |
| [▼B](http://publications.europa.eu/resource/celex/32004R2216) |  |  |
| Name | Obrigatório |  |
| MainActivityType | Obrigatório |  |
| Country | Obrigatório |  |
| PostalCode | Obrigatório |  |
| City | Obrigatório |  |
| Address1 | Obrigatório |  |
| Address2 | Facultativo |  |
| ParentCompany | Facultativo |  |
| SubsidiaryCompany | Facultativo |  |
| EPERIdentification | Facultativo |  |
| Latitude | Facultativo |  |
| Longitude | Facultativo |  |
| ContactPeople (see People) | Obrigatório |  |
| *People* (*) | Obrigatório |  |
| RelationshipCode | Obrigatório |  |
| PersonIdentifier | Obrigatório |  |
| FirstName | Facultativo |  |
| LastName | Obrigatório |  |
| Country | Obrigatório |  |
| PostalCode | Obrigatório |  |
| City | Obrigatório |  |
| Address1 | Obrigatório |  |
| Address2 | Facultativo |  |
| PhoneNumber1 | Facultativo |  |
| PhoneNumber2 | Facultativo |  |
| FaxNumber | Facultativo |  |
| Email | Facultativo |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Utilizações |  |  |
| Não aplicável |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço Web) |  |  |
| Objectivo |  |  |
| Esta função valida uma operação de encerramento de conta. Se um teste de validação falhar, o identificador de conta e o código de resposta serão juntos à lista dos códigos de resposta. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| Account (*) | Obrigatório |  |
| Objectivo |  |  |
| AccountIdentifier | Obrigatório |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response List | Facultativo |  |
| Mensagens |  |  |
| 7111; de 7114 a 7115; 7117; de 7153 a 7156; 7158; [**►M1**](http://publications.europa.eu/resource/celex/32007R0916) 7161.**◄** |  |  |
| Objectivo |  |  |
| Esta função encerra uma ou mais contas fixando o termo do prazo de validade da(s) conta(s) a encerrar na data corrente. |  |  |
| Parâmetros de entrada |  |  |
| Registry | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| *Account* (*) | Obrigatório |  |
| AccountIdentifier | Obrigatório |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Objectivo |  |  |
| Esta função valida uma actualização de emissões verificadas. Se um teste de validação falhar, o identificador da instalação e o código de resposta serão juntos à lista dos códigos de resposta. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| *VerifiedEmissions* (*) | Obrigatório |  |
| Year | Obrigatório |  |
| *Installations* (*) | Obrigatório |  |
| InstallationIdentifier | Obrigatório |  |
| VerifiedEmission | Obrigatório |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response List | Facultativo |  |
| Mensagens |  |  |
| De 7118 a 7119; de 7152 to 7156; 7159; [**►M1**](http://publications.europa.eu/resource/celex/32007R0916) 7525.**◄** |  |  |
| Objectivo |  |  |
| Actualiza as emissões verificadas relativamente ao ano e às instalações especificadas. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| *VerifiedEmissions* (*) | Obrigatório |  |
| Year | Obrigatório |  |
| *Installations* (*) | Obrigatório |  |
| InstallationIdentifier | Obrigatório |  |
| VerifiedEmission | Obrigatório |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
