#### 5.3. Algoritmo para o cálculo de somas criptográficas de controlo

As somas criptográficas de controlo são constituídas com recurso a um controlo de acesso ao meio (MAC) pormenorizado, nos termos da norma ANSI X9.19 com DES:

— fase inicial: o bloco inicial de verificação y0 é E(Ka, SSC),

— fase sequencial: os blocos de verificação y1, …, yn são calculados com recurso a Ka,

— fase final: a soma criptográfica de controlo é calculada com base no último bloco de verificação yn, do seguinte modo: E(Ka, D(Kb, yn)),

onde E() representa a criptagem com DES, e D() a descriptagem com DES.

Os quatro bytes mais significativos da soma criptográfica de controlo são transferidos.

O contador de sequências de envio (SSC) é iniciado durante o processo de concordância de chaves:

O contador de sequências de envio é acrescido de uma unidade antes de ser calculado cada MAC (ou seja, o SSC para o primeiro comando é SSC inicial + 1, o SSC para a primeira resposta é SSC inicial + 2).

O esquema seguinte representa o cálculo do MAC pormenorizado:
