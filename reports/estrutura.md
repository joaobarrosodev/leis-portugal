# Estrutura, entrada em vigor e vigência: cobertura

Gerado por `leis-portugal structure --dry-run` em 2026-12-07. Nenhum registo foi alterado.

## Artigos

| | Diplomas | % dos com texto |
| --- | --: | --: |
| Registos portugueses e regionais | 406.121 | |
| Com texto | 310.201 | 100% |
| Com artigos identificados (artigos, bases ou cláusulas) | 96.288 | 31,0% |
| Só com números do dispositivo (`1.º`, `1 -`) | 74.436 | 24,0% |
| Artigos só nos anexos | 1.889 | 0,6% |
| Sem divisão (texto único) | 137.588 | 44,4% |

- Diplomas com artigos identificados por títulos `######` (o que o export conta hoje): 63.731; só em texto corrido (novos): 105.967.
- Em vigor com texto: 141.904; com artigos: 45.884 (32,3%); com artigos ou números: 85.731 (60,4%).
- Artigos com id: 1.786.104; números com id: 400.997.
- Diplomas com anexos com artigos: 10.577; com numeração repetida na mesma parte (chave `art-5-2`): 1.592; com ids repetidos: 0.

## Entrada em vigor

| | Diplomas | % dos com texto |
| --- | --: | --: |
| Data calculada a partir da cláusula | 41.519 | 13,4% |
| Só a regra (não dá para calcular) | 10.665 | 3,4% |
| Regra supletiva (5.º dia após a publicação) | 52.443 | 16,9% |
| Sem cláusula e sem regra supletiva | 205.574 | 66,3% |

- Produção de efeitos: 13.730 com data; 5.876 só com a regra.
- Com fim de vigência no texto: 273; com cláusulas parciais (só alguns artigos): 25.765.

Regras mais frequentes que ficam sem data:

- 174 × no dia útil seguinte ao da sua publicação no diário da república
- 170 × no dia útil seguinte ao da sua publicação
- 161 × no primeiro dia útil seguinte ao da sua publicação no diário da república
- 127 × no dia seguinte ao da sua assinatura
- 116 × no primeiro dia útil seguinte ao da sua publicação
- 108 × na data da sua assinatura
- 108 × no primeiro dia útil seguinte à sua publicação no diário da república
- 96 × no primeiro dia útil após a sua publicação no diário da república
- 95 × no N.º dia útil seguinte ao da sua publicação
- 89 × no primeiro dia útil do mês seguinte ao da sua publicação
- 81 × no dia seguinte ao da sua aprovação
- 80 × após publicação no diário da república
- 78 × no ano letivo N/N
- 73 × no dia útil seguinte à sua publicação no diário da república
- 70 × no N.º dia útil do mês seguinte ao da sua publicação

Por jurisdição e série:

| | Com data | Só regra | Supletiva | Sem cláusula |
| --- | --: | --: | --: | --: |
| portugal / série I | 23.372 | 3.359 | 52.443 | 86.978 |
| portugal / série II | 13.306 | 6.960 | 0 | 112.044 |
| regional / série ? | 0 | 0 | 0 | 5 |
| regional / série I | 4.757 | 334 | 0 | 6.117 |
| regional / série II | 84 | 12 | 0 | 430 |

## Vigência desconhecida

Diplomas com `legal_status: unknown`: 205.058. Estado proposto com prova: **700** (not_in_force: 27, repealed: 673).

| Categoria | Diplomas |
| --- | --: |
| Caducado (vigência temporária já passada, sem alterações) | 27 |
| Provas em conflito (o mesmo revogador, total e parcial) | 7 |
| Só PDF e anterior a 1960: histórico, fora do índice de lei atual | 61.891 |
| Só revogação parcial: o resto continua desconhecido | 169 |
| Revogação sem âmbito conhecido (relação sem etiqueta) | 51 |
| Revogado (prova de revogação total) | 673 |
| Sem prova | 142.240 |

Revogações lidas nas normas revogatórias: 17.639 (sobre 15.542 diplomas).

Precisão das provas de revogação total nos diplomas cujo estado o DRE conhece:

| Prova | DRE: revogado | DRE: sem vigência | DRE: em vigor | Concordam |
| --- | --: | --: | --: | --: |
| Norma revogatória (texto) | 295 | 9.604 | 832 | 92,2% |
| Relação do DRE (etiqueta) | 0 | 20.605 | 1.132 | 94,8% |

**Texto contra o DRE.** 740 diplomas que o DRE dá em vigor têm uma revogação total lida na norma revogatória de outro diploma do acervo (747 provas). Cada prova tem um segmento: a identidade do diploma ligado (o número do rótulo, a data citada até 20 dias antes da publicação, a entidade e a série) e os sinais contra (alteração registada no DRE depois do revogador, outro revogador ou revogação parcial no DRE, repristinação, declaração de retificação, "legislação em contrário").

| Segmento | Provas | Amostra às cegas | Certos | Precisão ponderada | Wilson 95 % |
| --- | --: | --: | --: | --: | --: |
| a: identidade confirmada (número e data), nacional, sem sinais contra | 514 | 95 | 89 | 93,6% | 86,7% – 97,0% |
| b: só o número confirmado (sem data citada), nacional, sem sinais contra | 34 | 29 | 22 | 75,9% | 57,9% – 87,8% |
| c: algum sinal contra (identidade suspeita, série, alteração posterior, conflito no DRE, repristinação, retificação) ou regional | 199 | 26 | 16 | 61,4% | 41,6% – 78,0% |

Amostra de 2026-11-14 (seed 20261114, 150 casos nunca verificados, estratificada por segmento e tipo): verificadores às cegas e auditoria de todos os "não" e de 20 "sim" (43 de 45 concordam; prevalece a auditoria). A primeira amostra (2026-11-13, 113 casos: 78 certos, 69,0%) serviu para afinar a regra e não conta para a medida. Os erros que ficam: outro diploma com o mesmo número e data próxima (só a matéria os distingue), ressalvas de situações em curso noutro artigo e revogações diferidas. Nenhum segmento chega aos 98%: o estado do DRE não se substitui por esta prova. Só os casos verificados entram, como prova manual (`vigencia-manual.jsonl`). Lista, segmentos e veredictos: `vigencia-texto-contra-dre.jsonl`.

As propostas, com as provas e a proveniência de cada uma, estão em `vigencia-proposta.jsonl`.

### Como se resolve com prova

- **Só uma revogação total fixa o estado** (`repealed`). Conta a norma revogatória de outro diploma do acervo ("É revogado o [Decreto-Lei n.º 253/86]…", com a ligação ao diploma) e a etiqueta da relação do DRE ("Revogado pelo DEC LEI…"). Proveniência: `norma revogatória: <id do revogador>#<artigo>` ou `DRE repealed_by: <id>`.
- **Revogação parcial não resolve**: "os artigos 3.º e 5.º do…" ou "Revogado o nº 5 pela…" ficam registados como prova, mas o resto do diploma continua de vigência desconhecida (não se conclui que está em vigor).
- **Revogações condicionais ou diferidas não contam** ("a partir da entrada em vigor da portaria…", "mantido transitoriamente…"), e uma ligação noutro papel ("na redação dada pelo…", "aprovado pelo…") também não.
- **Relação `repealed_by` sem etiqueta**: não diz se é total ou parcial; fica "por confirmar" até haver o texto do revogador.
- **Caducidade**: só quando o próprio diploma fixa o fim ("vigora até 31 de dezembro de 2013"), a data já passou e o diploma não foi alterado depois (uma alteração pode ter prorrogado a vigência). Proveniência: `cláusula de vigência: <artigo>`.
- **Declarações de retificação** não têm vigência própria: seguem o diploma retificado (relação `corrects`).
- **Só PDF e anteriores a 1960**: sem texto não há prova; ficam marcados como históricos e saem do índice de lei atual, sem mudar `legal_status`.
- Ao escrever nos registos, o estado proposto vai para `legal_status` e as provas para `legal_status_basis`; um conflito entre provas (total num lado, parcial noutro) não muda nada.

### Em vigor por inferência (sem revogação conhecida)

É a única regra que dá um estado sem prova. O DRE deixou de preencher a vigência nos diplomas de 2014 em diante; esta regra dá-os como `in_force` quando nada diz o contrário:

> Diploma legislativo da 1.ª Série publicado de 2014 em diante, com texto, sem revogação conhecida (nenhuma relação «revogado por» no DRE e nenhuma norma revogatória lida no acervo), sem vigência limitada no sumário ou no texto e com a data de entrada em vigor, quando conhecida, já passada.

- **Marca:** `legal_status_basis.source: sem_revogacao_conhecida`, `inferred: true`, `dre_status: unknown` e a regra em `rule`. Não há provas (`evidence` vazio): é a falta delas que a regra usa.
- **Desfaz-se sozinha:** se aparecer uma revogação, uma caducidade ou um estado do DRE, o estado inferido sai. `leis-portugal structure --sem-vigencia-inferida` devolve todos a `unknown`.
- **Diplomas:** 1.897 (decreto-legislativo-regional: 321, decreto-lei: 917, decreto-regulamentar: 49, lei: 583, lei-organica: 27).
- **Ficam de fora, de vigência desconhecida:** com a entrada em vigor ainda por chegar: 5; anteriores a 2014: 7; com alguma prova de revogação ou caducidade, mesmo parcial: 45; temporários pelo sumário: 348; com vigência limitada no próprio texto: 140.
- **Amostra conferida (2026-11-20):** 300 diplomas ao acaso, 283 aceites pela regra; 0 com revogação e 1 com vigência limitada que a regra não viu (Lei n.º 51/2023: lei de política criminal para o biénio de 2023-2025, já findo; a regra do sumário foi alargada depois). Limite superior do erro a 95 %: 1,7 %.
- **O que quer dizer:** que não se conhece revogação nem caducidade. Um ato de alteração fica «em vigor» mesmo com o conteúdo já gasto.
- Lista: `vigencia-inferida.jsonl`.

## Validação do parser contra os consolidados do DRE

Amostra: 167 diplomas consolidados (de 8.685), comparando os artigos do parser com os fragmentos de artigo dos `.versoes.json`.

| Texto | Diplomas | Mesmo n.º de artigos | Números e epígrafes iguais | Mesmas partes | Epígrafes iguais |
| --- | --: | --: | --: | --: | --: |
| Atual (`.md`) | 167 | 95,8% | 95,2% | 99,4% | 6.251 de 6.473 |
| Original (1.ª versão) | 145 | 97,9% | 97,9% | 97,9% | 5.647 de 5.782 |

Diferenças (texto atual):

- `data/portugal/decretos-leis/2007/decreto-lei-8-2007.md`: parser 27, DRE 25; primeira diferença: {"posicao": 1, "parser": ["", "2.º", "Âmbito de aplicação"], "dre": ["", "3.º", "Modelos"]}
- `data/portugal/decretos-leis/2015/decreto-lei-4-2015.md`: parser 213, DRE 212; primeira diferença: {"posicao": 106, "parser": ["Anexo — CÓDIGO DO PROCEDIMENTO ADMINISTRATIVO", "96.º", "Objeto"], "dre": ["Anexo — CÓDIGO DO PROCEDIMENTO ADMINISTRATIVO", "97.º", "Petições"]}
- `data/portugal/decretos-leis/2018/decreto-lei-33-2018.md`: parser 184, DRE 183; primeira diferença: {"posicao": 168, "parser": ["", "169.º", "Alteração à Portaria n.º 145/2014, de 16 de julho"], "dre": ["", "170.º", "Alteração à Portaria n.º 283/2014, de 31 de dezembro"]}
- `data/portugal/decretos-leis/2021/decreto-lei-113-2021.md`: parser 35, DRE 34; primeira diferença: {"posicao": 13, "parser": ["", "14.º", "Organização"], "dre": ["", "15.º", "Serviços locais de saúde mental"]}
- `data/portugal/decretos/1980/decreto-50-80.md`: parser 51, DRE 51; primeira diferença: {"posicao": 26, "parser": ["Convention on International Trade in Endangered Species of Wild Fauna and Flora", "I", "Definitions"], "dre": ["Convention on International Trade in Endangered Species of Wild Fauna and Flora", "Article I", "Definitions"]}
- `data/portugal/leis/2021/lei-36-2021.md`: parser 56, DRE 54; primeira diferença: {"posicao": 16, "parser": ["", "17.º", "Norma transitória"], "dre": ["", "18.º", "Referências legais"]}
- `data/portugal/portarias/2004/portaria-786-2004.md`: parser 0, DRE 10; primeira diferença: null
- `data/portugal/resolucoes-conselho-ministros/1997/resolucao-conselho-ministros-13-97.md`: parser 1, DRE 8; primeira diferença: {"posicao": 0, "parser": ["", "6.º", "Natureza e cálculo dos incentivos a fundo perdido"], "dre": ["", "1.º", "Candidaturas"]}
