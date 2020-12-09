#### Formatos dos requisitos comuns em matéria de dados para o registo de operadores económicos e [►C2](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) outras pessoas◄

| E.D. N.º | Nome E.D. | Formato E.D. (Tipo/comprimento) | Lista de códigos constante do título II (S/N) | Cardinalidade | Notas |
| --- | --- | --- | --- | --- | --- |
| 1 | Número EORI | an..17 | N | 1x | A estrutura do número EORI é definida no título II. |
| 2 | Nome completo da pessoa | an..512 | N | 1x |  |
| 3 | Endereço do estabelecimento/endereço de residência | Rua e número: an..70 Código postal: an..9 Localidade: an..35 Código do País: a2 | N | 1x | Deve ser utilizado o código do país conforme definido no título II, no que se refere ao código de país E.D. 1 Número EORI. |
| 4 | Estabelecimento no território aduaneiro da União | n1 | S | 1x |  |
| 5 | Número(s) de identificação do IVA | Código do País: a2 Número de identificação do IVA: an..15 | N | 99x | O formato do número de identificação para efeitos de IVA é definido no artigo 215.º da Diretiva 2006/112/CE do Conselho relativa ao sistema comum do imposto sobre o valor acrescentado. |
| 6 | Estatuto jurídico | an..50 | N | 1x |  |
| 7 | Dados de contacto | Nome da pessoa de contacto: an..70 Rua e número: an..70 Código postal: an..9 Localidade: an..35 telefone: an..50 fax: an..50 Endereço de correio eletrónico an.. 50 | N | 9x |  |
| 8 | Número de identificação único de um país terceiro | an..17 | N | 99x |  |
| 9 | Consentimento para a divulgação dos dados pessoais enumerados nos pontos 1, 2 e 3 | n1 | S | 1x |  |
| 10 | [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) Nome abreviado**◄** | an..70 | N | 1x |  |
| 11 | Data de constituição | n8 [**►M1**](http://publications.europa.eu/resource/celex/32017R0989) (aaaammdd)**◄** | N | 1x |  |
| 12 | Tipo de pessoa | n1 | S | 1x |  |
| 13 | Principal atividade económica | an4 | S | 1x |  |
| 14 | Data de início do número EORI | n8 (aaaammdd) | N | 1x |  |
| 15 | [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) Data de fim de validade do número EORI**◄** | n8 (aaaammdd) | N | 1x |  |
