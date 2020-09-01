### 6.1.6. Relatório dos dados

Os dados registados durante o procedimento do ensaio de verificação devem ser comunicados à entidade homologadora que concedeu a licença para operar a ferramenta de simulação, do seguinte modo:

a) Os dados registados devem ser comunicados em sinais constantes de 2 Hz, como indicado no quadro 1. Os dados registados com frequências superiores a 2 Hz serão convertidos para 2 Hz através do cálculo da média dos intervalos de tempo próximos dos nós de 2 Hz. No caso, por exemplo, de uma amostra de 10 Hz, o primeiro nó de 2 Hz é definido pela média do segundo 0,1 a 0,5, e o segundo nó pela média do segundo 0,6 a 1,0. A marca temporal de cada nó deve ser a última marca temporal por nó, ou seja, 0,5, 1,0, 1,5 etc.

b) A potência de roda deve ser calculada a partir da medida do binário da roda e da velocidade de rotação da roda. Todos os valores devem ser primeiro convertidos em sinais de 2 Hz, em conformidade com a alínea a). De seguida, a potência da roda para cada roda motriz deve ser calculada a partir do binário de 2 Hz e dos sinais de velocidade como indicado na seguinte equação:

| i | = | índice para a roda direita e esquerda do eixo motor |
| --- | --- | --- |

| Pwheel-i (t) | = | potência da roda motora esquerda e direita no nó temporal (t) [kW] |
| --- | --- | --- |

| nwheel-i (t) | = | velocidade de rotação da roda motora esquerda e direita no nó temporal (t) [rpm] |
| --- | --- | --- |

| Mdwheel-i (t) | = | binário medido na roda motora esquerda e direita no nó temporal (t) [Nm] |
| --- | --- | --- |

| Pwheel(t) | = | potência total numa roda motora no nó temporal (t) [kW] |
| --- | --- | --- |

| wd | = | número de rodas motoras |
| --- | --- | --- |

| Quantidade | Unit | Dados de entrada do cabeçalho | Observações |
| --- | --- | --- | --- |
| nó temporal | [s] | <t> |  |
| velocidade do veículo | [km/h] | <v> |  |
| velocidade do motor | [rpm] | <n_eng> |  |
| velocidade da ventoinha de arrefecimento do motor | [rpm] | <n_fan> |  |
| roda esquerda do binário | [Nm] | <tq_left> |  |
| roda direita do binário | [Nm] | <tq_right> |  |
| velocidade de rotação da roda esquerda | [rpm] | <n_wh_left> |  |
| velocidade de rotação da roda direita | [rpm] | <n_wh_right> |  |
| velocidade engrenada | [-] | <gear> | sinal facultativo para MT e AMT |
| caudal de combustível | [g/h] | <fc> | para o NCV normalizado (ponto 7.2) |
