#### 3. INDICADORES DO PERCURSO

Os parâmetros dinâmicos, como a aceleração, (*v × aapos*) ou a aceleração positiva relativa (RPA), determinam-se com um sinal de velocidade com um rigor de 0,1 % para todos os valores de velocidade acima de 3 km/h e uma frequência de recolha de amostras de 1 Hz. Caso contrário, a aceleração deve ser determinada com um rigor de 0,01 m/s^2^ e uma frequência de recolha de amostras de 1 Hz. Neste caso, é necessário um sinal de velocidade separado para (*v × aapos*) que deve ter um rigor de, pelo menos, 0,1 km/h. O perfil de velocidade deve constituir a base para os cálculos e a discretização seguintes, tal como descrito nos pontos 3.1.2 e 3.1.3.

Os cálculos que se seguem devem ser realizados ao longo de todo o perfil de velocidade do início ao fim dos dados de ensaio.

O incremento de distância por amostra de dados calcula-se do seguinte modo:

em que:

| di |  | é a distância percorrida no intervalo de tempo i [m] |
| --- | --- | --- |
| *ν* i |  | é a velocidade real do veículo no intervalo de tempo i [km/h] |
| *N* t |  | é o número total de amostras |

A aceleração é calculada do seguinte modo:

em que:

| a*i* |  | é a aceleração no intervalo de tempo i [m/s^2^]. Para *i* = 1: *vi–1*= 0, para i = Nt: vi+ 1 =0. |
| --- | --- | --- |

O produto da velocidade do veículo pela aceleração é calculado do seguinte modo:

em que:

| *(v × a)i* |  | é o produto da velocidade real do veículo por aceleração no intervalo de tempo i [m^2^/s^3^ ou W/kg] |
| --- | --- | --- |

Após o cálculo de *ai* e de *(v × a)i*, devem ordenar-se os valores *vi*, *di*, *ai* e *(v × a)i* por ordem ascendente da velocidade do veículo.

Todos os conjuntos de dados com *vi* ≤ 60 km/h pertencem à classe de velocidade «urbana», todos os conjuntos de dados com 60 km/h < *vi* ≤ 90 km/h pertencem à classe de velocidade «rural» e todos os conjuntos de dados com *vi* > 90 km/h pertencem à classe de velocidade «em autoestrada».

Para os veículos da categoria N2 equipados com um dispositivo que limita a velocidade do veículo a 90 km/h, todos os conjuntos de dados com *vi* ≤ 60 km/h pertencem à classe de velocidade «urbana», todos os conjuntos de dados com 60 km/h < *vi* ≤ 80 km/h pertencem à classe de velocidade «rural» e todos os conjuntos de dados com *vi* > 80 km/h pertencem à classe de velocidade «em autoestrada».

O número de conjuntos de dados com valores de aceleração*ai* 0,1 m/s^2^ devem ser superiores ou iguais a 100 em cada classe de velocidade.

em que:

| Nk |  | é o número total de amostras das quotas de circulação em meio urbano, rural e em autoestrada. |
| --- | --- | --- |

O percentil 95 dos valores de (v × apos) calcula-se do seguinte modo:

Os valores de (v × apos)i,k em cada classe de velocidade ordenam-se por ordem ascendente em todos os conjuntos de dados com *ai,k* > 0,1 m/s^2^ e determina-se o número total destas amostras *Mk*.

Atribuem-se, em seguida, os valores dos percentis aos valores de (v × apos)i,k com *ai,k* > 0,1 m/s^2^ do seguinte modo:

O valor (v × apos) mais baixo recebe o percentil 1/*Mk*, o segundo valor mais baixo 2/*Mk*, o terceiro valor mais baixo 3/*Mk* e o valor mais elevado (Mk/Mk = 100 %).

(v × apos)k-[95] é o valor de (v × apos)j,k com j/Mk = 95 %. Se não for possível atingir j/Mk = 95 %, calcula-se (v × apos)k-[95] por interpolação linear entre amostras consecutivas *j* e *j+1* com *j/Mk* < 95 % e (*j+1*)/Mk > 95 %.

A aceleração positiva relativa por classe de velocidade calcula-se do seguinte modo:

em que:

| RPAk |  | é a aceleração positiva relativa para as quotas de circulação em meio urbano, rural e em autoestrada em [m/s^2^ ou kWs/(kg*km)] |
| --- | --- | --- |
| Mk |  | é o número de amostras das quotas de circulação em meio urbano, rural e em autoestrada com aceleração positiva |
| Nk |  | é o número total de amostras das quotas de circulação em meio urbano, rural e em autoestrada |
