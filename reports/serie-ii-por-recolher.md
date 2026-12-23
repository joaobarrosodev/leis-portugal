# 2.ª Série do Diário da República: o que falta recolher

Estado a 23/12/2026. O índice de 2015 a 2021 está lido (contagem). Os outros anos vêm de uma amostra e mudam quando o índice acabar.

## Contagem de 2015 a 2021

Leram-se os 1.827 dias úteis, sem falhas: 396.482 atos. Faltam os sábados e domingos.

| Tipo | No Diário | No acervo | Em falta |
|---|--:|--:|--:|
| Avisos (com extratos) | 135.440 | 628 | 134.812 |
| Despachos (com extratos) | 95.770 | 578 | 95.192 |
| Declarações de retificação | 7.299 | 8 | 7.291 |
| Portarias | 5.477 | 49 | 5.428 |
| Deliberações | 3.844 | 14 | 3.830 |
| Editais | 8.914 | 8.614 | 300 |
| Diretivas | 121 | 18 | 103 |
| Regulamentos | 6.673 | 6.581 | 92 |

Os despachos normativos, os regulamentos da CMVM e os avisos do Banco de Portugal estão no acervo, com uma exceção (um despacho normativo). Faltam também 3 resoluções e 13 declarações. As deliberações em extrato (7.074), os louvores, os acórdãos e os contratos não são tipos do vocabulário e ficam fora desta conta, tal como os anúncios de contratação pública.

Dos avisos, despachos, deliberações e restantes tipos sobretudo da 2.ª Série em falta, a triagem pelo sumário põe 11.914 em «regras», 3.862 em «consulta pública» e 172.703 em «pessoas». Das portarias em falta, 1.482 ficam em «pessoas».

## Os sitemaps do DRE não servem de total

A conta que tínhamos (693 mil atos em falta) usa os sitemaps públicos do DRE. Comparou-se essa lista com o sumário de 121 números do Diário, de dias úteis ao acaso entre 1980 e 2026:

| Anos | Avisos na amostra | Nos sitemaps | Despachos na amostra | Nos sitemaps |
|---|--:|--:|--:|--:|
| 2000-2004 | 811 | 16 | 1.197 | 1.129 |
| 2005-2009 | 923 | 112 | 1.379 | 1.261 |
| 2010-2014 | 821 | 88 | 633 | 632 |
| 2015-2019 | 644 | 8 | 545 | 197 |
| 2020-2021 | 170 | 0 | 86 | 30 |
| 2022-2026 | 912 | 912 | 409 | 409 |

Contam-se avisos e despachos, inteiros e em extrato. Desde 2022 os sitemaps estão completos nesta amostra.

**Estimativa do que falta:** cerca de 1,24 milhões de avisos e despachos desde 1977 (intervalo de 95 %, por reamostragem dos dias: 1,08 a 1,40 milhões). De 2020-2021 só há 2 dias na amostra, e os sábados e domingos ficaram de fora. O índice completo substitui esta estimativa por uma contagem.

## Também faltam tipos principais

Os tipos principais estavam dados como completos face aos sitemaps. Na 2.ª Série não estão:

| Tipo | Atos na amostra | No acervo |
|---|--:|--:|
| Portarias | 230 | 175 |
| Declarações de retificação | 190 | 125 |
| Outros tipos principais | 17 | 17 |

Das 49 portarias de 2015 a 2019 faltam 47. Das deliberações da amostra faltam 77 em 255, e dos editais 8 em 208.

**Na 1.ª Série não faltou nada:** 96 dias ao acaso, de 1911 a 2026, com 623 atos dos tipos principais, todos no acervo.

## Como se separam as regras gerais dos atos sobre pessoas

O sumário de cada número do Diário traz, num só pedido, o tipo, o emissor, o sumário e o caminho de cada ato. A triagem (`leis_portugal.sources.dre.serie2.classify`) lê só o sumário e dá uma de sete classes: regras, consulta pública, competências (delegações), ensino (planos de estudos), pessoas, outros e sem sumário.

- **Avisos e despachos com sumário, na amostra (n = 5.829):** cerca de 4 % ficam em «regras» e cerca de 78 % em «pessoas».
- **Medida em atos que não serviram para a desenhar:** 200 avisos e despachos ao acaso por classe, de 2020, 2021 e 2026, de dias fora da amostra, lidos sem ver a classe. Só leu um leitor (o Claude), e só o sumário.

  | Classe dada | Lidos | Com regras gerais |
  |---|--:|--:|
  | regras | 50 | 42 |
  | outros | 50 | 7 |
  | pessoas | 60 | 0 |
  | competências e ensino | 20 | 0 |

  Os 20 de «consulta pública» eram todos consultas públicas. Zero em 60 não prova que não haja nenhum: a taxa real pode ir até cerca de 5 %. Falta medir os anos anteriores a 2020.
- **«Outros» não se deve deitar fora:** 7 em 50 traziam regras gerais que o sumário não mostra bem (por exemplo, uma declaração de situação de alerta).
- **Sem sumário:** nos dias da amostra até 2004 nenhum aviso ou despacho tem sumário, e em 2005-2009 falta em cerca de 30 %. Aqui o índice só dá o emissor e o título, e é preciso outro critério.

## Ordem proposta

1. portarias e outros tipos principais em falta;
2. regras gerais e consultas públicas;
3. outros, competências e ensino;
4. atos sem sumário, depois de haver um critério;
5. atos sobre pessoas: só com decisão de quem mantém o projeto.

A 2 segundos por pedido são cerca de 43 mil atos por dia. A estimativa para as regras gerais e consultas públicas com sumário é de cerca de 40 mil atos, ou seja, cerca de um dia. Os 1,24 milhões seriam cerca de um mês.

Os sumários e os textos trazem nomes de particulares. Ficam em `recolhas/dr-serie2/`, fora do git, até a limpeza de nomes, contactos e identificadores estar feita e medida.
