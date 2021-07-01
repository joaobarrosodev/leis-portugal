## Anexo 9 — Regras relativas à informação a prestar à CMVM durante a vigência de produtos financeiros complexos

As entidades comercializadoras enviam semestralmente à CMVM um ficheiro referente à informação referida no presente anexo até à data de maturidade do PFC, até ao 10.º dia útil seguinte ao termo do semestre, por referência ao último dia útil do semestre civil a que a informação respeita, constituído pelos seguintes Campos, quando aplicável:

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "A05" a enviar à CMVM constam do documento "2020_reporte_A05_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM."

I - Opção de reporte perante inexistência de informação ("reporte nulo")

Na inexistência de informação a enviar para determinado período de referência, o presente ficheiro é enviado à CMVM com a indicação de "NULO" nos elementos ConteudoReporte do cabeçalho e no elemento identificador de reporte nulo do corpo do ficheiro.

Nesta circunstância todos os restantes elementos do corpo do ficheiro não devem ter conteúdo.

II - Opção de reporte com conteúdo

Existindo conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Bloco de informação n.º 1: Informação a prestar na vigência do PFC, com os seguintes campos:

Tipo de mercado (Campo 1): Campo de preenchimento obrigatório que identifica o tipo de mercado de admissão à negociação do PFC. Deve ser preenchido com um dos seguintes códigos:

MER - Mercado regulamentado;

MNR - Mercado não regulamentado;

NAN - Não admitido à negociação.

Mercado de admissão à negociação (Campo 2): Campo que identifica o mercado ao qual o PFC se encontra admitido, atribuído nos termos da norma ISO 10383, (código MIC), sempre que aplicável.

Preço unitário representativo (Campo 3): Campo monetário, que corresponde ao preço unitário representativo do PFC. Caso o PFC não se encontre admitido à negociação, ou caso o preço formado não seja representativo, deve ser introduzido o valor teórico calculado de acordo com metodologias tecnicamente adequadas às respetivas caraterísticas. O preço representativo deverá ser aquele que melhor representa o valor do PFC à data de referência do reporte.

Preço unitário do PFC em termos percentuais (Campo 4): Campo que identifica o preço unitário do PFC em termos percentuais. Este Campo só deve ser preenchido caso não tenham sido preenchidos os campos 2 e 3.

Observações (Campo 5): Este campo serve para as entidades apresentarem quaisquer observações relevantes.

Bloco de informação n.º 2: Informação sobre os montantes amortizados semestralmente durante a vigência do PFC, com os seguintes campos:

Montante amortizado (Campo 1): Campo monetário que identifica o(s) montante(s) do PFC ilíquido(s) de tributação e comissionamento, amortizado(s) no período, sempre que aplicável.

Data de amortização (Campo 2): Campo do tipo data que identifica a(s) respetiva(s) data(s) de amortização no período.

Bloco de informação n.º 3: Informação sobre os rendimentos do PFC distribuídos semestralmente durante a sua vigência, com os seguintes campos:

Rendimento do PFC (Campo 1): Campo monetário que identifica o(s) rendimento(s) do PFC, ilíquido(s) de tributação e comissionamento, pago(s) no período sempre que aplicável.

Data de rendimento (Campo 2): Campo do tipo data que identifica a(s) respetiva(s) data(s) de rendimento no período.

Informação durante a vigência dos PFC

(ver documento original)

Informação durante a vigência dos PFC

(ver documento original)

Informação durante a vigência dos PFC

(ver documento original)

> Aditado pelo/a Artigo 9.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
