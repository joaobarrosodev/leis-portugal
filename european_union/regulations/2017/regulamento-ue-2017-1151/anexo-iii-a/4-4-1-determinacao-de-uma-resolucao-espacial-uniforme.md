### 4.4.1. Determinação de uma resolução espacial uniforme

A distância total *dtot*(m) e um percurso determina-se somando as distâncias instantâneas *d* i. Determina-se a distância instantânea *d* i do seguinte modo:

Em que:

| *d* i | — | distância instantânea (m) |
| --- | --- | --- |

| *v* i | — | velocidade instantânea do veículo (km/h) |
| --- | --- | --- |

O ganho de cota positivo acumulado calcula-se a partir dos dados de uma resolução espacial constante de 1 m com início na primeira medição no início de um percurso *d(0)*. Os pontos de dados discretos com uma resolução de 1 m são referidos como pontos intermédios que se caracterizam por um determinado valor de distância d (e. g., 0, 1, 2, 3 m…) e a altitude que lhes corresponde *h(d)* (m acima do nível do mar).

A altitude de cada ponto intermédio discreto *d* calcula-se através da interpolação da altitude instantânea *hcorr(t)* como:

Em que:

| *h* int *(d)* | — | altitude interpolada no ponto intermédio discreto considerado *d* (m acima do nível do mar) |
| --- | --- | --- |

| *hcorr(0)* | — | altitude corrigida imediatamente antes do respetivo ponto intermédio *d* (m acima do nível do mar) |
| --- | --- | --- |

| *hcorr(1)* | — | altitude corrigida imediatamente após o respetivo ponto intermédio *d* (m acima do nível do mar) |
| --- | --- | --- |

| *d* | — | distância acumulada percorrida até ao ponto intermédio discreto considerado *d* (m) |
| --- | --- | --- |

| *d* 0 | — | distância acumulada percorrida até à medição efetuada imediatamente antes do respetivo ponto intermédio *d* (m) |
| --- | --- | --- |

| *d* 1 | — | distância acumulada percorrida até à medição efetuada imediatamente após o respetivo ponto intermédio *d* (m) |
| --- | --- | --- |
