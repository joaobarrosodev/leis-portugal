## Anexo 5 — Descrição do modelo

Considera-se que a maioria dos dados referentes à bioconcentração são razoavelmente descritos por recurso a um modelo simples do tipo «dois compartimentos/dois parâmetros», baseado na linearidade da curva obtida na representação gráfica em papel semi-logarítmico das concentrações nos peixes durante a fase de depuração em função do tempo. Caso não se obtenha uma curva linear, devem utilizar-se processos mais complexos, nomeadamente o processo descrito por Spacie e Hamelink (referência 1 do anexo 3).

Método gráfico para a determinação da constante de velocidade de depuração, k2

Representar graficamente, em papel semi-logarítmico, a concentração da substância em estudo nas diversas amostras de peixe em função dos tempos de amostragem. O declive da curva obtida fornece o valor de k2.

k2 = >NUM>ln (Cf1 / Cf2)

>DEN>t2 - t1

>REFERÊNCIA A UMA IMAGEN>

Deve sublinhar-se que quaisquer eventuais desvios à linearidade podem constituir indicação de um perfil de depuração mais complexo que o descrito por uma cinética de primeira ordem, podendo também aplicar-se métodos gráficos no caso de processos de depuração que não exibam uma cinética de primeira ordem.

Método gráfico para a determinação da constante de velocidade de fixação, k1

Conhecida a constante k2 calcular k1 do seguinte modo:

k1 = >NUM>Cfk2

>DEN>Cw x (1 - e-k)

(equação 1)

O valor de Cf é obtido a partir do ponto médio da curva de fixação obtida na representação gráfica do logaritmo da concentração em função do tempo.

Método computacional para o cálculo das constantes de velocidade de fixação e de depuração

O processo mais adequado para obter o factor de bioconcentração, bem como as constantes k1 e k2, consiste no recurso a métodos computacionais de estimativa não linear. Os programas utilizados permitem obter valores para k1 e k2 a partir de uma série sequencial de dados tempo/concentração, aplicando o seguinte modelo teórico:

Cf = Cw.

>NUM>k1

>DEN>k2

x (1 - e-k) 0 NUM>k1

>DEN>k2

x (e-k - e-k) t
