### 1. GENERALIDADES

Cada impressão é concretizada encadeando diversos blocos de dados, eventualmente identificados por um identificador de bloco.

Um bloco de dados contém um ou mais registos, eventualmente identificados por um identificador de registo.

Se um identificador de bloco preceder imediatamente um identificador de registo, este último não é impresso.

Caso um atributo de dado seja desconhecido ou não deva ser impresso por razões associadas a direitos de acesso aos dados, são no seu lugar impressos espaços.

Se o conteúdo de uma linha inteira for desconhecido ou não precisar de ser impresso, a linha inteira é omitida.

Os campos relativos a dados numéricos são impressos com alinhamento à direita, com um espaço de separação entre milhares e milhões e sem zeros não significativos.

Os campos relativos a dados em sequência são impressos com alinhamento à esquerda e, conforme necessário, preenchidos com espaços segundo o comprimento dos atributos dos dados, ou truncados segundo o comprimento dos atributos dos dados (nomes e endereços).
