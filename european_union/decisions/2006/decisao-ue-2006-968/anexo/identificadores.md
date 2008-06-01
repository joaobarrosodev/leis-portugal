#### Identificadores

1. A autoridade competente só aprovará a utilização de identificadores que, pelo menos, tenham sido testados, com resultados favoráveis, em conformidade com os métodos especificados no Acordo Internacional sobre Práticas de Controlo da Produtividade do Comité Internacional para o Controlo da Produtividade Animal (Directrizes do ICAR), referidos nas seguintes alíneas a) e b), no que se refere aos seguintes aspectos:

a) Conformidade com as normas ISO 11784 e ISO 11785, de acordo com o método especificado na secção 10.2.6.2.1, «*Conformance evaluation of RFID devices, Part 1: ISO 11784/11785 — conformance of transponders including granting and use of a manufacturer code*»; e

b) Capacidade de desempenho às distâncias de leitura indicadas na secção A, ponto 6, terceiro travessão, do anexo do Regulamento (CE) n.º 21/2004, de acordo com o método especificado na secção 10, apêndice 10.5 «*Performance evaluation of RFID devices, Part 1: ISO 11784/11785 — performance of transponders*», que incluirá medições:

i) da intensidade do campo de activação,

ii) do momento dipolar, e

iii) da estabilidade do comprimento de bits para o sistema FDX-B e da estabilidade de frequência para o HDX.

2. Os ensaios referidos no ponto 1 serão realizados numa quantidade mínima de 50 identificadores de cada modelo a testar.

3. A estrutura do código do transpondedor será conforme com a norma ISO 11784 e as descrições indicadas no quadro seguinte:

| N.º de bit(s) | N.º de dígitos | N.º de combinações | Descrição |
| --- | --- | --- | --- |
| 1 | 1 | 2 | Este bit indica se o identificador é utilizado para identificação animal ou não. Em todas as aplicações em animais, este bit tem o valor «1» |
| 2-4 | 1 | 8 | Contador de recolocação de marcas auriculares (0 a 7) |
| 5-9 | 2 | 32 | Campo de informação aos utilizadores. Este bit tem o valor «04» que codifica o código da Nomenclatura Combinada para ovinos e caprinos, em conformidade com o capítulo 1, secção I, parte II, do anexo do Regulamento (CEE) n.º 2658/87 do Conselho [(^1^)](http://publications.europa.eu/resource/cellar/54762526-8228-41a5-a32a-70d48e74488c.0018.03/DOC_1#E0002) |
| 10-15 | 2 | 64 | Vazio — só zeros (zona reservada a aplicações futuras) |
| 16 | 1 | 2 | Este bit indica a presença ou não de um bloco de dados (para utilização em animais, este bit tem o valor «0» = bloco sem dados) |
| 17-26 | 4 | 1 024 | Código do país como definido na alínea a) do capítulo 1 |
| 27-64 | 12 | 274 877 906 944 | Código de identificação nacional como definido na alínea b) do capítulo 1. Se o código de identificação nacional tiver menos de 12 dígitos, o espaço entre o código de identificação nacional e o código do país deve ser completado com zeros |
| (^1^)JO L 256 de 7.9.1987, p. 1. |  |  |  |

4. A autoridade competente pode requerer ensaios adicionais em termos da robustez e resistência dos identificadores, de acordo com os procedimentos descritos na parte 2 das Orientações Técnicas do Centro Comum de Investigação (CCI) da Comissão.

5. A autoridade competente pode requerer outros critérios de desempenho para assegurar a funcionalidade dos identificadores conforme as condições geográficas, climáticas e de gestão específicas do Estado-Membro em causa.
