### 3.4. Estabelecimento das classes de potência de roda para a classificação das emissões

| 3.4.1. | As classes de potência e as correspondentes proporções de tempo das classes de potência em condições normais de condução são definidas para que os valores de potência normalizada sejam representativos de todo e qualquer veículo ligeiro (quadro 1-2). *Quadro 1-2* **Frequências normalizadas de potência normal para a condução em zona urbana e uma média ponderada relativa a um trajeto total constituído por um terço de condução em zona urbana, um terço em estrada e um terço em autoestrada** Potência Classe n.º Pc,norm,j [-] Urbana Trajeto total De > a ≤ Proporção de tempo, tC,j 1 – 0,1 21,9700 % 18,5611 % 2 – 0,1 0,1 28,7900 % 21,8580 % 3 0,1 1 44,0000 % 43,4582 % 4 1 1,9 4,7400 % 13,2690 % 5 1,9 2,8 0,4500 % 2,3767 % 6 2,8 3,7 0,0450 % 0,4232 % 7 3,7 4,6 0,0040 % 0,0511 % 8 4,6 5,5 0,0004 % 0,0024 % 9 5,5 0,0003 % 0,0003 % As colunas Pc,norm do quadro 1-2 devem ser desnormalizadas por multiplicação com Pdrive, sendo Pdrive a potência efetiva de roda do veículo ensaiado nas regulações do banco dinamométrico para efeitos de homologação vref e aref. Pc,j [kW] = Pc,norm, j * Pdrive Em que: — *j* é o índice de classe de potência segundo o quadro 1 — *νref* = 66 km/h — *αref* = 0,44 m/s^2^ — Os coeficientes de resistência de condução *f0, f1, f2* são os valores da resistência ao avanço em estrada WLTP-alvo do veículo individual submetido ao ensaio PEMS, como definido no ponto 2.4 do subanexo 4 do anexo XXI — TMWLTP é a massa do veículo individual WLTP submetido ao ensaio PEMS, como definido no ponto 3.2.25 do anexo XXI. |  |  |  |
| --- | --- | --- | --- | --- |
| Potência Classe n.º | Pc,norm,j [-] | Urbana | Trajeto total |  |
| De > | a ≤ | Proporção de tempo, tC,j |  |  |
| 1 |  | – 0,1 | 21,9700 % | 18,5611 % |
| 2 | – 0,1 | 0,1 | 28,7900 % | 21,8580 % |
| 3 | 0,1 | 1 | 44,0000 % | 43,4582 % |
| 4 | 1 | 1,9 | 4,7400 % | 13,2690 % |
| 5 | 1,9 | 2,8 | 0,4500 % | 2,3767 % |
| 6 | 2,8 | 3,7 | 0,0450 % | 0,4232 % |
| 7 | 3,7 | 4,6 | 0,0040 % | 0,0511 % |
| 8 | 4,6 | 5,5 | 0,0004 % | 0,0024 % |
| 9 | 5,5 |  | 0,0003 % | 0,0003 % |

| 3.4.2. | *Correção das classes de potência de roda* A classe de potência de roda máxima a considerar é a classe mais alta do quadro 1 que inclua (Prated × 0,9). As proporções de tempo de todas as classes excluídas devem ser acrescentadas à categoria residual mais alta. A partir de cada Pc,norm,j, calcula-se a Pc,j correspondente para definir os limites superior e inferior em kW por classe de potência de roda para o veículo ensaiado, conforme ilustrado na figura 1. *Figura 1* **Esquema de conversão das frequências normalizadas de potência estandardizada numa frequência de potência específica de um veículo** Apresenta-se em seguida um exemplo de uma tal desnormalização. Exemplo de dados de entrada: Parâmetro Valor f0 [N] 86 f1 [N/(km/h)] 0,8 f2 [N/(km/h)^2^] 0,036 TM [kg] 1 590 Prated [kW] 120 (Exemplo 1) Prated [kW] 75 (Exemplo 2) Resultados correspondentes: Pdrive = 66[km/h]/3,6 * (86 + 0,8[N/(km/h)] * 66[km/h] + 0,036[N/(km/h)] * (66[km/h])^2^ + 1 590 [kg] * 0,44[m/s^2^]) * 0,001 Pdrive = 18,25 kW *Quadro 2* **Valores desnormalizados de frequências de potência estandardizada a partir do quadro 1 (Exemplo 1)** Classe de potência n.º Pc,j [kW] Urbana Trajeto total De > a ≤ Proporção de tempo, tC,j [%] 1 – 1,825 21,97 % 18,5611 % 2 – 1,825 1,825 28,79 % 21,8580 % 3 1,825 18,246 44,00 % 43,4583 % 4 18,246 34,667 4,74 % 13,2690 % 5 34,667 51,088 0,45 % 2,3767 % 6 51,088 67,509 0,045 % 0,4232 % 7 67,509 83,930 0,004 % 0,0511 % 8 83,930 100,351 0,0004 % 0,0024 % 9 100,351 0,00025 % 0,0003 % (^1^) Considera-se que a classe mais alta de potência de roda é a que contém 0,9 × Prated. Neste caso, 0,9 × 120 = 108. *Quadro 3* **Valores desnormalizados de frequências de potência estandardizada a partir do quadro 1 (Exemplo 2)** Potência Classe n.º Pc,j [kW] Urbana Trajeto total De > a < Proporção de tempo, tC,j [%] 1 Todos < – 1,825 – 1,825 21,97 % 18,5611 % 2 – 1,825 1,825 28,79 % 21,8580 % 3 1,825 18,246 44,00 % 43,4583 % 4 18,246 34,667 4,74 % 13,2690 % 5 34,667 51,088 0,45 % 2,3767 % 6 [(^1^)](http://publications.europa.eu/resource/cellar/8f58e3ad-3d68-4a95-b83d-d2835e9f3d4b.0015.02/DOC_786#E0063) 51,088 Todos > 51,088 0,04965 % 0,4770 % 7 67,509 83,930 — — 8 83,930 100,351 — — 9 100,351 Todos > 100,375 — — (^1^)Considera-se que a classe mais alta de potência de roda é a que contém 0,9 × Prated. Neste caso, 0,9 × 75 = 67,5. |  |  |  |
| --- | --- | --- | --- | --- |
| Parâmetro | Valor |  |  |  |
| f0 [N] | 86 |  |  |  |
| f1 [N/(km/h)] | 0,8 |  |  |  |
| f2 [N/(km/h)^2^] | 0,036 |  |  |  |
| TM [kg] | 1 590 |  |  |  |
| Prated [kW] | 120 (Exemplo 1) |  |  |  |
| Prated [kW] | 75 (Exemplo 2) |  |  |  |
| Classe de potência n.º | Pc,j [kW] | Urbana | Trajeto total |  |
| De > | a ≤ | Proporção de tempo, tC,j [%] |  |  |
| 1 |  | – 1,825 | 21,97 % | 18,5611 % |
| 2 | – 1,825 | 1,825 | 28,79 % | 21,8580 % |
| 3 | 1,825 | 18,246 | 44,00 % | 43,4583 % |
| 4 | 18,246 | 34,667 | 4,74 % | 13,2690 % |
| 5 | 34,667 | 51,088 | 0,45 % | 2,3767 % |
| 6 | 51,088 | 67,509 | 0,045 % | 0,4232 % |
| 7 | 67,509 | 83,930 | 0,004 % | 0,0511 % |
| 8 | 83,930 | 100,351 | 0,0004 % | 0,0024 % |
| 9 | 100,351 |  | 0,00025 % | 0,0003 % |
| (^1^) Considera-se que a classe mais alta de potência de roda é a que contém 0,9 × Prated. Neste caso, 0,9 × 120 = 108. |  |  |  |  |
| Potência Classe n.º | Pc,j [kW] | Urbana | Trajeto total |  |
| De > | a < | Proporção de tempo, tC,j [%] |  |  |
| 1 | Todos < – 1,825 | – 1,825 | 21,97 % | 18,5611 % |
| 2 | – 1,825 | 1,825 | 28,79 % | 21,8580 % |
| 3 | 1,825 | 18,246 | 44,00 % | 43,4583 % |
| 4 | 18,246 | 34,667 | 4,74 % | 13,2690 % |
| 5 | 34,667 | 51,088 | 0,45 % | 2,3767 % |
| 6 [(^1^)](http://publications.europa.eu/resource/cellar/8f58e3ad-3d68-4a95-b83d-d2835e9f3d4b.0015.02/DOC_786#E0063) | 51,088 | Todos > 51,088 | 0,04965 % | 0,4770 % |
| 7 | 67,509 | 83,930 | — | — |
| 8 | 83,930 | 100,351 | — | — |
| 9 | 100,351 | Todos > 100,375 | — | — |
| (^1^)Considera-se que a classe mais alta de potência de roda é a que contém 0,9 × Prated. Neste caso, 0,9 × 75 = 67,5. |  |  |  |  |
