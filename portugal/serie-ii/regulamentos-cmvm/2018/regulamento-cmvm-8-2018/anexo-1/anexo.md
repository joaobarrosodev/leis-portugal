## Anexo 1 — Notificação prévia do DIF à CMVM

É enviado à CMVM um ficheiro com extensão “.ZIP”, agregando dois ficheiros, um com extensão “.XML” e o outro com extensão “.PDF”. O ficheiro com a extensão “.PDF” deve ser pesquisável.

O ficheiro com extensão “.PDF” contém uma cópia do DIF notificado por meio deste Anexo. Caso exista mais do que uma versão linguística do mesmo DIF, nos termos admitidos pelo artigo 4.º do presente regulamento, o ficheiro com extensão “.PDF” inclui cada uma das versões.

Quanto aos nomes dos ficheiros:

| Anexo | Conteúdo | Nomenclatura dos ficheiros |  |
| --- | --- | --- | --- |
| 1 | Notificação prévia do DIF | Ficheiro de dados | ZNPNNNNNNSSAAAAMMDD.XML |
| Ficheiro de texto | ZNPNNNNNNSSAAAAMMDD.PDF |  |  |
| Ficheiro | ZNPNNNNNNSSAAAAMMDD.ZIP |  |  |
| ZNP identifica a informação notificada, ‘NNNNNN’ corresponde ao código de entidade notificante atribuído pela CMVM, ‘SS’ algarismo que corresponde a um número sequencial de notificações em cada dia e ‘AAAA’, ‘MM’, ‘DD’, correspondem, respetivamente, ao ano, mês e dia da notificação.Todos os caracteres do nome do ficheiro devem estar preenchidos. |  |  |  |

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro “ZNP” a enviar à CMVM constam do documento “2020_reporte_ZNP_schemas.zip” ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM.

Opção de reporte com conteúdo:

No conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação “REPO” e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Bloco de informação n.º 1: Informação que identifica a entidade notificante do DIF («Entidade Notificante»), com os seguintes campos:

Denominação (Campo 1): Campo de preenchimento obrigatório, que indica a denominação legal da Entidade Notificante.

LEI (Campo 2): Campo de preenchimento obrigatório, que indica o código LEI (legal entity identifier) da Entidade Notificante.

País (Campo 3): Campo de preenchimento obrigatório, que indica o país do domicílio fiscal ou sede efetiva da Entidade Notificante.

Qualidade (Campo 4): Campo de preenchimento obrigatório, que indica a qualidade em que a Entidade Notificante notifica o DIF, sendo preenchido com um dos seguintes códigos:

PN - Produtor Nacional;

PE - Produtor Estrangeiro;

CM - Comercializador;

RC - Representante comum designado pelo produtor.

Endereço de correio eletrónico (Campo 5): Campo de preenchimento obrigatório, que indica o endereço de correio eletrónico da Entidade Notificante para o qual deverá ser enviado o código do PRIIP.

Bloco de informação n.º 2: Informação que identifica o produtor do PRIIP («Produtor») a que se refere o DIF notificado, com os seguintes campos:

Denominação (Campo 1): Campo de preenchimento obrigatório, que indica a denominação legal do Produtor.

LEI (Campo 2): Campo de preenchimento obrigatório, que indica o código LEI (legal entity identifier) do Produtor.

País (Campo 3): Campo de preenchimento obrigatório, que indica o país do domicílio fiscal ou sede efetiva do Produtor.

Autoridade (Campo 4): Campo de preenchimento obrigatório, que indica o nome da autoridade competente responsável pela supervisão do produtor do PRIIP no que diz respeito ao DIF.

Website (Campo 5): Campo de preenchimento obrigatório, que indica o endereço do sítio da Internet do produtor onde será publicado o DIF notificado.

Bloco de informação n.º 3: Informação que identifica a(s) entidade(s) comercializadora(s) do PRIIP a que se refere o DIF notificado («Comercializador»), com um registo por cada Comercializador, com os seguintes campos:

Denominação (Campo 1): Campo de preenchimento obrigatório, que indica a denominação legal do Comercializador.

LEI (Campo 2): Campo de preenchimento obrigatório, que indica o código LEI (legal entity identifier) do Comercializador.

País (Campo 3): Campo de preenchimento obrigatório, que indica o país do domicílio fiscal ou sede efetiva do Comercializador.

Data de início da comercialização (Campo 4): Campo de preenchimento obrigatório, que indica a data em que o Comercializador iniciará a comercialização do PRIIP.

Data de fim da comercialização (Campo 5): Campo de preenchimento obrigatório se o campo 1 do bloco de informação n.º 7 for preenchido com o código «N», que indica a data em que o Comercializador cessará a comercialização do PRIIP.

Bloco de informação n.º 4: Informação que identifica o PRIIP a que se refere o DIF notificado («PRIIP»), com os seguintes campos:

Designação (Campo 1): Campo de preenchimento obrigatório, que indica o nome do PRIIP, tal como consta do DIF.

Tipo (Campo 2): Campo de preenchimento obrigatório, que indica o tipo de PRIIP, sendo preenchido com um dos seguintes códigos:

IFD - instrumentos financeiros derivados;

PLT - PRIIPs não admitidos à negociação e negociados em plataformas de negociação eletrónica;

VMD - valores mobiliários de estrutura derivada;

OVD - outros valores mobiliários representativos de dívida com possibilidade de reembolso abaixo do valor nominal por efeito da sua associação a outro produto ou evento, nomeadamente Notes;

DUA - produtos duais, produtos que compreendem a comercialização combinada de dois ou mais produtos financeiros, resultando, da combinação, um produto com a designação e com características específicas e incindíveis em relação aos elementos que o compõem;

VOP - valores mobiliários comercializados através de oferta pública com prospeto aprovado pela CMVM;

OUT - outros investimentos ou produtos.

ISIN (Campo 3): Campo que indica, caso exista, o International Securities Identification Number

(ISIN) do PRIIP.

UPI (Campo 4): Campo que indica, caso exista, o Unique Product Identifier (UPI) do PRIIP.

Código padrão de PLT (Campo 5): Campo de preenchimento obrigatório se o campo 2 for preenchido com o código «PLT». Este campo é preenchido com um código padrão de letras e/ou números escolhido pela Entidade Notificante. O código padrão considera-se escolhido no momento da notificação do primeiro DIF relativo à plataforma, devendo a Entidade Notificante preencher este campo com um único código padrão sempre que notificar DIF relativos à mesma plataforma de negociação eletrónica, de modo a permitir a associação dos vários DIF à respetiva plataforma. Os DIF que não apresentem o mesmo código padrão não serão considerados, para todos os efeitos, como DIF associados à mesma plataforma.

Bloco de informação n.º 5: Informação que indica se o DIF notificado tem caráter genérico e se o PRIIP oferece uma gama de opções de investimento (multi-option PRIIP, doravante «MOP»), com os seguintes campos:

Tipo de DIF (Campo 1): Campo de preenchimento obrigatório que indica o tipo de DIF notificado, sendo preenchido com um dos seguintes códigos:

GEN - o DIF notificado tem caráter genérico (incluindo o previsto na alínea b) do artigo 10.º do Regulamento Delegado DIF);

ESP - o DIF notificado não tem caráter genérico.

MOP (Campo 2): Campo de preenchimento obrigatório, que indica se o PRIIP é um MOP, sendo preenchido com um dos seguintes códigos:

S - sim (o PRIIP é um MOP);

N - não (o PRIIP não é um MOP).

Código padrão (Campo 3): Campo de preenchimento obrigatório se o campo 1 for preenchido com o código «ESP» e o campo 2 for preenchido com o código «S». Este campo é preenchido com um código padrão de letras e/ou números escolhido pela Entidade Notificante, obrigatoriamente igual para os vários DIF de tipo «ESP» relativos a opções de investimento do mesmo MOP, de modo a permitir a respetiva associação. O código padrão considera-se escolhido no momento da notificação do primeiro DIF de tipo «ESP» de um MOP, devendo a notificação dos DIF subsequentes apresentar o mesmo código padrão. Os DIF de tipo «ESP» que não apresentem o mesmo código padrão não serão considerados, para todos os efeitos, como DIF de tipo «ESP» relativos ao mesmo MOP.

Bloco de informação n.º 6: Informação que identifica as opções de investimento referidas no DIF de tipo «GEN». Todos os campos são de preenchimento obrigatório se o campo 1 do bloco de informação n.º 5 for preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 for preenchido com o código «S», com um registo por cada opção de investimento, com os seguintes campos:

Número da opção (Campo 1): Campo de controlo que indica a ordem em que a opção de investimento surge apresentada no DIF notificado, devendo ser preenchido, para cada registo, com o número de ordem em termos sequenciais, começando no n.º 1.

Nome da opção (Campo 2): Campo que indica o nome da opção de investimento correspondente ao número de ordem indicado no campo 1, devendo esse nome ser igual ao constante do DIF notificado.

Bloco de informação n.º 7: Informação relativa à comercialização do PRIIP a que se refere o DIF notificado («Comercialização»), com os seguintes campos:

Tipo de comercialização (Campo 1): Campo de preenchimento obrigatório, que indica se a Comercialização é contínua ou não, sendo preenchido com um dos seguintes códigos:

S - sim (a comercialização é contínua);

N - não (a comercialização não é contínua).

Tipo de oferta (Campo 2): Campo de preenchimento obrigatório, que indica o tipo de oferta inerente à Comercialização, sendo preenchido com um dos seguintes códigos:

PUB - oferta pública ou similar;

PAR - oferta particular.

Montante global da oferta (Campo 3): Campo de preenchimento obrigatório se o campo 1 for preenchido com o código «N», que indica o montante global da oferta; caso não exista montante global da oferta, preencher com ‘0’.

Data de início da oferta (Campo 4): Campo de preenchimento obrigatório, que indica a data de início da oferta inerente à Comercialização.

Data de fim da oferta (Campo 5): Campo de preenchimento obrigatório se o campo 1 for preenchido com o código «N», que indica a data de fim da oferta inerente à Comercialização.

Bloco de informação n.º 8: Informação relativa a datas relevantes do PRIIP a que se refere o DIF notificado («PRIIP»), com os seguintes campos:

Data de emissão ou produção (Campo 1): Campo que indica a data de emissão ou produção do PRIIP, quando exista ou seja determinada.

Maturidade (Campo 2): Campo de preenchimento obrigatório, que indica se o PRIIP tem uma data de maturidade definida no DIF notificado, sendo preenchido com um dos seguintes códigos:

S - sim (o PRIIP tem uma data de maturidade);

N - não (o PRIIP não tem uma data de maturidade).

Data de maturidade (Campo 3): Campo de preenchimento obrigatório se o campo 2 for preenchido com o código «S», que indica a data de maturidade do PRIIP definida no DIF notificado.

Bloco de informação n.º 9: Informação relativa ao DIF notificado, com os seguintes campos:

Tradução (Campo 1): Campo de preenchimento obrigatório, que indica se o DIF notificado corresponde a uma tradução de um DIF já divulgado no sítio da Internet do produtor do PRIIP, sendo preenchido com um dos seguintes códigos:

S - sim (o DIF notificado corresponde a uma tradução de um DIF já divulgado no sítio da Internet do produtor do PRIIP);

N - não (o DIF notificado não corresponde a uma tradução de um DIF já divulgado no sítio da Internet do produtor do PRIIP).

Data de divulgação do DIF original (Campo 2): Campo de preenchimento obrigatório se o campo 1 for preenchido com o código «S», que indica a data de divulgação do DIF original no sítio da Internet do produtor do PRIIP.

Data estimada de divulgação do DIF notificado (Campo 3): Campo de preenchimento obrigatório, que indica a data estimada de divulgação do DIF notificado no sítio da Internet do produtor do PRIIP.

Bloco de informação n.º 10: Informação relativa ao risco do PRIIP a que se refere o DIF notificado («PRIIP»), com os seguintes campos. Se o campo 1 do bloco de informação n.º 5 for preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 for preenchido com o código «S», insere-se um registo por cada opção de investimento, devendo entender-se a referência a PRIIP constante dos campos 2 a 5 como uma referência a cada opção de investimento.

Número da opção (Campo 1): Campo de preenchimento obrigatório. Se o campo 1 do bloco de informação n.º 5 for preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 for preenchido com o código «S», este campo é preenchido com o número de cada opção de investimento indicado no campo 1 do bloco de informação n.º 6; caso contrário, este campo é preenchido com ‘0’.

Classe da medida de risco de mercado (Campo 2): Campo de preenchimento obrigatório, que indica a classe da medida de risco de mercado (MRM) do PRIIP, sendo preenchido com um número de 1 a 7.

Categoria do risco de mercado (Campo 3): Campo de preenchimento obrigatório, que indica a categoria do risco de mercado do PRIIP, sendo preenchido com um número de 1 a 4.

Medida de risco de crédito (Campo 4): Campo de preenchimento obrigatório, que indica a medida de risco de crédito (CRM) do PRIIP, sendo preenchido com um número de 1 a 6.

Indicador sumário de risco (Campo 5): Campo de preenchimento obrigatório, que indica o indicador sumário de risco (SRI) do PRIIP, sendo preenchido com um número de 1 a 7.

Bloco de informação n.º 11: Informação relativa a outros dados relevantes do PRIIP a que se refere o DIF notificado («PRIIP»), com os seguintes campos. Se o campo 1 do bloco de informação n.º 5 for preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 for preenchido com o código «S», insere-se um registo por cada opção de investimento, devendo entender-se a referência a PRIIP constante dos campos 2 a 9 como uma referência a cada opção de investimento.

Número da opção (Campo 1): Campo de preenchimento obrigatório. Se o campo 1 do bloco de informação n.º 5 for preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 for preenchido com o código «S», este campo é preenchido com o número de cada opção de investimento indicado no campo 1 do bloco de informação n.º 6; caso contrário, este campo é preenchido com ‘0’.

Período de detenção recomendado (Campo 2): Campo de preenchimento obrigatório, que indica o horizonte temporal do período de detenção recomendado do PRIIP, sendo preenchido com o número de dias; caso o horizonte temporal seja apresentado no DIF com referência a uma data específica, este campo deverá ser preenchido com essa data.

Tipo de ativos subjacentes (Campo 3): Campo de preenchimento obrigatório que indica o tipo valores de referência ou de ativos subjacentes ao PRIIP, sendo preenchido com um ou vários dos seguintes códigos:

STK - Ações;

SVD - Dívida Pública; IDX - Índices;

DBT - Entidades/Obrigações/Ativos de Referência; IRB - Taxas de juro de referência;

CUR - Moeda/Taxas de câmbio; FTR - Contratos de Futuros; COM - Commodities;

OIC - Organismos de investimento coletivo em valores mobiliários; OIA - Organismos de investimento alternativo;

ETF - ETF;

OUT - Outros.

Proteção de capital (Campo 4): Campo de preenchimento obrigatório, que indica se o PRIIP garante o reembolso do capital investido, sendo preenchido com um dos seguintes códigos:

TOTAL - para PRIIP que garantam a 100 % o reembolso do capital investido;

PARCIAL - para PRIIP que garantam menos do que 100 % o reembolso do capital investido;

NADA - para PRIIP que não garantam o reembolso do capital investido.

Rendibilidade garantida (Campo 5): Campo de preenchimento obrigatório, que indica se o PRIIP apresenta rendibilidade garantida, sendo preenchido com um dos seguintes códigos:

S - sim (o PRIIP apresenta rendibilidade garantida);

N - não (o PRIIP não apresenta rendibilidade garantida).

Custos ao longo do tempo (Campo 6): Campo de preenchimento obrigatório, que indica a percentagem de custos em caso de resgate no fim do período de detenção recomendado, tal como consta do DIF notificado.

Custos de entrada (Campo 7): Campo de preenchimento obrigatório, que indica a percentagem de custos de entrada, tal como consta do DIF notificado.

Custos de saída (Campo 8): Campo de preenchimento obrigatório, que indica a percentagem de custos de saída, tal como consta do DIF notificado.

Barreiras do PRIIP (Campo 9): Campo de preenchimento obrigatório, que indica as barreiras do PRIIP, sendo preenchido com, pelo menos, um dos seguintes códigos, consoante aplicável:

KN - O PRIIP prevê barreira de knock (inclui knock-out, knock-in ou knock-opt);

BI - O PRIIP incorpora opção binária; NA - Nenhuma das anteriores.

Entidade notificante do DIF

| Campo | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Identificação | Denominação | LEI | País | Qualidade | Endereço de correio eletrónico |
| Domínio e Dimensão | Dimensão máxima de 100 carateres | ISO 17442 | ISO 3166 | PN PE CM RC | Dimensão máxima de 100 carateres |

Produtor do PRIIP

| Campo | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Identificação | Denominação | LEI | País | Autoridade | Website |
| Domínio e Dimensão | Dimensão máxima de 100 carateres | ISO 17442 | ISO 3166 | Dimensão máxima de 100 carateres | Dimensão máxima de 100 carateres |

Entidade(s) comercializadora(s)

| Campo | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Identificação | Denominação | LEI | País | Data de início da comercializ ação | Data de fim da comercialização |
| Domínio e Dimensão | Dimensão máxima de 100 carateres | ISO 17442 | ISO 3166 | ISO 8601 | ISO 8601 |

Identificação do PRIIP

| Campo | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Identificação | Designação | Tipo | ISIN | UPI | Código padrão de PLT |
| Domínio e Dimensão | Dimensão máxima de 100 carateres | IFD PLT VMD OVD DUA VOP OUT | ISO 6166 | Dimensão máxima de 100 carateres | Dimensão máxima de 100 carateres |

DIF Genérico e MOP

| Campo | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Identificação | Tipo de DIF | MOP | Código padrão |
| Domínio e Dimensão | GEN ESP | S N | Dimensão máxima de 100 carateres |

DIF genérico de um MOP

| Campo | 1 | 2 |
| --- | --- | --- |
| Identificação | Número da opção | Nome da opção |
| Domínio e Dimensão | Dimensão máxima de 6 carateres numéricos | Dimensão máxima de 100 carateres |

Comercialização do PRIIP

| Campo | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Identificação | Tipo de comercialização | Tipo de oferta | Montante global da oferta | Data de início da oferta | Data de fim da oferta |
| Domínio e Dimensão | S N | PUB PAR | Dimensão máxima de 16 carateres numéricos, com 4 casas decimais | ISO 8601 | ISO 8601 |

Datas relevantes do PRIIP

| Campo | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Identificação | Data de emissão ou produção | Maturidade | Data de maturidade |
| Domínio e Dimensão | ISO 8601 | S N | ISO 8601 |

DIF notificado

| Campo | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Identificação | Tradução | Data de divulgação do DIF original | Data de divulgação do DIF notificado |
| Domínio e Dimensão | S N | ISO 8601 | ISO 8601 |

Risco do PRIIP

| Campo | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Identificação | Número da opção | Classe da medida de risco de mercado | Categoria do risco de mercado | Medida de risco de crédito | Indicador sumário de risco |
| Domínio e Dimensão | Dimensão máxima de 6 carateres numéricos | 1234567 | 1234 | 123456 | 1234567 |

Outros dados relevantes

| Campo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Identificação | Número da opção | Período de detenção recomendado | Tipo de ativos subjacentes | Proteção de capital | Rendibilidade garantida | Custo ao longo do tempo | Custo de entrada | Custo de saída | Barreiras do PRIIP |
| Domínio e Dimensão | Dimensão máxima de 6 carateres numéricos | Dimensão máxima de 100 carateres numéri cos | STKSVDIDXDBTIRBCURFTRCOMOICOIAETFOUT | Total, Parcial, Nada | S, N | Dimensão máxima: 8 carateres numéricos, com 4 casas decimais | Dimensão máxima: 8 carateres numéricos, com 4 casas decimais | Dimensão máxima: 8 carateres numéricos, com 4 casas decimais | KN, BI, NA |

> Alterado pelo/a Anexo 1 do/a [Regulamento da CMVM n.º 3/2025 - Diário da República n.º 76/2025, Série II de 2025-04-17](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/3-2025-915280625), em vigor a partir de 2025-04-18

> Alterado pelo/a Artigo 9.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
