## ANEXO II — DESCRIÇÃO DOS FICHEIROS DE DADOS E DO SUPORTE DE TRANSMISSÃO

Para a transmissão dos quadros do regulamento aceitam-se dois formatos compatíveis EDI: "CSV" (Comma Separated Values) com ponto e vírgula (;) como separador de campos e GESMES-EDIFACT.

Lista e descrição dos campos a utilizar para cada quadro do regulamento:

O quadro recapitulativo que se segue indica, para cada quadro do regulamento ("A1", "B1" e "C1") e para cada registo (linha), a lista dos campos a fornecer. Na coluna associada ao quadro correspondente identificam-se dois tipos de campos diferentes:

- "X": campos que devem ser fornecidos para um quadro,

- " " (espaço): campos que não são pertinentes para o quadro. Normalmente, estes campos não devem ser fornecidos nos quadros correspondentes. Todavia, neste caso aceitam-se igualmente campos vazios (2 separadores de dados sem dados entre eles).

Formato e dimensão dos campos:

O formato de cada campo ou é numérico (n) ou alfabético (a) ou alfanumérico (an).

A dimensão ou é fixa ("formato + número" - por exemplo, "n4") ou variável com um número máximo de posições ("formato + '..' + número máximo de posições," - por exemplo: "n..12").

>POSIÇÃO NUMA TABELA>

Um quadro (para um período) deve corresponder a um ficheiro (ou "envio") transmitido ao Eurostat.

Cada ficheiro (quadro) deve ser identificado de acordo com o seguinte formato: "CCYYPPTT.csv" (para o formato csv) ou: "CCYYPPTT.ges" (para o formato gesmes), sendo "CC" o código do país (ISO 2 letras), "YY" o ano, "PP" o período (AN, Q1..Q4 ou 01..12) e "TT" a identificação do quadro ("A1", "B1" ou "C1").

Caso o ficheiro tenha sido comprimido, deve usar-se o sufixo "zip" e não "csv" ou "ges".

O suporte de transmissão deve ser compatível com o controlo e o processamento automáticos no Eurostat.

Dá-se preferência a ferramentas compatíveis EDI. Todavia, também se aceitam, durante um período transitório, ferramentas "Pre-EDI" bem como mensagens electrónicas estruturadas enviadas para o endereço que o Eurostat indicar.

Caso se utilize uma mensagem electrónica estruturada:

- campo "objecto" da mensagem electrónica deve incluir o nome do ficheiro (quadro) a enviar,

- o ficheiro (quadro) deve ser junto à mensagem electrónica (só se aceita um ficheiro por mensagem electrónica),

- podem ser introduzidos comentários aos dados em texto corrente, não formatado, no corpo da mensagem a que se juntou o quadro (não utilizar texto formatado).
