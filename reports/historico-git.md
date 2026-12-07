# Histórico git das versões: relatório (01/12/2026)

As versões consolidadas dos diplomas com histórico (`.versoes.json`) passaram a um histórico git: um ficheiro por artigo, um commit por versão, datado da versão e atribuído ao ato que a produziu. `git blame <artigo>` diz que ato escreveu cada parágrafo; `git log --follow <artigo>` lista as versões do artigo.

- **Gerador:** `scripts/historico_git.py`, com as regras em `src/leis_portugal/services/git_history.py` e os testes em `tests/test_git_history.py`.
- **Repositório gerado:** fora do git do projeto, na pasta ignorada `historico-git/`. Por decisão do João (01/12), vai para o ramo órfão `historico` deste repositório, sem tocar no `main`.
- **README do ramo:** gerado a partir de `scripts/historico_git_README.md`, com os números da geração.
- **Dados:** a pasta `data/` no commit `24964a2ffca` (30/11), com as versões até 2026-12-01.

## Como se gera e se confere

```bash
python scripts/historico_git.py gerar --saida historico-git --ate 2026-12-01
git -C historico-git repack -a -d -f --window=250 --depth=50
python scripts/historico_git.py verificar --saida historico-git --ate 2026-12-01
```

- O sandbox das sessões não deixa criar um `.git` dentro do worktree: a geração completa correu no Terminal.
- A mesma entrada dá os mesmos commits: a data do committer é a do autor, e o committer é sempre `leis-portugal`.
- O `verificar` refaz o texto de cada versão a partir do `indice.md` e dos ficheiros do commit. Compara-o com o texto do `version-at` dessa versão e confere o autor.

## Fase 1: piloto

Três diplomas com muitas versões (números com as regras finais):

| | Versões | Texto original | Com o ato | Com mais de um ato | Commits separados por ato | Só o editor | Ficheiros na última versão |
| --- | --: | --: | --: | --: | --: | --: | --: |
| Constituição | 8 | 1 | 7 | 0 | 0 | 0 | 298 |
| Código do Trabalho (Lei n.º 7/2009) | 21 | 1 | 20 | 1 | 1 (68 ficheiros) | 0 | 617 |
| Código Civil (Decreto-Lei n.º 47344) | 55 | 1 | 54 | 8 | 11 (103 ficheiros) | 0 | 2408 |

- **Datas:** as 81 versões que não são o texto original têm a data de entrada em vigor do DRE. Os 3 textos originais têm a data de publicação. O do Código Civil (1966-11-25) é anterior a 1970: o git não aceita essa data, por isso o commit tem 1970-01-01 e a data verdadeira vai no campo `Data:` da mensagem.
- **Verificação:** o texto refeito do repositório é igual ao do `version-at` nas 84 versões, e o autor está certo nas 84.
- **Repositório do piloto:** 4,8 MB.
- **Defeito da fonte:** na versão de 2013-10-01 do Código do Trabalho, o DRE devolve cada fragmento três vezes (1472 repetidos). Os repetidos ficaram de fora.

### Conferência à mão contra o DRE

Para cada linha, o texto que o `git blame` atribui ao ato está no texto publicado desse ato. A data do commit é a de entrada em vigor que o ato fixa. Quatro dos atos foram lidos ao vivo no DRE (`published_detail`, a 01/12); o quinto, na cópia do DRE em `data/`.

| Linha (`git blame`) | Ato | Data | Conferido |
| --- | --- | --- | --- |
| CT, art. 238.º, n.º 3 «Caso os dias de descanso do trabalhador coincidam com dias úteis…» e n.º 4 «(Revogado)» | Lei n.º 23/2012 | 2012-08-01 | No DRE, o texto está na lei; o art. 11.º diz «entra em vigor no primeiro dia do segundo mês seguinte ao da sua publicação» (publicada a 2012-06-25) |
| CC, art. 1577.º «Casamento é o contrato celebrado entre duas pessoas…» | Lei n.º 9/2010 | 2010-06-05 | No DRE, o texto está na lei, publicada a 2010-05-31; não tem norma de vigência, e vale o 5.º dia depois da publicação |
| CC, art. 122.º «É menor quem não tiver ainda completado dezoito anos de idade.» | Decreto-Lei n.º 496/77 | 1978-04-01 | No DRE, o texto está no decreto-lei; o art. 176.º diz «entra em vigor no dia 1 de Abril de 1978» |
| CRP, art. 295.º «…referendo sobre a aprovação de tratado que vise a construção e aprofundamento da união europeia» | Lei Constitucional n.º 1/2005 | 2005-08-17 | No DRE, o texto está na lei, publicada a 2005-08-12 |
| CRP, art. 33.º, n.º 4 «Só é admitida a extradição por crimes a que corresponda…» | Lei Constitucional n.º 1/2004 | 2004-07-29 | Texto na lei (cópia do DRE em `data/`), publicada a 2004-07-24 |

### O que o piloto mudou no desenho

- **Versões com vários atos:** no início, o commit ia para o primeiro ato da lista. No art. 238.º do CT era a Declaração de Retificação n.º 38/2012, e não a Lei n.º 23/2012.
  - Agora, cada artigo cujas notas do DRE («Alterado pelo/a … [Lei n.º 23/2012](…)») apontam para um só dos atos vai num commit desse ato, com a mesma data.
- **Divisões com o tipo de anexo:** o DRE marca «Princípios fundamentais» da Constituição com o tipo de anexo (14), e os artigos 1.º a 11.º iam para uma subpasta.
  - Agora, o tipo 14 só abre uma subpasta quando o rótulo não é uma divisão comum.

## Fase 2: todos os diplomas com versões

| | Total | Portugal | UE |
| --- | --: | --: | --: |
| Diplomas | 11 070 | 8 684 | 2 386 |
| Versões no repositório | 31 315 | 23 706 | 7 609 |
| … texto original (autor: o próprio diploma) | 10 197 | 8 369 | 1 828 |
| … primeira versão já consolidada (autor: o editor) | 872 | 315 | 557 |
| Versões seguintes | 20 246 | 15 022 | 5 224 |
| … com o ato que as produziu | 18 287 (90,3 %) | 14 285 (95,1 %) | 4 002 (76,6 %) |
| … com mais de um ato | 1 698 | 809 | 889 |
| … sem ato na fonte (autor: o editor) | 423 | 0 | 423 |
| … em que a fonte muda a divisão em artigos (autor: o editor) | 1 536 | 737 | 799 |
| Commits (mais um, o do README) | 32 330 | 24 721 | 7 609 |
| … separados por ato pelas notas do DRE | 1 015 (8 217 ficheiros) | 1 015 | 0 |
| Ficheiros na última versão | 302 502 | 244 649 | 57 853 |
| Versões com data anterior a 1970 (commit em 1970-01-01) | 454 | 432 | 22 |
| Versões futuras, deixadas de fora | 20 | 13 | 7 |

- **Datas:** em Portugal, as 15 337 versões que não são o texto original têm a data de entrada em vigor que o DRE dá à alteração. Os 8 369 textos originais têm a data de publicação. Na UE, a data é a da versão consolidada no EUR-Lex.
- **Atribuição:** «com o ato» quer dizer que a fonte identifica o ato. Desses atos, 46 (todos da UE) não têm identificador: ficam com o título.
- **Só o editor, por falta de dados:** 2 831 versões no total (872 primeiras já consolidadas e 1 959 seguintes). Em Portugal são 1 052 (4,4 % das 23 706); na UE, 1 779 (23,4 % das 7 609).

### Tempo e tamanho

Medidos neste Mac (Terminal, 6 processos):

| | |
| --- | --: |
| Geração (`gerar`) | 842 s (14 min), 4,1 GB de memória no pico |
| `repack` | 913 s (15 min) |
| Verificação (`verificar`) | 1 225 s (20 min) |
| `.git` depois do `fast-import` | 576 MB (pacote de 525 MB) |
| `.git` depois do `repack` | 386 MB (pacote de 335 MB) |
| Pasta com os ficheiros da última versão | 2,0 GB em disco (324 641 ficheiros) |
| Objetos | 773 085 |

- O `git gc` normal não reduz o pacote; é preciso o `repack -f`.
- 386 MB fica abaixo do limite de 1 GB da decisão do João.
- O ramo vai num repositório que já tem o `data/`: um `git clone` sem `--single-branch` passa a descarregar também os ~340 MB do ramo.

### Verificação

| | Versões |
| --- | --: |
| Com commit | 31 315 de 31 315 |
| Texto igual ao do `version-at` | 28 350 |
| … igual a menos da forma do número dos parágrafos (ver abaixo) | 416 |
| … igual a menos da formatação (UE, ver abaixo) | 2 549 |
| Texto diferente | 0 |
| Autor certo | 31 315 |

O `fsck` não dá erros. Na corrida anterior, 9 versões de 4 diplomas tinham o autor errado: o gerador contava os artigos pelo nome do ficheiro e a verificação pelo fragmento, e as duas discordavam sobre a «mudança de divisão em artigos». Agora os dois contam pelo fragmento, e os números acima são os da corrida final.

### Amostra da atribuição

A verificação confirma que o autor é o ato que a fonte dá a cada versão, mas não que esse ato escreveu a linha. Para isso tirou-se uma amostra aleatória (semente 20261201) do repositório final.
- **Como:** commits cujo autor é um ato do DRE; um artigo ao acaso do commit; uma linha ao acaso das que o `git blame` lhe atribui (40 caracteres ou mais, sem notas nem títulos).
- **Critério:** a linha conta como certa se o seu texto (só letras e algarismos) estiver no registo do ato em `data/`, que é o texto publicado no DRE.
- **Script:** `python scripts/historico_git_amostra.py historico-git 100 20261201 amostra.jsonl`.

| Linhas atribuídas a | n | Texto no ato | Texto em nenhum ato do histórico do diploma |
| --- | --: | --: | --: |
| Um ato de alteração | 69 | 53 (77 %) | 16 (23 %) |
| O próprio diploma (texto original) | 31 | 24 | 7 |

- **O critério é exigente.** Conta como errada uma linha certa cujo ato não tem texto no acervo (só o PDF, ou só os metadados), ou cujo texto o DRE consolidou com outra redação (gralhas corrigidas, «a) a)» repetido).
- **Não se separaram estas causas nas 16:** 77 % é um mínimo da atribuição certa, não uma estimativa. Nenhuma das 16 é só formatação: o script verifica essa causa, e deu 0.
- **Os originais não servem para medir:** comparam-se com o registo do diploma, que tem o texto em vigor e não o original.
- **Antes das duas últimas correções**, uma amostra igual no piloto (n = 30, originais incluídos) deu 19 linhas certas. Três das falhas eram parágrafos que só mudavam na forma do número.

### O que a geração completa mudou no desenho

Cada um destes casos apareceu nas contagens ou na verificação da geração completa, e foi corrigido antes da geração final:

- **O mesmo artigo em ficheiros diferentes.** Em muitos diplomas a primeira versão do DRE não tem o fragmento «Anexo», e os artigos do anexo só passavam para a subpasta na versão seguinte: 12 296 artigos do DRE mudavam de ficheiro.
  - O DRE mantém o identificador de cada artigo entre versões. Agora cada artigo tem, em todas as versões, o nome que tem na versão mais recente.
  - Ficaram 57 de 204 362, quando o nome estava ocupado nessa versão.
- **Texto num só bloco.** Em 638 diplomas portugueses o DRE dá o texto original num só bloco, e as versões seguintes divididas em artigos. Em 767 atos da UE é o contrário: a consolidação mais recente veio sem divisão.
  - Nessa passagem o blame dava o texto inteiro ao ato da versão.
  - Agora esse commit fica do editor, com os atos na mensagem: são 1 536 versões, 762 das quais tinham ato.
- **Forma do número dos parágrafos.** Quando o DRE regista uma alteração a um artigo, volta a escrever o artigo inteiro e às vezes muda a forma dos números dos parágrafos que não foram alterados («1.» passa a «1-»).
  - Numa amostra de 30 linhas do piloto atribuídas a um ato, 3 eram isso.
  - Agora o parágrafo que só muda na forma do número (ou nos espaços) fica como estava (4 009 parágrafos). A pontuação e as letras do texto contam.
- **Duas versões na mesma data** (o original e uma retificação em vigor no mesmo dia). A mensagem passou a ter o campo `Versao:`.
- **Repetidos na UE.** No EUR-Lex a chave do fragmento é o hash do texto, e o mesmo título em dois anexos é legítimo. Só as chaves numéricas do DRE repetidas na mesma versão são um defeito da fonte: ficaram de fora 2 054.
- **Índice na UE.** A regra «só formatação» também se aplicava ao `indice.md`, que ficava com ligações antigas (3 ficheiros em falta numa diretiva). Agora não se aplica ao índice.

## Ressalvas

- **Uma versão por data, não por ato.** Dois atos em vigor no mesmo dia ficam na mesma versão. A separação pelas notas do DRE cobre 8 217 ficheiros. O resto fica no commit com todos os atos («X e mais N atos»).
- **A fonte também erra nas datas.** No Código Civil, o DRE dá ao aditamento do art. 493.º-A pela Lei n.º 8/2017 a entrada em vigor «2015-05-01», e a versão fica atribuída a outro ato. O histórico segue a fonte.
- **O nome do ficheiro é o da versão mais recente.** Numa versão antiga, `artigo-0008.md` pode ter o texto do «Artigo 7.º» de então: foram 38 799 versões de artigos. Na UE e nos 2 923 diplomas portugueses cujo histórico não tem os identificadores do DRE, o ficheiro segue o número de cada versão.
- **Nomes repetidos.** 12 456 casos, 11 267 deles na UE: sobretudo títulos repetidos dentro dos anexos. Ficam em `nome.md`, `nome-2.md`…
- **Formatação na UE.** O texto do Jornal Oficial e as consolidações vêm de HTML diferente. Um ficheiro que só muda na formatação fica como estava (38 859 casos), e por isso 2 549 versões da UE ficam iguais ao `version-at` só a menos da formatação.

## Publicar e atualizar

O ramo `historico` é o `main` do repositório gerado:

```bash
git -C historico-git push https://github.com/joaobarrosodev/leis-portugal.git main:refs/heads/historico
```

- É um ramo novo e órfão, enviado por push normal, nunca force-push.
- Para atualizar com dados novos, gera-se de novo e envia-se para um ramo novo (`historico-AAAA-MM-DD`). O ramo antigo só se troca com a decisão do João, porque os commits mudam e o push deixaria de ser *fast-forward*.
