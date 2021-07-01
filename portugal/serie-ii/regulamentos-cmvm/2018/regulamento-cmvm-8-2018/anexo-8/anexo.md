## Anexo 8 — Reporte de PRIIPs com tipologia de derivados não admitidos à negociação e que não sejam comercializados em plataformas de negociação eletrónica

É enviado à CMVM um ficheiro de dados com extensão ".XML".

Se o campo 1 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «GEN» e o campo 2 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido com o código «S», insere-se um registo por cada opção de investimento.

Quanto ao nome do ficheiro:

(ver documento original)

Quanto à estrutura e conteúdo do ficheiro de dados:

As especificações técnicas relativas ao ficheiro "DER" a enviar à CMVM constam do documento "2020_reporte_DER_schemas.zip" ou em versões atualizadas do mesmo, disponível no sítio da internet da CMVM.

I - Opção de reporte perante inexistência de informação ("reporte nulo")

Na inexistência de informação a enviar para determinado período de referência, o presente ficheiro é enviado à CMVM com a indicação de "NULO" nos elementos ConteudoReporte do cabeçalho e no elemento identificador de reporte nulo do corpo do ficheiro.

Nesta circunstância todos os restantes elementos do corpo do ficheiro não devem ter conteúdo.

II - Opção de reporte com conteúdo

Existindo conteúdo a reportar o elemento ConteudoReporte do cabeçalho deve conter a indicação "REPO" e o elemento identificador de reporte nulo do corpo do ficheiro não deve ser preenchido, sendo preenchidos os restantes elementos do corpo do ficheiro de acordo com as instruções infra.

Número da opção (Campo 1): Campo de controlo que indica a ordem em que a opção de investimento surge apresentada no DIF notificado, devendo ser preenchido, para cada registo, com o número de ordem em termos sequenciais, começando no n.º 1, se o campo 1 do bloco de informação n.º 5 do Anexo 1 tiver sido preenchido como "GEN" e o campo 2 do bloco de informação n.º 5 do Anexo 1 com o código «S»; caso contrário este campo é preenchido com '0'.

Tipo de derivado (Campo 2): Campo de preenchimento obrigatório, que indica a tipologia do derivado, sendo preenchido com um dos seguintes códigos:

MR - Contratos derivados sobre mercadorias;

FT - Contratos de futuros;

CT - Contratos de forwards;

SW - Contratos de troca (Swap);

OC - Contratos de opções de compra;

OV - Contrato de opções de venda;

CD - Contratos diferenciais;

OB - Opções binárias;

ID - Contratos derivados sobre índices financeiros ou indicadores financeiros;

DV - Outros contratos de derivados sobre divisas;

TX - Outros contratos de derivados sobre taxas de juro;

UD - Outros contratos de derivados.

Volume negociado (Campo 3): Campo de preenchimento obrigatório, que identifica o valor nocional das posições abertas durante o semestre por Investidores para negociação do PRIIP.

Moeda de referência (Campo 4): Campo que identifica a moeda de referência do montante reportado no campo 3, de acordo com a Codificação prevista na Norma ISO 4217.

Posições fechadas com ganho (Campo 5): Campo de preenchimento obrigatório, que identifica a percentagem de posições sobre o PRIIP fechadas com ganho no semestre, relativamente ao total de posições fechadas no semestre.

Posições fechadas com perda (Campo 6): Campo de preenchimento obrigatório, que identifica a percentagem de posições sobre o PRIIP fechadas com perda no semestre, relativamente ao total de posições fechadas no semestre.

Montante de ganhos (Campo 7): Campo monetário de preenchimento obrigatório, que identifica o montante dos ganhos verificados nas posições sobre o PRIIP fechadas no semestre.

Número de Investidores associado ao montante de ganhos (Campo 8): Campo numérico de preenchimento obrigatório, que identifica o número de Investidores que fechou posições com ganho no semestre.

Montante de perdas (Campo 9): Campo monetário de preenchimento obrigatório, que identifica o montante o montante de perdas verificadas nas posições sobre o PRIIP fechadas no semestre.

Número de Investidores associados ao montante de perdas: (Campo 10): Campo numérico de preenchimento obrigatório, que identifica o número de Investidores que fechou posições com perda no semestre.

Número de Investidores que negociaram o PRIIP durante o semestre (Campo 11): Campo numérico de preenchimento obrigatório, que identifica o número de Investidores que deteve posições abertas sobre o PRIIP durante o semestre.

Observações (Campo 12): Este campo serve para as entidades apresentarem quaisquer observações relevantes.

Reporte de PRIIPs com tipologia de derivados não admitidos à negociação e que não sejam comercializados em plataformas de negociação eletrónica

(ver documento original)

Reporte de PRIIPs com tipologia de derivados não admitidos à negociação e que não sejam comercializados em plataformas de negociação eletrónica

(ver documento original)

> Aditado pelo/a Artigo 9.º do/a [Regulamento da CMVM n.º 6/2020 - Diário da República n.º 243/2020, Série II de 2020-12-16](https://diariodarepublica.pt/dr/detalhe/regulamento-cmvm/6-2020-151322794), em vigor a partir de 2021-07-01
