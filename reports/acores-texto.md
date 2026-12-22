# Jornal Oficial dos Açores: porque falta o texto e o que se consegue obter (22/12/2026)

## Resumo

- **A causa é a fonte.** Os 23.980 registos vêm do catálogo que o DRE guarda. Em 20.150 (84 %) esse catálogo não tinha texto nem PDF em outubro.
- **O DRE pôs entretanto texto em 364 deles**, quase todos de 2019. Com esses, a cobertura passa de 16,0 % para 17,5 %.
- **O resto só está no site oficial**, <https://jo.azores.gov.pt/>, que responde com uma verificação anti-robô, também nos PDF. Não se contornou e não se recolheu nada de lá.
- **Por isso não se sabe** quanto do que falta tem texto no PDF e quanto é digitalizado: não se abriu nenhum PDF antigo. Também não se confirmou que o site tenha os números anteriores a 2007.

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

## O que falta decidir

O caminho para os restantes ~19.800 é pedir à edição do Jornal Oficial (Governo Regional) uma cópia em bloco ou o acesso automático. O artigo 16.º do Decreto Legislativo Regional n.º 25/2003/A, na redação atual, diz que a edição é «um serviço público, de acesso universal e gratuito». Um rascunho, por enviar:

> Assunto: Cópia em bloco do Jornal Oficial da Região Autónoma dos Açores
>
> O leis-portugal é um projeto aberto e gratuito que reúne legislação portuguesa em texto pesquisável, com ligação à fonte oficial. Temos a referência de cerca de 19.800 atos publicados no Jornal Oficial entre 1976 e 2025, mas não o texto.
>
> O sítio jo.azores.gov.pt tem uma verificação que impede o acesso automático, e respeitámo-la. Pedimos, por isso, uma destas soluções: uma cópia dos números da I Série em PDF ou texto, ou autorização para os descarregar a um ritmo que nos indiquem.
>
> Pedimos também que nos digam as condições de reutilização e se os números mais antigos existem em formato digital. Indicaremos sempre o Jornal Oficial como fonte.
