## Anexo 19 — Riscos e encargos de organismos de investimento coletivo

O presente Anexo é preenchido nos termos do Regulamento da CMVM n.º 3/2016.

I - Especificidades relativas ao value at risk dos organismos de investimento coletivo VAR

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "VAR" a enviar à CMVM constam do documento "2020_reporte_VAR_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM.

Opção de reporte com conteúdo

No conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Código do OIC (Campo 1): Campo que identifica o código de OIC e o código do compartimento patrimonial autónomo, ambos atribuídos pela CMVM. No caso de organismo de investimento coletivo que não integre compartimentos patrimoniais autónomos, a componente do compartimento patrimonial autónomo é preenchida com '0000'.

Data da carteira (Campo 2): Campo que identifica a data da carteira.

Tipo de simulação (Campo 3): Campo que identifica o tipo de simulação:

"M", simulação monte carlo;

"H", simulação histórica;

"P", VaR paramétrico.

Valor do VAR (Campo 4): Campo que identifica o VaR (absoluto), em euros, com referência ao último dia do mês a que respeita o reporte, tendo por pressuposto um intervalo de confiança de 99 % para um período de 250 dias e assumindo um período de detenção de carteira de investimento em 20 dias. Caso a entidade responsável pela gestão calcule o VaR com pressupostos distintos dos anteriormente assumidos, além do valor apurado naqueles termos, reporta igualmente o VaR com os pressupostos por si assumidos.

Percentagem do VLGF (Campo 5): Campo que identifica o valor, em percentagem, correspondente ao quociente entre o VaR e o valor líquido global do organismo.

Pressupostos do VAR (Campo 6): Campo que identifica a entidade responsável pela gestão reporte do VaR com pressupostos diferentes dos referidos no campo "Valor do VAR", com os pressupostos assumidos separados pelo caráter "-", seguindo a seguinte ordem: intervalo de confiança, período de detenção da carteira de investimento (em dias).

(ver documento original)

II - Especificidades relativas à rotação média da carteira e indicador sintético de risco e remuneração

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "TGC" a enviar à CMVM constam do documento "2020_reporte_TGC_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM.

Opção de reporte com conteúdo

No conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Código do OIC (Campo 1): Campo que identifica o código de OIC e com o código do compartimento patrimonial autónomo, ambos atribuídos pela CMVM. No caso de organismo de investimento coletivo que não integre compartimentos patrimoniais autónomos, a componente do compartimento patrimonial autónomo é preenchida com '0000'.

Rotação média da carteira (Campo 2): Campo que identifica o valor em percentagem da rotação média da carteira respeitante ao ano civil anterior.

Categoria de unidades de participação (Campo 3): Campo de preenchimento obrigatório que identifica as diferentes categorias de unidades de participação, sendo preenchido com:

"C", seguido de 1 ou 2 carateres, que correspondem à identificação da categoria nos documentos constitutivos;

"NA", sempre que não existam categorias de unidades de participação.

Indicador sintético de risco e de remuneração (Campo 4): Campo que identifica o valor em percentagem da volatilidade subjacente ao indicador sintético de risco e de remuneração em vigor.

(ver documento original)

III - Especificidades relativas aos erros ocorridos no cálculo e divulgação do valor da unidade de participação ERR

O presente Anexo é preenchido nos termos do Regulamento da CMVM n.º 3/2016.

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "ERR" a enviar à CMVM constam do documento "2020_reporte_ERR_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM.

Opção de reporte com conteúdo

No conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Bloco de informação n.º 1: Informação sobre o erro no valor da unidade de participação, com os seguintes campos:

Data (Campo 1): Campo que identifica a data a que respeita o valor da unidade de participação.

Valor correto (Campo 2): Campo que identifica o valor correto da unidade de participação.

Valor utilizado (Campo 3): Campo que identifica o valor utilizado da unidade de participação.

Diferença do valor da unidade de participação (Campo 4): Campo que identifica a diferença entre o valor correto e o valor utilizado.

Percentagem da diferença no valor da unidade de participação (Campo 5): Campo que identifica o quociente entre a diferença apurada no campo de informação anterior e o valor utilizado.

Operações (Campo 6): Campo que identifica o código de tipo de operação e deve ser preenchido com os códigos:

"S", caso a operação se trate de subscrição de OIC;

"R", caso a operação se trate de resgate de OIC.

Número de operações (Campo 7): Campo que identifica o número de operações de subscrição ou de resgate realizadas.

Categoria de unidades de participação (Campo 8): Campo de preenchimento obrigatório que identifica as diferentes categorias de unidades de participação, sendo preenchido com:

"C", seguido de 1 ou 2 carateres, que correspondem à identificação da categoria nos documentos constitutivos;

"NA", sempre que não existam categorias de unidades de participação.

Quantidade (Campo 9): Campo que identifica o número de unidades de participação.

Valor apurado (Campo 10): Campo que identifica a diferença total considerando a discrepância entre o valor correto e o valor utilizado.

(ver documento original)

Bloco de informação n.º 2: Informação sobre o ressarcimento, com os seguintes campos:

Entidade (Campo 1): Campo que identifica a entidade em função do código de tipo de ressarcimento e deve ser preenchido com os códigos:

"O", caso a informação respeite ao ressarcimento do OIC;

"P", caso a informação respeite ao ressarcimento dos participantes.

Data (Campo 2): Campo que identifica a data do crédito em conta do organismo de investimento coletivo ou a data do último pagamento para efeitos de conclusão do ressarcimento aos participantes.

Montante (Campo 3): Campo que identifica o valor pago, em euros.

Tipo de operação (Campo 4): Caso o campo "Entidade" seja preenchido com a constante "P", é preenchido com o código de tipo de operação:

"S", caso se trate de subscrições de organismos de investimento coletivo;

"R", caso se trate de resgates de organismos de investimento coletivo.

Número de participantes (Campo 5): Caso o campo "Entidade" seja preenchido com a constante "P", é preenchido com o número de participantes ressarcidos.

(ver documento original)

IV - Especificidades relativas às operações sobre ações ou valores mobiliários que dão direito à sua aquisição e operações sobre unidades de participação

O presente Anexo é preenchido nos termos do Regulamento da CMVM n.º 3/2016.

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "COP" a enviar à CMVM constam do documento "2020_reporte_COP_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM.

Opção de reporte com conteúdo

No conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Bloco de informação n.º 1: Informação sobre as operações sobre valores mobiliários, com os seguintes campos:

Tipo de adquirente ou alienante (Campo 1): Campo que identifica o tipo de adquirente e deve ser preenchido com os códigos:

"OA", caso o adquirente ou alienante seja membro do órgão de administração da entidade responsável pela gestão;

"DI", caso o adquirente ou alienante seja responsável pelas decisões de investimento;

"OP", caso seja outra pessoa com relação com membro do órgão de administração ou com o responsável pelas decisões de investimento.

Descrição do adquirente ou alienante (Campo 2): Campo que identifica o nome ou denominação do adquirente ou alienante, sem utilização de abreviaturas.

NIF do adquirente ou alienante (Campo 3): Campo que identifica o número de identificação fiscal do adquirente ou alienante.

Descrição da pessoa de relação (Campo 4): Caso o campo "Tipo de Adquirente ou Alienante" seja preenchido com a abreviatura "OP", é preenchido com o nome da pessoa com a qual o adquirente ou alienante se encontre em relação, sem utilização de abreviaturas.

NIF da pessoa de relação (Campo 5): Caso o campo "Tipo de Adquirente ou Alienante" seja preenchido com a abreviatura "OP", é preenchido com o número de identificação fiscal da pessoa com a qual o adquirente ou alienante se encontre em relação.

Tipo de relação (Campo 6): Caso o campo "Tipo de Adquirente ou Alienante" seja preenchido com a abreviatura "OP", é preenchido com as abreviaturas "OA" ou "DI", consoante a pessoa com a qual o adquirente ou alienante se encontre em relação seja membro do órgão de administração da entidade responsável pela gestão ou responsável pelas decisões de investimento.

Código do Ativo (Campo 7): Campo que identifica o código ISIN do valor mobiliário.

Descrição do Ativo (Campo 8): Campo que identifica a designação do ativo, independentemente da existência de código do ativo.

Operação (Campo 9): Campo que identifica o tipo de operação e deve ser preenchido com os códigos:

"C", caso se trate de uma operação de compra;

"V", caso se trate de uma operação de venda;

"O", caso se trate de outro tipo de operação.

Quantidade (Campo 10): Campo que identifica a quantidade de ativos envolvidos na operação.

Preço (Campo 11): Campo que identifica o preço do ativo ao qual a operação foi concretizada.

Descrição do intermediário financeiro (Campo 12): Campo que identifica a denominação do intermediário financeiro que intermediou a operação, sem utilização de abreviaturas.

(ver documento original)

Bloco de informação n.º 2: Informação sobre a carteira do(s) OIC(s) geridos à data das operações sobre valores mobiliários, com os seguintes campos:

Código do Ativo (Campo 1): Campo que identifica o código ISIN.

Código do OIC (Campo 2): Campo que identifica com o código de OIC e com o código do compartimento patrimonial autónomo, ambos atribuídos pela CMVM. No caso de organismo de investimento coletivo que não integre compartimentos patrimoniais autónomos, a componente do compartimento patrimonial autónomo é preenchida com '0000'.

(ver documento original)

Bloco de informação n.º 3: Informação sobre as transações do(s) OIC(s) geridos à data da operação sobre valores mobiliários, com os seguintes campos:

Código do Ativo (Campo 1): Campo que identifica o código ISIN.

Código do OIC (Campo 2): Campo que identifica com o código de OIC e com o código do compartimento patrimonial autónomo, ambos atribuídos pela CMVM. No caso de organismo de investimento coletivo que não integre compartimentos patrimoniais autónomos, a componente do compartimento patrimonial autónomo é preenchida com '0000'.

Operação (Campo 3): Campo que identifica o tipo de operação e deve ser preenchido com os códigos:

"C", caso se trate de uma operação de compra;

"V", caso se trate de uma operação de venda;

"O", caso se trate de outro tipo de operação.

Quantidade (Campo 4): Campo que identifica a quantidade de ativos envolvidos na operação.

Preço (Campo 5): Campo que identifica o preço do ativo ao qual a operação foi concretizada.

Descrição do intermediário financeiro (Campo 6): Campo que identifica a denominação do intermediário financeiro que intermediou a operação, sem utilização de abreviaturas.

(ver documento original)

Bloco de informação n.º 4: Informação sobre as comunicações de operações sobre unidades de participação realizadas pela entidade responsável pela gestão, com os seguintes campos:

Tipo de adquirente ou alienante (Campo 1): Campo que identifica o tipo de adquirente e deve ser preenchido com os códigos:

"OA", caso o adquirente ou alienante seja membro do órgão de administração da entidade responsável pela gestão;

"DI", caso o adquirente ou alienante seja responsável pelas decisões de investimento;

"OP", caso seja outra pessoa com relação com membro do órgão de administração ou com o responsável pelas decisões de investimento.

Descrição do adquirente ou alienante (Campo 2): Campo que identifica o nome ou denominação do adquirente ou alienante, sem utilização de abreviaturas.

NIF do adquirente ou alienante (Campo 3): Campo que identifica o número de identificação fiscal do adquirente ou alienante.

Descrição da pessoa de relação (Campo 4): Caso o campo "Tipo de Adquirente ou Alienante" seja preenchido com a abreviatura "OP", é preenchido com o nome da pessoa com a qual o adquirente ou alienante se encontre em relação, sem utilização de abreviaturas.

NIF da pessoa de relação (Campo 5): Caso o campo "Tipo de Adquirente ou Alienante" seja preenchido com a abreviatura "OP", é preenchido com o número de identificação fiscal da pessoa com a qual o adquirente ou alienante se encontre em relação.

Tipo de relação (Campo 6): Caso o campo "Tipo de Adquirente ou Alienante" seja preenchido com a abreviatura "OP", é preenchido com as abreviaturas "OA" ou "DI", consoante a pessoa com a qual o adquirente ou alienante se encontre em relação seja membro do órgão de administração da entidade responsável pela gestão ou responsável pelas decisões de investimento.

Código do OIC (Campo 7): Campo que identifica o código de OIC e com o código do compartimento patrimonial autónomo, ambos atribuídos pela CMVM. No caso de organismo de investimento coletivo que não integre compartimentos patrimoniais autónomos, a componente do compartimento patrimonial autónomo é preenchida com '0000'.

Operação (Campo 8): Campo que identifica o tipo de operação e deve ser preenchido com os códigos:

"C", caso se trate de uma operação de compra;

"V", caso se trate de uma operação de venda;

"O", caso se trate de outro tipo de operação.

Quantidade (Campo 9): Campo que identifica a quantidade de ativos envolvidos na operação.

Preço (Campo 10): Campo que identifica o preço do ativo ao qual a operação foi concretizada.

Comissões (Campo 11): Campo que identifica o valor das comissões suportadas.

Percentagem de comissões (Campo 12): Campo que identifica a percentagens de comissões suportadas.

Descrição da entidade comercializadora (Campo 13): Campo que identifica a denominação da entidade comercializadora, sem utilização de abreviaturas. Caso se trate de aquisição ou alienação de unidades de participação admitidas à negociação em mercado, indicar o(s) mercado(s) de realização da operação.

(ver documento original)

> Aditado pelo/a Artigo 3.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
