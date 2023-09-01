#### 3. CORREÇÃO TEMPORAL DE PARÂMETROS

Para garantir o cálculo correto das emissões dependentes da distância, os vestígios registados da concentração de componentes, o caudal mássico das emissões de escape, a velocidade do veículo e outros dados do veículo devem ser corrigidos em função do tempo. A fim de facilitar a correção, os dados que são objeto de alinhamento temporal devem ser inscritos num único dispositivo de registo de dados ou marcados com um carimbo temporal sincronizado de acordo com o ponto 5.1 do apêndice 4. A correção e o alinhamento temporais dos parâmetros devem ser efetuados de acordo com a sequência descrita nos pontos 3.1 a 3.3.

Corrigem-se as curvas registadas das concentrações de todos os componentes mediante a aplicação de um desfasamento temporal inverso de acordo com os tempos de transformação dos analisadores. O tempo de transformação dos analisadores deve ser determinado de acordo com o ponto 4.4 do apêndice 5:

em que:

| *c* i,c |  | é a concentração da componente i corrigida temporalmente enquanto função do tempo *t* |
| --- | --- | --- |
| *c* i,r |  | é a concentração bruta da componente i corrigida temporalmente enquanto função do tempo *t* |
| Δtt,i |  | é o tempo de transformação t do analisador que mede o componente i |

O caudal mássico das emissões de escape medido com um caudalímetro de escape deve sofrer uma correção temporal mediante a aplicação de um desfasamento inverso, de acordo com o tempo de transformação do caudalímetro mássico das emissões de escape. O tempo de transformação do caudalímetro mássico deve ser determinado de acordo com ponto 4.4 do apêndice 5:

em que:

| *q* m,c |  | é o caudal mássico das emissões de escape corrigido temporalmente enquanto função do tempo *t* |
| --- | --- | --- |
| *q* m,r |  | é o caudal mássico bruto das emissões de escape corrigido temporalmente enquanto função do tempo *t* |
| Δtt,m |  | é o tempo de transformação t do caudalímetro mássico das emissões de escape |

Caso o caudal mássico das emissões de escape seja determinado pelos dados da ECU ou por um sensor, há que considerar um tempo de transformação adicional, obtido mediante a correlação cruzada entre o caudal mássico das emissões de escape calculado e o caudal mássico das emissões de escape medido de acordo com o ponto 4 do apêndice 3.

Outros dados provenientes de um sensor ou da ECU devem ser sujeitos a um alinhamento temporal por correlação cruzada com dados de emissão adequados (por exemplo, concentrações de componentes).

A fim de proceder ao alinhamento temporal da velocidade do veículo com o caudal mássico das emissões de escape, é necessário, em primeiro lugar, determinar um traçado de velocidade válido. No caso de a velocidade do veículo ser obtida a partir de fontes múltiplas (por exemplo, GNSS, sensor ou ECU), os valores da velocidade devem ser alinhados por correlação cruzada.

A velocidade do veículo deve ser alinhada temporalmente com o caudal mássico das emissões de escape por correlação cruzada entre o caudal mássico das emissões de escape e o produto da velocidade do veículo e da aceleração positiva.

Pode omitir-se o alinhamento temporal de sinais cujos valores variam lentamente e numa gama de pequena amplitude, por exemplo, a temperatura ambiente.
