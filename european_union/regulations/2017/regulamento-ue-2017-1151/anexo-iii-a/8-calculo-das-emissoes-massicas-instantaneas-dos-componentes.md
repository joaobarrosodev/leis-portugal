#### 8. CÁLCULO DAS EMISSÕES MÁSSICAS INSTANTÂNEAS DOS COMPONENTES GASOSOS

As emissões mássicas instantâneas [g/s] devem ser determinadas multiplicando a concentração instantânea do poluente em causa [ppm] pelo caudal mássico instantâneo das emissões de escape [kg/s], ambos corrigidos e alinhados quanto ao tempo de transformação, e o respetivo valor u no quadro A7/1. Se forem medidas em base seca, deve aplicar-se a correção base seca/base húmida em conformidade com o ponto 5.2. aos valores das concentrações instantâneas dos componentes antes de se fazerem outros cálculos. Se ocorrerem, os valores negativos de emissões instantâneas são integrados em todas as avaliações de dados posteriores. Os valores dos parâmetros devem entrar no cálculo das emissões instantâneas [g/s] indicadas pelo analisador, caudalímetro, sensor ou ECU. Deve aplicar-se a seguinte equação:

em que:

| *m* gas,i |  | é a massa da componente «gás» das emissões de escape [g/s] |
| --- | --- | --- |
| *u* gas |  | é a razão entre a densidade da componente «gás» das emissões de escape e a densidade total das emissões de escape, tal como indicado no quadro A7/1 |
| *c* gas,i |  | é a concentração medida da componente «gás» nas emissões de escape [ppm] |
| *q* *m*ew,i |  | caudal mássico das emissões de escape medido [kg/s] |
| *Gás* |  | é a respetiva componente |
| *i* |  | número da medição |

| Combustível | *ρ* e [kg/m^3^] | Componente ou poluente i |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NOx | CO | HC | CO2 | O2 | CH4 |  |  |
| *r* gas [kg/m^3^] |  |  |  |  |  |  |  |
| 2,052 | 1,249 | [(^1^)](http://publications.europa.eu/resource/cellar/b81680ab-ccc2-11f1-8b4c-01aa75ed71a1.0019.02/DOC_1#E0091) | 1,9630 | 1,4276 | 0,715 |  |  |
| *u* gas [(^2^)](http://publications.europa.eu/resource/cellar/b81680ab-ccc2-11f1-8b4c-01aa75ed71a1.0019.02/DOC_1#E0092) [(^6^)](http://publications.europa.eu/resource/cellar/b81680ab-ccc2-11f1-8b4c-01aa75ed71a1.0019.02/DOC_1#E0096)) |  |  |  |  |  |  |  |
| Gasóleo (B0) | 1,2893 | 0,001593 | 0,000969 | 0,000480 | 0,001523 | 0,001108 | 0,000555 |
| Gasóleo (B5) | 1,2893 | 0,001593 | 0,000969 | 0,000480 | 0,001523 | 0,001108 | 0,000555 |
| Gasóleo (B7) | 1,2894 | 0,001593 | 0,000969 | 0,000480 | 0,001523 | 0,001108 | 0,000555 |
| Etanol (ED95) | 1,2768 | 0,001609 | 0,000980 | 0,000780 | 0,001539 | 0,001119 | 0,000561 |
| CNG [(^3^)](http://publications.europa.eu/resource/cellar/b81680ab-ccc2-11f1-8b4c-01aa75ed71a1.0019.02/DOC_1#E0093) | 1,2661 | 0,001621 | 0,000987 | 0,000528 [(^4^)](http://publications.europa.eu/resource/cellar/b81680ab-ccc2-11f1-8b4c-01aa75ed71a1.0019.02/DOC_1#E0094) | 0,001551 | 0,001128 | 0,000565 |
| Propano | 1,2805 | 0,001603 | 0,000976 | 0,000512 | 0,001533 | 0,001115 | 0,000559 |
| Butano | 1,2832 | 0,001600 | 0,000974 | 0,000505 | 0,001530 | 0,001113 | 0,000558 |
| LPG [(^5^)](http://publications.europa.eu/resource/cellar/b81680ab-ccc2-11f1-8b4c-01aa75ed71a1.0019.02/DOC_1#E0095) | 1,2811 | 0,001602 | 0,000976 | 0,000510 | 0,001533 | 0,001115 | 0,000559 |
| Gasolina (E0) | 1,2910 | 0,001591 | 0,000968 | 0,000480 | 0,001521 | 0,001106 | 0,000554 |
| Gasolina (E5) | 1,2897 | 0,001592 | 0,000969 | 0,000480 | 0,001523 | 0,001108 | 0,000555 |
| Gasolina (E10) | 1,2883 | 0,001594 | 0,000970 | 0,000481 | 0,001524 | 0,001109 | 0,000555 |
| Etanol (E85) | 1,2797 | 0,001604 | 0,000977 | 0,000730 | 0,001534 | 0,001116 | 0,000559 |
| (^1^) Consoante o combustível. (^2^) com *λ* = 2, ar seco, 273 K, 101,3 kPa. (^3^) valores *u* com um rigor de 0,2 % para a composição mássica de: C = 66 - 76 %; H = 22 - 25 %; N = 0 - 12 %. (^4^) NMHC com base em CH2,93 (para THC, deve usar-se o coeficiente *u* gas de CH4). (^5^) valores *u* com um rigor de 0,2 % para a composição mássica de: C3 = 70 - 90 %; C4 = 10 - 30 %. (^6^) ugas é, por convenção, um parâmetro sem unidade; os valores de *u* gas incluem as conversões de unidades para assegurar que as emissões instantâneas são obtidas na unidade física especificada, isto é, g/s. |  |  |  |  |  |  |  |
