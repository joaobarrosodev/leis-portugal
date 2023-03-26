#### Apêndice 2

O principal parâmetro final de um ensaio de bioacumulação é o fator de bioacumulação — BAF. O BAF pode ser calculado dividindo a concentração no organismo sujeito ao ensaio, Ca, pela concentração no solo, Cs, em estado estacionário. Se não se atingir o estado estacionário durante a fase de absorção, calcula-se o BAFK a partir das constantes de velocidade, em vez do BAFss. Deve, porém, indicar-se se o BAF é ou não baseado nas concentrações em estado estacionário.

O meio habitual para obter o fator de bioacumulação cinético (BAFK), a constante de velocidade de absorção do solo (ks) e a constante de velocidade de eliminação (ke) são métodos informáticos de estimativa de parâmetros não lineares — por exemplo, com base nos modelos descritos na referência (68). Dado um conjunto de dados sequenciais de concentração em função do tempo e as equações de modelo:

|  | 0 < t < tc | (equação 1) |
| --- | --- | --- |

ou

|  | t > tc | (equação 2) |
| --- | --- | --- |

em que

| Ca | = | concentração do produto químico nos vermes [g por kg de massa húmida ou seca] |
| --- | --- | --- |

| ks | = | constante de velocidade de absorção nos tecidos [g de solo por kg de verme por dia] |
| --- | --- | --- |

| Cs | = | concentração do produto químico no solo [g por kg de massa húmida ou seca] |
| --- | --- | --- |

| ke | = | constante de velocidade de eliminação [dia^-1^] |
| --- | --- | --- |

| tc | = | tempo decorrido até ao final da fase de absorção, |
| --- | --- | --- |

esses programas informáticos calculam os valores de BAFK, ks e ke.

Se a concentração de fundo nos vermes não expostos — por exemplo, no dia 0 — diferir significativamente de zero (pode, por exemplo, ser o caso relativamente aos metais), essa concentração de fundo (Ca,0) deve ser incluída nas equações, transformando-as em:

|  | 0 < t < tc | (equação 3) |
| --- | --- | --- |

e

|  | t > tc | (equação 4) |
| --- | --- | --- |

Nos casos em que, durante a fase de absorção, se observa ao longo do tempo um decréscimo significativo da concentração do produto químico no solo, podem utilizar-se os seguintes modelos — p. ex., 67 e 79:

(equação 5)

em que

| Cs | = | concentração do produto químico no solo [g por kg de massa húmida ou seca] |
| --- | --- | --- |

| k0 | = | constante de velocidade de degradação no solo [dia^-1^] |
| --- | --- | --- |

| C0 | = | concentração inicial do produto químico no solo [g por kg de massa húmida ou seca] |
| --- | --- | --- |

|  | 0 < t < tc | (equação 6) |
| --- | --- | --- |
|  | t > tc | (equação 7) |

em que

| Ca | = | concentração do produto químico nos vermes [g por kg de massa húmida ou seca] |
| --- | --- | --- |

| ks | = | constante de velocidade de absorção nos tecidos [g de solo por kg de verme por dia] |
| --- | --- | --- |

| k0 | = | constante de velocidade de degradação no solo [dia^-1^] |
| --- | --- | --- |

| ke | = | constante de velocidade de eliminação [dia^-1^] |
| --- | --- | --- |

| tc | = | tempo decorrido até ao final da fase de absorção. |
| --- | --- | --- |

Se durante a fase de absorção for atingido o estado estacionário (ou seja, se t = ∞), a equação 1

|  | 0 < t < tc | (equação 1) |
| --- | --- | --- |

pode ser reduzida a:

ou

(equação 8)

Então ks/ke x Cs é uma aproximação à concentração do produto químico nos tecidos dos vermes em estado estacionário (Ca,ss).

O fator de acumulação biota-solo (BSAF) pode ser calculado pela seguinte fórmula:

(equação 9)

em que foc é a fração de carbono orgânico do solo e flip é a fração de lípidos dos vermes, ambas preferencialmente determinadas em amostras colhidas no âmbito do ensaio e baseadas, ambas, na massa seca ou na massa húmida.

As constantes cinéticas de eliminação podem ser modelizadas utilizando os dados da fase de eliminação e aplicando a equação de modelo *infra* e um método informático de estimativa de parâmetros não lineares. Se o gráfico dos dados em função do tempo indicar um decréscimo exponencial constante da concentração do produto químico nos animais, pode utilizar-se um modelo monocompartimental (equação 9) para descrever a eliminação ao longo do tempo.

(equação 10)

Os processos de eliminação revelam-se por vezes bifásicos, com rápido decréscimo de Ca durante as primeiras fases da eliminação e perda mais lenta do produto químico em estudo nas fases posteriores — p. ex., 27 e 68. As duas fases podem ser interpretadas admitindo que há dois compartimentos distintos no organismo, que eliminam a velocidades diferentes o produto químico em estudo. Nestes casos, deve consultar-se literatura específica — p. ex., 38, 39, 40 e 78.

Por meio das equações de modelo *supra,* os parâmetros cinéticos (ks e ke) podem também ser calculados de uma só vez aplicando o modelo de cinética de primeira ordem simultaneamente a todos os dados da fase de absorção e da fase de eliminação. Para a descrição de um método que permita esse cálculo combinado das constantes de velocidade de absorção e de eliminação, consultar, por exemplo, as referências 41, 73 e 70.

(equação 11)

*Nota:* Se os parâmetros de absorção e de eliminação forem estimados simultaneamente a partir dos dados combinados de absorção e de eliminação, o "m" que aparece na equação 11 é um descritor que permite ao programa informático associar os subtermos da equação aos conjuntos de dados da fase respetiva e efetuar corretamente os cálculos (m = 1 para a fase de absorção, m = 2 para a fase de eliminação).

Estas equações de modelo devem, porém, ser utilizadas com precaução, em especial se, durante o ensaio, ocorrerem alterações da biodisponibilidade ou da (bio)degradação do produto químico em estudo — p. ex., (79).
