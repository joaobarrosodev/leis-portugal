## ANEXO V — ESPECIFICAÇÕES TÉCNICAS PREFERIDAS PARA A TRANSMISSÃO DE FICHEIROS INFORMÁTICOS À COMISSÃO

1. MEIOS DE TRANSMISSÃO

A maioria dos meios em uso pode ser empregue após acordo da Comissão. A lista seguinte é uma lista não exaustiva de meios preferidos.

1.1. SUPORTES MAGNÉTICOS

- Disquete: 3,5 polegadas 1,4 MB (Dos/Windows)

compressão facultativa em formato ZIP

- Cartucho DAT

4 mm DDS-1 (90 m)

- CD-ROM (WORM)

1.2. TRANSMISSÃO ELECTRÓNICA DOS FICHEIROS

- Comunicação directa por e-mail

para ficheiros com até 5 Mb

compressão facultativa em formato ZIP

- Transferência por FTP

compressão facultativa em formato ZIP

2. NORMA PREFERIDA PARA OS FICHEIROS INFORMÁTICOS DOS ESTADOS-MEMBROS

Os ficheiros normalizados têm as seguintes características:

1. Cada registo começa com um código de três caracteres que identifica as informações contidas nesse registo. Existem dois tipos de registos:

1.a) Registos sobre o projecto, identificados pelo código "PRJ", que contêm informações gerais sobre o projecto. Os elementos do registo (campos 1 a 30) são os descritos no ponto 1.A do anexo IV.

1.b) Registos sobre as despesas, identificados pelo código "PAY", que contêm informações pormenorizadas sobre as despesas declaradas relativamente ao projecto. Os campos de registo (campos 31 a 64) são os descritos no ponto 1.B do anexo IV.

2. Os registos "PRJ", que contêm informações relativas a um projecto, são imediatamente seguidos por vários registos "PAY", que contêm informações sobre as despesas declaradas relativamente ao projecto, ou então os registos "PRJ" e "PAY" podem ser transmitidos em ficheiros separados.

3. Os campos serão separados por um ponto e vírgula (";"). Dois pontos e vírgulas seguidos significam que não há dados nesse campo ("campo vazio").

4. Os registos têm dimensão variável. Cada registo termina com o código "CR LF" ou "Carnage Return - Line Feed" (em hexadecimal: "0D 0A").

5. O ficheiro tem o formato ASCII.

6. Campos numéricos:

a) Separador decimal: ".";

b) O símbolo "+" ou "-" aparece à esquerda e é imediatamente seguido pelos algarismos;

c) Número fixo de casas decimais;

d) Inexistência de espaços entre os algarismos; inexistência de espaços para indicar milhares.

7. Campo da data: "DDMMYYYY" (dia em dois algarismos, mês em dois algarismos, ano em quatro algarismos).

8. Os dados em formato texto não devem ser colocados entre aspas (" "). O ponto e vírgula ";" também não deve ser utilizado nos dados em formato texto.

9. Todos os campos: não devem existir espaços no início nem no fim dos campos.

10. Os ficheiros que observam estas regras apresentarão a seguinte estrutura (exemplo):

PRJ; 2001E16COE001; Dublin Region Waste Water Treatment Scheme - Stage V; 29122000; Department of Finance; Dublin Corporation;...

PAY; 2001E16COE001; Dublin Region Waste Water Treatment Scheme - Stage V; 1234; 10000000; 8000000; 80 %;...

11. No que respeita aos ficheiros provenientes da Grécia, solicita-se que seja utilizada a codificação ELOT-928 ou ISO 8859-7.

3. DOCUMENTAÇÃO

Todos os ficheiros devem ser acompanhados pelos totais de controlo dos seguintes elementos:

1. Número de registos.

2. Montante total.

3. Soma dos subtotais relativos ao projecto.

No que respeita aos campos expressos através de um código, deve ser anexado ao ficheiro o significado de tais códigos.

A soma dos registos constantes do ficheiro informático por projecto deve corresponder aos pedidos de pagamento apresentados à Comissão para o período especificado no pedido de informações. Qualquer discrepância deve ser justificada numa nota anexada ao ficheiro.
