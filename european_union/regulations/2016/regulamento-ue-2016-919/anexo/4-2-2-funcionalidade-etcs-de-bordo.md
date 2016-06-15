### 4.2.2. Funcionalidade ETCS de bordo

O parâmetro fundamental para a funcionalidade ETCS de bordo descreve todas as funções necessárias para um comboio circular em segurança. A função principal consiste em assegurar a proteção de comboios e a sinalização de cabina automáticas mediante:

1. A introdução das características do comboio (por exemplo, velocidade máxima do comboio, desempenho de frenagem);

2. A seleção do modo de supervisão com base nas informações provenientes da via;

3. O desempenho das funções de odometria;

4. A localização do comboio num sistema de coordenação baseado em posições Eurobalise;

5. O cálculo do perfil dinâmico da curva de velocidade para a missão do comboio com base nas características do mesmo e nas informações provenientes da via;

6. A supervisão do perfil dinâmico da curva de velocidade durante a missão;

7. O fornecimento da função de intervenção.

Estas funções devem ser implementadas em conformidade com o anexo A, ponto 4.2.2, alínea b), e o seu desempenho deve estar conforme com o anexo A, ponto 4.2.2, alínea a).

Os requisitos para os ensaios são especificados no anexo A, ponto 4.2.2, alínea c).

Os identificadores ETCS dos equipamentos devem ser geridos em conformidade com o ponto 4.2.9 (Gestão de identificadores ETCS).

A funcionalidade principal é apoiada por outras funções, a que também se aplica o ponto 4.2.2, alíneas a) e b), do anexo A, juntamente com as especificações complementares a seguir indicadas:

1. Comunicação com o subsistema de controlo-comando e sinalização de via

a) Transmissão de dados Eurobalise. Ver ponto 4.2.5.2 (Comunicações Eurobalise com o comboio);

b) Transmissão de dados Euroloop. Ver ponto 4.2.5.3 (Comunicações Euroloop com o comboio). Esta funcionalidade é opcional a bordo, a menos que o Euroloop esteja instalado na via no ETCS de nível 1 e a velocidade de libertação seja fixada em zero por motivos de segurança (por exemplo, proteção de pontos de perigo).

c) Transmissão de dados rádio para *radio in-fill* (informação antecipada). Ver anexo A, ponto 4.2.2, alínea d), ponto 4.2.5.1 (Comunicações rádio com o comboio), ponto 4.2.6.2 (Interface entre as comunicações rádio de dados GSM-R e o ETCS) e ponto 4.2.8 (Gestão de chaves). Esta funcionalidade é opcional a bordo, a menos que a unidade de transmissão de dados rádio para *radio in-fill* (informação antecipada) esteja instalada na via no ETCS de nível 1 e a velocidade de libertação seja fixada em zero por motivos de segurança (por exemplo, proteção de pontos de perigo);

d) Transmissão de dados via rádio. Ver pontos 4.2.5.1 (Comunicações rádio com o comboio), 4.2.6.2 (Interface entre as comunicações rádio de dados GSM-R e o ERTMS/ETCS) e 4.2.8 (Gestão de chaves). Só é obrigatória a bordo para as aplicações do ETCS de nível 2 e 3.

2. Comunicação com o maquinista. Ver anexo A, ponto 4.2.2, alínea e), e ponto 4.2.12 (DMI do ETCS).

3. Comunicação com o STM. Ver ponto 4.2.6.1 (Interface entre o ETCS e o STM). Esta função inclui:

a) A gestão da informação do STM,

b) O fornecimento dos dados a utilizar pelo STM,

c) A gestão das transições STM.

4. Gestão das informações sobre a conformidade do comboio (integridade do comboio) – obrigatória para o nível 3, não necessária para os níveis 1 ou 2.

5. Monitorização do estado dos equipamentos e apoio em modo degradado. Esta função inclui:

a) A inicialização da funcionalidade ETCS de bordo,

b) O apoio em modo degradado,

c) O isolamento da funcionalidade ETCS de bordo,

6. Apoio ao registo de dados para fins regulamentares. Ver ponto 4.2.14 (Interface com o registo de dados para fins regulamentares).

7. Transmissão de informações/ordens e receção de informações sobre o estado do material circulante:

a) Para o DMI. Ver ponto 4.2.12 (DMI do ETCS);

b) Para/da unidade de interface do comboio. Ver anexo A, ponto 4.2.2, alínea f).
