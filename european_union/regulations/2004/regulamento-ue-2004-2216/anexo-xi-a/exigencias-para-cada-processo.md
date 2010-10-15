### Exigências para cada processo

2. No que respeita aos processos de alteração automática da tabela «Plano nacional de atribuição», será aplicável a seguinte sequência de mensagens: a) O administrador de registo iniciará o processo de alteração automática da tabela «Plano nacional de atribuição» pela atribuição ao seu pedido de um código de identificação de correlação único que inclua os elementos previstos no anexo VI; b) O administrador de registo activará a operação adequada no serviço *web* de alteração automática da tabela «Plano nacional de atribuição» do diário independente de operações da Comunidade; c) O diário independente de operações da Comunidade validará o pedido através da activação da função de validação adequada no diário independente de operações da Comunidade; d) Se a validação do pedido for bem sucedida e, consequentemente, este for aceite, o diário independente de operações da Comunidade corrigirá as informações que possui em conformidade com o pedido; e) O diário independente de operações da Comunidade activará a função «receiveNapOperationOutcome» (receber resultado de operação sobre o PNA) no serviço *web* de alteração automática da tabela «Plano nacional de atribuição» do registo que enviou o pedido, notificando esse registo do êxito da validação do pedido e da sua consequente aceitação ou do facto de ter sido encontrada uma discrepância no pedido e da sua consequente recusa; f) Se a validação do pedido for bem sucedida e, consequentemente, o pedido for aceite, o administrador de registo que enviou o pedido corrigirá as informações contidas no registo em conformidade com o pedido validado; caso contrário, se tiver sido encontrada uma discrepância no pedido e, consequentemente, este for rejeitado, o administrador do registo que enviou o pedido não corrigirá as informações contidas no registo em conformidade com o pedido rejeitado.

3. Nos casos em que o processo de alteração automática da tabela «Plano nacional de atribuição» passar pelo diário independente de operações da CQNUAC, o administrador de registo que envia o pedido deve receber do diário independente de operações da CQNUAC um aviso de recepção no prazo de 60 segundos e do diário independente de operações da Comunidade uma notificação da validação no prazo de 24 horas. Nos restantes casos, o administrador de registo que envia o pedido deve receber do diário independente de operações da Comunidade um aviso de recepção no prazo de 60 segundos e uma notificação da validação no prazo de 24 horas.

| 4. | As componentes e funções utilizadas durante a sequência das mensagens são apresentadas nos quadros XI-A-1 a XI-A-6. As entradas de todas as funções foram estruturadas de forma a corresponder aos requisitos de forma e conteúdo, descritos usando uma linguagem para descrições de serviços *web* e estabelecidos nas especificações funcionais e técnicas para as normas de intercâmbio de dados entre sistemas de registo no âmbito do Protocolo de Quioto, elaboradas em conformidade com a Decisão 24/CP.8 da Conferência das Partes na CQNUAC. Foi utilizado um asterisco «(*)» para indicar o facto de um elemento poder aparecer várias vezes como entrada. Quadro XI-A-1: Componentes e funções dos processos relacionados com a alteração automática da tabela «Plano nacional de atribuição» Componente Função Âmbito de aplicação NAPTableManagementWS AddNEInstallationtoNAP() Público IncreaseNAPallocationtoNEInstallation() Público RemoveNAPallocationofclosingInstallation() Público [▼M2](http://publications.europa.eu/resource/celex/32008R0994) IncreaseNAPallocationReserve Público RemoveNAPallocationReserve Público [▼M1](http://publications.europa.eu/resource/celex/32007R0916) Quadro XI-A-2: Componente NAPTableManagementWS Objectivo O objectivo desta componente é a gestão dos pedidos de gestão de alterações automáticas da tabela «Plano nacional de atribuição» através do serviço *web* Funções disponibilizadas pelos serviços *web* AddNEInstallationtoNAP() Tratamento dos pedidos de aditamento das novas instalações de novos intervenientes à tabela «Plano nacional de atribuição» IncreaseAllocationtoNEInstallationinNAP() Tratamento dos pedidos de aumento da atribuição, na tabela «Plano nacional de atribuição», para instalações existentes que sejam novos intervenientes RemoveNAPallocationofclosingInstallation() Tratamento dos pedidos de remoção da atribuição, na tabela «Plano nacional de atribuição», para instalações que são encerradas [▼M2](http://publications.europa.eu/resource/celex/32008R0994) IncreaseNAPallocationReserve() Tratamento dos pedidos de aumento à reserva, na tabela «Plano nacional de atribuição», de uma quantidade de licenças adquiridas pelo registo a título de «reposição das reservas» RemoveNAPallocationReserve() Tratamento dos pedidos de diminuição à reserva, na tabela «Plano nacional de atribuição», de uma quantidade de licenças adquiridas pelo registo a título de «reposição das reservas» [▼M1](http://publications.europa.eu/resource/celex/32007R0916) Outras funções Não aplicável. Papéis Diário independente de operações da Comunidade (para todas as funções) e registo (exclusivamente para a função ReceiveNapManagementOutcome (receber resultado de gestão do PNA). Quadro XI-A-3: Função NAPTableManagementWS.AddNEInstallationtoNAP() Objectivo Esta função recebe o pedido de aditamento de uma nova instalação de um novo interveniente ao plano nacional de atribuição. [**►M3**](http://publications.europa.eu/resource/celex/32010R0920) —**◄** Se não for atribuída nenhuma licença à nova instalação do novo interveniente, a quantidade de licenças será indicada pelo valor 0. Se forem atribuídas licenças à nova instalação do novo interveniente, a reserva será diminuída de uma quantidade equivalente de licenças. O diário independente de operações da Comunidade autentica o registo iniciador (*Originating Registry*) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta indicando a causa do erro. O parâmetro PermitIdentifier indica o código de identificação do título de emissão, que inclui os elementos constantes do anexo VI. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório InitiatingRegistry Obrigatório CommitmentPeriod Obrigatório NewValueofReserve Obrigatório *Installation (*)* Obrigatório PermitIdentifier Obrigatório InstallationIdentifier Obrigatório *Allocation (*)* Obrigatório YearinCommitmentPeriod Obrigatório AmountofAllowances Obrigatório Parâmetros de saída Result Identifier Obrigatório Response Code Facultativo Empregos — AuthenticateMessage — WriteToFile — CheckVersion Utilizado por Não aplicável (activado como um serviço *web*). Quadro XI-A-4: Função NAPTableManagementWS.IncreaseAllocationtoNEInstallationinNAPIncreaseallocationtoNEInstallationinNAP() Objectivo Esta função recebe o pedido de aumento da atribuição das instalações já existentes no plano nacional de atribuição que são consideradas novos intervenientes. [**►M3**](http://publications.europa.eu/resource/celex/32010R0920) —**◄** A reserva será diminuída de uma quantidade de licenças equivalente à quantidade atribuída pelo processo em curso. O diário independente de operações da Comunidade autentica o registo iniciador (*Originating Registry*) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta indicando a causa do erro. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório InitiatingRegistry Obrigatório CommitmentPeriod Obrigatório NewValueofReserve Obrigatório *Installation (*)* Obrigatório InstallationIdentifier Obrigatório *Allocation (*)* Obrigatório Yearincommitmentperiod Obrigatório AmountofAllowances Obrigatório Parâmetros de saída ResultIdentifier Obrigatório ResponseCode Facultativo Empregos — AuthenticateMessage — WriteToFile — CheckVersion Utilizado por Não aplicável (activado como um serviço *web*). Quadro XI-A-5: Função NAPTableManagementWS RemoveNAPallocationofclosingInstallation() Objectivo Esta função recebe o pedido de remoção de instalações existentes na tabela «Plano nacional de atribuição». As licenças por atribuir serão eliminadas e uma quantidade equivalente de licenças será acrescentada à reserva. O diário independente de operações da Comunidade autentica o registo iniciador (*Originating Registry*) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta indicando a causa do erro. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório InitiatingRegistry Obrigatório CommitmentPeriod Obrigatório NewValueofReserve Obrigatório *Installation (*)* Obrigatório InstallationIdentifier Obrigatório Parâmetros de saída Result Identifier Obrigatório Response Code Facultativo Empregos — AuthenticateMessage — WriteToFile — CheckVersion Utilizado por Não aplicável (activado como um serviço *web*). Quadro XI-A-6: Função NAPTableManagementWS receiveNapManagementOutcome () Objectivo Esta função recebe o resultado de uma operação de gestão do PNA. O registo iniciador (*Originating Regstry*) autentica o diário independente de operações da CQNUAD (ou o diário independente de operações da Comunidade, se todos os processos referidos no anexo VIII passarem pelo diário independente de operações da CQNUAC, a partir do qual são transmitidos ao diário independente de operações da Comunidade) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão do diário de operações através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta indicando a causa do erro. A lista dos códigos de resposta só é formada por pares (um código de resposta e eventualmente uma lista de identificadores das instalações) se o resultado for «0» para qualquer outra causa de erro. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório Outcome Obrigatório Response List Facultativo Parâmetros de saída Result Identifier Obrigatório Response Code Facultativo Empregos — AuthenticateMessage — WriteToFile — CheckVersion Utilizado por Não aplicável (activado como um serviço *web*). [▼M2](http://publications.europa.eu/resource/celex/32008R0994) Quadro XI-A-6-A: Função NAPTableManagementWS IncreaseNAPallocationReserve () Objectivo Esta função recebe um pedido de aumento da reserva na tabela «Plano nacional de atribuição». A reserva é aumentada de uma quantidade correspondente à quantidade de licenças adquiridas pelo registo a título de «reposição das reservas». O diário independente de operações da Comunidade autentica o registo iniciador (*Originating Registry*) através da activação da função *AuthenticateMessage*() e controla a versão do registo iniciador através da activação da função *CheckVersion*(). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta indicando a causa do erro. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório InitiatingRegistry Obrigatório CommitmentPeriod Obrigatório NewValueofReserve Obrigatório Parâmetros de saída Result Identifier Obrigatório Response Code Facultativo Utilizações — AuthenticateMessage — WriteToFile — CheckVersion Utilizado por Não aplicável (activado como um serviço *web*). Quadro XI-A-6-B Função NAPtableManagementWS RemoveNAPallocationReserve () Objectivo Esta função recebe um pedido de diminuição à reserva, na tabela «Plano nacional de atribuição», de uma quantidade de licenças adquiridas pelo registo a título de «reposição das reservas». O diário independente de operações da Comunidade autentica o registo iniciador (*Originating Registry*) invocando a função *AuthenticateMessage*() e verifica a versão do registo iniciador invocando a função *CheckVersion*(). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta indicando a causa do erro. Parâmetros de entrada From Obrigatório To Obrigatório CorrelationId Obrigatório MajorVersion Obrigatório MinorVersion Obrigatório InitiatingRegistry Obrigatório CommitmentPeriod Obrigatório NewValueofReserve Obrigatório Parâmetros de saída Result Identifier Obrigatório Response Code Facultativo Empregos — AuthenticateMessage — WriteToFile — CheckVersion Utilizado por Não aplicável (activado como um serviço *web*). [▼M1](http://publications.europa.eu/resource/celex/32007R0916) Quadro XI-A-7: Processos relacionados com as alterações das tabelas «PNA» Descrição do processo Códigos de resposta do diário independente de operações da Comunidade NAPTableManagementWS.AddNEInstallationtoNAP 7005, 7122, 7125, 7153, 7154, 7155, 7156, 7159, [**►M3**](http://publications.europa.eu/resource/celex/32010R0920) —**◄** 7451, 7452, 7700, 7701, 7702, 7703, 7704 NAPTableManagementWS.IncreaseallocationtoNEInstallationinNAP 7005, 7153, 7154, 7155, 7156, 7159, 7207, 7451, 7452, 7700, 7701, 7702, 7703, 7705 NAPTableManagementWS RemoveNAPallocationofclosingInstallation 7005, 7153, 7154, 7155, 7156, 7159, 7207, 7451, 7700, 7706 [▼M2](http://publications.europa.eu/resource/celex/32008R0994) IncreaseNAPallocationReserve 7005, 7122, 7153, 7154, 7155, 7156, 7700, 7702 7453 RemoveNAPallocationReserve 7005, 7122, 7153, 7154, 7155, 7156, 7700, 7702 7454 [▼M1](http://publications.europa.eu/resource/celex/32007R0916) |  |
| --- | --- | --- |
| Componente | Função | Âmbito de aplicação |
| NAPTableManagementWS | AddNEInstallationtoNAP() | Público |
| IncreaseNAPallocationtoNEInstallation() | Público |  |
| RemoveNAPallocationofclosingInstallation() | Público |  |
| [▼M2](http://publications.europa.eu/resource/celex/32008R0994) |  |  |
|  | IncreaseNAPallocationReserve | Público |
|  | RemoveNAPallocationReserve | Público |
| [▼M1](http://publications.europa.eu/resource/celex/32007R0916) |  |  |
| Objectivo |  |  |
| O objectivo desta componente é a gestão dos pedidos de gestão de alterações automáticas da tabela «Plano nacional de atribuição» através do serviço *web* |  |  |
| Funções disponibilizadas pelos serviços *web* |  |  |
| AddNEInstallationtoNAP() | Tratamento dos pedidos de aditamento das novas instalações de novos intervenientes à tabela «Plano nacional de atribuição» |  |
| IncreaseAllocationtoNEInstallationinNAP() | Tratamento dos pedidos de aumento da atribuição, na tabela «Plano nacional de atribuição», para instalações existentes que sejam novos intervenientes |  |
| RemoveNAPallocationofclosingInstallation() | Tratamento dos pedidos de remoção da atribuição, na tabela «Plano nacional de atribuição», para instalações que são encerradas |  |
| [▼M2](http://publications.europa.eu/resource/celex/32008R0994) |  |  |
| IncreaseNAPallocationReserve() | Tratamento dos pedidos de aumento à reserva, na tabela «Plano nacional de atribuição», de uma quantidade de licenças adquiridas pelo registo a título de «reposição das reservas» |  |
| RemoveNAPallocationReserve() | Tratamento dos pedidos de diminuição à reserva, na tabela «Plano nacional de atribuição», de uma quantidade de licenças adquiridas pelo registo a título de «reposição das reservas» |  |
| [▼M1](http://publications.europa.eu/resource/celex/32007R0916) |  |  |
| Outras funções |  |  |
| Não aplicável. |  |  |
| Papéis |  |  |
| Diário independente de operações da Comunidade (para todas as funções) e registo (exclusivamente para a função ReceiveNapManagementOutcome (receber resultado de gestão do PNA). |  |  |
| Objectivo |  |  |
| Esta função recebe o pedido de aditamento de uma nova instalação de um novo interveniente ao plano nacional de atribuição. [**►M3**](http://publications.europa.eu/resource/celex/32010R0920) —**◄** Se não for atribuída nenhuma licença à nova instalação do novo interveniente, a quantidade de licenças será indicada pelo valor 0. Se forem atribuídas licenças à nova instalação do novo interveniente, a reserva será diminuída de uma quantidade equivalente de licenças. O diário independente de operações da Comunidade autentica o registo iniciador (*Originating Registry*) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta indicando a causa do erro. O parâmetro PermitIdentifier indica o código de identificação do título de emissão, que inclui os elementos constantes do anexo VI. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| InitiatingRegistry | Obrigatório |  |
| CommitmentPeriod | Obrigatório |  |
| NewValueofReserve | Obrigatório |  |
| *Installation (*)* | Obrigatório |  |
| PermitIdentifier | Obrigatório |  |
| InstallationIdentifier | Obrigatório |  |
| *Allocation (*)* | Obrigatório |  |
| YearinCommitmentPeriod | Obrigatório |  |
| AmountofAllowances | Obrigatório |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response Code | Facultativo |  |
| Empregos |  |  |
| — AuthenticateMessage — WriteToFile — CheckVersion |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço *web*). |  |  |
| Objectivo |  |  |
| Esta função recebe o pedido de aumento da atribuição das instalações já existentes no plano nacional de atribuição que são consideradas novos intervenientes. [**►M3**](http://publications.europa.eu/resource/celex/32010R0920) —**◄** A reserva será diminuída de uma quantidade de licenças equivalente à quantidade atribuída pelo processo em curso. O diário independente de operações da Comunidade autentica o registo iniciador (*Originating Registry*) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta indicando a causa do erro. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| InitiatingRegistry | Obrigatório |  |
| CommitmentPeriod | Obrigatório |  |
| NewValueofReserve | Obrigatório |  |
| *Installation (*)* | Obrigatório |  |
| InstallationIdentifier | Obrigatório |  |
| *Allocation (*)* | Obrigatório |  |
| Yearincommitmentperiod | Obrigatório |  |
| AmountofAllowances | Obrigatório |  |
| Parâmetros de saída |  |  |
| ResultIdentifier | Obrigatório |  |
| ResponseCode | Facultativo |  |
| Empregos |  |  |
| — AuthenticateMessage — WriteToFile — CheckVersion |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço *web*). |  |  |
| Objectivo |  |  |
| Esta função recebe o pedido de remoção de instalações existentes na tabela «Plano nacional de atribuição». As licenças por atribuir serão eliminadas e uma quantidade equivalente de licenças será acrescentada à reserva. O diário independente de operações da Comunidade autentica o registo iniciador (*Originating Registry*) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão desse registo através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta indicando a causa do erro. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| InitiatingRegistry | Obrigatório |  |
| CommitmentPeriod | Obrigatório |  |
| NewValueofReserve | Obrigatório |  |
| *Installation (*)* | Obrigatório |  |
| InstallationIdentifier | Obrigatório |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response Code | Facultativo |  |
| Empregos |  |  |
| — AuthenticateMessage — WriteToFile — CheckVersion |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço *web*). |  |  |
| Objectivo |  |  |
| Esta função recebe o resultado de uma operação de gestão do PNA. O registo iniciador (*Originating Regstry*) autentica o diário independente de operações da CQNUAD (ou o diário independente de operações da Comunidade, se todos os processos referidos no anexo VIII passarem pelo diário independente de operações da CQNUAC, a partir do qual são transmitidos ao diário independente de operações da Comunidade) através da activação da função AuthenticateMessage() (autenticar mensagem) e controla a versão do diário de operações através da activação da função CheckVersion() (controlar versão). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta indicando a causa do erro. A lista dos códigos de resposta só é formada por pares (um código de resposta e eventualmente uma lista de identificadores das instalações) se o resultado for «0» para qualquer outra causa de erro. |  |  |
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
| Empregos |  |  |
| — AuthenticateMessage — WriteToFile — CheckVersion |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço *web*). |  |  |
| Objectivo |  |  |
| Esta função recebe um pedido de aumento da reserva na tabela «Plano nacional de atribuição». A reserva é aumentada de uma quantidade correspondente à quantidade de licenças adquiridas pelo registo a título de «reposição das reservas». O diário independente de operações da Comunidade autentica o registo iniciador (*Originating Registry*) através da activação da função *AuthenticateMessage*() e controla a versão do registo iniciador através da activação da função *CheckVersion*(). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta indicando a causa do erro. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| InitiatingRegistry | Obrigatório |  |
| CommitmentPeriod | Obrigatório |  |
| NewValueofReserve | Obrigatório |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response Code | Facultativo |  |
| Utilizações |  |  |
| — AuthenticateMessage — WriteToFile — CheckVersion |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço *web*). |  |  |
| Objectivo |  |  |
| Esta função recebe um pedido de diminuição à reserva, na tabela «Plano nacional de atribuição», de uma quantidade de licenças adquiridas pelo registo a título de «reposição das reservas». O diário independente de operações da Comunidade autentica o registo iniciador (*Originating Registry*) invocando a função *AuthenticateMessage*() e verifica a versão do registo iniciador invocando a função *CheckVersion*(). Se as operações de controlo da autenticação e da versão forem realizadas com êxito, é enviado um identificador de resultado «1», sem quaisquer códigos de resposta, o teor do pedido é armazenado num ficheiro através da activação da função WriteToFile() (armazenar em ficheiro) e o pedido é inscrito numa «fila» de pedidos. Se as operações de controlo da autenticação ou da versão falharem, é enviado um identificador de resultado «0», com um único código de resposta indicando a causa do erro. |  |  |
| Parâmetros de entrada |  |  |
| From | Obrigatório |  |
| To | Obrigatório |  |
| CorrelationId | Obrigatório |  |
| MajorVersion | Obrigatório |  |
| MinorVersion | Obrigatório |  |
| InitiatingRegistry | Obrigatório |  |
| CommitmentPeriod | Obrigatório |  |
| NewValueofReserve | Obrigatório |  |
| Parâmetros de saída |  |  |
| Result Identifier | Obrigatório |  |
| Response Code | Facultativo |  |
| Empregos |  |  |
| — AuthenticateMessage — WriteToFile — CheckVersion |  |  |
| Utilizado por |  |  |
| Não aplicável (activado como um serviço *web*). |  |  |
| Descrição do processo | Códigos de resposta do diário independente de operações da Comunidade |  |
| NAPTableManagementWS.AddNEInstallationtoNAP | 7005, 7122, 7125, 7153, 7154, 7155, 7156, 7159, [**►M3**](http://publications.europa.eu/resource/celex/32010R0920) —**◄** 7451, 7452, 7700, 7701, 7702, 7703, 7704 |  |
| NAPTableManagementWS.IncreaseallocationtoNEInstallationinNAP | 7005, 7153, 7154, 7155, 7156, 7159, 7207, 7451, 7452, 7700, 7701, 7702, 7703, 7705 |  |
| NAPTableManagementWS RemoveNAPallocationofclosingInstallation | 7005, 7153, 7154, 7155, 7156, 7159, 7207, 7451, 7700, 7706 |  |
| [▼M2](http://publications.europa.eu/resource/celex/32008R0994) |  |  |
| IncreaseNAPallocationReserve | 7005, 7122, 7153, 7154, 7155, 7156, 7700, 7702 7453 |  |
| RemoveNAPallocationReserve | 7005, 7122, 7153, 7154, 7155, 7156, 7700, 7702 7454 |  |
| [▼M1](http://publications.europa.eu/resource/celex/32007R0916) |  |  |

5. Se todos os controlos forem passados com êxito, o diário independente de operações da Comunidade repercutirá automaticamente a alteração da tabela «Plano nacional de atribuição» na sua base de dados e informará o administrador de registo e o administrador central do ocorrido.
