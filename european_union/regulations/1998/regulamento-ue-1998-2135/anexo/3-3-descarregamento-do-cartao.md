#### 3.3. Descarregamento do cartão

O descarregamento de um cartão tacográfico inclui as seguintes etapas:

— Descarregamento da informação comum do cartão para os EF ICC e IC. Esta informação é opcional e não é securizada com uma assinatura digital.

— Descarregamento dos EF Card_Certificate e CA_Certificate. Esta informação não é securizada com uma assinatura digital.

— Descarregamento dos outros EF de dados de aplicação (dentro do DF Tachograph), com excepção do EF Card_Download. Esta informação é securizada com uma assinatura digital.

— É obrigatório descarregar pelo menos os EF Application_Identification e ID por cada sessão de descarregamento.

— No descarregamento de um cartão de condutor é também obrigatório descarregar os seguintes EF:

— Events_Data,

— Faults_Data,

— Driver_Activity_Data,

— Vehicles_Used,

— Places,

— Control_Activity_Data,

— Specific_Conditions.

— No descarregamento de um cartão de condutor, actualizar a data de LastCard_Download no EF Card_Download.

— No descarregamento de um cartão de centro de ensaio, reinicializar o contador de calibração no EF Card_Download.

O IDE inicia a sequência do seguinte modo:

| Cartão | Direcção | IDE/IFD | Significado/Observações |
| --- | --- | --- | --- |
|  |  | Reinicialização do hardware |  |
| ATR |  |  |  |

É opcional utilizar PPS para passar a um ritmo mais elevado de báudios, desde que o ICC o suporte.

É a seguinte a sequência de descarregamento dos EF ICC, IC, Card_Certificate e CA_Certificate:

| Cartão | Direcção | IDE/IFD | Significado/Observações |
| --- | --- | --- | --- |
|  |  | Select File | Selecção por identificadores de ficheiro |
| OK |  |  |  |
|  |  | Read Binary | Se o ficheiro contiver mais dados do que o tamanho do tampão do leitor ou do cartão, o comando tem de ser repetido até todo o ficheiro ter sido lido. |
| Dados do ficheiro OK |  | Memorizar dados no ESM | Em conformidade com 3.4 (Formato de memorização dos dados). |

Nota: Antes de seleccionar o EF Card_Certificate, deve ser seleccionada a aplicação tacográfica (selecção por AID).

Utiliza-se a seguinte sequência para cada um dos seguintes ficheiros, que têm de ser descarregados com as respectivas assinaturas:

| Cartão | Dir. | IDE/IFD | Significado/Observações |
| --- | --- | --- | --- |
|  |  | Select File |  |
| OK |  |  |  |
|  |  | Perform Hash of File | Calcula o valor hash sobre o conteúdo dos dados do ficheiro seleccionado, utilizando o algoritmo prescrito nos termos do apêndice 11. Este comando não é um ISO-Command. |
| Calcular Hash of File e memorizar valor Hash temporariamente |  |  |  |
| OK |  |  |  |
|  |  | Read Binary | Se o ficheiro contiver mais dados do que o tampão do leitor ou o cartão suportar, o comando tem de ser repetido até todo o ficheiro ter sido lido. |
| Dados do ficheiro OK |  | Memorizar no ESM dados recebidos | Em conformidade com 3.4 (Formato de memorização dos dados). |
|  |  | PSO: Compute Digital Signature |  |
| Executar operação de segurança «Compute Digital Signature» utilizando o valor Hash temporariamente memorizado |  |  |  |
| Assinatura OK |  | Juntar os dados aos anteriormente memorizados no ESM | Em conformidade com 3.4 (Formato de memorização dos dados). |

É a seguinte a sequência utilizada para reinicializar o contador NoOfCalibrationsSinceDownload no EF Card_Download num cartão de centro de ensaio:

| Cartão | Dir. | IDE/IFD | Significado/Observações |
| --- | --- | --- | --- |
|  |  | Select File EF Card_Download | Selecção por identificadores de ficheiro |
| OK |  |  |  |
|  |  | Update Binary NoOfCalibrationsSinceDownload= ′00 00′ |  |
| Reinicializa o número de descarregamento do cartão |  |  |  |
| OK |  |  |  |
