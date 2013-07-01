### RELAÇÃO DE INVENTÁRIO FÍSICO (PIL)

| **Identificador (label)** | **Conteúdo** | **Observações** | **#** |
| --- | --- | --- | --- |
| MBA | Caracteres (4) | Código da MBA para a qual é elaborado o relatório | 1 |
| Report type | Caracteres (1) | P para relações do inventário físico | 2 |
| Report date | DDMMAAAA | Data em que o relatório foi preenchido | 3 |
| Report number | Numérico (8) | Número sequencial | 4 |
| PIT date | DDMMAAAA | Data em que a relação de inventário físico foi elaborada | 5 |
| Line count | Numérico (8) | Número total de linhas do relatório | 6 |
| Reporting person | Caracteres (30) | Nome do responsável pelo relatório | 7 |
| PIL_ITEM_ID | Numérico (8) | Número sequencial | 8 |
| Batch | Caracteres (20) | Identificador único para um lote de materiais nucleares | 9 |
| KMP | Caracteres (1) | Ponto principal de medição | 10 |
| Measurement | Caracteres (1) | Código de medição | 11 |
| Element category | Caracteres (1) | Categoria de materiais nucleares | 12 |
| Material form | Caracteres (2) | Código de forma do material | 13 |
| Material container | Caracteres (1) | Código de contentor de material | 14 |
| Material state | Caracteres (1) | Código de estado do material | 15 |
| Line number | Numérico (8) | Número sequencial | 16 |
| Items | Numérico (6) | Número de artigos | 17 |
| Element weight | Numérico (24,3) | Peso elementar | 18 |
| Isotope | Caracteres (1) | G para o U-235, K para o U-233, J para uma mistura de U-235 e U-233 | 19 |
| Fissile weight | Numérico (24,3) | Peso dos isótopos cindíveis | 20 |
| Obligation | Caracteres (2) | Compromisso em matéria de salvaguardas | 21 |
| Document | Caracteres (70) | Referência interna do operador para documentos de apoio | 22 |
| Container ID | Caracteres (20) | Identificador interno do operador para o contentor | 23 |
| Correction | Caracteres (1) | D para supressões, A para adições que façam parte dum par supressão/adição, L para linhas atrasadas (adições isoladas) | 24 |
| Previous report | Numérico (8) | Número do relatório com a linha a corrigir | 25 |
| Previous line | Numérico (8) | Número da linha a corrigir | 26 |
| Comment | Caracteres (256) | Comentários do operador | 27 |
| CRC | Numérico (20) | Código de controlo (hash code) da linha para efeitos de controlo de qualidade | 28 |
| Previous CRC | Numérico (20) | Código de controlo da linha a corrigir | 29 |

Notas explicativas

1. MBA:

2. REPORT TYPE/TIPO DE RELATÓRIO:

3. REPORT DATE/DATA DO RELATÓRIO:

4. REPORT NUMBER/NÚMERO DO RELATÓRIO:

5. PIT DATE/DATA DO PIT:

6. LINE COUNT/CONTAGEM DE LINHAS:

7. REPORTING PERSON/PESSOA RESPONSÁVEL:

8. PIL_ITEM_ID/IDENTIFICAÇÃO DO ARTIGO DO PIL:

9. BATCH/LOTE:

10. KMP:

11. MEASUREMENT/MEDIÇÃO:

| **Valor medido** | **Valor estimado** | **Explicação** |
| --- | --- | --- |
| M | E | Na área de balanço dos materiais para a qual o relatório é elaborado. |
| N | F | Noutra área de balanço dos materiais. |
| T | G | Na área de balanço dos materiais para a qual o relatório é elaborado, quando os pesos já foram indicados num relatório de alteração de inventário anterior ou numa relação do inventário físico. |
| L | H | Noutra área de balanço dos materiais, quando os pesos já foram indicados num relatório de alteração de inventário anterior ou numa relação do inventário físico para a área de balanço dos materiais actual. |

12. ELEMENT CATEGORY/CATEGORIA DO ELEMENTO:

**Categoria de materiais nucleares** **Código**

Plutónio P

Urânio altamente enriquecido (percentagem de enriquecimento de 20 % e superior) H

Urânio ligeiramente enriquecido (percentagem de enriquecimento superior à do urânio natural mas inferior a 20 %) L

Urânio natural N

Urânio empobrecido D

Tório T

13. MATERIAL FORM/FORMA DO MATERIAL:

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
| Pó | Homogéneo | PH |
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

14. MATERIAL CONTAINER/CONTENTOR DE MATERIAL:

**Tipo de contentor** **Código**

Cilindro C

Caixa P

Tambor D

Unidade de combustível separada S

Gaiola de transporte B

Garrafa F

Reservatório ou outro recipiente T

Outros O

15. MATERIAL STATE/ESTADO DO MATERIAL:

**Estado** **Código**

Materiais nucleares frescos F

Materiais nucleares irradiados I

Resíduos W

Materiais irrecuperáveis N

16. LINE NUMBER/NÚMERO DE LINHA:

17. ITEMS/ARTIGOS:

18. ELEMENT WEIGHT/PESO DO ELEMENTO:

19. ISOTOPE/ISÓTOPO:

20. FISSILE WEIGHT/PESO DOS ISÓTOPOS CINDÍVEIS:

21. OBLIGATION/COMPROMISSO:

22. DOCUMENT/DOCUMENTO:

23. CONTAINER ID/IDENTIFICAÇÃO DO CONTENTOR:

24. CORRECTION/CORRECÇÃO:

**Código** **Explicação**

D Supressão. A linha a suprimir deve ser identificada mediante a indicação, no campo 25, do número de relatório (4), no campo 26, do número de linha (16) e, no campo 29, do CRC (28) que tinham sido declarados para a linha original. Não é necessário comunicar o conteúdo de outros campos.

A Adição (fazendo parte dum par supressão/adição). A linha correcta deve ser comunicada com todos os campos de dados, incluindo os campos «relatório anterior» (25) e «linha anterior» (26). O campo «linha anterior» (26) deve conter o número de linha (16) da linha a substituir pelo par supressão/adição.

L Linha atrasada (adição isolada). A linha atrasada a acrescentar deve ser comunicada com todos os campos de dados, incluindo o campo «relatório anterior» (25). O campo «relatório anterior» (25) deve conter o número de relatório (4) do relatório em que a linha atrasada deveria ter sido incluída.

25. PREVIOUS REPORT/RELATÓRIO ANTERIOR:

26. PREVIOUS LINE/LINHA ANTERIOR:

27. COMMENT/COMENTÁRIO:

28. CRC:

29. PREVIOUS CRC/CRC ANTERIOR:

OBSERVAÇÕES GERAIS RELATIVAS À FORMA DE PREENCHER OS RELATÓRIOS

Se, na data de elaboração do inventário físico, não existiam materiais nucleares na área de balanço dos materiais, o relatório deve limitar-se às indicações dos identificadores de 1 a 7, 16, 17 e 28 *supra*.

As observações gerais n.^os^ 2, 3, 4, 5 e 6 no fim do anexo III aplicam-se *mutatis mutandis*.
