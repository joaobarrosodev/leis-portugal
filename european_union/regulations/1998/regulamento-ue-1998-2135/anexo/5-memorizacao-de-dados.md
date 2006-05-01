#### 5. Memorização de dados

Para efeitos da presente secção,

— as medidas de tempo são registadas com uma resolução de 1 minuto, salvo indicação diversa,

— os valores odométricos são registados com uma resolução de 1 km,

— as velocidades são registadas com uma resolução de 1 km/h.

As funções, os comandos e estruturas lógicas e os requisitos de memorização de dados, aplicáveis aos cartões tacográficos, constam do apêndice 2.

Nesta secção, é especificada a capacidade mínima de memorização para os ficheiros de dados das diversas aplicações. Os cartões tacográficos devem poder indicar ao aparelho de controlo a capacidade efectiva de memorização desses ficheiros.

A memorização dos dados relativos a outras aplicações, para as quais o cartão tenha eventualmente capacidade, deve cumprir o disposto na Directiva 95/46/CE. ([^19^](http://publications.europa.eu/resource/cellar/3a834f6f-b434-4796-a09f-526ab760bc80.0041.02/DOC_1#E0024))

Os cartões tacográficos devem poder memorizar os seguintes dados de identificação da aplicação:

— identificação da aplicação tacográfica,

— identificação do tipo de cartão tacográfico.

Os cartões tacográficos devem poder memorizar os seguintes dados de identificação do CI (circuito integrado):

— número de série do CI,

— referências de fabrico do CI.

Os cartões tacográficos devem poder memorizar os seguintes dados de identificação de cartões inteligentes:

— número de série do cartão (incluindo referências de fabrico),

— número de homologação do tipo de cartão,

— identificação personalizada do cartão (ID),

— identificação do fabricante do cartão,

— identificador do CI.

Os cartões tacográficos devem poder memorizar os seguintes elementos de segurança:

— chave pública europeia,

— certificado do Estado-Membro,

— certificado do cartão,

— chave privada do cartão.

O cartão de condutor deve poder memorizar os seguintes dados de identificação do cartão:

— número do cartão,

— Estado-Membro emissor, autoridade emissora, data de emissão,

— datas de início e de cessação do prazo de validade.

O cartão de condutor deve poder memorizar os seguintes dados de identificação do respectivo titular:

— apelido,

— nome próprio,

— data de nascimento,

— idioma preferencial.

O cartão de condutor deve poder memorizar os seguintes dados relativos à carta de condução:

— Estado-Membro emissor, autoridade emissora,

— número da carta de condução (à data de emissão do cartão).

Relativamente a cada dia de calendário em que o cartão seja utilizado e a cada período de utilização de um determinado veículo nesse dia (um período de utilização inclui a totalidade dos ciclos consecutivos de inserção/retirada do cartão no veículo, considerados do ponto de vista do cartão), o cartão de condutor deve poder memorizar os seguintes dados:

— data e hora da primeira utilização do veículo (ou seja, primeira inserção de cartão durante este período de utilização do veículo, ou 00h00 se o período de utilização estiver a decorrer no momento),

— valor odométrico do veículo no momento,

— data e hora da última utilização do veículo (ou seja, última retirada de cartão durante este período de utilização do veículo, ou 23h59 se o período de utilização estiver a decorrer no momento),

— valor odométrico do veículo no momento,

— VRN e Estado-Membro de matrícula do veículo.

O cartão de condutor deve poder memorizar pelo menos 84 registos deste tipo.

Relativamente a cada dia de calendário em que o cartão seja utilizado ou relativamente ao qual o condutor introduza actividades manualmente, o cartão de condutor deve poder memorizar os seguintes dados:

— data,

— contador de presença diária (com incrementos de uma unidade por cada um destes dias de calendário),

— distância total percorrida pelo condutor nesse dia,

— situação do condutor às 00h00,

— a cada mudança da actividade do condutor e/ou da situação da condução e/ou a cada inserção ou retirada do cartão do condutor:

— situação da condução (CREW, SINGLE)

— ranhura (DRIVER, CO-DRIVER)

— situação do cartão (INSERTED, NOT INSERTED)

— actividade (DRIVING, AVAILABILITY, WORK, BREAK/REST)

— tempo (hora) da mudança.

A memória do cartão de condutor deve poder guardar os dados relativos à actividade do condutor durante pelo menos 28 dias (define-se actividade média de um condutor como 93 mudanças de actividade por dia).

Os dados referidos nos n.^os^ 197 e 199 devem ser memorizados de modo a permitir a recuperação de actividades segundo a sua ordem de ocorrência, mesmo na eventualidade de sobreposição de tempos.

O cartão de condutor deve poder memorizar os seguintes dados relativos aos locais, introduzidos pelo condutor, em que se iniciam e/ou terminam os períodos de trabalho diário:

— data e hora da introdução (ou data e hora relativas à introdução se esta for manual),

— tipo de introdução (início ou final, condição da introdução),

— país e região introduzidos,

— valor odométrico do veículo.

A memória do cartão de condutor deve poder guardar pelo menos 42 pares de registos deste tipo.

Para efeitos desta secção, os tempos devem ser memorizados com a resolução de 1 segundo.

O cartão de condutor deve poder memorizar os dados relativos aos seguintes incidentes detectados pelo aparelho de controlo durante o período de inserção do cartão:

— sobreposição de tempos (se este cartão for a causa do incidente),

— inserção de cartão durante a condução (se este cartão for o protagonista do incidente),

— última sessão de cartão encerrada incorrectamente (se este cartão for o protagonista do incidente),

— interrupção da alimentação energética,

— erro nos dados de movimento,

— tentativa de violação da segurança.

O cartão de condutor deve poder memorizar os seguintes dados relativos àqueles incidentes:

— código do incidente,

— data e hora do início do incidente (ou da inserção do cartão caso o incidente estivesse em curso nesse momento),

— data e hora do final do incidente (ou da retirada do cartão caso o incidente estivesse em curso nesse momento),

— VRN e Estado-Membro de matrícula do veículo no qual se produziu o incidente.

*Nota:* no que se refere ao incidente «sobreposição de tempos»:

— a data e a hora de início do incidente devem corresponder à data e à hora de retirada do cartão do veículo anterior,

— a data e a hora do final do incidente devem corresponder à data e à hora de inserção do cartão no veículo presente,

— os dados relativos ao veículo devem corresponder ao veículo presente, no qual se produziu o incidente.

*Nota:* no que se refere ao incidente «última sessão de cartão encerrada incorrectamente»:

— a data e a hora de início do incidente devem corresponder à data e à hora de inserção do cartão na sessão encerrada incorrectamente,

— a data e a hora do final do incidente devem corresponder à data e à hora de inserção do cartão na sessão durante a qual o incidente foi detectado (sessão em curso),

— os dados relativos ao veículo devem corresponder ao veículo no qual a sessão não foi encerrada correctamente.

O cartão de condutor deve poder memorizar os dados relativos aos 6 incidentes mais recentes de cada um dos seis tipos indicados no n.º 204 (ou seja, os dados relativos a 36 incidentes).

Para efeitos desta secção, os tempos devem ser memorizados com a resolução de 1 segundo.

O cartão de condutor deve poder memorizar os dados relativos às seguintes falhas detectadas pelo aparelho de controlo durante o período de inserção do cartão:

— falha do cartão (se este for o protagonista da falha),

— falha do aparelho de controlo.

O cartão de condutor deve poder memorizar os seguintes dados relativos àquelas falhas:

— código da falha,

— data e hora do início da falha (ou da inserção do cartão caso a falha estivesse em curso nesse momento),

— data e hora do final da falha (ou da retirada do cartão caso a falha estivesse em curso nesse momento),

— VRN e Estado-Membro de matrícula do veículo no qual se produziu a falha.

O cartão de condutor deve poder memorizar os dados relativos às 12 falhas mais recentes de cada um dos dois tipos indicados no n.º 207 (ou seja, os dados relativos a 24 falhas).

O cartão de condutor deve poder memorizar os seguintes dados relativos a actividades de controlo:

— data e hora do controlo,

— número e Estado-Membro emissor do cartão de controlo,

— tipo do controlo: visualização, impressão, descarregamento da VU e/ou descarregamento do cartão (ver nota),

— período descarregado (se o controlo for de descarregamento),

— VRN e Estado-Membro de matrícula do veículo no qual teve lugar o controlo.

*Nota:* os requisitos de segurança implicam que o descarregamento do cartão só seja registado se executado por intermédio de um aparelho de controlo.

O cartão de condutor deve poder guardar 1 registo deste tipo.

O cartão de condutor deve poder memorizar os dados relativos ao veículo que abriu a sua sessão em curso:

— data e hora de abertura da sessão (ou seja, da inserção do cartão), com a resolução de 1 segundo,

— VRN e Estado-Membro de matrícula.

O cartão de condutor deve poder memorizar os seguintes dados relativos às condições especiais introduzidas durante o período de inserção do cartão (independentemente da ranhura):

— data e hora da introdução,

— tipo de condição especial.

O cartão de condutor deve poder guardar 56 registos deste tipo.

O cartão de centro de ensaio deve poder memorizar um número de identificação pessoal (código PIN).

O cartão de centro de ensaio deve poder memorizar as chaves criptográficas necessárias ao emparelhamento dos sensores de movimentos com as unidades-veículo.

O cartão de centro de ensaio deve poder memorizar os seguintes dados relativos à sua identificação:

— número do cartão,

— Estado-Membro emissor, autoridade emissora, data de emissão,

— datas de início e de cessação do prazo de validade.

O cartão de centro de ensaio deve poder memorizar os seguintes dados de identificação do respectivo titular:

— nome do centro de ensaio,

— endereço do centro de ensaio,

— apelido do titular,

— nome próprio do titular,

— idioma preferencial.

O cartão de centro de ensaio deve poder memorizar os dados relativos à utilização de veículos de modo idêntico a um cartão de condutor.

O cartão de centro de ensaio deve poder memorizar pelo menos 4 registos deste tipo.

O cartão de centro de ensaio deve poder memorizar os dados relativos à actividade de condutor de modo idêntico a um cartão de condutor.

O cartão de centro de ensaio deve poder guardar os dados relativos à actividade de condutor durante pelo menos 1 dia de actividade média do condutor.

O cartão de centro de ensaio deve poder memorizar os dados relativos ao início e/ou ao final dos períodos de trabalho diário de modo idêntico a um cartão de condutor.

O cartão de centro de ensaio deve poder guardar pelo menos 3 pares de registos deste tipo.

O cartão de centro de ensaio deve poder memorizar os dados relativos a incidentes e a falhas de modo idêntico a um cartão de condutor.

O cartão de centro de ensaio deve poder memorizar os dados relativos aos 3 incidentes mais recentes de cada um dos seis tipos indicados no n.º 204 (ou seja, os dados relativos a 18 incidentes) e os dados relativos às 6 falhas mais recentes de cada um dos dois tipos indicados no n.º 207 (ou seja, os dados relativos a 12 falhas).

O cartão de centro de ensaio deve poder memorizar os dados relativos à actividade de controlo de modo idêntico a um cartão de condutor.

O cartão de centro de ensaio deve poder guardar os registos relativos a operações de calibração e/ou de ajustamento do tempo executadas durante o período de inserção do cartão num aparelho de controlo.

Cada registo relativo a calibração deve poder guardar os seguintes dados:

— finalidade da calibração (primeira instalação, instalação, inspecção periódica),

— identificação do veículo,

— parâmetros actualizados ou confirmados (dimensões w, k, l, w, k, l, medida do pneumático, ponto de regulação do eventual dispositivo de limitação da velocidade, valor odométrico actual e anterior, data e hora actual e anterior),

— identificação do aparelho de controlo (número de peça da VU, número de série da VU, número de série do sensor de movimentos).

O cartão de centro de ensaio deve poder memorizar pelo menos 88 registos deste tipo.

O cartão de centro de ensaio deve ser equipado com um contador que indique o número total de calibrações executadas com o cartão.

O cartão de centro de ensaio deve ser equipado com um contador que indique o número de calibrações executadas desde o seu último descarregamento.

O cartão de centro de ensaio deve poder memorizar os dados relativos às condições especiais de modo idêntico a um cartão de condutor. O cartão de centro de ensaio deve poder memorizar 2 registos deste tipo.

O cartão de controlo deve poder memorizar os seguintes dados relativos à sua identificação:

— número do cartão,

— Estado-Membro emissor, autoridade emissora, data de emissão,

— eventuais datas de início e de cessação do prazo de validade.

O cartão de controlo deve poder memorizar os seguintes dados de identificação do respectivo titular:

— nome do organismo de controlo,

— endereço do organismo de controlo,

— apelido do titular,

— nome próprio do titular,

— idioma preferencial.

O cartão de controlo deve poder memorizar os seguintes dados relativos a actividades de controlo:

— data e hora do controlo,

— tipo do controlo (visualização, impressão, descarregamento da VU e/ou descarregamento do cartão),

— período do descarregamento (eventual),

— VRN e Estado-Membro de matrícula do veículo sujeito ao controlo,

— número do cartão e Estado-Membro emissor do cartão de condutor sujeito ao controlo.

O cartão de controlo deve poder guardar pelo menos 230 registos deste tipo.

O cartão de empresa deve poder memorizar os seguintes dados relativos à sua identificação:

— número do cartão,

— Estado-Membro emissor, autoridade emissora, data de emissão,

— eventuais datas de início e de cessação do prazo de validade.

O cartão de empresa deve poder memorizar os seguintes dados de identificação do respectivo titular:

— nome da empresa,

— endereço da empresa.

O cartão de empresa deve poder memorizar os seguintes dados relativos à actividade da empresa:

— data e hora da actividade,

— tipo de actividade: início (lock-in) e/ou final (lock-out) de bloqueamento da VU, descarregamento da VU e/ou descarregamento do cartão,

— período do descarregamento (eventual),

— VRN e Estado-Membro de matrícula do veículo,

— número e Estado-Membro emissor do cartão (em caso de descarregamento do cartão).

O cartão de empresa deve poder guardar pelo menos 230 registos deste tipo.
