### 4.2.3. Funcionalidade ETCS de via

Este parâmetro fundamental descreve a funcionalidade ETCS de via. Contém todas as funcionalidades do ETCS para assegurar um itinerário seguro a um comboio específico.

A funcionalidade principal consiste no seguinte:

1. Localização de um comboio específico num sistema de coordenação baseado em posições Eurobalise (nível 2 e nível 3);

2. Tradução da informação do equipamento de sinalização instalado na via para um formato normalizado para o equipamento de controlo-comando e sinalização de bordo;

3. Envio de autorizações de movimento, incluindo a descrição da via e as ordens dirigidas a um comboio específico.

Estas funções devem ser implementadas em conformidade com o anexo A, ponto 4.2.3, alínea b), devendo o seu desempenho estar conforme com o anexo A, ponto 4.2.3, alínea a).

Os identificadores ETCS dos equipamentos são geridos em conformidade com o ponto 4.2.9 (Gestão de identificadores ETCS).

A funcionalidade principal é apoiada por outras funções, a que também se aplica o ponto 4.2.3, alíneas a) e b), do anexo A, juntamente com as especificações complementares a seguir indicadas:

1. Comunicação com o subsistema de controlo-comando e sinalização de bordo. Nela se incluem:

a) A transmissão de dados Eurobalise. Ver pontos 4.2.5.2 (Comunicações Eurobalise com o comboio) e 4.2.7.4 [Eurobalise/Unidade eletrónica instalada na via (LEU)],

b) A transmissão de dados Euroloop. Ver pontos 4.2.5.3 (Comunicações Euroloop com o comboio) e 4.2.7.5 (Euroloop/LEU). O Euroloop só é relevante no nível 1, em que é opcional,

c) A transmissão de dados rádio para *radio in-fill* (informação antecipada). Ver anexo A, pontos 4.2.3, alínea d), 4.2.5.1 (Comunicações rádio com o comboio), 4.2.7.3 (Funcionalidade GSM-R/ETCS de via) e 4.2.8 (Gestão de chaves). A transmissão *radio in-fill* (informação antecipada) só é relevante no nível 1, em que é opcional,

d) A transmissão de dados via rádio. Ver pontos 4.2.5.1 (Comunicações rádio com o comboio), 4.2.7.3 (Funcionalidade GSM-R/ETCS de via) e 4.2.8 (Gestão de chaves). A transmissão de dados via rádio só é relevante para os níveis 2 e 3.

2. Geração de informações/ordens para o ETCS de bordo, nomeadamente informação para fechar/abrir os defletores de ar, baixar/subir o pantógrafo, abrir/fechar o interruptor principal da alimentação elétrica, passar do sistema de tração A para o sistema de tração B. A aplicação desta funcionalidade é opcional para a via. Pode, contudo, ser exigida por outras ETI ou normas nacionais aplicáveis ou pela aplicação para determinação e avaliação dos riscos, a fim de garantir a integração segura dos subsistemas.

3. Gestão das transições entre as zonas supervisionadas pelos diferentes sistemas de bloco rádio (RBC) (relevantes apenas para o nível 2 e para o nível 3). Ver pontos 4.2.7.1 (Interface funcional entre RBC) e 4.2.7.2 (Interface técnica entre RBC).
