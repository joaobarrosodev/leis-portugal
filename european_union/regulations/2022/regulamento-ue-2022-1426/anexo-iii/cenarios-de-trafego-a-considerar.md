### CENÁRIOS DE TRÁFEGO A CONSIDERAR

1. Conjunto mínimo de cenários de tráfego

1.1. Os cenários e parâmetros enumerados no ponto 1 devem ser utilizados sempre que esses cenários sejam relevantes para o ODD do ADS.

1.2. Parâmetros a utilizar pelo veículo totalmente automatizado nos cenários de mudança de via de trânsito

1.2.1. No que diz respeito à mudança de via de trânsito, devem ser aplicados os cenários e parâmetros em conformidade com o Regulamento n.º 157 da ONU ([^12^](http://publications.europa.eu/resource/cellar/a583895e-53d0-11f1-b3e2-01aa75ed71a1.0020.02/DOC_1#E0012)).

1.3. Parâmetros a utilizar pelo veículo totalmente automatizado nos cenários de viragem ou cruzamento.

1.3.1. Na ausência de regras de trânsito mais específicas, devem ser tidos em conta os seguintes requisitos no que diz respeito à interação com outros utentes da estrada envolvidos na manobra de viragem e cruzamento (ver figura 1) em condições de pavimento seco e adequado.

1.3.2. No caso de convergência para uma via de trânsito com prioridade durante a viragem, quer seja ou não necessário atravessar o sentido de trânsito oposto, o trânsito com prioridade na via de trânsito que se pretende seguir não deve ter de desacelerar. No entanto, é necessário garantir que o TTC do tráfego com prioridade que se aproxima na estrada que se pretende seguir (caso «a)» na figura 1) nunca desça abaixo do valor-limite*TTC* *dyn* definido por:

1.3.3. No caso de uma manobra de viragem que atravessa o sentido de trânsito oposto, o trânsito com prioridade na via de trânsito que se pretende seguir não deve ter de desacelerar em relação ao trânsito em aproximação. No entanto, se a densidade de trânsito o justificar, para além da distância em relação ao trânsito com prioridade em aproximação na estrada que se pretende seguir, deve garantir-se que o TTC do trânsito com prioridade no cruzamento em relação ao hipotético ponto de colisão (o ponto de intersecção das trajetórias: caso «b)» na figura 1) nunca fique abaixo do valor-limite *TTC* *int* definido por:

1.4. Parâmetros a utilizar pelo veículo totalmente automatizado nos cenários de manobra de emergência (DDT em cenários críticos)

1.4.1. O ADS deve prevenir a colisão com o veículo da frente quando este desacelera até à travagem completa, desde que nenhum outro veículo tenha entrado subitamente na via.

1.4.2. As colisões com veículos que entrem subitamente na via, peões e ciclistas que circulem no mesmo sentido, bem como com peões que comecem a atravessar a faixa de rodagem a pé devem ser prevenidas pelo menos nas condições determinadas pela seguinte equação.

| *v* *rel* [km/h] | [s] para veículos que transportem passageiros de pé ou passageiros que não utilizem um sistema de retenção | [s] para outros veículos |
| --- | --- | --- |
| 10 | 0,74 | 0,48 |
| 20 | 1,32 | 0,71 |
| 30 | 1,9 | 0,94 |
| 40 | 2,47 | 1,18 |
| 50 | 3,05 | 1,41 |
| 60 | 3,63 | 1,64 |

1.4.3. O ADS deve prevenir a colisão com um peão ou um ciclista que atravessa à frente do veículo.

1.4.3.1. Condições de condução urbana e rural

1.4.3.1.1. O ADS deve prevenir a colisão, até uma velocidade de 60 km/h, com um peão que atravesse a via à frente do veículo, do qual a visão esteja desobstruída, com um componente de deslocação lateral não superior a 5 km/h ou com um ciclista que atravesse a via à frente do veículo, do qual a visão esteja desobstruída com uma componente de deslocação lateral não superior a 15 km/h. Este comportamento deve ser assegurado independentemente da manobra específica que o ADS esteja a executar.

1.4.3.1.2. Se o peão ou o ciclista se deslocarem a velocidades superiores aos valores acima referidos e já não for possível para o ADS prevenir a colisão, a estratégia de comando do ADS só pode mudar entre prevenção e mitigação de colisões se o fabricante puder demonstrar que esta mudança aumenta a segurança dos ocupantes do veículo e dos outros utentes da estrada (por exemplo, dando prioridade à travagem em detrimento de uma manobra alternativa).

1.4.3.1.3. O ADS deve mitigar a colisão com um peão ou um ciclista que atravessa à frente do veículo, do qual a visão esteja obstruída, reduzindo a sua velocidade em pelo menos 20 km/h no momento do impacto. Este comportamento deve ser assegurado independentemente da manobra específica que o ADS esteja a executar.

1.4.3.1.4. Os cenários de ensaio e avaliação desenvolvidos no âmbito do Programa Europeu de Avaliação de Novos Veículos (Euro NCAP) podem servir de orientação para demonstrar o cumprimento dos requisitos anteriores relacionados com a travessia de peões e ciclistas à frente do veículo.

1.4.3.2. Condições de condução em autoestrada

1.4.3.2.1. No que diz respeito à travessia de peões, devem ser aplicados os cenários pertinentes conforme especificado no Regulamento n.º 157 da ONU.

1.4.3.2.2. Se o peão atravessar a via com valores de parâmetros fora dos limiares estabelecidos no Regulamento n.º 157 da ONU e já não for possível para o ADS prevenir a colisão, a estratégia de comando do ADS só pode mudar entre prevenção e mitigação de colisões se o fabricante puder demonstrar que esta mudança aumenta a segurança dos ocupantes do veículo e dos outros utentes da estrada (por exemplo, dando prioridade à travagem em detrimento de uma manobra alternativa).

1.5. Entrada na autoestrada

1.6. Saída da autoestrada

1.7. Passagem por portagem

1.8. Circulação noutros tipos de estrada que não autoestradas

1.9. Parâmetros a utilizar para o estacionamento automatizado

1.9.1. Consoante o ODD, devem ser aplicados os cenários pertinentes definidos nos pontos 1.3 a 1.5 acima. Os parâmetros a utilizar para estes cenários podem ter de ser adaptados para ter em conta a velocidade de condução limitada e a falta geral de visibilidade que pode ocorrer nas instalações de estacionamento. Deve ser dada especial atenção à prevenção de colisões com peões e, em especial, com crianças e carrinhos de bebé.

2. Cenários não abrangidos pelo ponto 1.

2.1. Devem ser criados cenários não enumerados no ponto 1 para abranger situações críticas razoavelmente previsíveis, incluindo avarias e perigos de trânsito dentro do âmbito do domínio de conceção operacional.

2.2. Nas situações em que as capacidades do ADS dependam de capacidades de controlo à distância, os cenários devem incluir avarias e perigos de trânsito decorrentes das capacidades de controlo à distância correspondentes.

2.3. O método seguido para criar cenários não enumerados no ponto 1 deve seguir os princípios estabelecidos no apêndice 1 da parte 1 do presente anexo.

2.4. O método utilizado pelo fabricante para criar cenários não enumerados no ponto 1 deve ser documentado no dossiê a fornecer para a avaliação do ADS.
