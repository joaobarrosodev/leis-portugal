### RELATÓRIO DE BALANÇO DOS MATERIAIS (MBR)

| **Identificador (label)** | **Conteúdo** | **Observações** | **#** |
| --- | --- | --- | --- |
| MBA | Caracteres (4) | Código da MBA para a qual é elaborado o relatório | 1 |
| Report type | Caracteres (1) | M para relatório de balanço dos materiais | 2 |
| Report date | DDMMAAAA | Data em que o relatório foi preenchido | 3 |
| Start report | DDMMAAAA | Data de início do MBR (data do último PIT +1 dia) | 4 |
| End report | DDMMAAAA | Data de fim do MBR (data do PIT actual) | 5 |
| Report number | Numérico (8) | Número sequencial | 6 |
| Element category | Caracteres (1) | Categoria de materiais nucleares | 7 |
| Line count | Numérico (8) | Número total de linhas do relatório | 8 |
| Reporting person | Caracteres (30) | Nome do responsável pelo relatório | 9 |
| IC code | Caracteres (2) | Tipo de alteração de inventário | 10 |
| Line number | Numérico (8) | Número sequencial | 11 |
| Element weight | Numérico (24.3) | Peso elementar | 12 |
| Isotope | Caracteres (1) | G para o U-235, K para o U-233, J para uma mistura de U-235 e U-233 | 13 |
| Fissile weight | Numérico (24.3) | Peso dos isótopos cindíveis | 14 |
| Obligation | Caracteres (2) | Compromisso em matéria de salvaguardas | 15 |
| Correction | Caracteres (1) | D para supressões, A para adições que façam parte dum par supressão/adição, L para linhas atrasadas (adições isoladas) | 16 |
| Previous report | Numérico (8) | Número do relatório com a linha a corrigir | 17 |
| Previous line | Numérico (8) | Número da linha a corrigir | 18 |
| Comment | Caracteres (256) | Comentários do operador | 19 |
| CRC | Numérico (20) | Código de controlo (hash code) da linha para efeitos de controlo de qualidade | 20 |
| Previous CRC | Numérico (20) | Código de controlo da linha a corrigir | 21 |

Notas explicativas

1. MBA:

2. REPORT TYPE/TIPO DE RELATÓRIO:

3. REPORT DATE/DATA DO RELATÓRIO:

4. START REPORT/INÍCIO DO RELATÓRIO:

5. END REPORT/FIM DO RELATÓRIO:

6. REPORT NUMBER/NÚMERO DO RELATÓRIO:

7. ELEMENT CATEGORY/CATEGORIA DO ELEMENTO:

**Categoria de materiais nucleares** **Código**

Plutónio P

Urânio altamente enriquecido (percentagem de enriquecimento de 20 % e superior) H

Urânio ligeiramente enriquecido (percentagem de enriquecimento superior à do urânio natural mas inferior a 20 %) L

Urânio natural N

Urânio empobrecido D

Tório T

8. LINE COUNT/CONTAGEM DE LINHAS:

9. REPORTING PERSON/PESSOA RESPONSÁVEL:

10. IC CODE/CÓDIGO IC:

| **Designação** | **Código** | **Explicação** |
| --- | --- | --- |
| Inventário físico inicial | PB | Inventário físico no início do período coberto pelo relatório (deve ser igual ao inventário físico no fim do período coberto pelo relatório anterior). |
| Inventory changes (only codes in the list below) |  | Para cada tipo de alteração de inventário, regista-se uma linha consolidada para o conjunto do período coberto pelo relatório (primeiro os aumentos, depois as diminuições). |
| Inventário de contabilidade final | BA | Inventário de contabilidade no fim do período coberto pelo relatório. Deve ser igual à soma aritmética dos registos de RBM *supra*. |
| Inventário físico final | PE | Inventário físico no fim do período coberto pelo relatório. |
| Diferença inexplicada de material | MF | Diferença inexplicada de material. Deve ser calculada como «inventário físico final (PE)» menos «inventário de contabilidade final (BA)». |

| **Designação** | **Código** | **Explicação** |
| --- | --- | --- |
| Recepção | RD | Recepção de materiais nucleares provenientes duma área de balanço dos materiais situada no interior da União Europeia. |
| Importação | RF | Importação de materiais nucleares de um país terceiro |
| Recepção proveniente duma actividade não sujeita a salvaguardas | RN | Recepção de materiais nucleares provenientes duma actividade não sujeita a salvaguardas (artigo 34.º). |
| Expedição | SD | Transferência de materiais nucleares para uma área de balanço dos materiais situada no interior da União Europeia. |
| Exportação | SF | Importação de materiais nucleares para um país terceiro. |
| Expedição para uma actividade não sujeita a salvaguardas | SN | Transferência de materiais nucleares para uma actividade não sujeita a salvaguardas (artigo 34.º). |
| Transferência para resíduos acondicionados | TC | Materiais nucleares contidos em resíduos, medidos ou estimados com base em medições e que foram acondicionados de tal forma (por exemplo, em vidro, cimento, betão ou betume) que não possam ser sujeitos a utilizações nucleares posteriores. A quantidade de materiais nucleares assim transferida deve ser retirada do inventário da área de balanço dos materiais. Devem conservar-se registos separados para este tipo de materiais. |
| Eliminação para o ambiente | TE | Materiais nucleares contidos em resíduos, medidos ou estimados com base em medições e que foram irreversivelmente eliminados para o ambiente como resultado de uma descarga planeada. A quantidade de materiais nucleares assim transferida deve ser retirada do inventário da área de balanço dos materiais. |
| Transferência para resíduos conservados | TW | Materiais nucleares produzidos por reciclagem ou na sequência de um acidente de exploração contidos em resíduos, medidos ou estimados com base em medições e que foram transferidos para um local determinado no interior da área de balanço dos materiais e do qual podem ser retirados. A quantidade de materiais nucleares assim transferida deve ser retirada do inventário da área de balanço dos materiais. Devem conservar-se registos separados para este tipo de materiais. |
| Retransferência proveniente de resíduos acondicionados | FC | Retransferência de resíduos acondicionados para o inventário da área de balanço dos materiais. Aplica-se sempre que os resíduos acondicionados são sujeitos a tratamento. |
| Retransferência proveniente de resíduos conservados | FW | Retransferência de resíduos conservados para o inventário da área de balanço dos materiais. Aplica-se sempre que os resíduos conservados são retirados de uma localização específica, situada no interior da área de balanço dos materiais, quer para tratamento com separação de elementos no interior da área de balanço dos materiais quer para expedição para fora desta área. |
| Perda acidental | LA | Perda, por inadvertência e irreparável, de uma quantidade de materiais nucleares devido a um acidente operacional. A utilização deste código no RBM só é permitida se tiver sido enviado à Comissão um relatório especial quando ocorreu ou se tomou conhecimento da alteração de inventário. |
| Ganho acidental | GA | Material nuclear encontrado inesperadamente, excepto quando detectado no decurso do estabelecimento dum inventário físico. A utilização deste código no RBM só é permitida se tiver sido enviado à Comissão um relatório especial quando ocorreu ou se tomou conhecimento da alteração de inventário. |
| Alteração de categoria | CE | Transferência contabilística de uma quantidade de materiais nucleares de uma categoria para outra (artigo 18.º) como resultado dum processo de enriquecimento. |
| Alteração de categoria | CB | Transferência contabilística de uma quantidade de materiais nucleares de uma categoria para outra (artigo 18.º) como resultado duma operação de mistura. |
| Alteração de categoria | CC | Transferência contabilística de uma quantidade de materiais nucleares de uma categoria para outra (artigo 18.º) para todos os tipos de alteração de categoria não abrangidos pelos códigos CE ou CB. |
| Alteração de compromisso especial | BR | Transferência contabilística de uma quantidade de materiais nucleares de um compromisso especial relativo a salvaguardas para outro (artigo 17.º), por forma a equilibrar as existências totais de urânio após uma operação de mistura. |
| Alteração de compromisso especial | PR | Transferência contabilística de uma quantidade de materiais nucleares de um compromisso especial relativo a salvaguardas para outro (artigo 17.º), utilizada quando os materiais nucleares entram ou saem dum agrupamento de instalações para efeitos contabilísticos. |
| Alteração de compromisso especial | SR | Transferência contabilística de uma quantidade de materiais nucleares de um compromisso especial relativo a salvaguardas para outro (artigo 17.º), após um intercâmbio ou uma substituição dum compromisso. |
| Alteração de compromisso especial | CR | Transferência contabilística de uma quantidade de materiais nucleares de um compromisso especial relativo a salvaguardas para outro (artigo 17.º), para todos os casos não abrangidos pelos códigos BR, PR ou SR. |
| Produção nuclear | NP | Aumento da quantidade de materiais nucleares devido a transformações nucleares. |
| Perda nuclear | NL | Diminuição da quantidade de materiais nucleares devido a transformações nucleares. |
| Diferença entre o expedidor e o destinatário | DI | Diferença entre o expedidor e o destinatário (ver n.º 19 do artigo 2.º). |
| Nova medição | NM | Quantidade de materiais nucleares, num determinado lote, contabilizada na área de balanço dos materiais, igual à diferença entre uma quantidade recentemente medida e a quantidade previamente contabilizada e que não corresponde nem a uma diferença entre o expedidor e o destinatário nem a uma correcção. |
| Ajustamento do balanço | BJ | Quantidade de materiais nucleares contabilizada na área de balanço dos materiais, igual à diferença entre o resultado dum inventário físico elaborado pelo operador para sua própria utilização (sem envio duma relação de inventário físico à Comissão) e o inventário de contabilidade estabelecido na mesma data. |
| Arredondamentos | RA | Ajustamentos por arredondamento destinados a fazer coincidir a soma das quantidades constantes do relatório para um dado período com o inventário de contabilidade final da área de balanço dos materiais. |
| Ajustamento de isótopos | R5 | Ajustamentos destinados a fazer coincidir a soma das quantidades de isótopos constantes do relatório com o inventário de contabilidade final para o U 235 da área de balanço dos materiais. |
| Produção de material | MP | Quantidade de materiais nucleares obtida a partir de substâncias que, na origem, não se encontravam sujeitas a salvaguardas e cuja concentração excede agora os níveis mínimos. |
| Fim da utilização | TU | Quantidade de materiais nucleares considerados irrecuperáveis por razões práticas ou económicas que: i) é incorporada em produtos finais utilizados para fins não nucleares ou ii) contida em resíduos, em concentrações muito baixas, medida ou estimada com base em medições, mesmo que estes materiais não sejam eliminados para o ambiente. A quantidade de materiais nucleares assim transferida deve ser retirada do inventário da área de balanço dos materiais. |

11. LINE NUMBER/NÚMERO DE LINHA:

12. ELEMENT WEIGHT/PESO DO ELEMENTO:

13. ISOTOPE/ISÓTOPO:

14. FISSILE WEIGHT/PESO DOS ISÓTOPOS CINDÍVEIS:

15. OBLIGATION/COMPROMISSO:

16. CORRECTION/CORRECÇÃO:

**Código** **Explicação**

D Supressão. A linha a suprimir deve ser identificada mediante a indicação, no campo 17, do número de relatório (6), no campo 18, do número de linha (11) e, no campo 21, do CRC (20) que tinham sido declarados para a linha original. Não é necessário comunicar o conteúdo de outros campos.

A Adição (fazendo parte dum par supressão/adição). A linha correcta deve ser comunicada com todos os campos de dados, incluindo os campos «relatório anterior» (17) e «linha anterior» (18). O campo «linha anterior» (18) deve repetir o número de linha (11) da linha a substituir pelo par supressão/adição.

L Linha atrasada (adição isolada). A linha atrasada a acrescentar deve ser comunicada com todos os campos de dados, incluindo o campo «relatório anterior» (17). O campo «relatório anterior» (17) deve conter o número de relatório (6) do relatório em que a linha atrasada deveria ter sido incluída.

17. PREVIOUS REPORT/RELATÓRIO ANTERIOR:

18. PREVIOUS LINE/LINHA ANTERIOR:

19. COMMENT/COMENTÁRIO:

20. CRC:

21. PREVIOUS CRC/CRC ANTERIOR:

OBSERVAÇÕES GERAIS RELATIVAS À FORMA DE PREENCHER OS RELATÓRIOS

As observações gerais n.^os^ 2, 3, 4, 5 e 6 que figuram no fim do anexo III aplicam-se *mutatis mutandis*.
