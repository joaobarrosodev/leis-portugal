#### 4. Ensaio de sistemas de máquina elétrica, IEPC e IHPC tipo 1

A UEE deve ser instalada e as mensurandas corrente, tensão, potência do inversor elétrico, velocidade de rotação e binário devem ser definidas em conformidade com a figura 1 e o ponto 4.1.1.

Os valores de potência devem ser calculados através da seguinte equação:

A potência elétrica de ou para o inversor (ou conversor CC/CC, se aplicável) é calculada de acordo com a seguinte equação:

*PINV_in = VINV_in × IINV_in*

em que:

PINV_in é a potência do inversor elétrico de ou para o inversor (ou conversor CC/CC, se aplicável), no lado CC do inversor (ou no lado da fonte de alimentação CC do conversor CC/CC) [W]

VINV_in é a tensão na entrada do inversor (ou conversor CC/CC, se aplicável), no lado CC do inversor (ou no lado da fonte de alimentação CC do conversor CC/CC) [V]

IINV_in é a corrente na entrada do inversor (ou conversor CC/CC, se aplicável), no lado CC do inversor (ou no lado da fonte de alimentação CC do conversor CC/CC) [A]

No caso de ligações múltiplas de inversor(es) (ou conversor(es) CC/CC, se aplicável) à fonte de alimentação elétrica CC, conforme definidas no ponto 4.1.3, deve ser medida a soma total de todas as diferentes potências do inversor elétrico.

A potência mecânica de saída da UEE deve ser calculada de acordo com a seguinte equação:

em que:

PUUT_out é a potência mecânica de saída da UEE [W]

TUUT é o binário da UEE [Nm]

n é a velocidade de rotação da UEE [min^-1^]

No caso de um sistema de máquina elétrica, o binário e a velocidade devem ser medidos no veio de rotação. Para um IEPC, o binário e a velocidade devem ser medidos do lado de saída da caixa de velocidades ou, se também estiver incluído um diferencial, do(s) lado(s) de saída do diferencial.

Para um IEPC com diferencial integrado, o(s) dispositivo(s) de medição do binário de saída pode(m) ser instalado(s) em ambos os lados de saída ou apenas num dos lados de saída. Para as instalações de ensaio com apenas um dinamómetro do lado da saída, a extremidade que gira livremente do IEPC com diferencial integrado deve ser presa rotativamente à outra extremidade do lado da saída (por exemplo, por um bloqueio do diferencial ativado ou por qualquer outro bloqueio mecânico do diferencial utilizado apenas para a medição).

No caso de um motor de roda com tipo de conceção IEPC, podem ser medidos um ou dois componentes desse tipo. Se forem medidos dois desses componentes, são aplicáveis as seguintes disposições, consoante a configuração:

— Para a configuração «L», o binário e a velocidade devem ser medidos do lado de saída da caixa de velocidades. Neste caso, o parâmetro de entrada «NrOfDesignTypeWheelMotorMeasured» deve ser fixado em 1.

— Para a configuração «T», o(s) dispositivo(s) de medição do binário de saída pode(m) ser instalado(s) em ambos os veios de saída ou apenas num dos veios de saída.

(a) Se os dispositivos de medição do binário de saída estiverem instalados em ambos os veios de saída, aplicam-se as seguintes disposições:

— Os valores do binário de ambos os veios de saída devem ser somados virtualmente no tratamento ou pós-tratamento de dados no banco de ensaio.

— A média dos valores de velocidade de ambos os veios de saída deve ser calculada virtualmente no tratamento ou pós-tratamento de dados no banco de ensaio.

— Neste caso, o parâmetro de entrada «NrOfDesignTypeWheelMotorMeasured» deve ser fixado em 2.

(b) Se um dispositivo de medição do binário de saída estiver instalado apenas num dos veios de saída, aplicam-se as seguintes disposições:

— O binário e a velocidade são medidos do lado de saída da caixa de velocidades.

— Neste caso, o parâmetro de entrada «NrOfDesignTypeWheelMotorMeasured» deve ser fixado em 1.

A pedido do requerente, pode ser aplicado um procedimento de rodagem à UEE. Durante o procedimento de rodagem são aplicáveis as disposições seguintes:

— O tempo de percurso total para a rodagem facultativa e a medição de uma UEE (exceto das extremidades das rodas) não deve exceder 120 horas.

— Para o procedimento de rodagem, apenas deve ser utilizado óleo lubrificante de origem. O óleo utilizado para a rodagem não também pode ser utilizado para o ensaio realizado em conformidade com o ponto 4.2.

— O perfil de velocidade e de binário para o procedimento de rodagem deve ser especificado pelo fabricante do componente.

— O procedimento de rodagem deve ser documentado pelo fabricante do componente no que diz respeito ao tempo de percurso, velocidade, binário e temperatura do óleo e comunicado à entidade homologadora.

— Os requisitos relativos à temperatura do óleo (ponto 4.1.8.1), à exatidão da medição (ponto 3.1) e à instalação de ensaio (pontos 4.1.3 a 4.1.7) não se aplicam ao procedimento de rodagem.

A alimentação elétrica do inversor (ou conversor CC/CC, se aplicável) deve provir de uma fonte de alimentação de corrente contínua e tensão constante, capaz de fornecer/absorver energia elétrica de/para o inversor (ou conversor CC/CC, se aplicável) à potência máxima (mecânica ou elétrica) da UEE durante os ensaios especificados no presente anexo.

A tensão de entrada CC para o inversor (ou conversor CC/CC, se aplicável) deve situar-se na gama de ±2 % do valor-alvo requerido de tensão de entrada CC para a UEE durante todos os períodos em que sejam registados dados de medição reais, utilizados como base para determinar os dados de entrada da ferramenta de simulação.

O quadro 2 do ponto 4.2 define o nível ou níveis de tensão a que devem ser efetuados os ensaios, Para as medições a efetuar, são definidos 2 níveis de tensão diferentes:

— Vmin,Test é o valor-alvo da tensão de entrada CC para a UEE correspondente à tensão mínima para uma capacidade de funcionamento ilimitada.

— Vmax,Test é o valor-alvo da tensão de entrada CC para a UEE correspondente à tensão máxima para uma capacidade de funcionamento ilimitada.

A tensão para capacidade de funcionamento ilimitada deve ser uma gama de tensões representativa normalmente aplicada em veículos reais e não deve necessariamente refletir a tensão de entrada mínima/máxima tecnicamente permitida para a UEE, nem deve refletir condições-limite extremas em que as capacidades de funcionamento da UEE são limitadas por um controlo de alto nível do veículo que não faz parte da lógica de controlo real da UEE (por exemplo, redução do binário de propulsão disponível da UEE devido a limitações no SRAEE do veículo).

Todos os cabos, blindagens, suportes, etc., devem estar em conformidade com as condições especificadas pelo(s) fabricante(s) dos diferentes componentes da UEE.

A temperatura de todos os elementos do sistema de máquina elétrica deve situar-se na gama permitida pelo fabricante do componente durante todo o tempo de execução de todos os ensaios realizados em conformidade com o presente anexo. No caso do IEPC e o IHPC tipo 1, tal inclui também todos os outros componentes como caixas de velocidades e eixos que façam parte do IEPC ou IHPC tipo 1.

Para todos os ensaios realizados em conformidade com o ponto 4.2, com exceção do EPMC em conformidade com o ponto 4.2.6, o fabricante do componente tem de declarar o número de circuitos de arrefecimento usados com ligação a um permutador de calor externo. Para cada um destes circuitos com ligação a um permutador de calor externo, devem ser declarados os seguintes parâmetros à entrada do respetivo circuito de arrefecimento da UEE:

— o caudal mássico máximo do fluido de arrefecimento ou pressão máxima de entrada especificada pelo fabricante do componente,

— as temperaturas máximas admitidas do fluido de arrefecimento especificadas pelo fabricante do componente,

— potência de arrefecimento máxima disponível no banco de ensaio.

Estes valores declarados devem ser documentados na ficha de informações relativa ao respetivo componente.

Os seguintes valores reais devem manter-se abaixo dos valores máximos declarados e ser registados para cada circuito de arrefecimento com ligação a um permutador de calor externo, juntamente com os dados de ensaio para todos os diferentes ensaios realizados em conformidade com o ponto 4.2, com exceção do EPMC em conformidade com o ponto 4.2.6:

— caudal volúmico ou caudal mássico do fluido de arrefecimento,

— temperatura do fluido de arrefecimento à entrada do circuito de arrefecimento da UEE,

— temperatura do fluido de arrefecimento à entrada e à saída do permutador de calor do banco de ensaio do lado da UEE.

Para todos os ensaios realizados em conformidade com o ponto 4.2, a temperatura mínima do fluido de arrefecimento à entrada do circuito de arrefecimento da UEE, no caso do arrefecimento por líquido, deve ser de 25 °C.

Se nos ensaios previstos no presente anexo forem utilizados fluidos que não sejam os fluidos de arrefecimento usuais, esses fluidos não devem exceder os limites de temperatura definidos pelo fabricante do componente.

No caso do arrefecimento por líquido, a potência de arrefecimento máxima disponível no banco de ensaio deve ser determinada com base no caudal mássico do fluido de arrefecimento, na diferença de temperatura do permutador de calor no banco de ensaio do lado da UEE e na capacidade térmica específica do fluido de arrefecimento.

Não deve ser permitida qualquer ventoinha adicional com o objetivo de arrefecer ativamente os componentes da UEE na instalação de ensaio.

O inversor deve ser posto a funcionar no mesmo modo e com as mesmas regulações especificadas pelo fabricante do componente para as condições reais de utilização a bordo do veículo.

Todos os ensaios devem ser realizados a uma temperatura ambiente na câmara de ensaio de 25 ±10 °C. A temperatura ambiente deve ser medida a uma distância de 1 m da UEE.

O óleo lubrificante deve cumprir o disposto nos pontos 4.1.8.1 a 4.1.8.4 *infra*. Estas disposições não são aplicáveis a sistemas de ME.

As temperaturas do óleo devem ser medidas no centro do cárter ou em qualquer outro ponto adequado, em conformidade com as boas práticas de engenharia.

Um sistema auxiliar de regulação em conformidade com o ponto 4.1.8.4 pode ser utilizado, se necessário, para manter as temperaturas dentro dos limites especificados pelo fabricante do componente.

No caso de acondicionamento externo do óleo, adicionado apenas para efeitos de ensaio, a temperatura do óleo pode ser medida na linha de saída da carcaça da UEE para o sistema de acondicionamento, a menos de 5 cm a jusante da saída. Em ambos os casos, a temperatura do óleo não deve exceder o limite de temperatura especificado pelo fabricante do componente. Deve ser fornecida à entidade homologadora uma justificação técnica sólida para explicar que o sistema externo de acondicionamento do óleo não é utilizado para melhorar a eficiência da UEE. Para os circuitos de óleo que não fazem parte nem estão ligados ao circuito de arrefecimento de quaisquer componentes do sistema de máquina elétrica, a temperatura não deve exceder 70 °C.

Para as medições, apenas devem ser utilizados óleos lubrificantes de origem, conforme especificados pelo fabricante do componente da UEE.

Se forem especificados diferentes óleos para o enchimento de origem (de fábrica), o fabricante do componente deve escolher um óleo cuja viscosidade cinemática (KV, *kinematic viscosity*) à mesma temperatura se situe na gama de ±10 % da viscosidade cinemática do óleo com a viscosidade mais elevada (dentro do intervalo de tolerância especificado para KV100) para a realização das medições da UEE relacionadas com a certificação.

O nível de óleo ou o volume de enchimento devem situar-se entre os níveis máximo e mínimo definidos nas especificações de manutenção do fabricante do componente.

São autorizados um acondicionamento do óleo e um sistema de filtragem externos. A carcaça da UEE pode ser alterada para incluir o sistema de acondicionamento do óleo.

O sistema de acondicionamento do óleo não deve ser instalado de forma a permitir a alteração dos níveis de óleo da UEE para aumentar a eficiência ou para gerar binários de propulsão de acordo com as boas práticas de engenharia.

A UEE deve ser instalada no banco de ensaio com um ângulo de inclinação correspondente à instalação no veículo, de acordo com as especificações de homologação ±1°. Em alternativa, deve ser instalada a 0°±1° no banco de ensaio para cobrir todas as diferentes variantes de instalação no veículo.

Os valores medidos do binário e da potência devem ter um sinal positivo para a UEE que aciona o dinamómetro e um sinal negativo para a UEE que trava o dinamómetro (ou seja, o dinamómetro a acionar a UEE).

Os valores medidos da corrente devem ter um sinal positivo para a UEE que extrai energia elétrica da fonte de alimentação para o inversor (ou conversor CC/CC, se aplicável) e um sinal negativo para a UEE que fornece energia elétrica ao inversor (ou conversor CC/CC, se aplicável) e à fonte de alimentação.

O quadro 2 define todos os ensaios a realizar para efeitos de certificação de uma família específica de sistemas de máquina elétrica ou família IEPC definida em conformidade com o apêndice 13.

O ciclo de mapeamento da potência elétrica (EPMC, *electric power mapping cycle*) em conformidade com o ponto 4.2.6 e a curva de resistência em conformidade com o ponto 4.2.3 devem ser omitidos para todos os outros membros de uma família, com exceção do precursor da família.

Se, a pedido do fabricante do componente, for aplicado o artigo 15.º, n.º 5, do presente regulamento, o EPMC em conformidade com o ponto 4.2.6 e a curva de resistência em conformidade com o ponto 4.2.3 devem ser realizados adicionalmente para essa ME ou IEPC específico.

| Ensaio | Referência ao ponto | Nível(s) de tensão necessário(s) (em conformidade com o ponto 4.1.3) | Exigido para o precursor | Exigido para outros motores da mesma família |
| --- | --- | --- | --- | --- |
| Limites de binário máximo e mínimo | 4.2.2 | Vmin,Test e Vmax,Test | Sim | Sim |
| Curva de resistência | 4.2.3 | Vmin,Test e Vmax,Test | Sim | Não |
| Binário máximo contínuo de 30 minutos | 4.2.4 | Vmin,Test e Vmax,Test | Sim | Sim |
| Características de sobrecarga | 4.2.5 | Vmin,Test e Vmax,Test | Sim | Sim |
| EPMC | 4.2.6 | Vmin,Test e Vmax,Test | Sim | Não |

A medição deve ser efetuada com todas as temperaturas da UEE durante o ensaio mantidas dentro dos valores-limite definidos pelo fabricante do componente.

Todos os ensaios devem ser realizados com a funcionalidade de redução dos valores especificados em função dos limites de temperatura do sistema de máquina elétrica totalmente ativa. Se os parâmetros adicionais de outros sistemas situados fora dos limites do sistema de máquina elétrica influenciarem o comportamento de redução dos valores especificados de aplicações a bordo do veículo, esses parâmetros adicionais não devem ser tidos em conta em todos os ensaios realizados em conformidade com o presente anexo.

Para um sistema de máquina elétrica, todos os valores do binário e da velocidade indicados devem referir-se ao veio de rotação da máquina elétrica, salvo indicação em contrário.

Para um IEPC, todos os valores de binário e velocidade indicados devem referir-se ao lado de saída da caixa de velocidades ou, se também estiver incluído um diferencial, ao lado de saída do diferencial, salvo indicação em contrário.

O ensaio mede as características do binário máximo e mínimo da UEE, a fim de verificar as limitações declaradas do sistema.

No caso de IEPC com caixa de velocidades múltiplas, o ensaio deve ser realizado em conformidade com as seguintes disposições:

a) O ensaio deve ser efetuado para a velocidade com a relação de transmissão mais próxima de 1;

b) Se as relações de transmissão de duas velocidades estiverem à mesma distância de uma relação de transmissão de 1, o ensaio deve ser efetuado para a velocidade com a mais elevada dessas relações de transmissão;

c) Além disso, o ensaio pode também ser realizado para todas as outras velocidades de marcha avante do IEPC, de modo a determinar um conjunto de dados específico para cada velocidade de marcha avante do IEPC.

O ensaio dos limites de binário máximo e mínimo deve ser realizado para cada combinação de tensão e velocidade aplicável (ou seja, nível de tensão ou velocidade de marcha avante no caso de um IEPC com caixa de velocidades múltiplas) declarado em conformidade com o ponto 4.2.2.1, aplicando as disposições estabelecidas nos pontos 4.2.2.2, 4.2.2.3 e 4.2.2.4 separadamente a cada uma dessas variantes aplicáveis.

O fabricante do componente deve declarar os valores dos binários máximo e mínimo da UEE em função da velocidade de rotação da UEE entre 0 rpm e a velocidade máxima de funcionamento da UEE antes do ensaio. [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) Essa declaração deve ser feita separadamente para cada velocidade de marcha avante de um IEPC com caixa de velocidades múltiplas medida em conformidade com o ponto 4.2.2 e também para cada um dos dois níveis de tensão Vmin,Test e Vmax,Test.**◄**

A UEE deve ser condicionada (isto é, sem operar o sistema) a uma temperatura ambiente de 25 ±10 °C durante, pelo menos, duas horas até ao início do ensaio. Se este ensaio for realizado diretamente após qualquer outro ensaio executado em conformidade com o presente anexo, o condicionamento durante, pelo menos, duas horas pode ser omitido ou reduzido, desde que a UEE permaneça dentro da câmara de ensaio cuja temperatura ambiente seja mantida a 25 ±10 °C.

Imediatamente antes de se iniciar o ensaio, a UEE deve funcionar no banco de ensaios durante três minutos, atingindo uma potência igual a 80 % da potência máxima à velocidade recomendada pelo fabricante do componente.

O binário de saída e a velocidade de rotação da UEE devem ser medidos pelo menos a 10 velocidades de rotação diferentes para definir corretamente a curva do binário máximo entre a velocidade mais baixa e a velocidade mais elevada.

O ponto de regulação da velocidade mais baixa deve ser especificado pelo fabricante do componente a uma velocidade igual ou inferior a 2 % da velocidade máxima de funcionamento da UEE declarada pelo fabricante do componente em conformidade com o ponto 4.2.2.1. Se a instalação de ensaio não permitir o funcionamento do sistema num tal ponto de regulação de velocidade baixa, o ponto de regulação da velocidade mais baixa deve ser especificado pelo fabricante do componente como a velocidade mais baixa que pode ser alcançada pela instalação de ensaio específica.

O ponto de regulação da velocidade mais elevada deve ser definido pela velocidade máxima de funcionamento da UEE declarada pelo fabricante do componente em conformidade com o ponto 4.2.2.1.

Os restantes 8 ou mais pontos de regulação da velocidade de rotação diferentes devem estar situados entre os pontos de regulação da velocidade mais baixa e mais elevada e devem ser especificados pelo fabricante do componente. O intervalo entre dois pontos de regulação da velocidade adjacentes não pode ser superior a 15 % da velocidade máxima de funcionamento da UEE declarada pelo fabricante do componente.

Todos os pontos de funcionamento devem ser mantidos durante um tempo de funcionamento mínimo de 3 segundos. O binário de saída e a velocidade de rotação da UEE devem ser registados como valor médio do último segundo da medição. O ensaio total deve ser completado em 5 minutos.

A UEE deve ser condicionada (isto é, sem operar o sistema) a uma temperatura ambiente de 25 ±10 °C durante, pelo menos, duas horas até ao início do ensaio. Se este ensaio for realizado diretamente após qualquer outro ensaio executado em conformidade com o presente anexo, o condicionamento durante, pelo menos, duas horas pode ser omitido ou reduzido, desde que a UEE permaneça dentro da câmara de ensaio cuja temperatura ambiente seja mantida a 25 ±10 °C.

Imediatamente antes de se iniciar o ensaio, a UEE deve funcionar no banco de ensaios durante três minutos, atingindo uma potência igual a 80 % da potência máxima à velocidade recomendada pelo fabricante do componente.

O binário de saída e a velocidade de rotação da UEE devem ser medidos às mesmas velocidades de rotação selecionadas no ponto 4.2.2.2.

Todos os pontos de funcionamento devem ser mantidos durante um tempo de funcionamento mínimo de 3 segundos. O binário de saída e a velocidade de rotação da UEE devem ser registados como valor médio do último segundo da medição. O ensaio total deve ser completado em 5 minutos.

O binário máximo da UEE, tal como declarado pelo fabricante do componente em conformidade com o ponto 4.2.2.1, deve ser aceite como valor final se não for superior a +2 % para o binário máximo global e a +4 % nos outros pontos de medição com uma tolerância de ±2 % para velocidades de rotação a partir dos valores medidos em conformidade com o ponto 4.2.2.2.

Se os valores do binário máximo declarados pelo fabricante do componente excederem os limites acima definidos, utilizam-se como valores finais os valores reais medidos.

Se os valores do binário máximo da UEE declarados pelo fabricante do componente em conformidade com o ponto 4.2.2.1 forem inferiores aos valores medidos em conformidade com o ponto 4.2.2.2, os valores declarados pelo fabricante do componente devem ser utilizados como valores finais.

O binário mínimo da UEE, tal como declarado pelo fabricante do componente em conformidade com o ponto 4.2.2.1, deve ser aceite como valor final se não for inferior a -2 % para o binário mínimo global e a -4 % nos outros pontos de medição com uma tolerância de ±2 % para velocidades de rotação a partir dos valores medidos em conformidade com o ponto 4.2.2.3.

Se os valores do binário mínimo declarados pelo fabricante do componente excederem os limites acima definidos, utilizam-se como valores finais os valores reais medidos.

Se os valores do binário mínimo da UEE declarados pelo fabricante do componente em conformidade com o ponto 4.2.2.1 forem superiores aos valores medidos em conformidade com o ponto 4.2.2.3, os valores declarados pelo fabricante do componente devem ser utilizados como valores finais.

O ensaio mede as perdas de resistência na UEE, ou seja, a energia mecânica e/ou elétrica necessária para fazer girar o sistema a uma determinada velocidade por fontes de energia externas.

A UEE deve ser condicionada (isto é, sem operar o sistema) a uma temperatura ambiente de 25 ±10 °C durante, pelo menos, duas horas. Se este ensaio for realizado diretamente após qualquer outro ensaio executado em conformidade com o presente anexo, o condicionamento durante, pelo menos, duas horas pode ser omitido ou reduzido, desde que a UEE permaneça dentro da câmara de ensaio cuja temperatura ambiente seja mantida a 25 ±10 °C.

Imediatamente antes de se iniciar o ensaio, a UEE pode, a título facultativo, funcionar no banco de ensaios durante três minutos, atingindo uma potência igual a 80 % da potência máxima à velocidade recomendada pelo fabricante do componente.

O ensaio efetivo deve ser realizado de acordo com uma das seguintes opções:

— Opção A: liga-se o veio de saída da UEE a uma máquina de carga (ou seja, dinamómetro) e a máquina de carga (ou seja, dinamómetro) deve acionar a UEE à velocidade de rotação visada. A alimentação elétrica do inversor (ou conversor CC/CC, se aplicável) ou os cabos de fase CA entre a máquina elétrica e o inversor podem desativados ou desligados.

— Opção B: O veio de saída da UEE não deve ser ligado a uma máquina de carga (ou seja, dinamómetro) e a UEE deve funcionar à velocidade de rotação visada com a energia elétrica fornecida ao inversor (ou conversor CC/CC, se aplicável).

— Opção C: liga-se o veio de saída da UEE a uma máquina de carga (ou seja, dinamómetro) e a UEE deve funcionar à velocidade de rotação visada com máquina de carga (isto é, dinamómetro) ou com energia elétrica fornecida ao inversor (ou conversor CC/CC, se aplicável) ou com uma combinação de ambas.

O ensaio deve ser realizado, pelo menos, às mesmas velocidades de rotação selecionadas no ponto 4.2.2.2, podendo ser acrescentados mais pontos de funcionamento a outras velocidades de rotação. Todos os pontos de funcionamento devem ser mantidos durante um tempo de funcionamento de pelo menos 10 segundos, durante o qual a velocidade real de rotação da UEE deve situar-se a ±2 % do ponto de regulação para a velocidade de rotação.

Os valores seguintes devem ser registados como valor médio nos últimos 5 segundos da medição, dependendo da opção de ensaio escolhida:

— Para as opções B e C *supra*: a potência elétrica para o inversor (ou conversor CC/CC, se aplicável).

— Para as opções A e C *supra*: o binário da máquina de carga (ou seja, dinamómetro) aplicado ao(s) veio(s) de saída da UEE.

— Para todas as opções: a velocidade de rotação da UEE.

Se a UEE for um IEPC com caixa de velocidades múltiplas, o ensaio deve ser realizado para a velocidade com a relação de transmissão mais próxima de 1. Se as relações de transmissão de duas velocidades estiverem à mesma distância de uma relação de transmissão de 1, o ensaio deve ser efetuado apenas para a velocidade com a mais elevada das duas relações de transmissão.

Além disso, o ensaio pode também ser realizado para todas as outras velocidades de marcha avante do IEPC, de modo a determinar um conjunto de dados específico para cada velocidade de marcha avante do IEPC.

O ensaio mede o binário máximo contínuo de 30 minutos que a UEE pode atingir, em média, durante 1 800 segundos.

Para um IEPC com caixa de velocidades múltiplas, o ensaio deve ser efetuado apenas para a velocidade com a relação de transmissão mais próxima de 1. Se as relações de transmissão de duas velocidades estiverem à mesma distância de uma relação de transmissão de 1, o ensaio deve ser efetuado apenas para a velocidade com a mais elevada das duas relações de transmissão.

O fabricante do componente deve declarar os valores para o binário máximo contínuo de 30 minutos da UEE, bem como a velocidade de rotação correspondente antes do ensaio. A velocidade de rotação deve situar-se numa gama em que a potência mecânica seja superior a 90 % da potência máxima global determinada a partir dos dados do limite máximo de binário registados em conformidade com o ponto 4.2.2 para o respetivo nível de tensão. Esta declaração deve ser feita separadamente para cada um dos dois níveis de tensão Vmin,Test e Vmax,Test.

A UEE deve ser condicionada (isto é, sem operar o sistema) a uma temperatura ambiente de 25 ±10 °C durante, pelo menos, quatro horas. Se este ensaio for realizado diretamente após qualquer outro ensaio executado em conformidade com o presente anexo, o condicionamento durante, pelo menos, quatro horas pode ser omitido ou reduzido, desde que a UEE permaneça dentro da câmara de ensaio cuja temperatura ambiente seja mantida a 25 ±10 °C.

A UEE deve funcionar no ponto de regulação do binário e da velocidade que corresponde ao binário máximo contínuo de 30 minutos declarado pelo fabricante do componente em conformidade com o ponto 4.2.4.1 durante um período total de 1 800 segundos.

O binário de saída e a velocidade de rotação da UEE, bem como a potência elétrica de ou para o inversor (ou conversor CC/CC, se aplicável) devem ser medidos durante este período de 1 800 segundos. O valor da potência mecânica medida ao longo do tempo deve situar-se na gama de ±5 % do valor da potência mecânica declarado pelo fabricante do componente em conformidade com o ponto 4.2.4.1; a velocidade de rotação deve situar-se a ±2 % do valor declarado pelo fabricante do componente em conformidade com o ponto 4.2.4.1. O binário máximo contínuo de 30 minutos é a média do binário de saída durante o período de medição de 1 800 segundos. A velocidade de rotação correspondente é a média da velocidade de rotação durante o período de medição de 1 800 segundos.

Os valores declarados pelo fabricante do componente em conformidade com o ponto 4.2.4.1 são aceites como valores finais se não divergirem dos valores médios determinados nos termos do ponto 4.2.4.2. em mais de +4 % para o binário, com uma tolerância de ±2 % para a velocidade de rotação.

Se os valores declarados pelo fabricante do componente excederem os limites acima definidos, repetem-se os requisitos referidos nos pontos 4.2.4.1 a 4.2.4.3 com diferentes valores para o binário máximo contínuo de 30 minutos e/ou a velocidade de rotação correspondente.

Se o valor do binário declarado pelo fabricante do componente em conformidade com o ponto 4.2.4.1 for inferior ao valor médio do binário determinado em conformidade com o ponto 4.2.4.2, com uma tolerância de ±2 % para a velocidade de rotação, utilizam-se como valores finais os valores declarados pelo fabricante do componente.

Além disso, calcula-se a média da potência elétrica real medida de ou para o inversor (ou conversor CC/CC, se aplicável) durante o período de medição de 1 800 segundos. Calcula-se também a potência média contínua de 30 minutos a partir dos valores finais do binário máximo contínuo de 30 minutos e da velocidade de rotação média correspondente.

O ensaio mede a duração da capacidade da UEE de fornecer o binário máximo de saída para obter as características de sobrecarga do sistema.

Para um IEPC com caixa de velocidades múltiplas, o ensaio deve ser efetuado apenas para a velocidade com a relação de transmissão mais próxima de 1. Se as relações de transmissão de duas velocidades estiverem à mesma distância de uma relação de transmissão de 1, o ensaio deve ser efetuado apenas para a velocidade com a mais elevada das duas relações de transmissão.

O fabricante do componente deve declarar o valor do binário máximo de saída da UEE à velocidade de rotação específica escolhida para o ensaio, bem como a velocidade de rotação correspondente antes do ensaio. A velocidade de rotação correspondente deve ser o mesmo ponto de regulação da velocidade utilizado para a medição efetuada em conformidade com o ponto 4.2.4.2 para o respetivo nível de tensão. O valor declarado para o binário máximo de saída da UEE deve ser igual ou superior ao valor do binário máximo contínuo de 30 minutos determinado em conformidade com o ponto 4.2.4.3 para o respetivo nível de tensão.

Além disso, o fabricante do componente deve declarar um período de tempo t0_maxP durante o qual é possível manter constantemente o binário máximo de saída da UEE a partir das condições definidas no ponto 4.2.5.2. Esta declaração deve ser feita separadamente para cada um dos dois níveis de tensão Vmin,Test e Vmax,Test.

A UEE deve ser condicionada (isto é, sem operar o sistema) a uma temperatura ambiente de 25 °C ± 10 °C durante, pelo menos, duas horas. Se este ensaio for realizado diretamente após qualquer outro ensaio executado em conformidade com o presente anexo, o condicionamento durante, pelo menos, duas horas pode ser omitido ou reduzido, desde que a UEE permaneça dentro da câmara de ensaio cuja temperatura ambiente seja mantida a 25 ±10 °C.

Imediatamente antes do início do ensaio, a UEE deve funcionar no banco de ensaio durante 30 minutos, atingindo 50 % do binário máximo contínuo de 30 minutos no respetivo ponto de regulação da velocidade, determinado em conformidade com o ponto 4.2.4.3.

Em seguida, a UEE deve funcionar no ponto de regulação do binário e da velocidade que corresponde ao binário máximo de saída declarado pelo fabricante do componente em conformidade com o ponto 4.2.5.1.

O binário de saída e a velocidade de rotação da UEE, bem como a tensão de entrada CC para o inversor (ou conversor CC/CC, se aplicável) e a potência elétrica de ou para o inversor (ou conversor CC/CC, se aplicável) devem ser medidos durante um período de t0_maxP declarado pelo fabricante do componente em conformidade com o ponto 4.2.5.1.

Os valores registados para o binário e a velocidade ao longo do tempo, medidos em conformidade com o ponto 4.2.5.2, são aceites se não divergirem dos valores declarados pelo fabricante do componente em conformidade com o ponto 4.2.5.1 durante todo o período de t0_maxP em mais de ±2 % para o binário e ±2 % para a velocidade de rotação.

Se os valores declarados pelo fabricante do componente estiverem fora das tolerâncias definidas no primeiro parágrafo do presente ponto, os procedimentos previstos nos pontos 4.2.5.1, 4.2.5.2 e no presente ponto devem ser repetidos com diferentes valores para o binário máximo de saída da UEE e/ou a duração t0_maxP.

A média dos valores reais medidos durante o período de t0_maxP, calculada para os diferentes sinais da velocidade de rotação, do binário e da tensão de entrada de CC para o inversor (ou conversor CC/CC, se aplicável), deve ser utilizada como valores finais para a caracterização do ponto de sobrecarga. Além disso, calcula-se a média da potência elétrica real medida de ou para o inversor (ou conversor CC/CC, se aplicável) durante o período de t0_maxP.

O ensaio EPMC mede a potência elétrica de ou para o inversor (ou conversor CC/CC, se aplicável) para diferentes pontos de funcionamento da UEE.

A UEE deve ser condicionada (isto é, sem operar o sistema) a uma temperatura ambiente de 25 ±10 °C durante, pelo menos, duas horas. Se este ensaio for realizado diretamente após qualquer outro ensaio executado em conformidade com o presente anexo, o condicionamento durante, pelo menos, duas horas pode ser omitido ou reduzido, desde que a UEE permaneça dentro da câmara de ensaio cuja temperatura ambiente seja mantida a 25 ±10 °C.

Para IEPC com caixa de velocidades múltiplas, os pontos de regulação da velocidade de rotação e do binário que devem ser medidos durante o ensaio efetivo devem ser determinados para cada velocidade de marcha avante, em conformidade com os pontos 4.2.6.2.1, 4.2.6.2.2 e 4.2.6.2.3.

Os pontos de regulação de um sistema autónomo de máquina elétrica ou de um IEPC sem possibilidade de mudança de velocidades devem ser definidos em conformidade com as seguintes disposições:

(a) Como pontos de regulação para a velocidade de rotação da UEE, utilizam-se os mesmos pontos de regulação utilizados para a medição efetuada nos termos do ponto 4.2.2.2 para o respetivo nível de tensão.

(b) Além dos pontos de regulação definidos na alínea a) *supra*, utiliza-se o ponto de regulação da velocidade para a verificação do binário máximo contínuo de 30 minutos, efetuada em conformidade com o ponto 4.2.4.2, para o respetivo nível de tensão.

(c) Podem ser definidos outros pontos de regulação da velocidade além dos previstos nas alíneas a) e b) *supra*.

No caso de um IEPC com caixa de velocidades múltiplas em que os limites de binário foram determinados apenas para uma única velocidade em conformidade com o ponto 4.2.2, alíneas a) e b), deve ser definido um conjunto de dados separado relativo aos pontos de regulação para a velocidade de rotação da UEE para cada velocidade de marcha avante, com base nas seguintes disposições:

(d) Os pontos de regulação da velocidade em rotação para a velocidade engrenável com a relação de transmissão mais próxima de 1 (nos casos em que as relações de transmissão de duas velocidades têm a mesma distância em relação a uma relação de transmissão de 1, o ensaio deve ser realizado apenas para a velocidade com a mais elevada das duas relações de transmissão), determinados em conformidade com as alíneas a) a c), nk,gear_iCT1, devem ser utilizados como base para o passo seguinte na alínea e).

(e) Estes pontos de regulação da velocidade de rotação devem ser convertidos nos respetivos pontos de regulação para todas as outras relações de transmissão através da seguinte equação:

| nk,gear | = | ponto de regulação k da velocidade de rotação para uma relação de transmissão específica (em que k = 1, 2, 3,..., número máximo de pontos de regulação da velocidade de rotação) (em que *gear* = 1,..., número da velocidade mais elevada) |
| --- | --- | --- |

| nk,gear_iCT1 | = | ponto de regulação k da velocidade de rotação para a relação de transmissão mais próxima de 1, em conformidade com a alínea d) (em que k = 1, 2, 3,..., número máximo de pontos de regulação da velocidade de rotação) |
| --- | --- | --- |

| igear | = | relação de transmissão de uma determinada velocidade [-] (em que *gear* = 1,..., número da velocidade mais elevada) |
| --- | --- | --- |

| igear_iCT1 | = | relação de transmissão da velocidade com a relação de transmissão mais próxima de 1 em conformidade com a alínea d) [-] |
| --- | --- | --- |

No caso de um IEPC com caixa de velocidades múltiplas em que os limites de binário foram determinados para cada velocidade de marcha avante em conformidade com o ponto 4.2.2, alínea c), deve ser definido um conjunto de dados separado relativo aos pontos de regulação para a velocidade de rotação da UEE para cada velocidade de marcha avante, com base nas seguintes disposições:

f) Como pontos de regulação para a velocidade de rotação da UEE, utilizam-se os mesmos pontos de regulação utilizados para a medição efetuada nos termos do ponto 4.2.2.2 para o respetivo nível de tensão e a respetiva velocidade de marcha avante;

g) Além dos pontos de regulação definidos na alínea f) do presente ponto, utiliza-se o ponto de regulação da velocidade para a verificação do binário máximo contínuo de 30 minutos, efetuada em conformidade com o ponto 4.2.4.2, para o respetivo nível de tensão. Esse ponto de regulação para a velocidade de rotação é convertido no respetivo ponto de regulação para uma velocidade de marcha avante específica através da equação definida na alínea e) do presente ponto.

h) Podem ser definidos outros pontos de regulação da velocidade além dos previstos nas alíneas f) e g).

Os pontos de regulação de um sistema autónomo de máquina elétrica ou de um IEPC sem possibilidade de mudança de velocidades devem ser definidos em conformidade com as seguintes disposições:

(a) Devem ser estabelecidos, para a medição, pelo menos 10 pontos de regulação do binário da UEE, situados tanto no lado do binário positivo (ou seja, de condução) como do negativo (isto é, de travagem). Os pontos de regulação do binário mais baixo e mais alto são definidos com base nos limites mínimo e máximo do binário determinados em conformidade com o ponto 4.2.2.4 para o respetivo nível de tensão, em que o ponto de regulação do binário mais baixo é o binário mínimo global, Tmin_overall, e o ponto de regulação do binário mais elevado é o binário máximo global, Tmax_overall, determinado a partir destes valores.

(b) Os restantes 8 ou mais pontos de regulação diferentes do binário devem estar situados entre o ponto de regulação do binário mais baixo e o mais elevado. O intervalo entre dois pontos de regulação do binário adjacentes não deve ser superior a 22.5 % do binário máximo global da UEE, determinado em conformidade com o ponto 4.2.2.4 para o respetivo nível de tensão.

(c) O valor-limite para o binário positivo a uma determinada velocidade de rotação é o limite máximo de binário neste ponto de regulação específico da velocidade de rotação, determinado em conformidade com o ponto 4.2.2.4 para o respetivo nível de tensão, menos 5 % de Tmax_overall. Todos os pontos de regulação do binário num determinado ponto de regulação da velocidade de rotação localizados acima do valor-limite para o binário positivo nesta velocidade de rotação específica devem ser substituídos por um ponto de regulação único do binário, localizado no limite máximo de binário neste ponto de regulação específico da velocidade de rotação.

(d) O valor-limite para o binário negativo a uma determinada velocidade de rotação é o limite mínimo de binário neste ponto de regulação específico da velocidade de rotação, determinado em conformidade com o ponto 4.2.2.4 para o respetivo nível de tensão, menos 5 % de Tmin_overall. Todos os pontos de regulação do binário num determinado ponto de regulação da velocidade de rotação localizados abaixo do valor-limite para o binário negativo nesta velocidade de rotação específica devem ser substituídos por um ponto de regulação único do binário, localizado no limite mínimo de binário neste ponto de regulação específico da velocidade de rotação.

(e) As limitações de binário mínimo e máximo para um determinado ponto de regulação da velocidade de rotação devem ser determinadas com base nos dados gerados em conformidade com o ponto 4.2.2.4 para o respetivo nível de tensão, utilizando a interpolação linear.

No caso de um IEPC com caixa de velocidades múltiplas em que os limites de binário foram determinados apenas para uma única velocidade em conformidade com o ponto 4.2.2, alínea a), deve ser definido um conjunto de dados separado relativo aos pontos de regulação para o binário da UEE para cada velocidade de marcha avante, com base nas seguintes disposições:

(f) Os pontos de regulação do binário para a velocidade com a relação de transmissão mais próxima de 1 (nos casos em que as relações de transmissão de duas velocidades têm a mesma distância em relação a uma relação de transmissão de 1, o ensaio deve ser realizado apenas para a velocidade com a mais elevada das duas relações de transmissão), determinados em conformidade com as alíneas a) a e), Tj,gear_iCT1, devem ser utilizados como base para o passo seguinte nas alíneas g) a h).

(g) Estes pontos de regulação do binário devem ser convertidos nos respetivos pontos de regulação para todas as outras velocidades através da seguinte equação:

| Tj,gear | = | ponto de regulação j do binário para uma velocidade específica (em que k = 1, 2, 3,..., número máximo de pontos de regulação do binário) (em que *gear* = 1,..., número da velocidade mais elevada) |
| --- | --- | --- |

| Tj,gear_iCT1 | = | ponto de regulação j do binário para a velocidade com a relação de transmissão mais próxima de 1 em conformidade com a alínea f) (em que k = 1, 2, 3,..., número máximo de pontos de regulação do binário) |
| --- | --- | --- |

| igear | = | relação de transmissão de uma determinada velocidade [-] (em que *gear* = 1,..., número da velocidade mais elevada) |
| --- | --- | --- |

| igear_iCT1 | = | relação de transmissão da velocidade com a relação de transmissão mais próxima de 1 em conformidade com a alínea f) [-] |
| --- | --- | --- |

(h) Não é necessário medir todos os pontos de regulação do binário Tj,gear que tenham um valor absoluto superior a 10 kNm durante o ensaio efetivo realizado em conformidade com o ponto 4.2.6.4.

No caso de um IEPC com caixa de velocidades múltiplas em que os limites de binário foram determinados para cada velocidade de marcha avante em conformidade com o ponto 4.2.2, alínea c), deve ser definido um conjunto de dados separado relativo aos pontos de regulação para o binário da UEE para cada velocidade de marcha avante, com base nas seguintes disposições:

i) Devem ser definidos pelo menos 10 pontos de regulação para o binário da UEE para a medição de cada velocidade de marcha avante, situados tanto do lado do binário positivo (ou seja, de condução) como do negativo (ou seja, de travagem), aplicando as disposições definidas nas alíneas a) a e) do presente ponto para a velocidade específica;

j) Não é necessário medir todos os pontos de regulação do binário resultantes que tenham um valor absoluto superior a 10 kNm durante o ensaio efetivo para a velocidade específica realizado em conformidade com o ponto 4.2.6.4.

Para cada ponto de regulação da velocidade de rotação definido em conformidade com o ponto 4.2.6.2.1, aplicam-se os seguintes requisitos:

a) Se o número de pontos de regulação do binário originais definidos em conformidade com o ponto 4.2.6.2.2 situados no lado positivo (ou seja, de condução) com um valor de binário absoluto inferior ou igual a 10 kNm for 1, devem ser acrescentados dois pontos de regulação do binário adicionais em conformidade com as seguintes disposições:

i) Se o ponto de regulação do binário original se situar acima de 6,66 kNm, devem ser definidos dois novos pontos de regulação do binário adicionais equidistantes entre o ponto de regulação do binário original e 0 kNm.

ii) Se o ponto de regulação do binário original se situar abaixo de 6,66 kNm:

— deve ser definido um novo ponto de regulação do binário adicional em 9,8 kNm.

— se o ponto de regulação do binário original se situar abaixo de 3,33 kNm, deve ser definido um novo ponto de regulação do binário adicional equidistante entre o ponto de regulação do binário original e 9,8 kNm.

— se o ponto de regulação do binário original se situar acima de 3,33 kNm ou neste valor, deve ser definido um novo ponto de regulação do binário adicional equidistante entre o ponto de regulação do binário original e 0 kNm.

b) Se o número de pontos de regulação do binário originais definidos em conformidade com o ponto 4.2.6.2.2 situados no lado positivo (ou seja, de condução) com um valor de binário absoluto inferior ou igual a 10 kNm for 2, aplicam-se as seguintes disposições:

i) Se não existir um ponto de regulação do binário original situado acima de 6,66 kNm, deve ser definido um novo ponto de regulação do binário adicional em 9,8 kNm.

ii) Se existir um ponto de regulação do binário original situado acima de 6,66 kNm e também existir um ponto de regulação do binário original situado abaixo de 3,33 kNm, deve ser definido um novo ponto de regulação do binário adicional equidistante entre os pontos de regulação do binário originais positivos mais baixo e mais alto (ou seja, de condução).

iii) Se existir um ponto de regulação do binário original situado acima de 6,66 kNm e também existir um ponto de regulação do binário original situado acima de 3,33 kNm ou neste valor, deve ser definido um novo ponto de regulação do binário adicional equidistante entre o ponto de regulação do binário positivo original mais baixo (ou seja, de condução) e 0 kNm.

c) Se o número de pontos de regulação do binário originais definidos em conformidade com o ponto 4.2.6.2.2 situados no lado negativo (ou seja, de travagem) com um valor de binário absoluto inferior ou igual a 10 kNm for 1, devem ser acrescentados dois pontos de regulação do binário adicionais em conformidade com as seguintes disposições:

i) Se o ponto de regulação do binário original se situar abaixo de 6,66 kNm, devem ser definidos dois novos pontos de regulação do binário adicionais equidistantes entre o ponto de regulação do binário original e 0 kNm.

ii) Se o ponto de regulação do binário original se situar abaixo de 6,66 kNm:

— deve ser definido um novo ponto de regulação do binário adicional em 9,8 kNm.

— se o ponto de regulação do binário original se situar acima de 3,33 kNm, deve ser definido um novo ponto de regulação do binário adicional equidistante entre o ponto de regulação do binário original e 9,8 kNm.

— se o ponto de regulação do binário original se situar abaixo de 3,33 kNm ou neste valor, deve ser definido um novo ponto de regulação do binário adicional equidistante entre o ponto de regulação do binário original e 0 kNm.

d) Se o número de pontos de regulação do binário originais definidos em conformidade com o ponto 4.2.6.2.2 situados no lado negativo (ou seja, de travagem) com um valor de binário absoluto inferior ou igual a 10 kNm for 2, aplicam-se as seguintes disposições:

i) Se não existir um ponto de regulação do binário original situado abaixo de 6,66 kNm, deve ser definido um novo ponto de regulação do binário adicional em 9,8 kNm.

ii) Se existir um ponto de regulação do binário original situado abaixo de 6,66 kNm e também existir um ponto de regulação do binário original situado acima de 3,33 kNm, deve ser definido um novo ponto de regulação do binário adicional equidistante entre os pontos de regulação do binário originais negativos (ou seja, de travagem) mais alto e mais baixo.

iii) Se existir um ponto de regulação do binário original situado abaixo de 6,66 kNm e também existir um ponto de regulação do binário original situado abaixo de 3,33 kNm ou neste valor, deve ser definido um novo ponto de regulação do binário adicional equidistante entre o ponto de regulação do binário original negativo (ou seja, de travagem) mais alto e 0 kNm.

Nos pontos de funcionamento especificados em conformidade com o 4.2.6.2, mede-se a potência elétrica de ou para o inversor (ou conversor CC/CC, se aplicável) e a velocidade e o binário de saída da UEE.

A sequência de ensaio consiste em pontos de regulação em estado estacionário com velocidade de rotação e binário definidos em cada ponto de regulação, em conformidade com o 4.2.6.2.

Em caso de interrupção imprevista, a sequência de ensaio pode ser prosseguida de acordo com as seguintes disposições:

— A UEE mantém-se dentro da câmara de ensaio, cuja temperatura ambiente deve ser 25 ±10 °C;

— Antes de se retomar o ensaio, a UEE deve funcionar no banco de ensaio para aquecer, de acordo com as recomendações do fabricante do componente.

— Após o aquecimento, a sequência de ensaio deve prosseguir no ponto de regulação da velocidade de rotação que se encontra logo abaixo do ponto de regulação da velocidade de rotação no qual ocorreu a interrupção.

— No ponto de regulação da velocidade de rotação imediatamente abaixo, deve seguir-se a sequência de ensaio descrita nas alíneas a) a m) *infra*, mas apenas para fins de pré-condicionamento sem registar quaisquer dados de medição.

— O registo dos dados de medição deve ser efetuado a partir do primeiro ponto de funcionamento no ponto de regulação da velocidade de rotação em que ocorreu a interrupção.

No caso de um IEPC, são aplicáveis os seguintes requisitos:

— A sequência de ensaio deve ser executada para cada velocidade individual, começando sequencialmente a partir da velocidade com a relação de transmissão mais elevada e prosseguindo com as velocidades por ordem decrescente da relação de transmissão.

— Todos os pontos de regulação de um conjunto de dados de uma velocidade específica, determinados em conformidade com o ponto 4.2.6.2, devem ser completados antes de a medição ser prosseguida numa velocidade diferente.

— É permitido interromper o ensaio depois de concluída a medição para cada velocidade específica.

— Podem ser utilizados medidores de binário diferentes.

Imediatamente antes de se iniciar o ensaio no primeiro ponto de regulação, a UEE deve funcionar no banco de ensaio para aquecer, em conformidade com as recomendações do fabricante do componente. O primeiro ponto de regulação da velocidade de rotação a testar no ensaio EPMC para a relação de transmissão real medida é o ponto de regulação da velocidade de rotação mais baixo.

Os restantes pontos de regulação para a relação de transmissão real medida devem ser aplicados pela seguinte ordem:

(a) O primeiro ponto de funcionamento num determinado ponto de regulação da velocidade de rotação é definido no binário mais elevado a essa velocidade específica.

(b) O ponto de funcionamento seguinte deve ser regulado à mesma velocidade e no ponto de regulação do binário positivo mais baixo (ou seja, de condução).

(c) O ponto de funcionamento seguinte deve ser regulado à mesma velocidade e no segundo ponto de regulação do binário positivo mais elevado (ou seja, de condução).

(d) O ponto de funcionamento seguinte deve ser regulado à mesma velocidade e no segundo ponto de regulação do binário positivo mais baixo (ou seja, de condução).

(e) Esta ordem de mudança de ponto de regulação do binário remanescente mais elevado para o remanescente mais baixo deve ser prosseguida até que sejam medidos todos os pontos de regulação do binário positivo (ou seja, de condução) num determinado ponto de regulação da velocidade de rotação.

(f) Antes de prosseguir com a etapa g), a UEE pode ser arrefecida em conformidade com as recomendações do fabricante do componente, mantendo-se a funcionar num determinado ponto de regulação definido pelo fabricante do componente.

(g) Em seguida, procede-se à medição dos pontos de regulação do binário negativo (ou seja, de travagem) no mesmo ponto de regulação da velocidade de rotação, começando pelo binário mais baixo a essa velocidade específica.

(h) O ponto de funcionamento seguinte deve ser regulado à mesma velocidade e no ponto de regulação do binário negativo mais elevado (ou seja, de travagem).

(i) O ponto de funcionamento seguinte deve ser regulado à mesma velocidade e no segundo ponto de regulação do binário negativo mais baixo (ou seja, de travagem).

(j) O ponto de funcionamento seguinte deve ser regulado à mesma velocidade e no segundo ponto de regulação do binário negativo mais elevado (ou seja, de travagem).

(k) Esta ordem de mudança de ponto de regulação do binário remanescente mais baixo para o remanescente mais elevado deve ser prosseguida até que sejam medidos todos os pontos de regulação do binário negativo (ou seja, de travagem) num determinado ponto de regulação da velocidade de rotação.

(l) Antes de se prosseguir com a etapa m), a UEE pode ser arrefecida em conformidade com as recomendações do fabricante do componente, mantendo-se a funcionar num determinado ponto de regulação definido pelo fabricante do componente.

(m) O ensaio deve continuar no ponto de regulação da velocidade de rotação imediatamente superior, repetindo as etapas a) a m) da sequência de ensaio acima definida, até estarem concluídos todos os pontos de regulação da velocidade de rotação para a relação de transmissão real medida.

Todos os pontos de funcionamento devem ser mantidos durante um tempo de funcionamento mínimo de 5 segundos. Durante este tempo de funcionamento, a velocidade de rotação da UEE deve ser mantida no ponto de regulação da velocidade de rotação com uma tolerância de ±1 % ou 20 rpm, consoante o que for maior. Além disso, durante esse tempo de funcionamento, exceto para os pontos de regulação do binário mais alto e mais baixo em cada ponto de regulação da velocidade de rotação, o binário médio deve ser mantido no ponto de regulação do binário com uma tolerância de ±1 % do valor do ponto de regulação do binário ou ±5 Nm (±2 % do valor do ponto de regulação do binário ou ±20 Nm no caso de a UEE ser um IEPC com uma caixa de velocidades e/ou um diferencial incluído), consoante o que for maior.

A potência elétrica de ou para o inversor (ou conversor CC/CC, se aplicável), a velocidade de rotação e o binário de saída da UEE devem ser registados como valor médio dos últimos dois segundos do tempo de funcionamento.

Todas as etapas de pós-tratamento definidas nos pontos 4.3.2 a 4.3.6 devem ser executadas separadamente para os conjuntos de dados medidos para os dois níveis de tensão diferentes, em conformidade com o ponto 4.1.3.

Os dados relativos aos limites de binário máximo e mínimo determinados em conformidade com o ponto 4.2.2.4 devem ser alargados por extrapolação linear (utilizando os dois pontos mais próximos) à velocidade de rotação zero e à velocidade máxima de funcionamento da UEE declarada pelo fabricante do componente, caso os dados de medição registados não abranjam estas gamas.

No caso de um IEPC com caixa de velocidades múltiplas em que os limites de binário foram determinados para cada velocidade de marcha avante em conformidade com o ponto 4.2.2, alínea c), a etapa de manipulação deve ser executada separadamente para cada velocidade de marcha avante.

Os dados relativos à curva de resistência, determinados em conformidade com o ponto 4.2.3, devem ser alterados em conformidade com as seguintes disposições, tendo em conta que o binário resistente deve ter um sinal negativo em conformidade com os sinais convencionados estabelecidos no ponto 4.1.9:

(1) Se a alimentação elétrica do inversor (ou conversor CC/CC, se aplicável) tiver sido desativada ou desligada, os respetivos valores de potência elétrica para o inversor (ou conversor CC/CC, se aplicável) devem ser regulados para 0.

(2) Se o veio de saída da UEE não tiver sido ligado à máquina de carga (ou seja, dinamómetro), os respetivos valores do binário devem ser regulados para 0.

(3) Os dados alterados em conformidade com os subpontos 1 e 2 *supra* devem ser alargados por extrapolação linear à velocidade máxima de funcionamento da UEE declarada pelo fabricante do componente, se os dados de medição registados não abrangerem essas gamas.

(4) Os valores da potência elétrica para o inversor (ou conversor CC/CC, se aplicável) modificados em conformidade com os subpontos 1 a 3 *supra* devem ser vistos como uma potência de perda mecânica virtual. Estes valores da potência de perda mecânica virtual devem ser convertidos em binário resistente virtual com a respetiva velocidade de rotação do veio de saída da UEE.

(5) Em cada ponto de regulação da velocidade de rotação do veio de saída da UEE indicado nos dados alterados em conformidade com os subpontos 1 a 3, o valor do binário resistente virtual determinado em conformidade com o subponto 4 *supra* deve ser adicionado ao binário real da máquina de carga (ou seja, dinamómetro) para definir o binário resistente total da UEE em função da velocidade de rotação.

(6) Os valores do binário resistente total da UEE no ponto de regulação da velocidade de rotação mais baixo, determinados a partir dos dados modificados em conformidade com o subponto 5 *supra*, devem ser copiados para uma nova entrada à velocidade de rotação de 0 rpm e acrescentados aos dados alterados nos termos do subponto 5 *supra*.

Os dados relativos ao EPMC determinados de acordo com o disposto no ponto 4.2.6.4 são alargados em conformidade com as disposições seguintes para cada velocidade de marcha avante medida, e também para cada um dos dois níveis de tensão Vmin,Test e Vmax,Test, separadamente:

(1) Os valores de todos os pares de dados para o binário de saída e a potência do inversor elétrico, determinados no ponto de regulação da velocidade de rotação mais baixo, devem ser copiados para uma nova entrada à velocidade de rotação zero.

(2) Os valores de todos os pares de dados para o binário de saída e a potência do inversor elétrico, determinados no ponto de regulação mais elevado da velocidade de rotação, devem ser copiados para uma nova entrada no ponto de regulação mais elevado da velocidade de rotação vezes 1.05.

(3) Se, num ponto de regulação da velocidade de rotação específico, incluindo os dados recentemente introduzidos em conformidade com os subpontos 1 e 2 do presente ponto, um ponto de regulação do binário determinado em conformidade com o ponto 4.2.6.2.2, alíneas a) a g) e i), tiver sido omitido para a medição real em conformidade com o ponto 4.2.6.2.2, alínea h) ou j), calcula-se um novo ponto de dados que represente o ponto omitido com base nas seguintes disposições:

a) Velocidade de rotação: utiliza-se o valor do ponto de regulação omitido para a velocidade de rotação;

b) Binário: utiliza-se o valor do ponto de regulação omitido para o binário;

c) Potência do inversor: calcula-se um novo valor por extrapolação linear de acordo com as disposições subsequentes do presente subponto. Os parâmetros da curva de regressão linear segundo o método dos mínimos quadrados (ou seja, declive e ordenada na origem) de um ponto omitido específico devem ser determinados com base nos três pontos efetivamente medidos (ou seja, pares de dados para o binário e a potência do inversor) localizados mais próximo do valor do binário da alínea b) para o ponto de regulação da velocidade de rotação correspondente. O valor extrapolado da potência do inversor deve ser determinado tomando como ponto de partida a potência do inversor do ponto efetivamente medido localizado mais próximo do valor do binário da alínea b) e aplicando apenas o declive da curva específica de regressão linear segundo o método dos mínimos quadrados;

d) Para os valores de binário positivo, os valores extrapolados da potência do inversor de que resultem valores inferiores ao medido no ponto de binário efetivamente medido localizado mais próximo do valor do binário da alínea b) devem ser regulados para a potência do inversor efetivamente medida no ponto de binário localizado mais próximo do valor do binário da alínea b);

e) Para os valores de binário negativo, os valores extrapolados da potência do inversor de que resultem valores superiores ao medido no ponto de binário efetivamente medido localizado mais próximo do valor do binário da alínea b) devem ser regulados para a potência do inversor efetivamente medida no ponto de binário localizado mais próximo do valor do binário da alínea b);

f) Sem prejuízo do disposto nas alíneas d) e e), os valores extrapolados da potência do inversor que resultem numa eficiência do IEPC total (ou seja, determinada com base na potência elétrica do inversor e na potência mecânica no veio de saída do componente) superior à resultante das duas eficiências indicadas na subalínea i) ou na subalínea ii), consoante o caso, devem ser substituídos por um novo valor de potência do inversor que reflita exatamente a eficiência:

i) a eficiência resultante para este ponto de funcionamento específico quando são aplicadas as disposições para a determinação dos valores normalizados em conformidade com o apêndice 9,

ii) ou a eficiência do ponto de binário efetivamente medido localizado mais próximo do valor do binário da alínea b) menos 2 pontos percentuais (por exemplo, 90,5 %–2 % = 88,5 %).

(4) Em cada ponto de regulação da velocidade de rotação (incluindo os dados recentemente introduzidos de acordo com os subpontos 1 a 3 *supra*), calcula-se um novo ponto de dados com base nos dados do ponto de regulação do binário mais elevado, em conformidade com as seguintes regras:

(a) Velocidade de rotação: utiliza-se o mesmo valor para a velocidade de rotação

(b) Binário: utiliza-se o valor do binário multiplicado por um fator de 1,05

(c) Potência do inversor: calcula-se um novo valor de modo que a eficiência definida como a relação entre a potência mecânica e a potência do inversor se mantenha constante

(5) Em cada ponto de regulação da velocidade de rotação (incluindo os dados recentemente introduzidos de acordo com os subpontos 1 a 3 *supra*), calcula-se um novo ponto de dados com base nos dados do ponto de regulação do binário mais baixo, em conformidade com as seguintes regras:

(a) Velocidade de rotação: utiliza-se o mesmo valor para a velocidade de rotação

(b) Binário: utiliza-se o valor do binário multiplicado por um fator de 1.05

(c) Potência do inversor: calcula-se um novo valor de modo que a eficiência definida como a relação entre a potência do inversor e a potência mecânica se mantenha constante

A partir dos dados relativos às características de sobrecarga determinados em conformidade com o ponto 4.2.5.3, determina-se um valor de eficiência dividindo a potência mecânica média de saída ao longo do período de t0_maxP pela potência elétrica média de ou para o inversor (ou conversor CC/CC, se aplicável) ao longo do período de t0_maxP.

A partir dos dados determinados em conformidade com o ponto 4.2.4.3, determina-se um valor de eficiência dividindo a potência média contínua de 30 minutos pela potência elétrica média de ou para o inversor (ou conversor CC/CC, se aplicável).

A partir dos dados de medição para o binário máximo contínuo de 30 minutos determinado em conformidade com o ponto 4.2.4.2, os seguintes valores médios devem ser determinados com base nos valores com resolução temporal obtidos durante o período de medição de 1 800 segundos para cada circuito de arrefecimento com ligação a um permutador de calor externo separadamente:

— potência de arrefecimento,

— temperatura do fluido de arrefecimento à entrada do circuito de arrefecimento da UEE.

A potência de arrefecimento deve ser determinada com base na capacidade calorífica específica do fluido de arrefecimento, no caudal mássico do fluido de arrefecimento e na diferença de temperatura em relação ao permutador de calor existente no banco de ensaio do lado da UEE.

Os IHPC tipo 1 estão divididos virtualmente em dois componentes separados para manuseamento na ferramenta de simulação, nomeadamente um sistema de máquina elétrica e uma transmissão. Por conseguinte, devem ser determinados dois conjuntos de dados de componentes separados de acordo com as disposições descritas no presente ponto.

Para o ensaio de componentes dos IHPC tipo 1, aplicam-se os pontos 4.1 a 4.2 do presente anexo.

Para um IHPC tipo 1, medem-se o binário e a velocidade no veio de saída do sistema (ou seja, no lado de saída da caixa de velocidades em direção às rodas do veículo).

A definição de famílias em conformidade com o apêndice 13 não é permitida para os IHPC tipo 1. Por conseguinte, não é permitida a omissão de ensaios e todos os ensaios descritos no ponto 4.2 devem ser realizados para um IHPC tipo 1 específico. Não obstante estas disposições, o ensaio da curva de resistência em conformidade com o ponto 4.2.3 deve ser omitido para os IHPC tipo 1.

Não é permitida a geração de dados de entrada para os IHPC tipo 1 com base em valores normalizados.

O presente ponto descreve os pormenores para determinar as características de todo o IHPC tipo 1, incluindo as perdas da parte da caixa de velocidades dentro do sistema.

Os ensaios seguintes devem ser realizados em conformidade com as disposições definidas para IEPC com caixa de velocidades múltiplas nos respetivos pontos. Para todos estes ensaios, o veio de entrada do binário de propulsão no sistema deve estar desligado e rodar livremente ou ser fixado sem rotação.

Ensaio Referência ao ponto

Limites de binário máximo e mínimo 4.2.2

Binário máximo contínuo de 30 minutos 4.2.4

Características de sobrecarga 4.2.5

EPMC 4.2.6

Devido à aplicabilidade das disposições definidas para IEPC com caixa de velocidades múltiplas aos IHPC tipo 1, o EPMC deve ser medido para cada velocidade de marcha avante em conformidade com o ponto 4.2.6.2.

O presente ponto descreve os pormenores para determinar as perdas da parte da caixa de velocidades dentro do sistema.

Por conseguinte, o sistema deve ser ensaiado em conformidade com o disposto no anexo VI, ponto 3.3. Não obstante o acima disposto, são aplicáveis as seguintes disposições:

— O veio de entrada do binário de propulsão no sistema deve ser ligado e acionado por um dinamómetro, em conformidade com o disposto no anexo VI, ponto 3.3.

— A alimentação elétrica entre a fonte de CC e o(s) inversor(es) (ou conversor(es) CC/CC, se aplicável) deve ser desligada. Para que seja possível desligá-la sem que quaisquer partes do sistema estejam danificadas, o sistema pode ser modificado de modo que ímanes ou rotores fictícios sejam utilizados na parte da(s) máquina(s) elétrica(s) para a medição.

— A gama de binários definida no anexo VI, ponto 3.3.6.3, deve ser alargada de modo a abranger também valores de binário negativos, de forma que os mesmos pontos de regulação do binário do lado positivo sejam também medidos com um sinal algébrico negativo.

Para o pós-tratamento dos dados de medição dos IHPC tipo 1, são aplicáveis todas as disposições previstas no ponto 4.3, salvo indicação em contrário.

Todos os dados de medição determinados em conformidade com o ponto 4.4.1.1 devem ser tratados em conformidade com o disposto nos pontos 4.3.1 a 4.3.6. As disposições do ponto 4.3.3 devem ser omitidas, uma vez que a medição da curva de resistência em conformidade com o ponto 4.2.3 não é efetuada para os IHPC tipo 1. Caso existam disposições específicas definidas para a IEPC com caixa de velocidades múltiplas nos respetivos pontos, essas disposições específicas devem ser aplicadas.

Todos os dados de medição determinados em conformidade com o ponto 4.4.1.2 devem ser tratados em conformidade com o disposto no anexo VI, ponto 3.4. Não obstante o acima disposto, são aplicáveis as seguintes disposições:

— As disposições do anexo VI, pontos 3.4.2 a 3.4.5, devem ser aplicadas por analogia também aos valores do binário negativo.

— Não são aplicáveis as disposições previstas no anexo VI, ponto 3.4.6.

Para determinar os dados de componente do sistema da máquina elétrica virtual, aplicam-se os seguintes passos: As seguintes etapas de pós-processamento devem ser omitidas para os dois valores de eficiência determinados em conformidade com os pontos 4.3.5 e 4.3.6, uma vez que estes valores de eficiência servem apenas para avaliar a conformidade das propriedades certificadas relativas às emissões de CO2 e ao consumo de combustível.

(a) Todos os valores da velocidade e do binário dos dados de medição tratados em conformidade com o ponto 4.4.2.1 devem ser convertidos do veio de saída para o veio de entrada do IHPC tipo 1 de acordo com as equações que se seguem. Se tiver sido efetuado o mesmo ensaio para várias velocidades, a conversão deve ser efetuada separadamente para cada velocidade.

| nEM,virt | = | velocidade de rotação do sistema de máquina elétrica virtual referente ao veio de entrada do IHPC tipo 1 [1/min] |
| --- | --- | --- |

| noutput | = | velocidade de rotação medida no veio de saída do IHPC tipo 1 [1/min] |
| --- | --- | --- |

| igbx | = | relação da velocidade de rotação no veio de entrada sobre a velocidade de rotação no veio de saída do IHPC tipo 1 para uma velocidade específica engatada durante a medição [-] |
| --- | --- | --- |

| nEM,virt | = | binário do sistema de máquina elétrica virtual referente ao veio de entrada do IHPC tipo 1 [1/min] |
| --- | --- | --- |

| Toutput | = | binário medido no veio de saída do IHPC tipo 1 [Nm] |
| --- | --- | --- |

| Tloss,gbx | = | perda de binário dependente da velocidade de rotação e do binário no veio de entrada do IHPC tipo 1 [Nm]. É calculada por meio de interpolação linear bidimensional a partir dos mapas de perda da caixa de velocidades determinados em conformidade com o ponto 4.4.2.2 para a respetiva velocidade. |
| --- | --- | --- |

| Velocidade engrenada | = | velocidade específica engatada durante a medição [-] |
| --- | --- | --- |

(b) Os mapas de potência elétrica determinados para cada velocidade de marcha avante em conformidade com o ponto 4.4.2.1 e convertidos no veio de entrada em conformidade com o ponto 4.4.2.3, alínea a), devem ser utilizados como base para os cálculos que se seguem. Todos os valores da potência do inversor elétrico destes mapas de potência elétrica são convertidos nos respetivos mapas para o sistema de máquina elétrica virtual deduzindo as perdas da parte da caixa de velocidades de acordo com a seguinte equação:

Pel,virt potência do inversor elétrico do sistema da máquina elétrica virtual [W]

nEM,virt velocidade de rotação do sistema de máquina elétrica virtual referente ao veio de entrada do IHPC tipo 1, determinada em conformidade com a alínea a) do ponto 4.4.2.3 [1/min]

TEM,virt binário do sistema de máquina elétrica virtual referente ao veio de entrada do IHPC tipo 1, determinado em conformidade com a alínea a) do ponto 4.4.2.3 [Nm]

Pel,meas potência medida do inversor elétrico [W]

Tloss,gbx perda de binário dependente da velocidade de rotação e do binário no veio de entrada do IHPC tipo 1 [Nm]. É calculada por meio de interpolação linear bidimensional a partir dos mapas de perda da caixa de velocidades determinados em conformidade com o ponto 4.4.2.2 para a respetiva velocidade.

gear velocidade específica engatada durante a medição [-]

(c) Os valores do binário resistente do sistema de máquina elétrica virtual devem ser especificados nos mesmos pontos de regulação da velocidade de rotação, nEM,virt, fazendo referência ao veio de entrada do IHPC tipo 1 utilizado para a definição das curvas do binário máximo e mínimo do sistema de máquina elétrica virtual. Cada valor único do binário resistente em Nm indicado nos diferentes pontos de regulação da velocidade de rotação deve ser fixado em zero.

(d) Calcula-se a inércia de rotação do sistema de máquina elétrica virtual convertendo o(s) valor(es) de inércia da(s) máquina(s) elétrica(s) real(ais), determinados em conformidade com o apêndice 8, ponto 8, do presente anexo, no valor correspondente de inércia de rotação referente ao veio de entrada do IHPC tipo 1,

Os IHPC tipo 1 estão divididos virtualmente em dois componentes separados para manuseamento na ferramenta de simulação. Devem ser determinados dados de entrada separados para um sistema de máquina elétrica e para uma transmissão. O número de certificação indicado nos dados de entrada deve ser o mesmo para ambos os componentes, para o sistema de máquina elétrica e para a transmissão.

Os dados de entrada para o sistema de máquina elétrica virtual devem ser gerados em conformidade com as definições relativas ao sistema de máquina elétrica constantes do apêndice 15, com base nos dados finais resultantes da aplicação do disposto no ponto 4.4.2.3.

Os dados de entrada para a transmissão virtual devem ser gerados em conformidade com as definições para a transmissão constantes dos quadros 1 a 3 do anexo VI, apêndice 12, com base nos dados finais resultantes da aplicação das disposições do ponto 4.4.2.2. O valor do parâmetro «TransmissionType» no quadro 1 é definido como «IHPC Type 1».
