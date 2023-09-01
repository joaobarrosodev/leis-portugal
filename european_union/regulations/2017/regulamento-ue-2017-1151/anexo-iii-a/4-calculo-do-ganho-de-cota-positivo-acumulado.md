#### 4. CÁLCULO DO GANHO DE COTA POSITIVO ACUMULADO

O ganho de cota positivo acumulado de um percurso RDE calcula-se num procedimento de duas etapas, a saber i) a correção dos dados de altitude instantânea do veículo, e ii) o cálculo do ganho de cota positivo acumulado.

Obtém-se com GNSS a altitude *h(0)* no início de um percurso em *d(0)* e verifica-se a correção com informação de uma carta topográfica. O desvio não pode ser superior a 40 m. Corrigem-se os dados da altitude instantânea *h(t)* se for aplicável a condição seguinte:

Aplica-se correção da altitude de modo que:

em que:

| h(t) | — | altitude do veículo após a verificação preliminar e a verificação dos princípios de qualidade dos dados no ponto t de recolha de dados [m acima do nível do mar] |
| --- | --- | --- |
| h(t-1) | — | altitude do veículo após a verificação preliminar e a verificação dos princípios de qualidade dos dados no ponto t-1 de recolha de dados [m acima do nível do mar] |
| v(t) | — | velocidade do veículo no ponto de recolha de dados t [km/h] |
| hcorr(t) | — | altitude instantânea corrigida do veículo no ponto de recolha de dados t [m acima do nível do mar] |
| hcorr(t-1) | — | altitude instantânea corrigida do veículo no ponto de recolha de dados t-1 [m acima do nível do mar] |

Após a conclusão do processo de correção, estabelece-se um conjunto de dados de altitude válido. Usa-se este conjunto de dados para o cálculo final do ganho de cota positivo acumulado, tal como descrito no ponto a seguir.

O ganho de cota acumulado calcula-se a partir dos dados de uma resolução espacial constante de 1 m com início na primeira medição no início de um percurso *d(0)*. Os pontos de dados discretos com uma resolução de 1 m são referidos como pontos intermédios que se caracterizam por um determinado valor de distância d (por exemplo, 0, 1, 2, 3 m…) e a altitude que lhes corresponde *h(d)* [m acima do nível do mar].

A altitude de cada ponto intermédio discreto *d* calcula-se através da interpolação da altitude instantânea *hcorr(t)* como:

em que:

| hint(d) | — | altitude interpolada no ponto intermédio discreto considerado *d* [m acima do nível do mar] |
| --- | --- | --- |
| hcorr(0) | — | altitude corrigida imediatamente antes do respetivo ponto intermédio *d*[m acima do nível do mar] |
| hcorr(1) | — | altitude corrigida imediatamente após o respetivo ponto intermédio *d* [m acima do nível do mar] |
| *d* | — | distância acumulada percorrida no ponto intermédio discreto considerado *d* [m] |
| d0 | — | distância acumulada percorrida até à medição efetuada imediatamente antes do respetivo ponto intermédio *d* [m] |
| d1 | — | distância acumulada percorrida até à medição efetuada imediatamente após o respetivo ponto intermédio *d* [m] |

Alisam-se os dados da altitude obtidos para cada ponto intermédio discreto mediante a aplicação de um procedimento em duas etapas; *d* a e *d* e denotam o primeiro e o último ponto de dados, respetivamente (figura A10/1). O primeiro alisamento é aplicado do seguinte modo:

em que:

| roadgrade,1(d) | — | declive da via alisado no ponto intermédio discreto considerado após o primeiro alisamento [m/m] |
| --- | --- | --- |
| hint(d) | — | altitude interpolada no ponto intermédio discreto considerado *d* [m acima do nível do mar] |
| hint,sm,1(d) | — | altitude interpolada alisada após o primeiro alisamento no ponto intermédio discreto considerado *d* [m acima do nível do mar] |
| *d* | — | distância acumulada percorrida no ponto intermédio discreto considerado [m] |
| da | — | ponto intermédio de referência em *d(0)* [m] |
| de | — | distância acumulada percorrida até ao último ponto intermédio discreto [m] |

O segundo alisamento é aplicado do seguinte modo:

em que:

| roadgrade,2(d) | — | declive da via alisado no ponto intermédio discreto considerado após o segundo alisamento [m/m] |
| --- | --- | --- |
| hint,sm,1(d) | — | altitude interpolada alisada após o primeiro alisamento no ponto intermédio discreto considerado *d* [m acima do nível do mar] |
| *d* | — | distância acumulada percorrida no ponto intermédio discreto considerado [m] |
| da | — | ponto intermédio de referência em *d(0)* [m] |
| de | — | distância acumulada percorrida até ao último ponto intermédio discreto [m] |

O ganho de cota positivo acumulado de um percurso total calcula-se através da integração de todos os declives positivos da via interpolados e alisados, ou seja, *roadgrade,2(d)*. O resultado deve ser normalizado para a distância total do ensaio *d* tot e expresso em metros de ganho de cota acumulado por cem quilómetros de distância.

A velocidade do veículo no ponto intermédio vw deve ser calculada para cada ponto intermédio de 1 m:

O ganho de cota positivo acumulado da parte urbana de um percurso calcula-se com base na velocidade do veículo ao longo de cada ponto intermédio discreto. Todos os conjuntos de dados com vw ≤ 60 km/h pertencem à parte urbana do percurso. Devem ser integrados todos os declives positivos da via interpolados e alisados que correspondem a conjuntos de dados urbanos.

O número de pontos intermédios de 1 m que correspondem a conjuntos de dados urbanos devem ser integrados e convertidos em km para definir a distância do ensaio urbano d urban [km].

O ganho de cota positivo acumulado da parte urbana do percurso calcula-se então dividindo o ganho de cota urbana pela distância do ensaio urbano e expresso em metros de ganho de cota acumulado por cem quilómetros de distância.
