### RELATÓRIO DE ALTERAÇÃO DE INVENTÁRIO (ICR)

| **Identificador (label)** | **Conteúdo** | **Observações** | **#** |
| --- | --- | --- | --- |
| MBA | Caracteres (4) | Código da MBA para a qual é elaborado o relatório | 1 |
| Report type | Caracteres (1) | I para relatório de alteração de inventário | 2 |
| Report date | DDMMAAAA | Data em que o relatório foi preenchido | 3 |
| Report number | Numérico (8) | Número sequencial | 4 |
| Line count | Numérico (8) | Número total de linhas do relatório | 5 |
| Start report | DDMMAAAA | Data do primeiro dia do período coberto pelo relatório | 6 |
| End report | DDMMAAAA | Data do último dia do período coberto pelo relatório | 7 |
| Reporting person | Caracteres (30) | Nome do responsável pelo relatório | 8 |
| Transaction ID | Numérico (8) | Número sequencial | 9 |
| IC code | Caracteres (2) | Tipo de alteração de inventário | 10 |
| Batch | Caracteres (20) | Identificador único para um lote de materiais nucleares | 11 |
| KMP | Caracteres (1) | Ponto principal de medição | 12 |
| Measurement | Caracteres (1) | Código de medição | 13 |
| Material form | Caracteres (2) | Código de forma do material | 14 |
| Material container | Caracteres (1) | Código de contentor de material | 15 |
| Material state | Caracteres (1) | Código de estado do material | 16 |
| MBA from | Caracteres (4) | Código da MBA expedidora (para alterações de inventário, usar apenas os códigos RD ou RF) | 17 |
| MBA to | Caracteres (4) | Código da MBA destinatária (para alterações de inventário, usar apenas os códigos SD ou SF) | 18 |
| Previous batch | Caracteres (20) | Nome do lote anterior (para alterações de inventário, usar apenas o código RB) | 19 |
| Original date | DDMMAAAA | Data contabilística da linha a corrigir (sempre a da primeira linha da cadeia de correcções) | 20 |
| PIT date | DDMMAAAA | Data da elaboração do inventário físico (PIT) a que se referem os ajustamentos das diferenças inexplicadas de material (para alterações de inventário, usar apenas o código MF) | 21 |
| Line number | Numérico (8) | Número sequencial | 22 |
| Accounting date | DDMMAAAA | Data na qual ocorreu ou se tomou conhecimento da alteração de inventário | 23 |
| Items | Numérico (6) | Número de artigos | 24 |
| Element category | Caracteres (1) | Categoria de materiais nucleares | 25 |
| Element weight | Numérico (24,3) | Peso do elemento | 26 |
| Isotope | Caracteres (1) | G para o U-235, K para o U-233, J para uma mistura de U-235 e U-233 | 27 |
| Fissile weight | Numérico (24,3) | Peso dos isótopos cindíveis | 28 |
| Isotopic Composition | Caracteres (130) | Peso dos isótopos U, Pu (se tiver sido acordado nas disposições especiais de salvaguardas) | 29 |
| Obligation | Caracteres (2) | Compromisso em matéria de salvaguardas | 30 |
| Previous category | Caracteres (1) | Categoria anterior de materiais nucleares (para alterações de inventário, usar apenas os códigos CB, CC ou CE) | 31 |
| Previous obligation | Caracteres (2) | Compromisso anterior (para alterações de inventário, usar apenas os códigos BR, CR ou PR) | 32 |
| CAM code from | Caracteres (8) | Código de identificação de pequenos detentores expedidores | 33 |
| CAM code to | Caracteres (8) | Código de identificação de pequenos detentores receptores | 34 |
| Document | Caracteres (70) | Referência interna do operador para documentos de apoio | 35 |
| Container ID | Caracteres (20) | Identificador interno do operador para o contentor | 36 |
| Correction | Caracteres (1) | D para supressões, A para adições que façam parte dum par supressão/adição, L para linhas atrasadas (adições isoladas) | 37 |
| Previous report | Numérico (8) | Número do relatório com a linha a corrigir | 38 |
| Previous line | Numérico (8) | Número da linha a corrigir | 39 |
| Comment | Caracteres (256) | Comentários do operador | 40 |
| Burn-up | Numérico (6) | Taxa de combustão em MW dia/tonelada (para alterações de inventário, usar apenas os códigos NL e NP em reactores nucleares) | 41 |
| CRC | Numérico (20) | Código de controlo (hash code) da linha para efeitos de controlo de qualidade | 42 |
| Previous CRC | Numérico (20) | Código de controlo da linha a corrigir | 43 |
| Advance notification | Caracteres (8) | Referência a uma notificação prévia enviada ao Euratom (para alterações de inventário, usar apenas os códigos RD, RF, SD ou SF) | 44 |
| Campaign | Caracteres (12) | Identificador de campanha para instalações de reprocessamento | 45 |
| Reactor | Caracteres (12) | Código do reactor para campanhas de reprocessamento | 46 |
| Error path | Caracteres (8) | Código especial para efeitos de avaliação Notas explicativas | 47 |

Notas explicativas

1. MBA:

2. REPORT TYPE/TIPO DE RELATÓRIO:

3. REPORT DATE/DATA DO RELATÓRIO:

4. REPORT NUMBER/NÚMERO DO RELATÓRIO:

5. LINE COUNT/CONTAGEM DE LINHAS:

6. START REPORT/INÍCIO DO RELATÓRIO:

7. END REPORT/FIM DO RELATÓRIO:

8. REPORTING PERSON/PESSOA RESPONSÁVEL:

9. TRANSACTION ID/IDENTIFICAÇÃO DA TRANSACÇÃO:

10. IC CODE/CÓDIGO IC:

| **Designação** | **Código** | **Explicação** |
| --- | --- | --- |
| Recepção | RD | Recepção de materiais nucleares provenientes duma área de balanço dos materiais situada no interior da União Europeia. |
| Importação | RF | Importação de materiais nucleares de um país terceiro |
| Recepção proveniente duma actividade não sujeita a salvaguardas | RN | Recepção de materiais nucleares provenientes duma actividade não sujeita a salvaguardas (artigo 34.º). |
| Expedição | SD | Transferência de materiais nucleares para uma área de balanço dos materiais situada no interior da União Europeia. |
| Exportação | SF | Exportação de materiais nucleares para um país terceiro |
| Expedição para uma actividade não sujeita a salvaguardas | SN | Transferência de materiais nucleares para uma actividade não sujeita a salvaguardas (artigo 34.º). |
| Transferência para resíduos acondicionados | TC | Materiais nucleares contidos em resíduos, medidos ou estimados com base em medições e que foram acondicionados de tal forma (por exemplo, em vidro, cimento, betão ou betume) que não possam ser sujeitos a utilizações nucleares posteriores. A quantidade de materiais nucleares assim transferida deve ser retirada do inventário da área de balanço dos materiais. Devem conservar-se registos separados para este tipo de materiais. |
| Eliminação para o ambiente | TE | Materiais nucleares contidos em resíduos, medidos ou estimados com base em medições e que foram irreversivelmente eliminados para o ambiente como resultado de uma descarga planeada. A quantidade de materiais nucleares assim transferida deve ser retirada do inventário da área de balanço dos materiais. |
| Transferência para resíduos conservados | TW | Materiais nucleares produzidos por reciclagem ou na sequência de um acidente de exploração, contidos em resíduos, medidos ou estimados com base em medições e que foram transferidos para um local determinado no interior da área de balanço dos materiais e do qual podem ser retirados. A quantidade de materiais nucleares assim transferida deve ser retirada do inventário da área de balanço dos materiais. Devem conservar-se registos separados para este tipo de materiais. |
| Retransferência proveniente de resíduos acondicionados | FC | Retransferência de resíduos acondicionados para o inventário da área de balanço dos materiais. Aplica-se sempre que os resíduos acondicionados são sujeitos a tratamento. |
| Retransferência proveniente de resíduos conservados | FW | Retransferência de resíduos conservados para o inventário da área de balanço dos materiais. Aplica-se sempre que os resíduos conservados são retirados de uma localização específica, situada no interior da área de balanço dos materiais, quer para tratamento com separação de elementos no interior da área de balanço dos materiais quer para expedição para fora desta área. |
| Perda acidental | LA | Perda, por inadvertência e irreparável, de uma quantidade de materiais nucleares devido a um acidente operacional. A utilização deste código requer o envio dum relatório especial à Comissão. |
| Ganho acidental | GA | Material nuclear encontrado inesperadamente, excepto quando detectado no decurso do estabelecimento dum inventário físico. A utilização deste código requer o envio dum relatório especial à Comissão. |
| Alteração de categoria | CE | Transferência contabilística de uma quantidade de materiais nucleares de uma categoria para outra (artigo 18.º) como resultado dum processo de enriquecimento (deve registar-se uma única linha por alteração de categoria). |
| Alteração de categoria | CB | Transferência contabilística de uma quantidade de materiais nucleares de uma categoria para outra (artigo 18.º) como resultado duma operação de mistura (deve registar-se uma única linha por alteração de categoria). |
| Alteração de categoria | CC | Transferência contabilística de uma quantidade de materiais nucleares de uma categoria para outra (artigo 18.º) para todos os tipos de alteração de categoria não abrangidos pelos códigos CE ou CB (deve registar-se uma única linha por alteração de categoria). |
| Modificação do lote | RB | Transferência contabilística de uma quantidade de materiais nucleares de um lote para outro (deve registar-se uma única linha por modificação de lote). |
| Alteração de compromisso especial | BR | Transferência contabilística de uma quantidade de materiais nucleares de um compromisso especial relativo a salvaguardas para outro (artigo 17.º, n.º 1), por forma a equilibrar as existências totais de urânio após uma operação de mistura (deve registar-se uma única linha por alteração de compromisso). |
| Alteração de compromisso especial | PR | Transferência contabilística de uma quantidade de materiais nucleares de um compromisso especial relativo a salvaguardas para outro (artigo 17.º, n.º 1), utilizada quando os materiais nucleares entram ou saem dum agrupamento de instalações para efeitos contabilísticos (deve registar-se uma única linha por alteração de compromisso). |
| Alteração de compromisso especial | SR | Transferência contabilística de uma quantidade de materiais nucleares de um compromisso especial relativo a salvaguardas para outro (artigo 17.º, n.º 1), após um intercâmbio ou uma substituição dum compromisso (deve registar-se uma única linha por alteração de compromisso). |
| Alteração de compromisso especial | CR | Transferência contabilística de uma quantidade de materiais nucleares de um compromisso especial relativo a salvaguardas para outro (artigo 17.º, n.º 1), para todos os casos não abrangidos pelos códigos BR, PR ou SR (deve registar-se uma única linha por alteração de compromisso). |
| Produção nuclear | NP | Aumento da quantidade de materiais nucleares devido a transformações nucleares. |
| Perda nuclear | NL | Diminuição da quantidade de materiais nucleares devido a transformações nucleares. |
| Diferença entre o expedidor e o destinatário | DI | Diferença entre o expedidor e o destinatário (ver n.º 19 do artigo 2.º). |
| Nova medição | NM | Quantidade de materiais nucleares, num determinado lote, contabilizada na área de balanço dos materiais, igual à diferença entre uma quantidade recentemente medida e a quantidade previamente contabilizada e que não corresponde nem a uma diferença entre o expedidor e o destinatário nem a uma correcção. |
| Ajustamento do balanço | BJ | Quantidade de materiais nucleares contabilizada na área de balanço dos materiais, igual à diferença entre o resultado dum inventário físico elaborado pelo operador para sua própria utilização (sem envio duma relação de inventário físico à Comissão) e o inventário de contabilidade estabelecido na mesma data. |
| Diferença inexplicada de material | MF | Ajustamento contabilístico para diferenças inexplicadas de materiais. Deve ser igual à diferença entre o inventário físico final (PE) e o inventário de contabilidade final (BA) comunicados no relatório de balanço dos materiais (anexo IV). A data de origem deve ser a da elaboração do inventário físico enquanto que a data contabilística deve ser posterior. |
| Arredondamentos | RA | Ajustamentos por arredondamento destinados a fazer coincidir a soma das quantidades constantes do relatório para um dado período com o inventário de contabilidade final da área de balanço dos materiais. |
| Ajustamento de isótopos | R5 | Ajustamentos destinados a fazer coincidir a soma das quantidades de isótopos constantes do relatório com o inventário de contabilidade final para o U 235 da área de balanço dos materiais. |
| Produção de material | MP | Quantidade de materiais nucleares obtida a partir de substâncias que, na origem, não se encontravam sujeitas a salvaguardas e cuja concentração excede agora os níveis mínimos. |
| Fim da utilização | TU | Quantidade de materiais nucleares considerados irrecuperáveis por razões práticas ou económicas que: i) é incorporada em produtos finais utilizados para fins não nucleares, ou ii) contida em resíduos, em concentrações muito baixas, medida ou estimada com base em medições, mesmo que estes materiais não sejam eliminados para o ambiente. A quantidade de materiais nucleares assim transferida deve ser retirada do inventário da área de balanço dos materiais. |
| Inventário de contabilidade final | BA | Inventário de contabilidade no fim do período coberto pelo relatório e na data da elaboração do inventário físico, separado para cada categoria de materiais nucleares e para cada compromisso especial relativo a salvaguardas. |

11. BATCH/LOTE:

a) No caso da alteração de inventário intitulada «recepção (RD)», deve ser comunicada a designação do lote escolhida pelo expedidor;

b) Uma designação não deve ser usada novamente para outro lote na mesma área de balanço dos materiais.

12. KMP:

13. MEASUREMENT/MEDIÇÃO:

| **Valor medido** | **Valor estimado** | **Explicação** |
| --- | --- | --- |
| M | E | Na área de balanço dos materiais para a qual o relatório é elaborado. |
| N | F | Noutra área de balanço dos materiais. |
| T | G | Na área de balanço dos materiais para a qual o relatório é elaborado, quando os pesos já foram indicados num relatório de alteração de inventário anterior ou numa relação do inventário físico. |
| L | H | Noutra área de balanço dos materiais, quando os pesos já foram indicados num relatório de alteração de inventário anterior ou numa relação do inventário físico para a área de balanço dos materiais actual. |

14. MATERIAL FORM/FORMA DO MATERIAL:

| **Tipo principal de forma do material** | **Subtipo** | **Código** |
| --- | --- | --- |
| Minérios |  | OR |
| Concentrados |  | YC |
| Hexafluoreto de urânio (UF6) |  | U6 |
| Tetrafluoreto de urânio (UF4) |  | U4 |
| Dióxido de urânio (UO2) |  | U2 |
| Trióxido de urânio (UO3) |  | U3 |
| Óxido de urânio (U3O8) |  | U8 |
| Óxido de tório (ThO2) |  | T2 |
| Soluções | Nitrato | LN |
| Fluoreto | LF |  |
| Outros | LO |  |
| Pó | Homogéneos | PH |
| Heterogéneo | PN |  |
| Cerâmicas | Pastilhas | CP |
| Elementos esféricos | CS |  |
| Outros | CO |  |
| Metal | Puro | MP |
| Ligas | MA |  |
| Combustível | Varas, agulhas | ER |
| Placas | EP |  |
| Feixes | EB |  |
| Elementos | EA |  |
| Outros | EO |  |

| **Tipo principal de forma do material** | **Subtipo** | **Código** |
| --- | --- | --- |
| Fontes seladas |  | QS |
| Pequenas quantidades, amostras |  | SS |
| Refugos | Homogéneos | SH |
| Heterogéneos (sobras, escória, lamas, finos, outros) | SN |  |
| Resíduos sólidos | Invólucros | AH |
| Mistos (plásticos, luvas, papéis, etc.) | AM |  |
| Material contaminado | AC |  |
| Outros | AO |  |
| Resíduos líquidos | De baixa actividade | WL |
| De média actividade | WM |  |
| De alta actividade | WH |  |
| Resíduos acondicionados | Vidro | NG |
| Betume | NB |  |
| Betão | NC |  |
| Outros | NO |  |

15. MATERIAL CONTAINER/CONTENTOR DE MATERIAL:

**Tipo de contentor** **Código**

Cilindro C

Caixa P

Tambor D

Unidade de combustível separada S

Gaiola de transporte B

Garrafa F

Reservatório ou outro recipiente T

Outros O

16. MATERIAL STATE/ESTADO DO MATERIAL:

**Estado** **Código**

Materiais nucleares frescos F

Materiais nucleares irradiados I

Resíduos W

Materiais irrecuperáveis N

17. MBA FROM/MBA EXPEDIDORA:

18. MBA TO/MBA DESTINATÁRIA:

19. PREVIOUS BATCH/LOTE ANTERIOR:

20. ORIGINAL DATE/DATA DE ORIGEM:

21. PIT DATE/DATA DO PIT:

22. LINE NUMBER/NÚMERO DE LINHA:

23. ACCOUNTING DATE/DATA CONTABILÍSTICA:

24. ITEMS/ARTIGOS:

25. ELEMENT CATEGORY/CATEGORIA DO ELEMENTO:

**Categoria de materiais nucleares** **Código**

Plutónio P

Urânio altamente enriquecido (percentagem de enriquecimento de 20 % e superior) H

Urânio ligeiramente enriquecido percentagem de enriquecimento superior à do urânio natural mas inferior a 20 %) L

Urânio natural N

Urânio empobrecido D

Tório T

26. ELEMENT WEIGHT/PESO DO ELEMENTO:

27. ISOTOPE/ISÓTOPO:

28. FISSILE WEIGHT/PESO DOS ISÓTOPOS CINDÍVEIS:

29. COMPOSIÇÃO ISOTÓPICA:

30. OBLIGATION/COMPROMISSO:

31. PREVIOUS CATEGORY/CATEGORIA ANTERIOR:

32. PREVIOUS OBLIGATION/COMPROMISSO ANTERIOR:

33. CAM CODE FROM/CÓDIGO CAM EXPEDIDOR:

34. CAM CODE TO/CÓDIGO CAM DESTINATÁRIO:

35. DOCUMENT/DOCUMENTO:

36. CONTAINER ID/IDENTIFICAÇÃO DO CONTENTOR:

37. CORRECTION/CORRECÇÃO:

**Código** **Explicação**

D Supressão. A linha a suprimir deve ser identificada mediante a indicação, no campo 38, do número de relatório (4), no campo 39, do número de linha (22) e, no campo 43, do CRC (42) que tinham sido declarados para a linha original. Não é necessário comunicar o conteúdo de outros campos.

A Adição (fazendo parte dum par supressão/adição). A linha correcta deve ser comunicada com todos os campos de dados, incluindo os campos «relatório anterior» (38) e «linha anterior» (39). O campo «linha anterior» (39) deve repetir o número de linha (22) da linha a substituir pelo par supressão/adição.

L Linha atrasada (adição isolada). A linha atrasada a acrescentar deve ser comunicada com todos os campos de dados, incluindo o campo «relatório anterior» (38). O campo «relatório anterior» (38) deve conter o número de relatório (4) do relatório em que a linha atrasada deveria ter sido incluída.

38. PREVIOUS REPORT/RELATÓRIO ANTERIOR:

39. PREVIOUS LINE/LINHA ANTERIOR:

40. COMMENT/COMENTÁRIO:

41. BURN-UP/TAXA DE COMBUSTÃO:

42. CRC:

43. PREVIOUS CRC/CRC ANTERIOR:

44. ADVANCE NOTIFICATION/NOTIFICAÇÃO PRÉVIA:

45. CAMPAIGN/CAMPANHA:

46. REACTOR:

47. ERROR PATH/PROPAGAÇÃO DO ERRO:

OBSERVAÇÕES GERAIS RELATIVAS À FORMA DE PREENCHER OS RELATÓRIOS

1. Em caso de transferência de materiais nucleares, o expedidor deve fornecer ao destinatário todas as informações que lhe sejam necessárias para elaborar o relatório da alteração de inventário.

2. Se os dados numéricos incluírem fracções de unidades, as casas decimais deverão ser precedidas por um ponto.

3. Podem ser utilizados os 55 sinais seguintes: as 26 letras maiúsculas de A a Z, os algarismos de 0 a 9 e os sinais «mais», «menos», «barra oblíqua», «asterisco», «espaço», «igual», «superior a», «inferior a», «ponto», «vírgula», «abrir parêntesis», «fechar parêntesis», «dois pontos», «dólar», «percentagem», «aspas», «ponto e vírgula», «ponto de interrogação» e «e comercial».

4. Em conformidade com o artigo 79.º do Tratado, as pessoas e empresas sujeitas às obrigações do presente regulamento notificarão às autoridades do Estado-Membro em causa as comunicações feitas à Comissão por força do artigo 78.º e do primeiro parágrafo do artigo 79.º do Tratado.

5. Os relatórios devem ser elaborados segundo um modelo definido por identificadores mundialmente aceite, acordado entre a Comissão e os operadores.

6. Os relatórios, devidamente preenchidos e assinados electronicamente, deve ser enviados a: Comissão Europeia, Salvaguardas Euratom, L-2920 Luxemburgo.
