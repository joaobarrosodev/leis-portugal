#### Identificadores

1. A autoridade competente só aprovará a utilização de identificadores que tenham sido testados, com resultados favoráveis no que se refere aos seguintes aspectos:

a) Conformidade com as normas ISO 11784 e ISO 11785, de acordo com os procedimentos de ensaio especificados no ponto 7 da norma ISO 24631-1; e

b) Cumprimento de um desempenho mínimo em termos de distância de leitura, tal como definido no ponto 2, em conformidade com os procedimentos especificados no ponto 7 da norma ISO 24631-3.

2. No sentido de alcançar estas distâncias de leitura, tal como definidas na secção A, ponto 6, alínea c), do anexo do Regulamento (CE) n.º 21/2004, o transpondedor tem de cumprir os seguintes parâmetros:

a) Os transpondedores que utilizam tecnologia HDX devem possuir uma força mínima de activação do campo magnético inferior ou igual a 1,2 A/m, medida em conformidade com a parte 7.6.5 «*Minimal activating magnetic field strength in HDX mode*» da norma ISO 24631-3 e devem desenvolver uma amplitude de modulação equivalente a 10 mV em resposta a uma força de campo magnético igual ou inferior a 1,2 A/m, medida em conformidade com a parte 7.6.7 «*Modulation amplitude in HDX mode*» da norma ISO 24631-3;

b) Os transpondedores que utilizam tecnologia FDX-B devem possuir uma força mínima de activação do campo magnético inferior ou igual a 1,2 A/m, medida em conformidade com a parte 7.6.4 «*Minimal activating magnetic field strength in FDX-B mode*» da norma ISO 24631-3 e devem desenvolver uma amplitude de modulação equivalente a 10 mV em resposta a uma força de campo magnético igual ou inferior a 1,2 A/m, medida em conformidade com a parte 7.6.6 «*Modulation amplitude in FDX-B mode*» da norma ISO 24631-3.;

3. A estrutura do código do transpondedor será conforme com a norma ISO 11784 e as descrições indicadas no quadro seguinte:

| N.º de bit(s) | N.º de dígitos | N.º de combinações | Descrição |
| --- | --- | --- | --- |
| 1 | 1 | 2 | Este bit indica se o identificador é utilizado para identificação animal ou não. Em todas as aplicações em animais, este bit tem o valor «1» |
| 2-4 | 1 | 8 | Contador de recolocação de marcas auriculares (0 a 7) |
| 5-9 | 2 | 32 | Campo de informação aos utilizadores. Este bit tem o valor «04» que codifica o código da Nomenclatura Combinada para ovinos e caprinos, em conformidade com o capítulo 1, secção I, parte II, do anexo do Regulamento (CEE) n.º 2658/87 do Conselho [(^1^)](http://publications.europa.eu/resource/cellar/82cc5204-3167-4986-b405-ba358cb6ab98.0018.03/DOC_1#E0002) |
| 10-15 | 2 | 64 | Vazio — só zeros (zona reservada a aplicações futuras) |
| 16 | 1 | 2 | Este bit indica a presença ou não de um bloco de dados (para utilização em animais, este bit tem o valor «0» = bloco sem dados) |
| 17-26 | 4 | 1 024 | Código do país como definido na alínea a) do capítulo 1 |
| 27-64 | 12 | 274 877 906 944 | Código de identificação nacional como definido na alínea b) do capítulo 1. Se o código de identificação nacional tiver menos de 12 dígitos, o espaço entre o código de identificação nacional e o código do país deve ser completado com zeros |
| (^1^)JO L 256 de 7.9.1987, p. 1. |  |  |  |

4. A autoridade competente pode requerer ensaios adicionais em termos da robustez e resistência dos identificadores, de acordo com os procedimentos descritos na parte 2 das Orientações Técnicas do Centro Comum de Investigação (CCI) da Comissão.

5. A autoridade competente pode requerer outros critérios de desempenho para assegurar a funcionalidade dos identificadores conforme as condições geográficas, climáticas e de gestão específicas do Estado-Membro em causa.

6. As aprovações concedidas pela autoridade competente até 30 de Junho de 2010 para identificadores testados em conformidade com os métodos de aprovação de identificadores aplicáveis até essa data devem continuar a ser válidas..
