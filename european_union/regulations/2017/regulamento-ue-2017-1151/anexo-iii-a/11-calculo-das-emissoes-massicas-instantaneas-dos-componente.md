### 11. CÁLCULO DAS EMISSÕES MÁSSICAS INSTANTÂNEAS DOS COMPONENTES GASOSOS

As emissões mássicas instantâneas (g/s), devem ser determinadas multiplicando a concentração instantânea do poluente em causa (ppm) pelo caudal mássico instantâneo dos gases de escape (kg/s), ambos corrigidos e alinhados quanto ao tempo de transformação, e o respetivo valor *u* do quadro 1. Se forem medidas em base seca, deve aplicar-se a correção base seca/base húmida, descrita no ponto 8.1, aos valores das concentrações instantâneas antes de se fazerem outros cálculos. Se ocorrerem, os valores negativos de emissões instantâneas são integrados em todas as avaliações de dados posteriores. Os valores dos parâmetros devem entrar no cálculo das emissões instantâneas (g/s) indicadas pelo analisador, medidor de caudais, sensor ou ECU. Deve aplicar-se a seguinte equação:

em que:

*m* gas,i é a massa da componente «gás» dos gases de escape (g/s)

*u* gas é a razão entre a densidade da componente «gás» nos gases de escape e a densidade total dos gases de escape, tal como indicado no quadro 1

*c* gas,i é a concentração medida da componente «gás» nos gases de escape (ppm)

*q* *m*ew,i é o caudal mássico dos gases de escape medido (kg/s)

*gas* é a respetiva componente

*i* número da medição

| Combustível | *ρ* e [kg/m^3^] | Componente ou poluente i |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| NOx: | CO | HC | CO2 | O2 | CH4 |  |  |
| *ρ* gas [kg/m^3^] |  |  |  |  |  |  |  |
| 2,053 | 1,250 | [(^1^)](http://publications.europa.eu/resource/cellar/8f58e3ad-3d68-4a95-b83d-d2835e9f3d4b.0015.02/DOC_786#E0055) | 1,9636 | 1,4277 | 0,716 |  |  |
| *u* gas [(^2^)](http://publications.europa.eu/resource/cellar/8f58e3ad-3d68-4a95-b83d-d2835e9f3d4b.0015.02/DOC_786#E0056), [(^6^)](http://publications.europa.eu/resource/cellar/8f58e3ad-3d68-4a95-b83d-d2835e9f3d4b.0015.02/DOC_786#E0060) |  |  |  |  |  |  |  |
| Gasóleo (B7) | 1,2943 | 0,001586 | 0,000966 | 0,000482 | 0,001517 | 0,001103 | 0,000553 |
| Etanol (ED95) | 1,2768 | 0,001609 | 0,000980 | 0,000780 | 0,001539 | 0,001119 | 0,000561 |
| CNG [(^3^)](http://publications.europa.eu/resource/cellar/8f58e3ad-3d68-4a95-b83d-d2835e9f3d4b.0015.02/DOC_786#E0057) | 1,2661 | 0,001621 | 0,000987 | 0,000528 [(^4^)](http://publications.europa.eu/resource/cellar/8f58e3ad-3d68-4a95-b83d-d2835e9f3d4b.0015.02/DOC_786#E0058) | 0,001551 | 0,001128 | 0,000565 |
| Propano | 1,2805 | 0,001603 | 0,000976 | 0,000512 | 0,001533 | 0,001115 | 0,000559 |
| Butano | 1,2832 | 0,001600 | 0,000974 | 0,000505 | 0,001530 | 0,001113 | 0,000558 |
| LPG [(^5^)](http://publications.europa.eu/resource/cellar/8f58e3ad-3d68-4a95-b83d-d2835e9f3d4b.0015.02/DOC_786#E0059) | 1,2811 | 0,001602 | 0,000976 | 0,000510 | 0,001533 | 0,001115 | 0,000559 |
| Gasolina (E10) | 1,2931 | 0,001587 | 0,000966 | 0,000499 | 0,001518 | 0,001104 | 0,000553 |
| Etanol (E85) | 1,2797 | 0,001604 | 0,000977 | 0,000730 | 0,001534 | 0,001116 | 0,000559 |
| (^1^)Consoante o combustível. (^2^)com *λ* = 2, ar seco, 273 K, 101,3 kPa. (^3^) *valores* u com uma precisão de 0,2 % para a composição mássica de: C=66-76 %; H=22-25 %; N=0-12 %. (^4^)NMHC com base em CH2,93 (para THC, deve usar-se o coeficiente *u* gas de CH4. (^5^) *valores* u com uma precisão de 0,2 % para a composição mássica de: C3=70-90 %; C4=10-30 %. (^6^)ugas é, por convenção, um parâmetro sem unidade; os valores de *u* gas incluem as conversões de unidades para assegurar que as emissões instantâneas são obtidas na unidade física especificada, isto é, g/s. |  |  |  |  |  |  |  |
