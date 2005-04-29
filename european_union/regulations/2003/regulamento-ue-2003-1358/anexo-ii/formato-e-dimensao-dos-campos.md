### Formato e dimensão dos campos:

O formato de cada campo ou é numérico (n) ou alfabético (a) ou alfanumérico (an).

A dimensão ou é fixa («formato + número» — por exemplo, «n4») ou variável com um número máximo de posições («formato + “..” + número máximo de posições,» — por exemplo: «n..12»).

| Pos. | Campos | Formato e dimensão | Quadros |  |  |
| --- | --- | --- | --- | --- | --- |
| A1 | B1 | C1 |  |  |  |
| 1 | Identificação do quadro | an2 | X | X | X |
| 2 | País declarante | a2 | X | X | X |
| 3 | Ano de referência | n2 | X | X | X |
| 4 | Período de referência | an2 | X | X | X |
| 5 | Aeroporto declarante | an4 | X | X | X |
| 6 | Aeroporto parceiro | an4 | X | X |  |
| 7 | Chegada/partida | n1 | X | X |  |
| 8 | Serviços regulares/não regulares | n1 | X | X |  |
| 9 | Voo de passageiros/Voo polivalente de carga e correio | n1 | X | X |  |
| 10 | Informações sobre a transportadora aérea | a3 | X | X | X |
| 11 | Tipo de aeronave | an..4 | X |  |  |
| *12* | *Passageiros* | *n..12* | *X* | *X* | *X* |
| *13* | *Passageiros em trânsito directo* | *n..12* |  |  | *X* |
| *14* | *Carga e correio* | *n..12* | *X* | *X* | *X* |
| *15* | *Voos comerciais (Quadro «A1») Total dos movimentos de aeronaves comerciais (Quadro «C1»)* | *n..12* | *X* |  | *X* |
| *16* | *Total dos movimentos de aeronaves* | *n..12* |  |  | *X* |
| *17* | *Lugares de passageiro disponíveis* | *n..12* | *X* |  |  |

Um quadro (para um período) deve corresponder a um ficheiro (ou «envio») transmitido ao Eurostat.

Cada ficheiro (quadro) deve ser identificado de acordo com o seguinte formato: «CCYYPPTT.csv» (para o formato csv) ou: «CCYYPPTT.ges» (para o formato gesmes), sendo «CC» o código do país (ISO 2 letras), «YY» o ano, «PP» o período (AN, Q1..Q4 ou 01..12) e «TT» a identificação do quadro («A1», «B1» ou «C1»).

Caso o ficheiro tenha sido comprimido, deve usar-se o sufixo «zip» e não «csv» ou «ges».

*O suporte de transmissão deve ser compatível com o controlo e o processamento automáticos no Eurostat.*

*Dá-se preferência a ferramentas compatíveis EDI. Todavia, também se aceitam, durante um período transitório, ferramentas «Pre-EDI» bem como mensagens electrónicas estruturadas enviadas para o endereço que o Eurostatindicar.*

Caso se utilize uma mensagem electrónica estruturada:

— campo «objecto» da mensagem electrónica deve incluir o nome do ficheiro (quadro) a enviar,

— o ficheiro (quadro) deve ser junto à mensagem electrónica (só se aceita um ficheiro por mensagem electrónica),

— podem ser introduzidos comentários aos dados em texto corrente, não formatado, no corpo da mensagem a que se juntou o quadro (não utilizar texto formatado).
