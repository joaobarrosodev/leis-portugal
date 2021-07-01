## Anexo 6 — Informação sobre fluxos monetários e preço unitário representativo

É enviado à CMVM um ficheiro de dados com extensão ".XML", sendo os valores reportados baseados nos fluxos verificados durante o período de reporte.

Os PRIIPs relativamente aos quais tenha sido reportado o campo 1 do bloco de informação n.º 5 do Anexo 1 como "GEN" e o campo 2 do bloco de informação n.º 5 do Anexo 1 com o código «S», deverão reportar, para cada um dos campos infra, tantos registos quantas as opções reportadas no bloco de informação n.º 6 do Anexo 1. Se o campo 1 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 do Anexo 1 com o código «S», insere-se um registo por cada opção de investimento.

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "FLX" a enviar à CMVM constam do documento "2020_reporte_FLX_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM."

I - Opção de reporte perante inexistência de informação ("reporte nulo")

Na inexistência de informação a enviar para determinado período de referência, o presente ficheiro é enviado à CMVM com a indicação de "NULO" nos elementos ConteudoReporte do cabeçalho e no elemento identificador de reporte nulo do corpo do ficheiro.

Nesta circunstância todos os restantes elementos do corpo do ficheiro não devem ter conteúdo.

II - Opção de reporte com conteúdo

Existindo conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Número da opção (Campo 1): Campo de controlo que indica a ordem em que a opção de investimento surge apresentada no DIF notificado, devendo ser preenchido, para cada registo, com o número de ordem em termos sequenciais, começando no n.º 1, se o campo 1 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido como "GEN" e o campo 2 do bloco de informação n.º 5 do Anexo 1 com o código «S»; caso contrário este campo é preenchido com '0'.

Montante entregue ao Investidor (Campo 2): Campo que identifica o montante pago ao Investidor.

Moeda de referência (Campo 3): Campo que identifica a moeda de referência do montante reportado no campo 2, de acordo com a Codificação prevista na Norma ISO 4217.

Data em que a entrega foi feita ao Investidor (Campo 4): Campo que identifica a data em que o montante foi entregue ao Investidor.

Identificação da justificação/tipologia de fluxo (Campo 5): Campo que identifica o tipo/natureza do fluxo monetário de acordo com os seguintes Códigos:

(ver documento original)

Preço unitário representativo (Campo 6): Campo que indica o preço unitário representativo do PRIIP. Caso o PRIIP não se encontre admitido à negociação, ou caso o preço formado não seja representativo, deve ser introduzido o valor teórico calculado de acordo com metodologias tecnicamente adequadas às respetivas caraterísticas. O preço representativo deverá ser aquele que melhor representa o valor do PRIIP à data de referência do reporte.

Informação sobre os fluxos monetários do PRIIP e sobre preço unitário

(ver documento original)

> Alterado pelo/a Artigo 9.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
