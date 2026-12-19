# Código Comercial e bases soltas: levantamento de 19/12/2026

Só pesquisa. Não se recolheu nada, não se mudou o `data/` e não se tocou no índice. Responde aos dois pontos de
«Falhas da camada 1 que ficam como estão» do `PENDENTE.md`.

## 1. Código Comercial: há fonte oficial do texto consolidado?

**Não encontrei nenhuma.** O que há, por fonte (consultado a 19/12/2026, no browser):

| Fonte | O que tem | Serve? |
|---|---|---|
| **DRE, registo da Carta de Lei** ([1888-321492](https://diariodarepublica.pt/dr/detalhe/carta-lei/1888-321492)) | Só a Carta de Lei, que aprova o código «que faz parte da presente lei». Uma página (DG n.º 203/1888, p. 233). Dá-a como em vigor. | Já está no acervo. Não tem o articulado. |
| **DRE, «Análise jurídica → Modificações»** do mesmo registo | 40 modificações listadas, com a nota do próprio DRE: «por se tratar de diploma muito antigo, não se garante a totalidade das modificações». Notas sobre o DL 363/77 (revogação do art. 8.º com efeitos diferidos), o DL 389/77 e o DL 403/86. | É a lista oficial dos alteradores, incompleta por declaração do DRE. Não é texto consolidado. |
| **DRE, pesquisa «"Código Comercial"» filtrada por Consolidações** | 28 resultados: DL 202/98, 76-A/2006, Lei 41/2013, DL 352/86, 430/73, 118/2010, 203/98, 201/98, 718/73, 239/2003, 72/2008, 625/71, 36/92, 183/88, 147/94, 160/2019, 403/86, 190/81, 46369, 108/2009, 12/2022, 158/2009, 45103, 262/86, 102/2008, 265/72, 32/2018 e 329-A/95. | Nenhum é o Código Comercial: são diplomas consolidados que o citam. |
| **Procuradoria-Geral Regional de Lisboa** (antiga PGDL, `pgdlisboa.pt/leis`) | Na lista de 1.544 «códigos» do formulário há o Código Civil, o das Sociedades Comerciais e o do Registo Comercial, mas **não o Código Comercial**. As pesquisas por assunto («Código Comercial», «actos de comércio», «conta em participação») e por tipo de diploma (não há «Carta de lei» na lista de tipos) não o devolvem. | Pode existir uma página que não esteja indexada nestes formulários, mas pelos caminhos do site não se chega a ela. E não é fonte oficial de publicação. |
| **Compilações privadas** (Datajuris, Verbojurídico, sociedadescomerciais.pt, PDFs de escritórios e faculdades) | Textos «atualizados» com datas diferentes. O da Datajuris diz «todos os direitos reservados». | Não. Não são oficiais, e algumas têm direitos reservados. |
| **Biblioteca Nacional Digital** (`bndigital.bnportugal.gov.pt`) | A pesquisa abre uma página de verificação anti-robô. Não a contornei. | Por ver, à mão: pode ter a edição de 1888 da Imprensa Nacional digitalizada, que seria o texto original oficial (domínio público), não o consolidado. |

**Correção ao `reports/camada-1-falhas-de-dados.md` (linha 10):** a Carta de Lei tem **9 artigos**, não cinco. O
registo do acervo tem os 9 (`data/portugal/outros/carta-lei/1888/carta-lei-1888-09-06-321492.md`). O art. 4.º manda
inserir no código as modificações futuras e o art. 8.º autoriza o Governo a rever a redação para a «publicação
official do mesmo codigo». Isto sugere que a edição oficial do código saiu à parte, e não no DG n.º 203 (não
confirmei).

### O que isto quer dizer para a decisão do João

- A pergunta «usar ou não a PGDL» perde parte da razão de ser: hoje a PGRL não mostra o Código Comercial pelos
  caminhos normais do site. Antes de pedir as condições de reutilização, convém confirmar com eles que o têm.
- **Um caminho só com fontes oficiais** seria consolidar o código pela camada de consolidação do projeto, marcado sem
  valor oficial (princípio 2):
  1. o texto original de 1888, de uma digitalização oficial (Imprensa Nacional, na BND ou noutra biblioteca pública),
     com OCR;
  2. os alteradores, a partir da lista do DRE (40, incompleta por declaração do próprio DRE).
  É trabalho grande: um texto do século XIX, com OCR, e uma lista de alteradores que o DRE não garante completa. Não
  avancei com nada disto: precisa de decisão.
- **Por fazer, se se seguir este caminho:** contar quantos dos 40 alteradores já estão no acervo (a lista completa
  está em «Ver lista completa sem paginação» na página das modificações do DRE, que este ambiente não alcança fora
  do browser) e procurar a edição oficial de 1888 na BND à mão.

## 2. Os 242 registos com bases soltas

**Lista completa:** [`reports/bases-soltas/registos.jsonl`](bases-soltas/registos.jsonl), um registo por linha, com
o ficheiro, o estado no DRE, onde ficam as bases no índice e o grupo. Gerada por
`python scripts/levantar_bases_soltas.py` (só lê; parte do `reports/inventario-camada-1/leitura-fora-dos-artigos.jsonl`).

**Universo:** os registos do inventário da camada 1 com pelo menos uma «Base N» solta e com estado `in_force`,
`partially_in_force` ou `unknown` no DRE: **242 registos, 8.401 bases** (213 em vigor, 6 parcialmente, 23 de vigência
desconhecida). Bate com o `PENDENTE.md` e o `rag/README.md`. O levantamento lê mais 62 bases do que o inventário,
porque conta também as que abrem com aspas («Base II); essas são citações.

### Grupos

Classificados por expressões regulares sobre o markdown de cada registo. **É um teto, não uma verificação.** Confirmei
à mão só as amostras indicadas.

| Grupo | O que é | Registos | Bases | Onde ficam hoje as bases | Amostra lida à mão |
|---|---|--:|--:|---|---|
| **1-texto** | Uma só numeração, de I a N, no próprio texto, sem citações. O diploma *é* as bases (leis de 1960–73, contratos e concessões do Estado Novo). | 104 | 2.532 | 98 em blocos, 6 com artigos | 5 (amostra aleatória de 8 nos dois grupos 1): todas certas |
| **1-anexo** | Uma só numeração, de I a N, toda num `## Anexo`, sem citações. Inclui a **Lei n.º 95/2019** (37 bases). Sobretudo bases de concessões (27 de 35). | 35 | 1.727 | 772 dentro de um artigo, 836 cortadas, 119 em blocos | 3 (da mesma amostra de 8): todas certas |
| **2-texto / 2-anexo** | Uma só numeração, sem citações, mas com falhas ou a começar depois de I: uma base com outra forma que a expressão não apanha (Lei 5/72 começa em II; Decreto 48077 salta a X), ou excertos sem aspas (Portaria 21411: XVII–XXI). | 30 + 10 | 368 | quase todas em blocos | 3 vistos: dos dois tipos |
| **3** | Só redação nova citada em artigos de alteração, sem anexo. A base citada fica no artigo que a altera, o que está certo. | 28 | 332 | dentro do artigo ou cortadas | 3 vistos |
| **4-anexo-uma-numeracao** | Redação citada nos artigos de alteração **e** a republicação das bases num `## Anexo`, com uma só numeração de I a N no anexo. As concessões de 2010 e 2015 (DL 44-B a 44-G/2010, 105 a 113/2015, 214-A e 214-B/2015). | 24 | 2.567 | 1.773 cortadas, 794 dentro de um artigo | 3 vistos (44-B/2010, DLR 36/2008/M, 57-C/2024): o artigo «Republicação» e o `## ANEXO` batem |
| **4-anexo-varias-numeracoes** | O mesmo, mas com várias numerações no anexo (vários anexos de bases): DL 195/2009, 215-B/2012, 231/2012, 21/2022. | 4 | 589 | metade cortadas | 1 visto (21/2022): republicação de um anexo seguida do anexo I próprio |
| **5** | Várias numerações, sem citações (dois contratos no mesmo decreto, bases antigas e novas): Lei 2119, Decretos 46878 e 49071, DR 5/81, DL 265/2003, DLR 7/2009/M, DL 225/2012. | 7 | 286 | — | — |

### O que se tira daqui

- **O problema descrito no `PENDENTE.md` (redação citada misturada com a republicação) é de 28 registos**, os do
  grupo 4, mas são os que têm mais bases (3.156, 38 %). Em **24 deles** a republicação está num `## Anexo` com uma
  só numeração de I a N, e as citações ficam todas antes, dentro dos artigos de alteração. Ler como bases só o que
  está **depois** do `## Anexo` separa as duas coisas nesses 24, pelo menos nas 3 amostras.
- **139 registos (grupos 1-texto e 1-anexo, 4.259 bases) não têm mistura nenhuma:** uma só numeração de I a N, sem
  citações. É a regra mais simples: num registo destes, cada «Base N» abre uma unidade, como `###### Base`.
- Os grupos 2, 3 e 5 (75 registos, 986 bases) ficam como estão: o grupo 3 já está certo, e o 2 e o 5 precisam de
  leitura caso a caso.

### Ressalvas

- Os grupos vêm de expressões regulares. Só li à mão as amostras da tabela: 18 registos dos 242.
- A posição «antes/depois do `## Anexo`» depende do markdown do conversor. Um anexo sem título `## ` conta como texto.
- Nada disto foi medido na pesquisa. Qualquer regra que saia daqui tem de passar pelo ensaio de leitura
  (`rag/README.md`, como em 20/11) e pela medição antes de entrar no índice. E o índice está parado até se acabar a
  medição das 1.298 e a troca para o de 18/12.

## Fontes consultadas

- [DRE, Carta de Lei de 28/6/1888](https://diariodarepublica.pt/dr/detalhe/carta-lei/1888-321492) e a página de
  modificações do mesmo registo
- [DRE, pesquisa](https://diariodarepublica.pt/dr/pesquisa) por «"Código Comercial"», filtro Consolidações
- [Procuradoria-Geral Regional de Lisboa, base de legislação](https://www.pgdlisboa.pt/leis/lei_main.php)
- [Biblioteca Nacional Digital](https://bndigital.bnportugal.gov.pt/): por ver (verificação anti-robô)
