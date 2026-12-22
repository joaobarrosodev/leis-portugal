# Jornal Oficial dos Açores: porque falta o texto e o que se consegue obter (22/12/2026)

## Resumo

- **A causa é a fonte.** Os 23.980 registos vêm do catálogo que o DRE guarda. Em 20.150 (84 %) esse catálogo não tinha texto nem PDF em outubro.
- **O DRE pôs entretanto texto em 364 deles**, quase todos de 2019. Com esses, a cobertura passa de 16,0 % para 17,5 %.
- **O resto está no site oficial, em números completos do jornal.** A página inicial e os PDF por ato de <https://jo.azores.gov.pt/> respondem com uma verificação anti-robô, que não se contornou. Mas os PDF de `/pdf/jornais/` abrem sem verificação nenhuma, e o `robots.txt` não proíbe nada.
- **De 2002 em diante os PDF têm texto; de 1977 a 2001 são imagem** e precisam de OCR (um número por ano, 1977 a 2020).

## O que falta, por década de publicação

| Década | Sem texto nem PDF (outubro) | Com algum texto (outubro) |
|---|--:|--:|
| 1970 | 918 | 0 |
| 1980 | 5.834 | 2 |
| 1990 | 6.596 | 0 |
| 2000 | 3.707 | 173 |
| 2010 | 2.935 | 778 |
| 2020 | 158 | 2.877 |

A estes juntam-se dois registos com a data 1914 (Resoluções n.os 101/2014 e 103/2014): o erro é do catálogo do DRE, que dá `1914-05-30` a atos assinados em maio de 2014.

São sobretudo resoluções (8.485), despachos normativos (6.617) e portarias (3.798). Nem tudo o que conta como «com algum texto» é o ato completo: 724 registos sem PDF têm um corpo com menos de 400 caracteres, muitas vezes só o sumário.

## O texto novo no DRE

Pediu-se de novo a ficha dos 1.209 registos vazios publicados de 2015 em diante, com um processo e o ritmo do coletor.

| Ano | Vazios | Já com texto e PDF |
|---|--:|--:|
| 2015 a 2017 | 367 | 0 |
| 2018 | 342 | 23 |
| 2019 | 342 | 285 |
| 2020 | 102 | 43 |
| 2021 | 45 | 12 |
| 2022 | 1 | 1 |
| 2023 a 2025 | 10 | 0 |

- 7 dos 1.209 vieram com a página vazia (4 de 2019, 2 de 2020 e 1 de 2024, contados como sem texto).
- **Até 2014 só se viu uma amostra:** 137 registos, nenhum com texto. Isto não exclui que haja alguns: com 0 em 137, até cerca de 2 % ainda é compatível com a amostra.
- 187 dos 364 textos remetem para anexos em PDF («Aceder ao PDF»), que o texto do DRE não traz.

## Nomes de pessoas

Passou-se a limpeza comum (`leis-portugal anonimizar`, com o spaCy) nos 364:

- **273 sem nenhum corte.** Podem entrar com o texto oficial tal e qual. Lista: [`acores-texto-novo-sem-cortes.jsonl`](acores-texto-novo-sem-cortes.jsonl).
- **91 por rever.** 77 com cortes, 3 com cortes e texto com muitas palavras desconhecidas, 11 só com muitas palavras desconhecidas. Lista: [`acores-texto-novo-por-rever.jsonl`](acores-texto-novo-por-rever.jsonl).

Procuraram-se depois, nos primeiros 337 textos já limpos, sequências de nomes que começassem por um nome próprio da lista. Ficaram governantes e dirigentes que assinam, dois nomeados para cargos públicos e o autor de uma embarcação tradicional. É uma procura por padrão, não uma leitura integral: um nome fora da lista de nomes próprios escapa-lhe.

A limpeza também corta o que não devia: «Madalena» (o concelho do Pico) foi cortada 16 vezes, e um cargo saiu em iniciais. Num ato legal isso estraga o texto, por isso os 91 não devem entrar com os cortes automáticos.

## Como aplicar

No checkout principal, quando o Mac estiver livre (são 273 atos, poucos minutos):

```
leis-portugal collect dre --refs reports/acores-texto-novo-sem-cortes.jsonl
```

Experimentou-se com 2 atos: os registos passaram a ter o texto, o PDF e as notas corrigidas. Não se gravou nada no `data/`. Depois é preciso validar, e medir antes de o índice mudar.

## Os números completos no site oficial

O endereço é `https://jo.azores.gov.pt/pdf/jornais/<série>-<ano>-<número>-S<suplemento>.pdf`, por exemplo [`I-2005-003-S0.pdf`](https://jo.azores.gov.pt/pdf/jornais/I-2005-003-S0.pdf). `S0` é o número principal e `S1` o primeiro suplemento.

Pediu-se um número da I Série por ano, de 1976 a 2020, sorteado entre os que têm atos sem texto, a 2 segundos por pedido:

- **44 dos 45 abriram.** Só falhou o de 1976 (404).
- **2002 a 2020: os 19 têm texto.** 1977 a 2001: os 25 são imagem, com 15 páginas em média.
- Também abriram os 4 suplementos e os 2 números da II Série (1985 e 1999) que se experimentaram.

**Os atos que faltam estão lá?** Procurou-se o número de cada ato em falta no texto do jornal (padrão `n.º NN/AA`, sem ver o tipo nem ler o ato):

| | Atos em falta nesses números | Encontrados |
|---|--:|--:|
| 2002 a 2020, texto do PDF | 81 | 73 |
| 7 números de 1977 a 2001, OCR do Tesseract | 61 | 44 |

Muitos dos não encontrados estão nos suplementos (por exemplo, as Resoluções n.os 195-A/98 e 49-A/2001), que a procura não abriu. O OCR lê bem o corpo, mas falha palavras nos sumários; não se mediu a taxa de erro.

**O que falta, em volume:**

| Época | Atos | Números do jornal (sem contar suplementos à parte) |
|---|--:|--:|
| 2002 em diante | 5.592 | 2.052 |
| 1976 a 2001 | 14.192 | 1.233 |
| Data errada (1914) | 2 | 1 |

## O que falta fazer

1. **Confirmar as condições.** Leu-se o `robots.txt`; os termos do site não, porque a página está atrás da verificação. O artigo 16.º do Decreto Legislativo Regional n.º 25/2003/A diz que a edição é «um serviço público, de acesso universal e gratuito», e os textos legais não são protegidos pelo direito de autor (artigo 8.º, n.º 1, do CDADC). A recolha da fonte nova decide-a quem mantém o projeto.
2. **Coletor** dos números completos, a 2 segundos por pedido, que para se aparecer a verificação. Grava em `recolhas/`, fora do git.
3. **Cortar cada ato** dentro do número e conferir o corte. É a parte com mais risco de erro.
4. **Limpar os nomes e medir** o que escapa, antes de qualquer texto entrar no repositório.

Começar por 2002 em diante: tem texto e não precisa de OCR. O João decidiu a 22/12 não pedir uma cópia ao Jornal Oficial.
