### 5.1. Métodos para determinar as perdas de resistência do retardador

A perda de binário de resistência do retardador depende da velocidade do rotor. Uma vez que o retardador pode ser integrado em diferentes partes do grupo motopropulsor do veículo, a velocidade do seu rotor depende do elemento motor (= referência de velocidade) e da razão de multiplicação entre o elemento motor e o rotor do retardador, como indicado no quadro 2.

| Configuração | Referência de velocidade | Cálculo da velocidade do rotor do retardador |
| --- | --- | --- |
| A. Retardador do motor | Velocidade do motor | *nretarder = nengine * istep-up* |
| B. Retardador de entrada da transmissão | Velocidade do veio de entrada da transmissão | *nretarder = ntransm.input * istep-up* *= ntransm.output * itransm * istep-up* |
| C. Retardador de saída da transmissão ou retardador do veio de transmissão | Velocidade do veio de saída da transmissão | *nretarder = ntransm.output * istep-up* |

em que:

| istep-up | = | razão de multiplicação = velocidade do rotor do retardador/velocidade dos elementos motores |
| --- | --- | --- |

| itransm | = | razão de transmissão = velocidade de entrada da transmissão/velocidade de saída da transmissão |
| --- | --- | --- |

As configurações do retardador que estão integradas no motor e não podem ser separadas dele devem ser ensaiadas em combinação com o motor. A presente secção não abrange estes retardadores integrados e inseparáveis do motor.

Considera-se que os retardadores que podem ser desconectados do grupo motopropulsor ou do motor por qualquer tipo de embraiagem têm uma velocidade de rotor igual a zero quando estão desconectados e, por conseguinte, não apresentam perdas de energia.

As perdas de resistência do retardador devem ser medidas através de um dos dois métodos seguintes:

(1) Medição no retardador como unidade autónoma

(2) Medição em combinação com a transmissão
