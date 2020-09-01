### 4. Conversor de binário (TC)

As características do conversor de binário que devem ser determinadas para os dados de entrada da ferramenta de simulação são *Tpum* 1000 (o binário de referência a uma velocidade de entrada de 1 000 rpm) e *μ* (a razão de binário do conversor de binário). Ambos dependem da relação de velocidade *v* (= velocidade de saída [turbina] / velocidade de entrada [bomba] para o conversor de binário) do conversor de binário.

Para determinar as características do TC, o requerente do certificado deve aplicar o seguinte método, independentemente da opção escolhida para avaliação das perdas de binário da transmissão.

De maneira a ter em conta as duas configurações possíveis do TC e as peças da transmissão mecânica, deve aplicar-se a seguinte diferenciação entre o caso S e o caso P:

| Caso S | : | TC e peças da transmissão mecânica na configuração de série |
| --- | --- | --- |

| Caso P | : | TC e peças da transmissão mecânica na configuração paralela (instalação com divisão de energia) |
| --- | --- | --- |

Relativamente às configurações do caso S, as características do TC podem ser avaliadas quer separadamente da transmissão mecânica quer em combinação com a transmissão mecânica. Relativamente às configurações do caso P, a avaliação das características do TC só é possível em combinação com a transmissão mecânica. No entanto, nesse caso, e relativamente às engrenagens hidromecânicas sujeitas a medição, a configuração inteira, conversor de binário e transmissão mecânica, é considerada um TC com as curvas características similares às de um conversor de binário independente.

Para determinar as características do conversor de binário podem ser aplicadas duas opções de medição:

i) Opção A: medição a uma velocidade de entrada constante

ii) Opção B: medição com um binário de entrada constante, em conformidade com a norma SAE J643

O fabricante pode escolher a opção A ou a opção B para as configurações do caso S e do caso P.

Para os dados de entrada da ferramenta de simulação, a razão de binário μ e o binário de referência *Tpum* do conversor de binário devem ser medidos para uma gama de *v* ≤ 0,95 (= modo de propulsão do veículo). A gama de *v* ≥ 1,00 (= modo de desaceleração do veículo) pode ser medida ou calculada com recurso aos valores normalizados do quadro 1.

Se as medições se realizarem juntamente com uma transmissão mecânica, o ponto de sobrerrotação pode ser diferente de *v* = 1,00 e, por conseguinte, a gama de relações de velocidade medidos deve ser ajustada em conformidade.

Se se usarem valores normalizados, os dados sobre as características do conversor de binário fornecidos à ferramenta de simulação devem apenas cobrir a gama de v ≤ 0,95 (ou a relação de velocidade ajustada). a ferramenta de simulação acrescenta automaticamente os valores normalizados em condições de sobrerrotação.

| *v* | *μ* | *Tpum* 1000 |
| --- | --- | --- |
| 1,000 | 1,0000 | 0,00 |
| 1,100 | 0,9999 | – 40,34 |
| 1,222 | 0,9998 | – 80,34 |
| 1,375 | 0,9997 | – 136,11 |
| 1,571 | 0,9996 | – 216,52 |
| 1,833 | 0,9995 | – 335,19 |
| 2,200 | 0,9994 | – 528,77 |
| 2,500 | 0,9993 | – 721,00 |
| 3,000 | 0,9992 | – 1 122,00 |
| 3,500 | 0,9991 | – 1 648,00 |
| 4,000 | 0,9990 | – 2 326,00 |
| 4,500 | 0,9989 | – 3 182,00 |
| 5,000 | 0,9988 | – 4 242,00 |
