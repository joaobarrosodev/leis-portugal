#### 10. VHE, FCHV e VEE

As disposições que se seguem aplicam-se apenas no caso de VHE, FCHV e VEE.

A configuração do grupo motopropulsor do veículo deve ser determinada de acordo com as seguintes definições:

No caso de um VHE:

(a) «P» no caso de um VHE paralelo

(b) «S» no caso de um VHE de série

(c) «S-IEPC» no caso de um componente IEPC estar presente no veículo

(d) «IHPC Type 1», no caso de o parâmetro «IHPCType» do componente da máquina elétrica ser definido como «IHPC Type 1»

No caso de um VEE:

(a) «E» no caso de um componente de ME estar presente no veículo

(b) «E-IEPC» no caso de um componente IEPC estar presente no veículo

No caso de um FCHV:

a) «F» no caso de um componente de ME estar presente no veículo;

b) «F-IEPC» no caso de um componente IEPC estar presente no veículo

Se a configuração do grupo motopropulsor do veículo em conformidade com o ponto 10.1.1 for «P», «S», «F» ou «E», a posição da ME instalada no grupo motopropulsor do veículo deve ser determinada em conformidade com as definições constantes do quadro 14.

| Índice de posição de ME | Configuração do grupo motopropulsor nos termos do ponto 10.1.1 | Tipo de transmissão nos termos do anexo VI, apêndice 12, quadro 1 | Definição/Requisitos [(^1^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0028) | Outras explicações |
| --- | --- | --- | --- | --- |
| 1 | P | AMT, APT-S, APT-P | Ligada ao grupo motopropulsor a montante da embraiagem (no caso de AMT) ou a montante do veio de entrada do conversor de binário (no caso de APT-S ou APT-P). A ME está ligada à cambota do MCI diretamente ou através de um tipo de ligação mecânica (p. ex., correia). | Distinção de P0: As ME que, em princípio, não podem contribuir para a propulsão do veículo (ou seja, alternadores) são tratadas ao introduzir os dados relativos aos sistemas auxiliares (ver o quadro 3, relativo aos camiões, e o quadro 3-A, relativo aos autocarros, do presente anexo e o anexo IX). No entanto, as ME nesta posição, que podem, em princípio, contribuir para a propulsão do veículo, mas para as quais o binário máximo declarado em conformidade com o quadro 9 do presente anexo é fixado em zero, devem ser declaradas como «P1». |
| 2 | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) E, S, F**◄** | AMT | A máquina elétrica está ligada ao grupo motopropulsor a jusante da embraiagem e a montante do veio de entrada da transmissão. |  |
| 2 | E, S | AMT, APT-N, APT-S, APT-P | A máquina elétrica está ligada ao grupo motopropulsor a montante do veio de entrada da transmissão (no caso de AMT ou APT-N) ou a montante do veio de entrada do conversor de binário (no caso de APT-S, APT-P). |  |
| 2,5 | P | AMT, APT-S, APT-P | A máquina elétrica está ligada ao grupo motopropulsor a jusante da embraiagem (no caso de AMT) ou a jusante do veio de entrada do conversor de binário (no caso de APT-S ou APT-P) e a montante do veio de saída da transmissão. | A ME está ligada a um veio específico no interior da transmissão (p. ex., eixo secundário). Deve ser fornecida uma relação de transmissão específica para cada velocidade mecânica na transmissão em conformidade com o quadro 8. |
| 3 | P | AMT, APT-S, APT-P | A máquina elétrica está ligada ao grupo motopropulsor a jusante do veio de saída da transmissão e a montante do eixo. |  |
| 3 | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) E, S, F**◄** | n.a. | A máquina elétrica está ligada ao grupo motopropulsor a montante do eixo. |  |
| 4 | P | AMT, APT-S, APT-P | A máquina elétrica está ligada ao grupo motopropulsor a jusante do eixo. |  |
| 4 | [**►M4**](http://publications.europa.eu/resource/celex/32025R0258) E, S, F**◄** | n.a. | A máquina elétrica está ligada ao cubo da roda e a mesma configuração está instalada duas vezes em aplicação simétrica (isto é, uma do lado esquerdo e outra do lado direito do veículo, na mesma posição em relação à roda na direção longitudinal). |  |
| GEN | S | n.a. | A máquina elétrica está ligada mecanicamente a um MCI, mas não está ligada mecanicamente às rodas do veículo. |  |
| (^1^) O termo ME aqui utilizado inclui um componente adicional da transmissão (ADC), se existir. |  |  |  |  |

O valor de entrada do ID da arquitetura do grupo motopropulsor ID exigido em conformidade com o quadro 7 deve ser determinado com base na configuração do grupo motopropulsor em conformidade com o ponto 10.1.1 e na posição da ME no grupo motopropulsor do veículo em conformidade com o ponto 10.1.2 (se aplicável) a partir das combinações válidas de dados de entrada na ferramenta de simulação enumerados no quadro 15.

No caso de a configuração do grupo motopropulsor em conformidade com o ponto 10.1.1 ser «IHPC Type 1», aplicam-se as seguintes disposições:

(a) O ID «P2» da arquitetura do grupo motopropulsor deve ser declarado em conformidade com o quadro 7 e os dados dos componentes do grupo motopropulsor indicados no quadro 15 para «P2» devem ser introduzidos na ferramenta de simulação com dados de componente separados para a ME e a transmissão, determinados em conformidade com o anexo X-B, ponto 4.4.3.

(b) Os dados de componente para a ME em conformidade com a alínea a) devem ser inseridos na ferramenta de simulação com o parâmetro «PowertrainPosition» definido como «2» em conformidade com o quadro 8.

| Tipo de grupo motopropulsor | Configuração do grupo motopropulsor | ID da arquitetura para introdução na ferramenta VECTO | Componente do grupo motopropulsor presente no veículo | Observações |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MCI | ME posição GEN | ME posição 1 | ME posição 2 | Transmissão | ME posição 3 | Eixo | ME posição 4 |  |  |  |  |
| VEE | E | E2 | Não | Não | Não | Sim | Sim | Não | Sim | Não |  |
| E3 | Não | Não | Não | Não | Não | Sim | Sim | Não |  |  |  |
| E4 | Não | Não | Não | Não | Não | Não | Não | Sim |  |  |  |
| IEPC | E-IEPC | Não | Não | Não | Não | Não | Não | [(^1^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0029) | Não |  |  |
| VHE | P | P1 | Sim | Não | Sim | Não | Sim | Não | Sim | Não |  |
| P2 | Sim | Não | Não | Sim | Sim | Não | Sim | Não | [(^2^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0030) |  |  |
| P2.5 | Sim | Não | Não | Sim | Sim | Não | Sim | Não | [(^3^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0031) |  |  |
| P3 | Sim | Não | Não | Não | Sim | Sim | Sim | Não | [(^4^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0032) |  |  |
| P4 | Sim | Não | Não | Não | Sim | Não | Sim | Sim |  |  |  |
| S | S2 | Sim | Sim | Não | Sim | Sim | Não | Sim | Não |  |  |
| S3 | Sim | Sim | Não | Não | Não | Sim | Sim | Não |  |  |  |
| S4 | Sim | Sim | Não | Não | Não | Não | Não | Sim |  |  |  |
| S-IEPC | Sim | Sim | Não | Não | Não | Não | [(^1^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0029) | Não |  |  |  |
| [▼M4](http://publications.europa.eu/resource/celex/32025R0258) |  |  |  |  |  |  |  |  |  |  |  |
| FCHV | F | F2 | Não | Não | Não | Sim | Sim | Não | Sim | Não |  |
| F3 | Não | Não | Não | Não | Não | Sim | Sim | Não |  |  |  |
| F4 | Não | Não | Não | Não | Não | Não | Não | Sim |  |  |  |
| F-IEPC | Não | Não | Não | Não | Não | Não | [(^1^)](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0029) | Não |  |  |  |
| (^1^) «Sim» (ou seja, componente do eixo presente) apenas no caso de ambos os parâmetros «DifferentialIncluded» e «DesignTypeWheelMotor» serem definidos como «falsos» (^2^) Não aplicável aos tipos de transmissão APT-S e APT-P (^3^) Quando o EM está ligado a um veio específico no interior da transmissão (por exemplo, o eixo secundário) em conformidade com a definição estabelecida no quadro 8 (^4^) Não aplicável aos veículos com tração dianteira. |  |  |  |  |  |  |  |  |  |  |  |

Nos casos em que o veículo está equipado com dois grupos motopropulsores e em que cada grupo é propulsor de diferentes eixos de rodas do veículo e os diferentes grupos motopropulsores não podem, em circunstância alguma, ser ligados mecanicamente, o fabricante do veículo deve declarar um segundo ID do grupo motopropulsor definido em conformidade com o ponto 10.1.3. Além disso, os dois grupos motopropulsores devem partilhar o mesmo SRAEE e conversores de energia elétrica em mecânica separados.

A este respeito, os eixos hidráulicos devem, em conformidade com o ponto 5, segundo parágrafo, alínea a), do presente anexo, ser tratados como eixos não motores e, por conseguinte, não devem ser contados como um grupo motopropulsor independente mecanicamente.

Só os grupos motopropulsores de configuração S, S-IEPC, F, F-IEPC e E, em conformidade com o ponto 10.1.1, podem ser declarados em caso de presença de um segundo grupo motopropulsor independente mecanicamente. Além disso, só podem ser declaradas as combinações de ID da arquitetura para o primeiro e segundo grupos motopropulsores indicados com «sim» no quadro 15-A.

| Architecture ID ArchitectureIDPwt2 | E2 | E3 | E4 | E-IEPC | S2 | S3 | S4 | S-IEPC | F2 | F3 | F4 | F-IEPC |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E2 | Sim | Sim | Sim | Sim | Não | Não | Não | Não | Não | Não | Não | Não |
| E3 | Sim | Sim | Sim | Sim | Não | Não | Não | Não | Não | Não | Não | Não |
| E4 | Sim | Sim | Sim | Sim | Não | Não | Não | Não | Não | Não | Não | Não |
| E-IEPC | Sim | Sim | Sim | Sim | Não | Não | Não | Não | Não | Não | Não | Não |
| S2 | Não | Não | Não | Não | Sim | Sim | Sim | Sim | Não | Não | Não | Não |
| S3 | Não | Não | Não | Não | Sim | Sim | Sim | Sim | Não | Não | Não | Não |
| S4 | Não | Não | Não | Não | Sim | Sim | Sim | Sim | Não | Não | Não | Não |
| S-IEPC | Não | Não | Não | Não | Sim | Sim | Sim | Sim | Não | Não | Não | Não |
| F2 | Não | Não | Não | Não | Não | Não | Não | Não | Sim | Sim | Sim | Sim |
| F3 | Não | Não | Não | Não | Não | Não | Não | Não | Sim | Sim | Sim | Sim |
| F4 | Não | Não | Não | Não | Não | Não | Não | Não | Sim | Sim | Sim | Sim |
| F-IEPC | Não | Não | Não | Não | Não | Não | Não | Não | Sim | Sim | Sim | Sim |

O fabricante do veículo pode declarar limitações ao binário total de propulsão de todo o grupo motopropulsor relativamente ao veio de entrada da transmissão para um VHE paralelo, a fim de restringir as capacidades de aceleração do veículo.

A declaração de tais limitações só é permitida se a configuração do grupo motopropulsor em conformidade com o ponto 10.1.1 for «P» ou «IHPC Type 1».

As limitações são declaradas como binário adicional permitido no topo da curva do MCI a plena carga, dependendo da velocidade de rotação do veio de entrada da transmissão. A ferramenta de simulação efetua uma interpolação linear para determinar o binário adicional aplicável entre os valores declarados a duas velocidades de rotação específicas. Na gama de velocidade de rotação entre 0 e *ralenti* (em conformidade com o ponto 7.1), o binário a plena carga disponível a partir do MCI é igual apenas ao binário a plena carga do MCI em *ralenti* devido à modelização do comportamento da embraiagem durante o arranque do veículo.

Se essa limitação for declarada, os valores para o binário adicional devem ser declarados pelo menos a uma velocidade de rotação de 0 e à velocidade máxima de rotação da curva do MCI a plena carga. Qualquer número arbitrário de valores pode ser declarado na gama entre zero e a velocidade máxima de rotação da curva do MCI a plena carga. Não são permitidos valores declarados inferiores a zero para o binário adicional.

O fabricante do veículo pode declarar limitações que correspondam exatamente à curva do MCI a plena carga, declarando valores de 0 Nm para o binário adicional.

Se o veículo estiver equipado com uma função «para/arranca» do motor em conformidade com o ponto 8.1.1, tendo em conta as condições-limite determinadas no ponto 8.4, o parâmetro de entrada P271 nos termos do quadro 6 deve ser definido como verdadeiro.
