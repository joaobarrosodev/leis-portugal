### 2. Método para determinar as emissões de CO2 e o consumo de combustível dos autocarros pesados

2.1. No que concerne aos autocarros pesados, as especificações do veículo completo ou completado, incluindo as propriedades da carroçaria final e das unidades auxiliares, devem refletir-se nos resultados das emissões de CO2 e do consumo de combustível. No caso dos autocarros pesados construídos por fases, o processo de geração de dados e informações de entrada e a utilização da ferramenta de simulação podem envolver mais do que um único fabricante. As emissões de CO2 e o consumo de combustível dos autocarros pesados devem basear-se nas duas simulações seguintes:

(a) para o veículo primário,

(b) para o veículo completo ou completado.

2.2. Se um autocarro pesado for homologado por um fabricante como veículo completo, as simulações devem ser efetuadas tanto para o veículo primário como para o veículo completo.

2.3. Para o veículo primário, os dados de entrada da ferramenta de simulação abrangem dados relativas ao motor, transmissão, pneus e informações de entrada para um subconjunto de unidades auxiliares ([^5^](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0017)). A classificação em grupos de veículos é efetuada em conformidade com o quadro 3, com base no número de eixos e na informação sobre se o veículo é ou não um autocarro articulado. Nas simulações do veículo primário, a ferramenta de simulação atribui um conjunto de quatro carroçarias genéricas diferentes (carroçaria de piso elevado e de piso rebaixado, de um andar e de dois andares) e simula os 11 perfis de utilização enumerados no quadro 3 para cada grupo de veículos em duas condições de carga diferentes. Tal conduz a um conjunto de 22 resultados para as emissões de CO2 e o consumo de combustível de um autocarro pesado primário. A ferramenta de simulação produz o ficheiro de informações do veículo para a fase inicial (FIV1), que contém todos os dados necessários para serem entregues na fase de fabrico subsequente. O FIV1 inclui todos os dados de entrada não confidenciais, os resultados relativos ao consumo de energia ([^6^](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0018)) em [MJ/km], informações sobre o fabricante primário e as dispersões ([^7^](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0019)) relevantes.

Grupo de veículos completos Grupo de veículos primários a calcular

31a, 31b1, 31b2, 31d P31 SD

31c, 31e P31 DD

32a, 32b, 32c, 32d P32 SD

32e, 32f P32 DD

33a, 33b1, 33b2, 33d P33 SD

33c, 33e P33 DD

34a, 34b, 34c, 34d P34 SD

34e, 34f P34 DD

35a, 35b1, 35b2 P35 SD

35c P35 DD

36a, 36b, 36c, 36d P36 SD

36e, 36f P36 DD

37a, 37b1, 37b2, 37d P37 SD

37c, 37e P37 DD

38a, 38b, 38c, 38d P38 SD

38e, 38f P38 DD

39a, 39b1, 39b2 P39 SD

39c P39 DD

40a, 40b, 40c, 40d P40 SD

40e, 40f P40 DD

2.4. O fabricante do veículo primário deve pôr o FIV1 à disposição do fabricante responsável pela fase de fabrico subsequente. Se o fabricante de um veículo primário fornecer dados que vão além dos requisitos estabelecidos no anexo III para o veículo primário, esses dados não influenciam os resultados da simulação do veículo primário, mas são inseridos no FIV1 para serem considerados em fases posteriores. Para um veículo primário, a ferramenta de simulação produz ainda um ficheiro de registos do fabricante.

2.5. No caso de um veículo intermédio, o fabricante intermédio é responsável por um subconjunto de dados de entrada e informações de entrada relevantes para a carroçaria final ([^8^](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0020)). Um fabricante intermédio não solicita a certificação do veículo completado. Um fabricante intermédio deve acrescentar ou atualizar informações relevantes para o veículo completado e utilizar a ferramenta de simulação para produzir uma versão atualizada e com dispersão do ficheiro de informações do veículo (FIVi) ([^9^](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0021)). O FIVi deve ser disponibilizado ao fabricante responsável pela fase de fabrico subsequente. Para os veículos intermédios, o FIVi também abrange a atividade de documentação destinada às entidades homologadoras. Não são realizadas simulações das emissões de CO2 e/ou do consumo de combustível em veículos intermédios.

2.6. Se um fabricante efetuar modificações a um veículo intermédio, completo ou completado, que exigiriam atualizações dos dados ou informações de entrada atribuídos ao veículo primário (por exemplo, uma mudança de eixo ou de pneus), o fabricante que efetua a modificação atua como fabricante do veículo primário com as responsabilidades correspondentes.

2.7. Para um veículo completo ou completado, o fabricante deve complementar e, se necessário, atualizar os dados e as informações de entrada para a carroçaria final, tal como transmitidos no FIVi a partir da fase de fabrico anterior, e deve utilizar a ferramenta de simulação para calcular as emissões de CO2 e o consumo de combustível. Para as simulações nesta fase, os autocarros pesados são classificados, com base nos seis critérios estabelecidos no ponto 1.2.3, nos grupos de veículos enumerados nos quadros 4, 5 e 6. Para determinar as emissões de CO2 e o consumo de combustível dos veículos completos ou completados que sejam autocarros pesados, a ferramenta de simulação executa as seguintes etapas de cálculo:

2.7.1. Etapa 1 — Seleção do subgrupo de veículos primários correspondente à carroçaria do veículo completo ou completado (por exemplo, «P34 DD» para «34f») e disponibilização dos resultados correspondentes ao consumo de energia da simulação do veículo primário.

2.7.2. Etapa 2 — Realização de simulações para quantificar a influência da carroçaria e dos dispositivos auxiliares do veículo completo ou completado em comparação com a carroçaria genérica e os dispositivos auxiliares, tal como considerados nas simulações do veículo primário no que respeita ao consumo de energia. Nestas simulações, são utilizados dados genéricos para o conjunto de dados do veículo primário que não fazem parte da transferência de informações entre as diferentes fases de fabrico, assegurada pelo FIV ([^10^](http://publications.europa.eu/resource/cellar/89df9629-1224-11f1-8870-01aa75ed71a1.0018.02/DOC_1#E0022)).

2.7.3. Etapa 3 — Ao combinar os resultados do consumo de energia da simulação do veículo primário, disponibilizados na etapa 1, com os resultados da etapa 2 obtêm-se os resultados do consumo de energia do veículo completo ou completado. O manual do utilizador da ferramenta de simulação documenta os pormenores desta etapa de cálculo.

2.7.4. Etapa 4 — Os resultados das emissões de CO2 e do consumo de combustível do veículo são calculados com base nos resultados da etapa 3 e nas especificações genéricas do combustível armazenadas na ferramenta de simulação. As etapas 2, 3 e 4 são executadas separadamente para cada combinação de perfis de utilização indicada nos quadros 4, 5 e 6 para os grupos de veículos, tanto em condições de carga baixa como representativa.

2.7.5. Para um veículo completo ou completado, a ferramenta de simulação produz um ficheiro de registos do fabricante, um ficheiro de informações ao cliente, bem como um FIVi. O FIVi deve ser posto à disposição do fabricante subsequente, caso o veículo seja submetido a uma nova fase para ser completado.
