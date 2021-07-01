## Anexo 5 — Informação contínua à CMVM - Resultado da comercialização do PRIIP

É enviado à CMVM um ficheiro com extensão ".XML".

Os PRIIPs relativamente aos quais tenha sido reportado o campo 1 do bloco de informação n.º 5 do Anexo 1 como "GEN" e o campo 2 do Bloco de informação n.º 5 do Anexo 1 com o código «S», deverão poder reportar, para cada um dos campos infra, tantas linhas quantas as opções reportadas no bloco de informação n.º 6 do Anexo 1. Se o campo 1 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 do Anexo 1 com o código «S», insere-se uma linha por cada opção de investimento.

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "RES" a enviar à CMVM constam do documento "2020_reporte_RES_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM."

I - Opção de reporte perante inexistência de informação ("reporte nulo")

Na inexistência de informação a enviar para determinado período de referência, o presente ficheiro é enviado à CMVM com a indicação de "NULO" nos elementos ConteudoReporte do cabeçalho e no elemento identificador de reporte nulo do corpo do ficheiro.

Nesta circunstância todos os restantes elementos do corpo do ficheiro não devem ter conteúdo.

II - Opção de reporte com conteúdo

Existindo conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Número da opção (Campo 1): Campo de controlo que indica a ordem em que a opção de investimento surge apresentada no DIF notificado, devendo ser preenchido, para cada registo, com o número de ordem em termos sequenciais, começando no n.º 1, se o campo 1 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido como "GEN" e o campo 2 do bloco de informação n.º 5 do Anexo 1 com o código «S»; caso contrário este campo é preenchido com '0'.

Montante colocado (Campo 2): Campo que identifica o montante global colocado.

Moeda de referência (Campo 3): Campo que identifica a moeda de referência do PRIIP, definido tendo por base a Norma ISO 4217.

Montante colocado junto de Investidores Não Profissionais (INP) (Campo 4): Campo que identifica o montante colocado junto de Investidores Não Profissionais.

Número de Investidores Não Profissionais que subscreveram o PRIIP (Campo 5): Campo que indica o número de Investidores Não Profissionais que subscreveram o PRIIP.

Informação sobre o resultado da comercialização do PRIIP

(ver documento original)

> Alterado pelo/a Artigo 9.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
