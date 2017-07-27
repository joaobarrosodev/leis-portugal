### 4.3. Correção dos dados da altitude instantânea do veículo

Obtém-se com GPS a altitude *h(0)* no início de um percurso em *d(0)* e verifica-se a correção com informação de uma carta topográfica. O desvio não pode ser superior a 40 m. Corrigem-se os dados da altitude instantânea *h(t)* se for aplicável a condição seguinte:

Aplica-se correção da altitude de modo a que:

em que:

| *h(t)* | — | altitude do veículo após a verificação preliminar e a verificação dos princípios de qualidade dos dados no ponto t de recolha de dados [m acima do nível do mar] |
| --- | --- | --- |

| *h(t-1)* | — | altitude do veículo após a verificação preliminar e a verificação dos princípios de qualidade dos dados no ponto t-1 de recolha de dados [m acima do nível do mar] |
| --- | --- | --- |

| *v(t)* | — | velocidade do veículo no ponto de recolha de dados t [km/h] |
| --- | --- | --- |

| *hcorr(t)* | — | altitude instantânea corrigida do veículo no ponto de recolha de dados t (m acima do nível do mar) |
| --- | --- | --- |

| *hcorr(t-1)* | — | altitude instantânea corrigida do veículo no ponto de recolha de dados t-1 (m acima do nível do mar) |
| --- | --- | --- |

Após a conclusão do processo de correção, estabelece-se um conjunto de dados de altitude válido. Usa-se este conjunto de dados para o cálculo final do ganho de cota positivo acumulado, tal como descrito no ponto 13.4.
