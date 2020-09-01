### 3.2 Sistema de governo

Para a potência da bomba de direção, utilizam-se os valores normalizados [W] que figuram no quadro 2, em função da aplicação, em combinação com os fatores de correção:

| Identificação da configuração do veículo |  | Consumo de energia da direção P [W] |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Número de eixos | Configuração dos eixos | Configuração do quadro | Massa máxima em carga tecnicamente admissível (toneladas) | Grupo de veículos | Longo curso | Distribuição regional | Distribuição urbana | Serviço municipal | Construção |  |  |  |  |  |  |  |  |  |  |
| U + F | B | S | U + F | B | S | U + F | B | S | U + F | B | S | U + F | B | S |  |  |  |  |  |
| 2 | 4 × 2 | Camião rígido + (Trator) | > 7,5 – 10 | 1 |  |  |  | 240 | 20 | 20 | 220 | 20 | 30 |  |  |  |  |  |  |
|  | Camião rígido + (Trator) | > 10 – 12 | 2 | 340 | 30 | 0 | 290 | 30 | 20 | 260 | 20 | 30 |  |  |  |  |  |  |  |
|  | Camião rígido + (Trator) | > 12 – 16 | 3 |  |  |  | 310 | 30 | 30 | 280 | 30 | 40 |  |  |  |  |  |  |  |
|  | Camião rígido | > 16 | 4 | 510 | 100 | 0 | 490 | 40 | 40 | 430 | 40 | 50 | 430 | 30 | 50 | 580 | 30 | 70 |  |
|  | Trator | > 16 | 5 | 600 | 120 | 0 | 540 | 90 | 40 |  |  |  |  |  |  | 640 | 50 | 80 |  |
| 4 × 4 | Camião rígido | > 7,5 – 16 | 6 | — |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Camião rígido | > 16 | 7 | — |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Trator | > 16 | 8 | — |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 3 | 6 × 2/2-4 | Camião rígido | todas | 9 | 600 | 120 | 0 | 490 | 60 | 40 | 440 | 50 | 50 | 430 | 30 | 50 | 640 | 50 | 80 |
|  | Trator | todas | 10 | 450 | 120 | 0 | 440 | 90 | 40 |  |  |  |  |  |  | 640 | 50 | 80 |  |
| 6 × 4 | Camião rígido | todas | 11 | 600 | 120 | 0 | 490 | 60 | 40 |  |  |  | 430 | 30 | 50 | 640 | 50 | 80 |  |
|  | Trator | todas | 12 | 450 | 120 | 0 | 440 | 90 | 40 |  |  |  |  |  |  | 640 | 50 | 80 |  |
| 6 × 6 | Camião rígido | todas | 13 | — |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
|  | Trator | todas | 14 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 4 | 8 × 2 | Camião rígido | todas | 15 | — |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| 8 × 4 | Camião rígido | todas | 16 |  |  |  |  |  |  |  |  |  |  |  |  | 640 | 50 | 80 |  |
| 8 × 6/8 × 8 | Camião rígido | todas | 17 | — |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

em que:

| U | = | Sem carga — bombeia combustível sem pressão do sistema de direção |
| --- | --- | --- |

| F | = | Atrito — atrito na bomba |
| --- | --- | --- |

| B | = | Inclinação — correção da direção devido a inclinação da estrada ou vento lateral |
| --- | --- | --- |

| S | = | Direção — consumo de energia da bomba de direção devido a curvas e manobras |
| --- | --- | --- |

Para considerar o efeito de diferentes tecnologias, devem ser aplicados os fatores de proporcionalidade em função da tecnologia apresentados nos quadros 3 e 4.

|  | Fator c1 em função da tecnologia |  |  |
| --- | --- | --- | --- |
| **Tecnologia** | **c1,U + F** | **c1,B** | **c1,S** |
| Deslocamento fixo | 1 | 1 | 1 |
| Delocamento fixo com controlo eletrónico | 0,95 | 1 | 1 |
| Deslocamento duplo | 0,85 | 0,85 | 0,85 |
| Deslocamento variável, com controlo mecânico | 0,75 | 0,75 | 0,75 |
| Deslocamento variável, com controlo elétrico | 0,6 | 0,6 | 0,6 |
| Elétrica | 0 | 1,5/ηalt | 1/ηalt |

com *ηalt* = eficiência do alternador = const. = 0,7

Se uma nova tecnologia não constar da lista, a tecnologia «deslocamento fixo» deve ser tida em conta na ferramenta de simulação.

|  | Fator c2 em função do número de eixos direcionais |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| número de eixos direcionais | Longo curso | Distribuição regional | Distribuição urbana | Serviço municipal | Construção |  |  |  |  |  |  |  |  |  |  |
| c2,U + F | c2,B | c2,S | c2,U + F | c2,B | c2,S | c2,U + F | c2,B | c2,S | c2,U + F | c2,B | c2,S | c2,U + F | c2,B | c2,S |  |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | 0,7 | 0,7 | 1,0 | 0,7 | 0,7 | 1,0 | 0,7 | 0,7 | 1,0 | 0,7 | 0,7 | 1,0 | 0,7 | 0,7 |
| 3 | 1 | 0,5 | 0,5 | 1,0 | 0,5 | 0,5 | 1,0 | 0,5 | 0,5 | 1,0 | 0,5 | 0,5 | 1,0 | 0,5 | 0,5 |
| 4 | 1,0 | 0,5 | 0,5 | 1,0 | 0,5 | 0,5 | 1,0 | 0,5 | 0,5 | 1,0 | 0,5 | 0,5 | 1,0 | 0,5 | 0,5 |

O consumo de energia final é calculado do seguinte modo:

Se forem utilizadas tecnologias diferentes para eixos multidirecionais, devem ser utilizados os valores médios dos fatores c1 correspondentes.

O consumo de energia final é calculado do seguinte modo:

Ptot = Σi(PU+F * média(c1,U+F) * (c2i,U+F)) + Σi(PB * média(c1,B) * (c2i,B)) + Σi(PS * média(c1,S) * (c2i,S))

em que:

| *Ptot* | = | Consumo de energia total [W] |
| --- | --- | --- |

| *P* | = | Consumo de energia [W] |
| --- | --- | --- |

| *c1* | = | Fator de correção em função da tecnologia |
| --- | --- | --- |

| *c2* | = | Fator de correção em função do número de eixos direcionais |
| --- | --- | --- |

| *U + F* | = | Sem carga + atrito [-] |
| --- | --- | --- |

| *B* | = | Com inclinação [-] |
| --- | --- | --- |

| *S* | = | Direção [-] |
| --- | --- | --- |

| *i* | = | Número de eixos direcionais [-] |
| --- | --- | --- |
