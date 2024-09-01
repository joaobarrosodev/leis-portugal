#### Coerência

16. Os dados transmitidos num quadro devem ser internamente coerentes. Os valores transmitidos para a mesma variável em diferentes quadros de dados devem ser coerentes do ponto de vista numérico quando tenham o mesmo prazo ou quando devam ser retransmitidos no mesmo prazo com outros quadros.

17. A soma dos valores trimestrais de uma variável não corrigida de efeitos sazonais e de calendário num quadro com dados trimestrais deve ser numericamente coerente, para qualquer ano de referência, com a mesma variável num quadro correspondente com dados anuais, se os quadros correspondentes tiverem o mesmo prazo.

| Código | Lista de variáveis | Dados T t+2/(3) meses | Dados A t+2/(3)/9 meses | Repartição | Unidade |
| --- | --- | --- | --- | --- | --- |
| B.1*g | Produto interno bruto a preços de mercado | x | x |  | CUP, PYP, CLV |
| Principais agregados da produção |  |  |  |  |  |
| B.1g | Valor acrescentado bruto a preços de base | x | x | A*10 | CUP, PYP, CLV |
| D.21 – D.31 | Impostos (líquidos de subsídios) sobre produtos | x | x |  | CUP, PYP, CLV |
| D.21 | Impostos sobre os produtos | o | t+9 |  | CUP, PYP, CLV |
| D.31 | Subsídios aos produtos | o | t+9 |  | CUP, PYP, CLV |
| Principais agregados da despesa |  |  |  |  |  |
| B.1*g | Produto interno bruto a preços de mercado | x | x |  | CUP, PYP, CLV |
| P.3_S1 | Despesa de consumo final total | x | x |  | CUP, PYP, CLV |
| P.3_S14 | Despesa de consumo final das famílias (conceito interno) | x | x |  | CUP, PYP, CLV |
| Da qual | Repartições por durabilidade (DUR) |  |  |  |  |
|  | — Bens duradouros | x | x | DUR | CUP, PYP, CLV |
|  | — Outros bens e serviços | x | x | DUR | CUP, PYP, CLV |
|  | - - Bens semiduradouros | x | x | DUR | CUP, PYP, CLV |
|  | - - Bens não duradouros | x | x | DUR | CUP, PYP, CLV |
|  | - - Serviços | x | x | DUR | CUP, PYP, CLV |
| P.3_S.1M | Despesa de consumo final das famílias e das ISFLSF (conceito nacional) | x | x |  | CUP, PYP, CLV |
| P.3_S.14 | Despesa de consumo final das famílias (conceito nacional) | x | x |  | CUP, PYP, CLV |
| P.3_S.15 | Despesa de consumo final das ISFLSF | x | x |  | CUP, PYP, CLV |
| P.3_S.13 | Despesa de consumo final das administrações públicas | x | x |  | CUP, PYP, CLV |
| P.31_S.13 | Despesa de consumo individual das administrações públicas | x | x |  | CUP, PYP, CLV |
| P.32_S.13 | Despesa de consumo coletivo das administrações públicas | x | x |  | CUP, PYP, CLV |
| P.41 | Consumo individual efetivo | x | x |  | CUP, PYP, CLV |
| P.5 | Formação bruta de capital | x | x |  | CUP, PYP, CLV |
| P.51g | Formação bruta de capital fixo | x | x |  | CUP, PYP, CLV |
| Da qual | Repartições por tipo de ativo (AN_F6) |  |  |  |  |
| AN.111 | Habitações | x | x | AN_F6 | CUP, PYP, CLV |
| AN.112 | Outros edifícios e construções | x | x | AN_F6 | CUP, PYP, CLV |
| AN.113 + AN.114 | Maquinaria e equipamento + sistemas de armamento | x | x | AN_F6 | CUP, PYP, CLV |
| AN.1131 | Equipamento de transporte | x | x | AN_F6 | CUP, PYP, CLV |
| AN.1132 | Equipamento TIC | o | t+9 | AN_F6 | CUP, PYP, CLV |
| AN.1139 + AN.114 | Outra maquinaria e equipamento + sistemas de armamento | o | o | AN_F6 | CUP, PYP, CLV |
| AN.115 | Recursos biológicos cultivados | x | x | AN_F6 | CUP, PYP, CLV |
| AN.117 | Produtos de propriedade intelectual | x | x | AN_F6 | CUP, PYP, CLV |
| P.52 | Variação de existências | x | x |  | CUP, PYP |
| P.53 | Aquisições líquidas de cessões de objetos de valor | x | x |  | CUP, PYP |
| P.6 | Exportação de bens (FOB) e serviços | x | x | GEO | CUP, PYP, CLV |
| P.61 | Exportação de bens | o | o | GEO | CUP, PYP, CLV |
| P.62 | Exportação de serviços | o | o | GEO | CUP, PYP, CLV |
| P.7 | Importação de bens (FOB) e serviços | x | x | GEO | CUP, PYP, CLV |
| P.71 | Importação de bens | o | o | GEO | CUP, PYP, CLV |
| P.72 | Importação de serviços | o | o | GEO | CUP, PYP, CLV |
| B.11 | Saldo externo de bens e serviços | x | x |  | CUP, PYP |
| B.111 | Saldo externo de bens | o | o |  | CUP, PYP |
| B.112 | Saldo externo de serviços | o | o |  | CUP, PYP |
| Principais agregados do rendimento |  |  |  |  |  |
| B.2g + B.3g | Excedente de exploração bruto e rendimento misto bruto | x | x |  | CUP |
| D.2 - D.3 | Impostos líquidos de subsídios sobre a produção e a importação | x | x |  | CUP |
| D.2 | Impostos sobre a produção e a importação | x | x |  | CUP |
| D.3 | Subsídios | x | x |  | CUP |
| D.1 | Remuneração dos empregados a trabalhar em produção residente (conceito interno) | x | x | A*10 | CUP |
| D.11 | Ordenados e salários | x | x | A*10 | CUP |
| D.12 | Contribuições sociais dos empregadores | x | x | A*10 | CUP |
