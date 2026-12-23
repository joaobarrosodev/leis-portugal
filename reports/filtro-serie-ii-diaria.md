# Filtro da recolha diária da 2.ª Série

Medido a 23/12/2026. A atualização diária passa a trazer portarias, resoluções, despachos normativos e declarações de retificação da 2.ª Série (e os extratos). Muitos destes atos têm nomes de pessoas, por isso cada um passa por um filtro antes de entrar no `data/`.

## O que o filtro faz

- O ato entra inteiro ou fica retido inteiro. Nada é cortado.
- Na dúvida, retém: nomes, palavras com maiúscula que não estão no vocabulário do DRE (`config/palavras-comuns.txt`), moradas com número de porta, telefones, e-mails que não sejam de um serviço, NIF e outros identificadores, júris, listas de nomes, currículos e atos sobre uma pessoa (louvor, nomeação, condecoração).
- O único nome aceite é o de quem assina no exercício de um cargo público, na linha da assinatura.
- Um ato só com PDF também fica retido, porque não há texto para verificar.
- Os retidos ficam em `reports/dre-2serie-com-nomes.jsonl` com o caminho no DRE, a data e o tipo do que se encontrou, sem nomes. O `collect dre --missing` e o `--referenced` deixam de os trazer.

## O que se mediu

O filtro foi afinado com atos de 2023 a 2025. As medições são noutros anos, em atos que já estavam no acervo.

| Conjunto | Versão do filtro | Atos | Passam | Retidos | Particulares encontrados nos que passam |
|---|---|--:|--:|--:|--:|
| 2026, amostra aleatória | congelada antes da medição | 300 | 141 | 159 | 0 nomes, moradas ou contactos |
| 2026, os restantes | a mesma | 1.111 | 544 | 567 | 0 |
| 2022, todos | final | 1.568 | 848 | 720 | 0 |

Como se verificou:
- **Amostra de 300:** li os 141 que passaram numa vista reduzida (todas as frases com maiúsculas, números longos ou @). Num ato muito longo sobre provas de exame só vi o início.
- **Restantes de 2026 e 2022:** não li os textos. Revi a lista das expressões com maiúscula que incluem um nome conhecido ou uma palavra rara (555 e 655 expressões), mais as moradas e os e-mails.

O que a medição de 2026 mostrou, e que mudou o filtro:
- Um ato que passou tinha um perfil profissional sem nome. O filtro passou a reter currículos.
- Um nome com «da» no meio não foi reconhecido. Era o de um titular de cargo a assinar, mas podia ter sido outro. Está corrigido.

A versão final, com estas correções, foi medida em 2022, que não serviu para nada disto. Nos 1.411 atos de 2026 retém 718 (51 %).

## Ressalvas

- 0 em 848 é compatível com uma taxa real até cerca de 0,35 % (limite de 95 %), e só se a revisão da lista não tiver falhado nada.
- Um nome feito só de palavras comuns, que o filtro também não visse, não apareceria na lista revista.
- O vocabulário foi tirado de atos de 2015 a 2025, que incluem 2022, por isso a medição de 2022 pode ser um pouco otimista: uma palavra rara de 2022 pode já lá estar. A de 2026 não tem esse problema.
- Os atos medidos estavam no acervo, e o DRE tem mais do que os que lá estão.
- O filtro retém de mais: cerca de 25 dos 159 retidos da amostra não tinham nenhuma pessoa viva (contagem aproximada, minha). Os retidos podem ser revistos e pedidos um a um.

## Ensaio com o DRE

A 23/12, numa pasta à parte, com os números de 21 e 22 de dezembro: 12 atos listados, 7 gravados, 5 retidos, 0 falhas, em 72 segundos. Vi os 7 gravados: só têm os nomes de quem assina. Reler a semana anterior acrescenta um pedido por dia e outro por número do Diário.
