### 4.2.3. Funcionalidade ETCS de via

Este parâmetro fundamental descreve a funcionalidade ETCS de via. Contém todas as funcionalidades do ETCS para assegurar um itinerário seguro a um comboio específico.

A funcionalidade principal consiste no seguinte:

(1) Localização de um comboio específico num sistema de coordenadas baseado em posições das Eurobalizas (nível 2 e nível 3);

(2) Tradução da informação do equipamento de sinalização instalado na via para um formato normalizado utilizado pelo equipamento de controlo-comando e a sinalização de bordo;

(3) Envio de autorizações de movimento, incluindo a descrição da via e as ordens dirigidas a um comboio específico.

Estas funções devem ser implementadas em conformidade com o anexo A, ponto 4.2.3, alínea b), e o seu desempenho deve estar conforme com o anexo A, ponto 4.2.3, alínea a).

A funcionalidade principal é apoiada por outras funções, a que também se aplica o ponto 4.2.3, alíneas a) e b), do anexo A, juntamente com as especificações complementares a seguir indicadas:

(1) Comunicação com o subsistema de controlo-comando e sinalização de bordo. Compreende:

a) A transmissão de dados Eurobaliza. Ver pontos 4.2.5.2 (Comunicações Eurobaliza com o comboio) e 4.2.7.4 [Eurobaliza/Unidade eletrónica instalada na via (LEU)],

b) A transmissão de dados Eurolaço. Ver pontos 4.2.5.3 (Comunicações Eurolaço com o comboio) e 4.2.7.5 (Eurolaço/LEU). O Eurolaço só é relevante no nível 1, em que é facultativo,

c) Transmissão de dados por rádio para «radio in-fill». Ver anexo A, pontos 4.2.3, alínea d), 4.2.5.1 (Comunicações rádio com o comboio), 4.2.7.3 (Funcionalidade GSM-R/ETCS de via) e 4.2.8 (Gestão de chaves). O sistema *radio in-fill* só é relevante no nível 1, em que é facultativo,

d) Transmissão de dados por rádio. Ver pontos 4.2.5.1 (Comunicações rádio com o comboio), 4.2.7.3 (Funcionalidade GSM-R/ETCS de via) e 4.2.8 (Gestão de chaves). A transmissão de dados por rádio só é relevante para os níveis 2 e 3.

(2) Geração de informações/ordens para o ETCS de bordo, nomeadamente informação para fechar/abrir os defletores de ar, baixar/subir o pantógrafo, abrir/fechar o interruptor principal da alimentação elétrica, passar do sistema de tração A para o sistema de tração B. A aplicação desta funcionalidade é opcional para a via. Pode, contudo, ser exigida por outras ETI ou normas nacionais aplicáveis ou pela aplicação de uma avaliação ou análise dos riscos, a fim de garantir a integração segura dos subsistemas.

(3) Gestão das transições entre as zonas supervisionadas pelos diferentes sistemas de bloco rádio («radio block centres», RBC) (relevante apenas para o nível 2 e para o nível 3). Ver pontos 4.2.7.1 (Interface funcional entre RBC) e 4.2.7.2 (Interface técnica entre RBC).
