## Anexo 4 — Notificação prévia do DIF revisto à CMVM

É enviado à CMVM um ficheiro agregador com extensão “.ZIP”, agregando três ficheiros, um com extensão “.XML” e dois com extensão “.PDF”:

a) Um dos ficheiros com extensão “.PDF” deve conter o DIF revisto em versão limpa, correspondendo ao documento divulgado no sítio da Internet do produtor de PRIIPs;

b) O outro ficheiro com extensão “.PDF” deve conter o DIF revisto com alterações marcadas face à anterior versão do DIF, por forma a permitir a visualização gráfica e imediata das alterações efetuadas no documento.

Caso exista mais do que uma versão linguística do mesmo DIF, nos termos admitidos pelo artigo 4.º do presente regulamento, os ficheiros com extensão “.PDF” referidos nas alíneas a) e b) do parágrafo anterior incluem cada uma das versões linguísticas.

Os ficheiros com a extensão “.PDF” devem ser pesquisáveis.

Quanto aos nomes dos ficheiros:

| Anexo | Conteúdo | Nomenclatura dos ficheiros |  |
| --- | --- | --- | --- |
| 4 | Informação sobre a revisão do DIF | Ficheiro de dados | ZRDNNNNNNPPPPPXXXXX0AAAAMMDD.XML |
| Ficheiro de texto | ZRDNNNNNNPPPPPXXXXX0AAAAMMDD.PDF |  |  |
| Ficheiro de texto | ZRDNNNNNNPPPPPXXXXX0AAAAMMDD_TC.PDF |  |  |
| Ficheiro agregador | ZRDNNNNNNPPPPPXXXXX0AAAAMMDD.ZIP |  |  |
| ZRD identifica a informação reportada, ‘NNNNNN’ corresponde ao código de entidade notificante atribuído pela CMVM, ‘PPPPPXXXXX’ corresponde ao Código de PRIIP, de acordo com a comunicação feita pela CMVM após notificação prévia do DIF (dimensão fixa de dez caracteres), ‘0’ algarismo que corresponde a um caracter fixo e ‘AAAA’, ‘MM’, ‘DD’, correspondem, respetivamente, ao ano, mês e dia a que respeita a informação.Todos os caracteres do nome do ficheiro devem estar preenchidos. |  |  |  |

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro “ZRD” a enviar à CMVM constam do documento “2020_reporte_ZRD_schemas.zip” ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM.

Opção de reporte com conteúdo:

No conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação “REPO” e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Bloco de informação n.º 1: Informação sobre o procedimento de revisão do DIF, com os seguintes campos:

Data de divulgação no sítio da Internet do produtor (Campo 1): Campo de preenchimento obrigatório, que identifica a data em que o Produtor irá divulgar o DIF revisto no seu sítio da Internet.

Observações complementares (Campo 2): Campo de preenchimento opcional para inclusão de eventuais observações e informações de enquadramento sobre os factos comunicados.

Bloco de informação n.º 2: Informação sobre as secções revistas, com os seguintes campos:

Identificação das Secções do DIF objeto de revisão (Campo 1): Campo de preenchimento obrigatório, que identifica o número da(s) Secção(ões) alterada(s) de acordo com os seguintes Códigos:

| Identificação da Secção do DIF | Código |
| --- | --- |
| Secção de informação de carácter geral | 1 |
| Secção «Em que consiste este produto?» | 2 |
| Secção «Quais são os riscos e qual poderá ser i meu retorno?» | 3 |
| Secção «O que sucede se [nome do Produtor do PRIIP] não puder pagar?» | 4 |
| Secção «Quais são os custos?» | 5 |
| Secção «Por quanto tempo devo manter o PRIIP? E posso fazer mobilizações antecipadas de capital?» | 6 |
| Secção «Como posso apresentar queixa?» | 7 |
| Secção «Outras informações relevantes» | 8 |

Descrição sintética dos fundamentos da revisão (Campo 2): Campo de preenchimento obrigatório, com texto sucinto, que identifica de forma sintética, para cada Secção objeto de revisão, quais os fundamentos considerados para rever o DIF.

Bloco de informação n.º 3: Informação que identifica o produtor do PRIIP («Produtor») a que se refere o DIF notificado, com os seguintes campos:

Denominação (Campo 1): Campo de preenchimento obrigatório, que indica a denominação legal do Produtor.

LEI (Campo 2): Campo de preenchimento obrigatório, que indica o código LEI (legal entity identifier) do Produtor.

País (Campo 3): Campo de preenchimento obrigatório, que indica o país do domicílio fiscal ou sede efetiva do Produtor.

Autoridade (Campo 4): Campo de preenchimento obrigatório, que indica o nome da autoridade competente responsável pela supervisão do produtor do PRIIP no que diz respeito ao DIF.

Website (Campo 5): Campo de preenchimento obrigatório, que indica o endereço do sítio da Internet do produtor onde será publicado o DIF notificado.

Bloco de informação n.º 4: Informação que identifica o PRIIP a que se refere o DIF notificado («PRIIP»), com os seguintes campos:

Designação (Campo 1): Campo de preenchimento obrigatório, que indica o nome do PRIIP, tal como consta do DIF.

ISIN (Campo 2): Campo que indica, caso exista, o International Securities Identification Number

(ISIN) do PRIIP.

UPI (Campo 3): Campo que indica, caso exista, o Unique Product Identifier (UPI) do PRIIP.

Bloco de informação n.º 5: Informação que identifica as opções de investimento referidas no DIF de tipo «GEN», com os seguintes campos. Todos os campos são de preenchimento obrigatório se o campo 1 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «S», com um registo por cada opção de investimento.

Número da opção (Campo 1): Campo de controlo que indica a ordem em que a opção de investimento surge apresentada no DIF notificado, devendo ser preenchido, para cada registo, com o número de ordem em termos sequenciais, começando no n.º 1.

Nome da opção (Campo 2): Campo que indica o nome da opção de investimento correspondente ao número de ordem indicado no campo 1, devendo esse nome ser igual ao constante do DIF notificado.

Bloco de informação n.º 6: Informação relativa à comercialização do PRIIP a que se refere o DIF notificado («Comercialização»), com os seguintes campos:

Tipo de comercialização (Campo 1): Campo de preenchimento obrigatório, que indica se a Comercialização é contínua ou não, sendo preenchido com um dos seguintes códigos:

S - sim (a comercialização é contínua);

N - não (a comercialização não é contínua).

Data de fim da oferta (Campo 2): Campo de preenchimento obrigatório se o campo 1 for preenchido com o código «N», que indica a data de fim da oferta inerente à Comercialização.

Bloco de informação n.º 7: Informação relativa a datas relevantes do PRIIP a que se refere o DIF notificado («PRIIP»), com os seguintes campos:

Data de emissão ou produção (Campo 1): Campo que indica a data de emissão ou produção do PRIIP, quando exista ou seja determinada.

Maturidade (Campo 2): Campo de preenchimento obrigatório, que indica se o PRIIP tem uma data de maturidade definida no DIF notificado, sendo preenchido com um dos seguintes códigos:

S - sim (o PRIIP tem uma data de maturidade);

N - não (o PRIIP não tem uma data de maturidade).

Data de maturidade (Campo 3): Campo de preenchimento obrigatório se o campo 2 for preenchido com o código «S», que indica a data de maturidade do PRIIP definida no DIF notificado.

Bloco de informação n.º 8: Informação relativa ao risco do PRIIP a que se refere o DIF notificado («PRIIP»), com os seguintes campos. Se o campo 1 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «S», insere-se um registo por cada opção de investimento, devendo entender-se a referência a PRIIP constante dos campos 2 a 5 como uma referência a cada opção de investimento.

Número da opção (Campo 1): Campo de preenchimento obrigatório se o campo 1 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «S», preenchendo-se com o número de cada opção de investimento indicado no campo 1 do bloco de informação n.º 6 do Anexo 1; caso contrário, este campo é preenchido com ‘0’.

Classe da medida de risco de mercado (Campo 2): Campo de preenchimento obrigatório, que indica a classe da medida de risco de mercado (MRM) do PRIIP, sendo preenchido com um número de 1 a 7.

Categoria do risco de mercado (Campo 3): Campo de preenchimento obrigatório, que indica a categoria do risco de mercado do PRIIP, sendo preenchido com um número de 1 a 4.

Medida de risco de crédito (Campo 4): Campo de preenchimento obrigatório, que indica a medida de risco de crédito (CRM) do PRIIP, sendo preenchido com um número de 1 a 6.

Indicador sumário de risco (Campo 5): Campo de preenchimento obrigatório, que indica o indicador sumário de risco (SRI) do PRIIP, sendo preenchido com um número de 1 a 7.

Bloco de informação n.º 9: Informação relativa a outros dados relevantes do PRIIP a que se refere o DIF notificado («PRIIP»), com os seguintes campos. Se o campo 1 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «S», insere-se um registo por cada opção de investimento, devendo entender-se a referência a PRIIP constante dos campos 2 a 9 como uma referência a cada opção de investimento.

Número da opção (Campo 1): Campo de preenchimento obrigatório se o campo 1 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «S», preenchendo-se com o número de cada opção de investimento indicado no campo 1 do bloco de informação n.º 6 do Anexo 1; caso contrário, este campo é preenchido com ‘0’.

Período de detenção recomendado (Campo 2): Campo de preenchimento obrigatório, que indica o horizonte temporal do período de detenção recomendado do PRIIP, sendo preenchido com o número de dias; caso o horizonte temporal seja apresentado no DIF com referência a uma data específica, este campo deverá ser preenchido com essa data.

Tipo de ativos subjacentes (Campo 3): Campo de preenchimento obrigatório que indica o tipo valores de referência ou de ativos subjacentes ao PRIIP, sendo preenchido com um ou vários dos seguintes códigos:

STK - Ações;

SVD - Dívida Pública;

IDX - Índices;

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

Informação sobre o procedimento de revisão do DIF

| Campo | 1 | 2 |
| --- | --- | --- |
| Identificação | Data de divulgação no sítio da Internet do produtor | Observações complementares |
| Domínio e Dimensão | ISO 8601 | Dimensão máxima de 2500 carateres |

Secções Revistas

| Campo | 1 | 2 |
| --- | --- | --- |
| Identificação | Secções Revistas | Fundamentos da revisão |
| Domínio e Dimensão | 1, 2, 3, 4, 5, 6, 7, 8 | Dimensão máxima de 2500 carateres |

Produtor do PRIIP

| Campo | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Identificação | Denominação | LEI | País | Autoridade | Website |
| Domínio e Dimensão | Dimensão máxima de 100 carateres | ISO 17442 | ISO 3166 | Dimensão máxima de 100 carateres | Dimensão máxima de 100 carateres |

Identificação do PRIIP

| Campo | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Identificação | Designação | ISIN | UPI |
| Domínio e Dimensão | Dimensão máxima de 100 carateres | ISO 6166 | Dimensão máxima de 100 carateres |

DIF genérico de um MOP

| Campo | 1 | 2 |
| --- | --- | --- |
| Identificação | Número da opção | Nome da opção |
| Domínio e Dimensão | Dimensão máxima de 6 carateres | Dimensão máxima de 100 carateres |

Comercialização do PRIIP

| Campo | 1 | 2 |
| --- | --- | --- |
| Identificação | Tipo de comercialização | Data de fim da oferta |
| Domínio e Dimensão | S N | ISO 8601 |

Datas relevantes do PRIIP

| Campo | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Identificação | Data de emissão ou produção | Maturidade | Data de maturidade |
| Domínio e Dimensão | ISO 8601 | S N | ISO 8601 |

Risco do PRIIP

| Campo | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Identificação | Número da opção | Classe da medida de risco de mercado | Categoria do risco de mercado | Medida de risco de crédito | Indicador sumário de risco |
| Domínio e Dimensão | Dimensão máxima de 6 carateres | 1234567 | 1234 | 123456 | 1234567 |

> Alterado pelo/a Anexo 4 do/a [Regulamento da CMVM n.º 3/2025 - Diário da República n.º 76/2025, Série II de 2025-04-17](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/3-2025-915280625), em vigor a partir de 2025-04-18

> Alterado pelo/a Artigo 9.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
