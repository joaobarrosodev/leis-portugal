### 4.4.2. Alisamento adicional dos dados

Alisam-se os dados da altitude obtidos para cada ponto intermédio discreto mediante a aplicação de um procedimento em duas etapas; *d* a e *d* e denotam o primeiro e o último ponto de dados, respetivamente (figura 1). O primeiro alisamento é aplicado do seguinte modo:

Em que:

| *roadgrade,1(d)* | — | declive da estrada alisado no ponto intermédio discreto considerado após o primeiro alisamento (m/m) |
| --- | --- | --- |

| *h* int *(d)* | — | altitude interpolada no ponto intermédio discreto considerado *d* (m acima do nível do mar) |
| --- | --- | --- |

| *h* int,sm,1 *(d)* | — | altitude interpolada alisada após o primeiro alisamento no ponto intermédio discreto considerado *d* (m acima do nível do mar) |
| --- | --- | --- |

| *d* | — | distância acumulada percorrida no ponto intermédio discreto considerado (m) |
| --- | --- | --- |

| *d* a | — | ponto intermédio de referência a uma distância de zero metros (m) |
| --- | --- | --- |

| *d* e | — | distância acumulada percorrida até ao último ponto intermédio discreto (m) |
| --- | --- | --- |

O segundo alisamento é aplicado do seguinte modo:

Em que:

| *roadgrade,2(d)* | — | declive da estrada alisado no ponto intermédio discreto considerado após o segundo alisamento (m/m) |
| --- | --- | --- |

| *h* int,sm,1 *(d)* | — | altitude interpolada alisada após o primeiro alisamento no ponto intermédio discreto considerado *d* (m acima do nível do mar) |
| --- | --- | --- |

| *d* | — | distância acumulada percorrida no ponto intermédio discreto considerado (m) |
| --- | --- | --- |

| *d* a | — | ponto intermédio de referência a uma distância de zero metros (m)\ |
| --- | --- | --- |

| *d* e | — | distância acumulada percorrida até ao último ponto intermédio discreto (m) |
| --- | --- | --- |
