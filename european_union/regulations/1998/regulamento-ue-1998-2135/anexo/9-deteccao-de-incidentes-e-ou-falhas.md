#### 9. Detecção de incidentes e/ou falhas

Esta função deve detectar os seguintes incidentes e/ou falhas:

Este incidente produz-se quando é inserido um cartão não válido e/ou quando expira o prazo de validade de um cartão inserido.

Este incidente produz-se quando se verifica qualquer uma das combinações entre cartões válidos assinaladas com X no quadro seguinte:

| Conflito de cartões | Ranhura do condutor |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Cartão ausente | Cartão de condutor | Cartão de controlo | Cartão de centro de ensaio | Cartão de empresa |  |  |
| Ranhura do ajudante | Cartão ausente |  |  |  |  |  |
| Cartão de condutor |  |  |  | X |  |  |
| Cartão de controlo |  |  | X | X | X |  |
| Cartão de centro de ensaio |  | X | X | X | X |  |
| Cartão de empresa |  |  | X | X | X |  |

Este incidente produz-se quando a data/hora da última retirada de um cartão de condutor, lida nesse cartão, é posterior à data/hora actual do aparelho de controlo no qual o cartão está inserido.

Este incidente produz-se quando se verifica qualquer uma das combinações entre cartões tacográficos assinaladas com X no quadro seguinte, quando a actividade do condutor muda para DRIVING ou quando há mudança no modo de funcionamento sendo DRIVING a actividade do condutor:

| Condução sem cartão adequado | Ranhura do condutor |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| Cartão ausente ou não válido | Cartão de condutor | Cartão de controlo | Cartão de centro de ensaio | Cartão de empresa |  |  |
| Ranhura do ajudante | Cartão ausente ou não-válido | X |  | X |  | X |
| Cartão de condutor | X |  | X | X | X |  |
| Cartão de controlo | X | X | X | X | X |  |
| Cartão de centro de ensaio | X | X | X |  | X |  |
| Cartão de empresa | X | X | X | X | X |  |

Este incidente produz-se quando é inserido um cartão tacográfico em qualquer ranhura sendo DRIVING a actividade do condutor.

Este incidente produz-se quando, na inserção de um cartão, o aparelho de controlo detecta que, apesar do disposto na secção III.1, a anterior sessão não foi encerrada correctamente (cartão retirado antes de nele terem sido registados todos os dados importantes). Este incidente só será produzido por cartões de condutor e de centro de ensaio.

Este incidente produz-se em situações de excesso de velocidade.

Este incidente produz-se, fora do modo de calibração, se a alimentação energética do sensor de movimentos e/ou da unidade-veículo for interrompida durante mais de 200 milissegundos. O limiar da interrupção deve ser indicado pelo fabricante. A queda na alimentação energética em consequência da colocação do motor do veículo em marcha não deve accionar este incidente.

Este incidente produz-se em caso de interrupção no fluxo normal de dados entre o sensor de movimentos e a unidade-veículo e/ou em caso de erro na integridade ou na autenticação de dados durante o intercâmbio destes entre o sensor de movimentos e a unidade-veículo.

Este incidente produz-se, fora do modo de calibração, perante qualquer outro incidente que afecte a segurança do sensor de movimentos e/ou da unidade-veículo, conforme consta dos objectivos gerais de segurança destes componentes.

Esta falha ocorre se se verificar algum defeito no cartão durante o funcionamento.

Esta falha ocorre, fora do modo de calibração, perante qualquer das seguintes:

— falha interna da VU

— falha da impressora

— falha do visor

— falha do descarregamento

— falha do sensor
