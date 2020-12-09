### 2. O segundo componente (an..35)

O número de identificação do documento utilizado ou outra referência reconhecível do documento devem ser aqui indicados.

No caso [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) do MRN**◄** ser referido no documento anterior, o número de referência deve ter a seguinte estrutura:

| Campo | Conteúdo |  | Formato | Exemplos |
| --- | --- | --- | --- | --- |
| 1 | Dois últimos dígitos do ano da aceitação formal da declaração (AA) |  | n2 | 15 |
| 2 | Identificador do país onde a declaração/prova do estatuto aduaneiro das mercadorias UE/notificação é apresentada (código de país alfa 2) |  | a2 | RO |
| 3 | Identificador único de mensagem por ano e país |  | an12 | 9876AB889012 |
| 4 | Identificador do procedimento |  | a1 | B |
| 5 | Dígito de controlo |  | an1 | 5 |

Preencher os campos 1 e 2 como acima indicado.

O campo 3 deve ser preenchido com um código que identifica a mensagem em causa. A forma como o campo é utilizado é da responsabilidade das administrações nacionais, embora cada mensagem manuseada num dado ano no país em causa deva ter um número único em relação ao procedimento em causa.

As administrações nacionais que pretendam incluir o número de referência da estância aduaneira competente no NRM podem utilizar, no máximo, os primeiros seis caracteres para o representar.

O campo 4 deve ser preenchido com um identificador do procedimento, tal como definido no quadro infra.

Indicar no campo 5 um valor que corresponda ao dígito de controlo para todo o NRM. Este campo permite detetar erros aquando da captação de todo o NRM.

Códigos a utilizar no campo 4 Identificador do procedimento:

| Código | Regime | Colunas correspondentes no quadro do Título I, Capítulo 1 |
| --- | --- | --- |
| A | Apenas exportação | B1, B2, B3 ou C1 |
| B | Declaração sumária de saída e de exportação | Combinações de A1 ou de A2, com B1, B2, B3 ou C1 |
| C | Apenas declaração sumária de saída | A1 ou A2 |
| D | Notificação de reexportação | A3 |
| E | Expedição de mercadorias em relação com os territórios fiscais especiais | B4 |
| J | Apenas declaração de trânsito | D1, D2 ou D3 |
| K | Declaração de trânsito e declaração sumária de saída | Combinações de D1, D2 ou D3 com A1 ou A2 |
| L | Declaração de trânsito e declaração sumária de entrada | Combinações de D1, D2 ou D3 com F1a, F2a, F3a, F4a ou F5 |
| M | Prova do estatuto aduaneiro de [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) mercadorias UE**◄**/ [**►C2**](http://publications.europa.eu/resource/celex/32015R2447R%2802%29) manifesto aduaneiro das mercadorias**◄** | E1, E2 |
| R | Apenas declaração de importação | H1, H2, H3, H4, H6 ou I1 |
| S | Declaração de importação e declaração sumária de entrada | Combinações de H1, H2, H3, H4, H6 ou I1 com F1a, F2a, F3a, F4a ou F5 |
| T | Apenas declaração sumária de entrada | F1a, F1b, F1c, F1d, F2a, F2b, F2c, F2d, F3a, F3b, F4a, F4b, F4c ou F5 |
| U | Declaração de depósito temporário | G4 |
| V | Introdução de mercadorias em relação com os territórios fiscais especiais | H5 |
| W | Declaração de depósito temporário e declaração sumária de entrada | Combinações de G4 com F1a, F2a, F3a, F4a ou F5 |
