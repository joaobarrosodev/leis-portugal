# Legislação portuguesa e europeia: o histórico das versões em git

Este ramo (`historico`) do leis-portugal tem as versões consolidadas de 11 070 diplomas, portugueses e da União Europeia, com um ficheiro por artigo e um commit por versão. Cada commit tem a data da versão e, como autor, o ato que a produziu. Assim:

- `git blame <artigo>` diz que ato escreveu cada parágrafo do artigo;
- `git log --follow <artigo>` lista todas as versões do artigo, com a data e o ato;
- `git log -- <pasta do diploma>` lista as versões do diploma.

É um ramo à parte, sem história em comum com o `main`: foi gerado a partir do [leis-portugal](https://github.com/joaobarrosodev/leis-portugal), com os dados até 2026-12-01 (commit 24964a2ffca (2026-11-30) da pasta `data/` do `main`), pelo script `scripts/historico_git.py` do `main`. A mesma entrada dá sempre os mesmos commits.

Para ter só este ramo: `git clone --single-branch --branch historico https://github.com/joaobarrosodev/leis-portugal.git leis-portugal-historico`.

**Os textos não têm valor oficial.** O que faz fé é o Diário da República e o Jornal Oficial da União Europeia. As versões consolidadas são do Diário da República Eletrónico (DRE) e do EUR-Lex; este ramo só as reorganiza. É informação jurídica, não consulta jurídica: não analisa nenhum caso concreto nem substitui um advogado.

## Exemplo

```
$ git log --follow --format='%ad  %an' --date=short -- portugal/leis/2009/lei-7-2009/anexo/artigo-0238.md
2012-08-01  Lei n.º 23/2012
2009-02-12  Lei n.º 7/2009

$ git blame -c --date=short portugal/leis/2009/lei-7-2009/anexo/artigo-0238.md
… (Lei n.º 7/2009    2009-02-12  3)1 - O período anual de férias tem a duração mínima de 22 dias úteis.
… (Lei n.º 23/2012   2012-08-01  9)4 - (Revogado).
```

O artigo 238.º do Código do Trabalho (o Código é o anexo da Lei n.º 7/2009) tem o texto original de 2009, e o n.º 4 foi revogado pela Lei n.º 23/2012, em vigor desde 1 de agosto de 2012.

## Como está organizado

Cada diploma é uma pasta, com o mesmo caminho que tem na pasta `data/` do leis-portugal (`portugal/<tipo>/<ano>/<diploma>/` ou `european_union/<tipo>/<ano>/<ato>/`). Dentro:

| Ficheiro | O que tem |
| --- | --- |
| `artigo-0001.md`, `artigo-0012-a.md`, `base-xii.md`… | Um artigo (ou base), com as notas da fonte («Alterado pelo/a …»). O número tem quatro algarismos para os ficheiros ficarem pela ordem. |
| `anexo/artigo-0001.md`… | Os artigos de um anexo, numa subpasta com o nome do anexo. É aí que estão os códigos aprovados por um diploma (o Código Civil é o anexo do Decreto-Lei n.º 47344, o Código do Trabalho o da Lei n.º 7/2009). |
| `preambulo.md`, `assinatura.md`, … | Os fragmentos com texto que não são artigos. |
| `indice.md` | O título e a estrutura (partes, títulos, capítulos, secções) pela ordem do texto, com uma ligação a cada ficheiro. Trocando cada ligação pelo ficheiro obtém-se o texto inteiro da versão. |
| `README.md` | O diploma, a fonte e a lista das versões. |

## Os commits

Há um commit por versão, por ordem de data de todos os diplomas juntos.

- **Data:** a data da versão. Nos diplomas portugueses é a data de entrada em vigor que o DRE dá à alteração; na primeira versão (o texto original) é a data de publicação. Na UE é a data da versão consolidada no EUR-Lex. O git não aceita datas anteriores a 1970: essas versões (454) têm a data 1970-01-01, e a data verdadeira está no campo `Data:` da mensagem.
- **Autor:** o ato que produziu a versão. No texto original, o próprio diploma. Quando uma versão junta vários atos com a mesma data de entrada em vigor, cada artigo cujas notas do DRE apontam para um só desses atos vai num commit desse ato, com a mesma data (1 015 commits destes, com 8 217 ficheiros); o resto vai num commit com o primeiro ato e «e mais N atos».
- **Quando não se sabe:** o autor é `leis-portugal (ato por identificar)`. Acontece em três casos, para não se atribuir a um ato o que ele pode não ter escrito:
  - uma versão sem ato identificado na fonte;
  - uma primeira versão que já é consolidada e junta o texto original com alterações anteriores que a fonte não separa;
  - a versão em que a fonte passa a dividir o texto em artigos, ou deixa de o dividir. Em muitos diplomas antigos o DRE dá o texto original num só bloco e as versões seguintes divididas em artigos; em centenas de atos da UE, a consolidação mais recente veio do EUR-Lex num só bloco. Nessa passagem todos os ficheiros mudam, e o commit fica do editor, com os atos da versão na mensagem.
- **Mensagem:** os atos (com o identificador e a ligação para o DRE ou o EUR-Lex), as modificações que a fonte regista e, no fim, os campos `Diploma:`, `Pasta:`, `Versao:` (o número da versão no histórico do diploma), `Data:`, `Versao-anterior:` e `Fonte:`, que se leem com `git log --format='%(trailers)'`.

## O que tem

Contagens da geração com os dados até 2026-12-01:

| | Total | Portugal | UE |
| --- | --: | --: | --: |
| Diplomas | 11 070 | 8 684 | 2 386 |
| Versões no ramo | 31 315 | 23 706 | 7 609 |
| … das quais o texto original | 10 197 | 8 369 | 1 828 |
| … primeira versão já consolidada (autor: o editor) | 872 | 315 | 557 |
| Versões seguintes (alterações) | 20 246 | 15 022 | 5 224 |
| … com o ato que as produziu | 18 287 (90,3 %) | 14 285 (95,1 %) | 4 002 (76,6 %) |
| … sem ato identificado (autor: o editor) | 423 | 0 | 423 |
| … em que a fonte muda a divisão em artigos (autor: o editor) | 1 536 | 737 | 799 |
| … total atribuído ao editor | 1 959 (9,7 %) | 737 (4,9 %) | 1 222 (23,4 %) |
| … com mais de um ato | 1 698 | 809 | 889 |
| Commits (com os separados por ato) | 32 330 | 24 721 | 7 609 |
| Ficheiros na última versão (artigos e outros fragmentos) | 302 502 | 244 649 | 57 853 |

## O que não tem

- **Só os diplomas com histórico de versões no leis-portugal.** São os consolidados pelo DRE e pelo EUR-Lex que o projeto recolheu com as versões. Um diploma que nunca foi alterado, ou que a fonte não consolida, não está aqui.
- **Uma versão por data, não por ato.** O DRE dá o texto em cada data de entrada em vigor; dois atos que entram em vigor no mesmo dia ficam na mesma versão. Os commits separados por ato só cobrem os artigos em que as notas do DRE apontam para um só ato; na UE as consolidações não têm essas notas, e os artigos ficam no commit com todos os atos da versão.
- **As datas em que a fonte não tem texto.** Quando o DRE não tem o texto numa data, a alteração dessa data aparece junta com a versão seguinte que tem texto.
- **As versões futuras.** As versões com data posterior a 2026-12-01 (20) ficam de fora; entram quando o ramo for gerado de novo.
- **O nome do ficheiro é o da versão mais recente.** Nos diplomas portugueses, cada artigo tem no DRE um identificador que se mantém de versão para versão; o ficheiro tem, em todas as versões, o nome que o artigo tem hoje. Assim o artigo não muda de ficheiro quando o DRE acrescenta um anexo que faltava na primeira versão, ou quando uma revisão o renumera; numa versão antiga, `artigo-0008.md` pode ter o texto do «Artigo 7.º» de então. Aconteceu a 38 799 versões de artigos. Mesmo assim, 57 dos 204 362 artigos do DRE passam por mais de um ficheiro (o nome estava ocupado nessa versão), e 141 ficheiros têm mais de um artigo do DRE ao longo das versões (o DRE deu-lhe um identificador novo, por exemplo numa republicação). Na UE, e nos 2 923 diplomas portugueses em que o histórico não tem os identificadores do DRE, o ficheiro segue o número do artigo em cada versão.
- **Formatação na UE.** O texto original do Jornal Oficial e as consolidações do EUR-Lex vêm de HTML diferente. Quando um ficheiro só muda na formatação (as mesmas letras e algarismos), fica como estava, para a linha não passar para o ato seguinte (38 859 casos).
- **A forma do número dos parágrafos.** Quando o DRE regista uma alteração a um artigo, volta a escrever o artigo inteiro e às vezes muda a forma dos números dos parágrafos que não foram alterados («1.» passa a «1-»). Esses parágrafos (e os que só mudam nos espaços) ficam como estavam, para não passarem para o ato que não os escreveu (4 009 parágrafos). Por isso, nalgumas versões o texto difere do da fonte na forma do número e nos espaços; as letras, os algarismos e a pontuação do resto do texto são os da fonte.
- **Defeitos da fonte.** Em algumas versões o DRE devolve cada fragmento duas ou três vezes; os repetidos ficaram de fora (2 054). Dois fragmentos com o mesmo nome na mesma versão ficam em `artigo-0001.md` e `artigo-0001-2.md` (12 456 casos, 11 267 deles na UE, sobretudo títulos repetidos dentro dos anexos).

## Como se verifica

1. **Contra o histórico do leis-portugal.** No `main`, `python scripts/historico_git.py verificar --saida <pasta com este ramo>` refaz o texto de cada versão a partir do `indice.md` e dos ficheiros do commit, e compara-o com o texto que o comando `leis-portugal version-at` dá para essa data. Confere também o autor de cada versão.
2. **Contra o DRE.** Cada versão tem na mensagem a ligação para o ato no DRE ou no EUR-Lex. Para uma linha do `git blame`, abre-se o ato e confirma-se que tem aquele texto e que a data de entrada em vigor é a do commit. Cada artigo traz também as notas do DRE («Alterado pelo/a Artigo 2.º do/a Lei n.º 23/2012 …, em vigor a partir de 2012-08-01»).
3. **Gerar de novo.** No `main`, com os mesmos dados e a mesma data limite, `python scripts/historico_git.py gerar --saida <outra pasta> --ate 2026-12-01` dá os mesmos commits, com os mesmos identificadores.

## Licença e atribuição

Os textos são do Diário da República Eletrónico (Imprensa Nacional-Casa da Moeda) e do EUR-Lex (União Europeia, Publicações da União Europeia), e seguem as condições de reutilização de cada fonte; a organização em ficheiros e commits é do leis-portugal (licença MIT). As condições e a forma de atribuir estão no [`REUTILIZACAO.md`](https://github.com/joaobarrosodev/leis-portugal/blob/main/REUTILIZACAO.md) do leis-portugal.
