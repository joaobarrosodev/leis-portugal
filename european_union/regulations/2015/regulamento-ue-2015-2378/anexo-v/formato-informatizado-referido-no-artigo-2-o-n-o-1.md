### Formato informatizado referido no artigo 2.º, n.º 1

Os formatos eletrónicos para a troca automática de informações obrigatória prevista no artigo 8.º, n.º 1, da Diretiva 2011/16/UE são conformes à estrutura em árvore que se segue e contêm as seguintes séries de elementos ([^7^](http://publications.europa.eu/resource/cellar/5883b273-779a-11f0-9af8-01aa75ed71a1.0019.02/DOC_1#E0007)):

a) No que respeita à mensagem geral:

- Um cabeçalho («HEADER») com:

-- Um país de origem («ORIGINATING COUNTRY»),

-- Países de destino («DESTINATION COUNTRIES»),

-- Um identificador de mensagem único («MESSAGE ID»),

-- Um identificador de correlação («CORRELATION ID»),

-- Um indicador de hora («TIMESTAMP») e

-- Um indicador do tipo de mensagem(«MESSAGE TYPE INDIC»);

– E um texto («BODY») que retoma a estrutura em árvore e as séries de elementos de um dos textos incluídos nas alíneas b) a g) do presente anexo, em função da natureza das informações a trocar automaticamente.

b) [▼M4](http://publications.europa.eu/resource/celex/32022R1467)

No que respeita ao texto para comunicar informações sobre rendimentos do trabalho, os honorários de administradores e *royalties*:

- Um identificador de aplicação («APPLICATION ID») indicando a natureza da informação trocada,

- Um ano fiscal («TAX YEAR») e

- Um ou mais módulos contendo:

-- Um ou mais destinatários («RECIPIENTS») com informações sobre cada destinatário, e com:

--- Um ou mais pagadores («PAYERS») com informações sobre cada pagador, e com:

---- Uma ou mais relações («RELATIONSHIPS») com informações sobre a natureza de cada relação entre o destinatário e o pagador, e com:

----- Um ou mais locais de trabalho («WORKPLACE») em que a relação é executada e

----- Um ou mais rendimentos («INCOMES») com informações sobre cada rendimento ou honorário no quadro da relação, e com:

------ O número («QUANTITY») de dias gastos ou trabalhados pelo destinatário;

-- E/ou uma ou mais invalidações de destinatário («RECIPIENT INVALIDATIONS») em caso de correção ou anulação de informações previamente trocadas.

c) No que respeita ao texto para comunicar informações sobre pensões:

- Um identificador de aplicação («APPLICATION ID») indicando a natureza da informação trocada,

- Um ano fiscal («TAX YEAR») e

- Um ou mais módulos contendo:

-- Um ou mais destinatários («RECIPIENTS») com informações sobre cada destinatário, e com:

--- Um ou mais pagadores («PAYERS») com informações sobre cada pagador, e com:

---- Um ou mais regimes («SCHEMES») com informações sobre cada pensão, e com:

----- Uma ou mais informações sobre a referência do regime («SCHEME REFERENCE INFOS»),

----- Um ou mais valores do capital («CAPITAL VALUES»),

----- Um administrador "ADMINISTRATOR",

----- Um ou mais titulares («OWNERS»),

----- Uma ou mais ocorrências («EVENTS») com informações gerais sobre cada ocorrência abrangida pelo regime, e com:

------ Uma ou mais informações sobre a ocorrência («EVENT INFO») com informações pormenorizadas sobre a ocorrência e uma ou mais informações financeiras («FINANCIAL INFO») e/ou

------ Uma ou mais informações fiscais («TAX INFO») com informações pormenorizadas sobre impostos e uma ou mais informações financeiras («FINANCIAL INFO»);

-- E/ou uma ou mais invalidações de destinatário («RECIPIENT INVALIDATIONS») em caso de correção ou anulação de informações previamente trocadas.

d) No que respeita ao texto para comunicar informações sobre produtos de seguro de vida:

- Um identificador de aplicação («APPLICATION ID») indicando a natureza da informação trocada,

- Um ano fiscal («TAX YEAR») e

- Um ou mais módulos contendo:

-- Uma ou mais apólices («POLICIES») com informações sobre cada produto, e com:

--- Uma duração das contribuições («CONTRIBUTION DURATION»),

--- Uma duração das contribuições («CONTRIBUTION DURATION»),

--- Opções de apólice («POLICY OPTIONS»),

--- Um ou mais valores do capital da apólice («POLICY CAPITAL VALUES»),

--- Um agente segurador/pagador («INSURER/PAYING AGENT»),

--- Um ou mais beneficiários («BENEFICIARIES»),

--- Um ou mais segurados por um contrato de seguro de vida («LIFE INSURED»),

--- Um ou mais pagadores de prémios («PAYERS OF PREMIUMS»),

--- Um ou mais titulares da apólice («POLICY OWNERS»),

--- Uma ou mais ocorrências («EVENTS») com informações gerais sobre cada ocorrência abrangida pela apólice, e com:

---- Uma ou mais informações sobre a ocorrência («EVENT INFO») com informações pormenorizadas sobre a ocorrência e uma ou mais informações financeiras («FINANCIAL INFO») e/ou

---- Uma ou mais informações fiscais («TAX INFO») com informações pormenorizadas sobre impostos e uma ou mais informações financeiras («FINANCIAL INFO»);

-- E/ou uma ou mais invalidações de apólice («POLICY INVALIDATIONS») em caso de correção ou anulação de informações previamente trocadas.

e) No que respeita ao texto para comunicar informações sobre a propriedade e o rendimento de bens imóveis:

- Um identificador de aplicação («APPLICATION ID») indicando a natureza da informação trocada,

- Um ano fiscal («TAX YEAR») e

- Um ou mais módulos contendo:

-- Uma ou mais partes («PARTIES») com informações sobre cada destinatário, e com:

--- Um sócio(«PARTNER») com informações sobre o cônjuge e

--- Opção 1, quando as informações são relativas a um rendimento que não pode ser associado (mesmo que indiretamente) a um ou mais bens identificados: um ou mais rendimentos («INCOMES») ou

--- Opção 2, quando as informações são relativas quer a uma outra informação que não o rendimento, quer a um rendimento que pode ser associado (mesmo que indiretamente) a um ou mais bens identificados: um ou mais bens «PROPERTIES») com informações sobre cada bem, e com:

---- uma ou mais propriedades («OWNERSHIPS») e respetivo direito associado («RIGHT») com informações sobre cada propriedade e direito associado na propriedade, e com:

----- Uma ou mais transações («TRANSACTIONS») com informações sobre cada transação relativa ao bem,

----- Um ou mais rendimentos («INCOMES») com informações sobre cada rendimento relativo ao bem;

-- E/ou uma ou mais invalidações da parte («PARTY INVALIDATIONS») em caso de correção ou anulação de informações previamente trocadas.

f) No que respeita ao texto, caso não existam informações a comunicar em relação a uma categoria específica:

- Um identificador de aplicação («APPLICATION ID») indicando a natureza da informação trocada,

- Um pormenor («DETAIL») indicando o motivo da ausência de dados e

- Um ano («YEAR»).

g) No que diz respeito ao texto para o aviso de receção de informações sobre uma categoria específica:

- Um identificador de aplicação («APPLICATION ID») indicando a natureza da informação trocada,

- Um estado da mensagem («STATUS») com informações sobre a aceitação ou rejeição de uma mensagem recebida e

- Um ou mais erros («ERROR») com informações sobre erros identificados numa mensagem recebida.
