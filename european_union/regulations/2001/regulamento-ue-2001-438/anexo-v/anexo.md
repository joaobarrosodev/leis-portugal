## ANEXO V — ESPECIFICAÇÕES TÉCNICAS PREFERIDAS PARA A TRANSMISSÃO DE FICHEIROS INFORMÁTICOS À COMISSÃO

1. Meios de transmissão

A maioria dos meios em uso pode ser empregue após acordo da Comissão. A lista de meios seguinte não é exaustiva.

1. Suportes magnéticos

- Disquete: 3,5 polegadas 1,4 MB (Dos/Windows)

compressão facultativa em formato ZIP.

- Cartucho DAT

4 mm DDS-1 (90 m)

- CD-ROM (WORM)

2. Transmissão electrónica dos ficheiros

- Comunicação directa por e-mail

para ficheiros com até 5 Mb

compressão facultativa em formato ZIP

- transferência por FTP

compressão facultativa em formato ZIP.

2. Norma preferida para os ficheiros informáticos dos Estados-Membros

Os ficheiros normalizados têm as seguintes características:

1. Cada registo começa com um código de três caracteres que identifica as informações contidas nesse registo. Existem dois tipos de registos:

a) Registos sobre a operação, identificados pelo código "PRJ", que contêm informações gerais sobre essa operação. Os elementos do registo (campos 1 a 42) são os indicados no anexo IV;

b) Registos sobre as despesas, identificados pelo código "PAY", que contêm informações pormenorizadas sobre a despesa efectuada no âmbito da operação. Os elementos do registo (campos 43 a 79) são os descritos no anexo IV.

2. Os registos "PRJ", que contêm informações relativas a uma operação, são imediatamente seguidos por vários registos "PAY", que contêm informações sobre despesa efectuada nessa operação ou então os registos "PRJ" e "PAY" podem ser transmitidos em ficheiros separados.

3. Os campos serão separados por um ponto e vírgula (";"). Dois ponto e vírgula seguidos significam que não há dados nesse campo ("campo vazio").

4. Os registos têm dimensão variável. Cada registo termina com o código "CR LF" ou "Carnage Return - Line Feed" (em hexadecimal: "0D 0A").

5. O ficheiro tem o formato ASCII.

6. Campos numéricos, que representam montantes:

a) Separador decimal: "."

b) Se necessário, o símbolo ("+" ou "-") aparece à esquerda e é imediatamente seguido pelos algarismos.

c) Número fixo de casas decimais.

d) Inexistência de espaços entre os algarismos; inexistência de espaços para indicar milhares.

7. Campo da data: "DDMMYYYY" (dia em dois algarismos, mês em dois algarismos, ano em quatro algarismos).

8. Os dados em formato texto não devem ser colocados entre aspas (""). O ponto e vírgula ";" também não deve ser utilizado nos dados em formato texto.

9. Todos os campos: não devem existir espaços no início nem no fim dos campos.

10. Os ficheiros que observam estas regras apresentarão a seguinte estrutura (exemplo):

PRJ;1999FI161DO002;Objectivo 1 Este da Finlândia;2;Desenvolvimento Comercial;1;Apoio ao Investimento;...

PAY;1234;Parque Comercial Joensuu;2315;103300;51650;50 %...

11. No que respeita aos ficheiros provenientes da Grécia, solicita-se que seja utilizada a codificação ELOT-928 ou ISO 8859-7.

3. Documentação

Todos os ficheiros devem ser acompanhados pelos totais de controlo dos seguintes elementos:

1. Número de registos

2. Montante total

3. Soma dos subtotais para cada intervenção

No que respeita aos campos expressos através de um código, deve ser anexado ao ficheiro o significado de tais códigos.

A soma dos registos constantes do ficheiro informático, por intervenção e subprograma (prioridade), deve corresponder às declarações de pagamento apresentadas à Comissão para o período especificado no pedido de informação. Qualquer discrepância deve ser justificada numa nota anexada ao ficheiro.
