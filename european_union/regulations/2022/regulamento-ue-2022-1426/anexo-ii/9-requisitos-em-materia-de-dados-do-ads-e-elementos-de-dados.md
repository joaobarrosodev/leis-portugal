### 9. Requisitos em matéria de dados do ADS e elementos de dados específicos para o aparelho de registo de eventos em veículos totalmente automatizados

9.1. O ADS deve registar as seguintes ocorrências sempre que for ativado:

9.1.1. Ativação/reinicialização do ADS (se aplicável);

9.1.2. Desativação do ADS (se aplicável);

9.1.3. Pedido enviado pelo ADS ao operador de intervenção à distância (se aplicável);

9.1.4. Pedido/instruções enviadas pelo operador de intervenção à distância (se aplicável);

9.1.5. Início do funcionamento de emergência;

9.1.6. Fim do funcionamento de emergência;

9.1.7. Envolvimento numa colisão detetada;

9.1.8. Intervenção que ativa o gravador de dados de eventos (EDR – Event Data Recorder);

9.1.9. Ativação da manobra de risco mínimo pelo ADS;

9.1.10. Condição de risco mínima atingida pelo veículo totalmente automatizado;

9.1.11. Avaria do ADS (descrição).

9.1.12. Avaria do veículo

9.1.13. Início do procedimento de mudança da via de trânsito

9.1.14. Fim do procedimento de mudança da via de trânsito

9.1.15. Cancelamento do procedimento de mudança da via de trânsito

9.1.16. Início da travessia intencional da via de trânsito

9.1.17. Fim da travessia intencional da via de trânsito

9.2 Só é obrigatório armazenar os registos das ocorrências referidas nos pontos 9.1.13, 9.1.14, 9.1.16 e 9.1.17 se estas ocorrerem 30 segundos antes das ocorrências referidas nos pontos 9.1.5, 9.1.7, 9.1.15 ou 9.1.8:

9.3. Elementos de dados do ADS

9.3.1. Para cada ocorrência enumerada no ponto 9.1, devem ser registados os seguintes elementos de dados de forma claramente identificável:

9.3.2. O sinal de ocorrência registado;

9.3.3. O motivo da ocorrência, se aplicável;

9.3.4. Data (resolução: aaaa/mm/dd);

9.3.5. Localização (coordenadas GPS);

9.3.6. Carimbo temporal:

a) resolução: hh/mm/ss faixa horária, por exemplo, 12:59:59 UTC;

b) exatidão: ± 1,0 segundos.

9.4. Para cada ocorrência registada devem ser claramente identificáveis o RXSWIN ou as versões do *software*, com indicação do *software* que estava presente no momento da ocorrência do evento.

9.5. Pode ser autorizado um único carimbo temporal para vários elementos registados em simultâneo na resolução temporal dos vários elementos dos dados. Se houver mais de um elemento registado com o mesmo carimbo temporal, a informação proveniente de cada um dos elementos deve indicar a sua ordem cronológica.

9.6. Disponibilidade dos dados

9.6.1. Os elementos de dados do ADS devem estar disponíveis em conformidade com os requisitos especificados no direito da União ou nacional ([^4^](http://publications.europa.eu/resource/cellar/a583895e-53d0-11f1-b3e2-01aa75ed71a1.0020.02/DOC_1#E0004)).

9.6.2. Uma vez atingidos os limites da capacidade de armazenamento, os dados existentes só podem ser substituídos por meio de um processo «primeiro a entrar, primeiro a sair», respeitando os requisitos aplicáveis em matéria de disponibilidade dos dados.

9.6.3. Para os veículos das categorias M1 e N1 **,** deve ser possível recuperar os elementos de dados mesmo após um choque com um nível de gravidade definido nos Regulamentos n.^os^ 94 ([^5^](http://publications.europa.eu/resource/cellar/a583895e-53d0-11f1-b3e2-01aa75ed71a1.0020.02/DOC_1#E0005)), 95 ([^6^](http://publications.europa.eu/resource/cellar/a583895e-53d0-11f1-b3e2-01aa75ed71a1.0020.02/DOC_1#E0006)) ou 137 ([^7^](http://publications.europa.eu/resource/cellar/a583895e-53d0-11f1-b3e2-01aa75ed71a1.0020.02/DOC_1#E0007)) da ONU.

9.6.4. Para os veículos das categorias M2, M3, N2 e N3, deve ser possível recuperar os elementos de dados enumerados no ponto 9.2 mesmo após uma colisão. Para demonstrar essa capacidade, aplica-se o seguinte:

a) Aplica-se um choque mecânico aos dispositivos de armazenamento de dados a bordo, se existentes, com um nível de gravidade conforme o especificado no ensaio de componentes do anexo 9C da série 03 de alterações do Regulamento n.º 100 da ONU ([^8^](http://publications.europa.eu/resource/cellar/a583895e-53d0-11f1-b3e2-01aa75ed71a1.0020.02/DOC_1#E0008))^,^ e

b) Os dispositivos de armazenamento de dados a bordo devem ser montados na cabina/habitáculo do veículo ou numa posição com integridade estrutural suficiente para garantir a sua proteção contra danos físicos que impeçam a recuperação dos dados. Isto deve ser demonstrado ao serviço técnico acompanhado de documentação adequada (por exemplo, cálculos ou simulações);

c) O fabricante demonstra o cumprimento dos requisitos do ponto 9.6.3 (por exemplo veículos M2/N2 derivados de M1/N1).

9.6.5. Se a principal fonte de alimentação de energia elétrica a bordo do veículo não estiver disponível, deve continuar a ser possível recuperar todos os dados registados.

9.6.6. Os dados armazenados devem ser facilmente legíveis de forma normalizada, por meio de uma interface de comunicação eletrónica, pelo menos através da interface normalizada (porta OBD).

9.7 Elementos de dados específicos para o aparelho de registo de eventos em veículos totalmente automatizados

9.7.1. No caso dos veículos equipados com um aparelho de registo de eventos em conformidade com o artigo 6.º do Regulamento (UE) 2019/2144, deve ser possível aceder, através da interface normalizada (porta OBD), aos elementos de dados do ADS referidos nos pontos 9.3.1 e 9.3.2, registados durante, pelo menos, os últimos 30 segundos antes da última ativação do sinal de ocorrência «Intervenção que ativa o gravador de dados de eventos (EDR – Event Data Recorder)», juntamente com os elementos de dados especificados no Regulamento n.º 160 da ONU ([^9^](http://publications.europa.eu/resource/cellar/a583895e-53d0-11f1-b3e2-01aa75ed71a1.0020.02/DOC_1#E0009)), anexo 4 (Dados do RDE).

9.7.2. Na ausência de qualquer ocorrência referida no ponto 9.1 nos últimos 30 segundos antes da última ativação do sinal de ocorrência «Intervenção que ativa o gravador de dados de eventos (EDR)», deve ser possível aceder, para além dos dados do RDE, pelo menos ao elemento de dados correspondente às últimas ocorrências no mesmo ciclo energético referido nos pontos 9.1.1 e 9.1.2.

9.7.3. Os elementos de dados obtidos em conformidade com os pontos 9.7.1 ou 9.7.2 não devem incluir a data, o carimbo temporal ou quaisquer outras informações que permitam a identificação do veículo, do seu utilizador ou do seu proprietário. Em vez disso, o carimbo temporal deve ser substituído por informações que representem a diferença de tempo entre o sinal de ocorrência «Intervenção que ativa o gravador de dados de eventos (EDR)» e o sinal de ocorrência do respetivo elemento de dados do ADS.

9.8. O fabricante deve fornecer instruções sobre como aceder aos dados.

9.9. Proteção contra a manipulação

9.9.1. Dever-se-á assegurar que existe proteção adequada contra a manipulação (por exemplo, apagamento de dados) dos dados armazenados, como por exemplo, através da conceção contra manipulação não autorizada.
