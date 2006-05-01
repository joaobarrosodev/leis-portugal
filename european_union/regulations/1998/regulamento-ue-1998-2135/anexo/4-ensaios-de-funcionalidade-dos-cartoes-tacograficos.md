### 4. ENSAIOS DE FUNCIONALIDADE DOS CARTÕES TACOGRÁFICOS

| N.º | Ensaio | Descrição | Requisitos correlatos |
| --- | --- | --- | --- |
| 1. | **Exame administrativo** |  |  |
| 1.1. | Documentação | Justeza da documentação |  |
| 2. | **Inspecção visual** |  |  |
| 2.1. |  | Verificar se todos os elementos de protecção e dados visíveis estão conformes e correctamente impressos no cartão | 171 a 181 |
| 3. | **Ensaios físicos** |  |  |
| 3.1. | Verificar dimensão do cartão e localização dos contactos | 184 ISO/IEC 7816-1 ISO/IEC 7816-2 |  |
| 4. | **Ensaios de protocolo** |  |  |
| 4.1. | ATR | Verificar a conformidade da ATR | ISO/IEC 7816-3 TCS 304, 307, 308 |
| 4.2. | T=0 | Verificar a conformidade do protocolo T=0 | ISO/IEC 7816-3 TCS 302, 303, 305 |
| 4.3. | PTS | Verificar a conformidade do comando PTS, passando de T=0 a T=1 | ISO/IEC 7816-3 TCS 309 a 311 |
| 4.4. | T=1 | Verificar a conformidade do protocolo T=1 | ISO/IEC 7816-3 TCS 303, / 306 |
| 5. | **Estrutura do cartão** |  |  |
| 5.1. |  | Verificar a conformidade da estrutura de ficheiro do cartão, controlando a presença dos ficheiros obrigatórios no cartão e as suas condições de acesso | TCS 312 TCS 400*, 401, 402, 403*, 404, 405*, 406, 407, 408*, 409, 410*, 411, 412, 413*, 414, 415*, 416, 417, 418*, 419 |
| 6. | **Ensaios de funcionalidade** |  |  |
| 6.1. | Processamento normal | Verificar pelo menos uma vez cada uma das utilizações autorizadas de cada comando (ex: ensaiar o comando UPDATE BINARY com CLA=′00′, com CLA=′0C′ e com diferentes parâmetros P1, P2 e Lc). Verificar se as operações foram realmente executadas no cartão (ex: ler o ficheiro no qual o comando foi executado) | TCS 313 a TCS 379 |
| 6.2. | Mensagens de erro | Verificar pelo menos uma vez cada uma das mensagens de erro (cf. apêndice 2) para cada comando. Verificar pelo menos uma vez cada um dos erros genéricos (excepto os erros de integridade ′6400′ controlados durante a certificação de segurança) |  |
| 7. | **Ensaios ambientais** |  |  |
| 7.1. |  | Verificar se o funcionamento dos cartões respeita as condições-limite definidas segundo ISO/IEC 10373 | 185 a 188 ISO/IEC 7816-1 |
