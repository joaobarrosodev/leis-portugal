### 2. ESPECIFICAÇÕES RELATIVAS AOS BLOCOS DE DADOS

Nesta secção aplicam-se as seguintes convenções à notação de formato:

— caracteres a negro (bold) indicam texto normal a imprimir (a impressão vem em caracteres normais),

— caracteres normais indicam variáveis (pictogramas ou dados) a substituir pelos seus valores para impressão,

— ao lado dos nomes das variáveis são acrescentados travessões que indicam o comprimento de atributo disponível para cada variável,

— as datas são especificadas pelo formato «dd/mm/aaaa» (dia, mês, ano), podendo também ser utilizado o formato «dd.mm.aaaa»,

— o termo «identificação do cartão» traduz-se pela seguinte composição: tipo do cartão (através de uma combinação de pictogramas); código do Estado-Membro emissor do cartão; barra inclinada para a frente; número do cartão (com os índices de substituição e de renovação separados por um espaço):

Na impressão utilizam-se os seguintes blocos de dados e/ou registos de dados, com os seguintes significados e formatos:

Número do bloco ou do registo Significado

1 **Data e hora de impressão do documento**

2 **Tipo de impressão** Identificador de bloco Combinação de pictogramas de impressão (ver apêndice 3) Fixação do dispositivo de limitação da velocidade (apenas impressão de velocidade excessiva)

3 **Identificação do titular do cartão** Identificador de bloco. P = pictograma de pessoa Apelido do titular Nome próprio do titular (eventual) Identificação do cartão Prazo de validade do cartão (eventual) Se se tratar de um cartão não pessoal, ao qual não se aplique apelido do titular, o nome impresso será o da empresa, do centro de ensaio ou do organismo de controlo.

4 **Identificação do veículo** Identificador de bloco VIN Estado-Membro de matrícula e VRN

5 **Identificação da VU** Identificador de bloco Nome do fabricante da VU Número de peça da VU

6 **Última calibração do aparelho de controlo** Identificador de bloco Nome do centro de ensaio Identificação do cartão do centro de ensaio Data da calibração

7 **Último controlo (por um agente controlador)** Identificador de bloco Identificação do cartão do controlador Data, hora e tipo do controlo Tipo de controlo: até quatro pictogramas. O tipo de controlo pode ser (uma combinação) de:: Descarregamento do cartão,: Descarregamento da VU,: Impressão,: Visualização

8 **Actividades de condutor memorizadas num cartão por ordem de ocorrência** Identificador de bloco Data do pedido (dia de calendário que é alvo da impressão) + Contador de presença diária do cartão

8.1 *Período durante o qual o cartão não esteve inserido* 8.1aIdentificador de registo (início do período)8.1b *Período desconhecido*. Hora de início e de final, duração8.1c *Actividade introduzida manualmente* Pictograma da actividade, hora de início e de final (inclusive), duração, períodos de repouso de pelo menos uma hora assinalados por uma estrela.

8.2 *Inserção do cartão na ranhura S* Identificador de registo; S = Pictograma de ranhura Estado-Membro de matrícula e VRN do veículo Valor odométrico do veículo à inserção do cartão

8.3 *Actividade (enquanto o cartão esteve inserido)* Pictograma da actividade, hora de início e de final (inclusive), duração, situação da condução (pictograma de tripulação se for CREW, em branco se for SINGLE), períodos de repouso de pelo menos uma hora assinalados por uma estrela.

8.3a *Condição especial.* Hora de introdução, pictograma da condição especial (ou combinação de pictogramas).

8.4 *Retirada do cartão* Valor odométrico do veículo e distância percorrida desde a última inserção com valor odométrico conhecido

9 **Actividades de condutor memorizadas numa VU por ranhura e em ordem cronológica** Identificador de bloco Data do pedido (dia de calendário alvo da impressão) Valor odométrico do veículo às 00:00 e às 24:00

10 **Actividades tratadas na ranhura S** Identificador de bloco

10.1 *Período em que não esteve nenhum cartão inserido na ranhura S* Identificador de registo Nenhum cartão inserido Valor odométrico do veículo no início do período

10.2 *Inserção de cartão* Identificador de registo da inserção do cartão Apelido do condutor Nome próprio do condutor Identificação do cartão de condutor Prazo de validade do cartão de condutor EM de matrícula e VRN do veículo anterior Data e hora de retirada do cartão do veículo anterior Linha em branco Valor odométrico do veículo à inserção do cartão, bandeira a indicar se houve introdução manual de actividades de condutor (M se sim, em branco se não).

10.3 *Actividade* Pictograma da actividade, hora de início e de final (inclusive), duração, situação da condução (pictograma de tripulação se for CREW, em branco se for SINGLE), períodos de repouso de pelo menos uma hora assinalados por uma estrela.

10.3a *Condição especial*. Hora de introdução, pictograma da condição especial (ou combinação de pictogramas).

10.4 *Retirada do cartão ou final do período «sem cartão»* Valor odométrico do veículo à retirada do cartão ou no final do período «sem cartão» e distância percorrida desde a inserção ou desde o início do período «sem cartão».

11 **Síntese diária** Identificador de bloco

11.1 *Síntese da VU para os períodos sem cartão na ranhura do condutor* Identificador de bloco

11.2 *Síntese da VU para os períodos sem cartão na ranhura do ajudante* Identificador de bloco

11.3 *Síntese da VU por cada condutor (principal ou ajudante)* Identificador de registo Apelido do condutor Nome próprio do condutor Identificação do cartão de condutor

11.4 *Introdução do lugar de início e/ou final de um período de trabalho diário* pi = pictograma do lugar, hora, país, região, Valor odométrico

11.5 *Totais de actividade (de um cartão)* Duração total da condução, distância percorrida Duração total do trabalho e da disponibilidade Duração total dos períodos de repouso e desconhecidos Duração total das actividades da tripulação

11.6 *Totais de actividade (períodos sem ranhura de cartão de condutor principal)* Duração total da condução, distância percorrida Duração total do trabalho e da disponibilidade Duração total dos períodos de repouso

11.7 *Totais de actividade (períodos sem ranhura de cartão de ajudante)* Duração total do trabalho e da disponibilidade Duração total dos períodos de repouso

11.8 *Totais de actividade (por condutor, incluídas ambas as ranhuras)* Duração total da condução, distância percorrida Duração total do trabalho e da disponibilidade Duração total dos períodos de repouso Duração total das actividades de tripulação Se se pretender uma impressão deste tipo para a data actual, a síntese diária é calculada com base nos dados disponíveis no momento da impressão.

12 **Incidentes e/ou falhas memorizados num cartão**

12.1Identificador de bloco para os últimos 5 «incidentes e falhas» do cartão

12.2Identificador de bloco para todos os «incidentes» registados no cartão

12.3Identificador de bloco para todas as «falhas» registadas no cartão

12.4 *Registo de incidente e/ou falha* Identificador de registo Pictograma do incidente/falha, objectivo do registo, data e hora de início Código adicional do incidente/falha (eventual), duração Estado-Membro de matrícula e VRN do veículo no qual se produziu o incidente ou a falha

13 **Incidentes e/ou falhas memorizados ou em curso numa VU**

13.1Identificador de bloco para os últimos 5 «incidentes e falhas» da VU

13.2Identificador de bloco para todos os «incidentes» registados ou em curso na VU

13.3Identificador de bloco para todas as «falhas» registadas ou em curso na VU

13.4 *Registo de incidente e/ou falha* Identificador de registo Pictograma do incidente/falha, objectivo do registo, data e hora de início Código adicional do incidente/falha (eventual), quantidade de incidentes similares no mesmo dia, duração Identificação dos cartões inseridos no início ou final do incidente ou falha (até 4 linhas sem repetir duas vezes os mesmos números de cartão) Caso em que não esteja nenhum cartão inserido O objectivo do registo (p) é um código numérico que explica por que foi registado o incidente ou a falha, codificados segundo o elemento de dado EventFaultRecordPurpose.

14 **Identificação da VU** Identificador de bloco Nome do fabricante da VU Endereço do fabricante da VU Número de peça da VU Número de homologação da VU Número de série da VU Ano de fabrico da VU Versão do software da VU e sua data de instalação

15 **Identificação do sensor** Identificador de bloco Número de série do sensor Número de homologação do sensor Data da primeira instalação do sensor

16 **Dados da calibração** Identificador de bloco

16.1 *Registo da calibração* Identificador de registo Centro de ensaio que efectuou a calibração Endereço do centro de ensaio Identificação do cartão do centro de ensaio Prazo de validade do cartão do centro de ensaio Linha em branco Data da calibração + objectivo da calibração VIN Estado-Membro de matrícula e VRN Coeficiente característico do veículo Constante do aparelho de controlo Perímetro efectivo dos pneumáticos das rodas Dimensão dos pneumáticos montados Instalação do dispositivo de limitação da velocidade Valores odométricos antigo e novo O objectivo da calibração (p) é um código numérico que explica por que foram registados estes parâmetros de calibração, codificados segundo o elemento de dado CalibrationPurpose.

17 **Ajustamento do tempo** Identificador de bloco

17.1 *Registo do ajustamento do tempo* Identificador do registo Data e hora antigas Data e hora novas Centro de ensaio que efectuou o ajustamento do tempo Endereço do centro de ensaio Identificação do cartão do centro de ensaio Prazo de validade do cartão do centro de ensaio

18 **Incidente e falha mais recentes registados na VU** Identificador de bloco Data e hora do incidente mais recente Data e hora da falha mais recente

19 **Informação sobre controlo de excesso de velocidade** Identificador de bloco Data e hora do último OVER SPEEDING CONTROL Data e hora do primeiro excesso de velocidade e quantidade de tais incidentes desde então

20 **Registo do excesso de velocidade**

20.1Identificador do bloco «primeiro excesso de velocidade desde a última calibração»

20.2Identificador do bloco «os 5 mais graves nos últimos 365 dias»

20.3Identificador do bloco «o mais grave de cada um dos últimos 10 dias de ocorrência»

20.4Identificador do registo Data, hora e duração Velocidades máxima e média, quantidade de incidentes similares no mesmo dia Apelido do condutor Nome próprio do condutor Identificação do cartão do condutor

20.5Não existindo registo de excesso de velocidade num bloco

21 **Informação manuscrita** Identificador de bloco21.1Lugar do controlo21.2Assinatura do controlador21.3Das horas21.4Às horas21.5Assinatura do condutor «Informação manuscrita»: por cima de um atributo manuscrito, inserir linhas em branco em quantidade suficiente para poder escrever a informação necessária ou proceder à assinatura.
