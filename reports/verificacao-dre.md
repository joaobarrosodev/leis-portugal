# O texto em vigor contra o Diário da República, palavra a palavra

Medido a 1/12/2026 sobre o `data/` do commit `ffc890b877f`, contra o texto consolidado que o DRE dava nesse dia como em vigor a 2026-12-01. Os erros nossos corrigiram-se no mesmo dia, e a medição repetiu-se: ver [Depois da correção](#depois-da-correção).

O script é o `scripts/verificar_texto_dre.py` e o teste é o `tests/test_verificar_texto_dre.py`. Os resultados estão em `reports/verificacao-dre/`:

- `resumo.json`: os totais e uma linha por diploma;
- `diferencas.jsonl`: uma linha por unidade diferente, com a causa, os ids de versão dos dois lados e os primeiros troços diferentes.
- `resumo-depois.json` e `diferencas-depois.jsonl`: o mesmo, depois da correção.

## Resultado

Na Constituição e em 37 diplomas dos códigos principais, **16.834 de 16.939 unidades (99,4 %) são iguais palavra a palavra** ao texto consolidado do DRE. Nos artigos são **13.844 de 13.930 (99,4 %)**.

| | DRE | Acervo |
|---|--:|--:|
| Diplomas | 38 | 38 |
| Unidades (artigos, divisões, preâmbulo) | 16.939 | 16.941 |
| … artigos e bases | 13.930 | 13.930 |
| Palavras | 2.075.915 | 2.076.779 |
| Unidades iguais | 16.834 | |
| Palavras diferentes (soma dos troços diferentes) | 3.197 | |

- **20 dos 38 diplomas são iguais de ponta a ponta,** entre eles a Constituição (346 unidades), o Código Civil (2.893), o Código Penal, o Código de Processo Penal, o Código das Sociedades Comerciais e o Código do IVA.
- **As 107 unidades diferentes** são versões diferentes (56: o `.md` ou o DRE com outra redação), HTML ou parágrafos mal convertidos com as palavras todas lá (50), e um anexo com palavras coladas (1). Fora das versões, o acervo não trocou nem perdeu nenhuma palavra da lei. O pormenor está abaixo.

### Ressalvas

- **Não é uma verificação independente do DRE.** O texto em vigor do acervo vem da própria legislação consolidada do DRE. O que isto mede é se a recolha, a conversão e a atualização do acervo mantêm o texto do DRE: não mede se a consolidação do DRE está certa face aos diplomas publicados.
- **É só a Constituição e os códigos.** São 38 dos 8.039 consolidados do acervo, os mais consultados. Não é um número para o acervo inteiro.
- **«Palavra»** é o que fica entre espaços depois da normalização abaixo: «n.º», «2,» e «(*)» contam como uma palavra cada. As «palavras diferentes» de uma unidade somam, em cada troço diferente, o maior dos dois lados.
- **As notas do DRE não entram.** As notas e a lista de alterações que o DRE mostra ao lado de cada artigo («Alterado pelo/a…») não são texto da lei, e não se comparam.
- **Vale para o dia 1/12/2026.** O DRE muda o texto consolidado sem aviso (ver «O que o DRE mudou»); outro dia dá outro número.

## Depois da correção

No mesmo dia, 1/12:
- o conversor foi corrigido nos três pontos (`ee8a65a465f`, com testes);
- 14 diplomas foram recolhidos de novo do DRE no checkout principal (`dfea708aa98`): CT, CPC, CPTA, CIRC, IMI/IMT, ISV/IUC, IEC, CCP, CIRE, CVM, Registo Comercial, Publicidade, LTFP e o DL 49/2014. O CPA e o CIRS também se recolheram, mas não mudaram (ver abaixo).

Depois, o texto do DRE pediu-se outra vez e a comparação repetiu-se:

| | Antes | Depois |
|---|--:|--:|
| Unidades iguais | 16.834 de 16.939 | **16.904 de 16.939** |
| Artigos iguais | 13.844 de 13.930 | **13.905 de 13.930** |
| `.md` atrás do próprio histórico | 21 | 0 |
| HTML por converter | 44 | 1 |
| Parágrafo partido / palavras coladas | 6 / 1 | 0 / 0 |
| O DRE com uma versão que o acervo não tem | 27 | 27 |
| O DRE mudou o texto sem nova versão | 8 | 8 |

Sobram 36 diferenças: 35 unidades do DRE, mais a Secção IV do CCP, que só o acervo ainda tem. Ficam no `PENDENTE.md` como duvidosas:

- **HTML mal formado no próprio DRE (1): CIRC, art. 95.º.** O conversor deixa a linha como veio, porque tirar a etiqueta à força apagava «2011/96/CE».
- **O DRE dá para hoje um texto que não dá para a data da última versão (35).** É o caso do CCP (26, com a Secção IV), do CIRS art. 78.º-A, de 7 preâmbulos (CPC, CIRS, CIRC, CE, LTFP, Código Cooperativo e CPI) e do CPA art. 96.º.
  - A recolha (`collect_history`) pede o texto em cada data de entrada em vigor do histórico e guarda cada id de versão com o texto da primeira data em que aparece.
  - O DRE devolve, para o mesmo id de versão, um texto diferente conforme a data pedida, e tem versões novas (no CCP) sem data de entrada em vigor na cronologia.
  - Por isso a nova recolha não as apanha: no CPA e no CIRS, o histórico ficou igual.
  - Para as apanhar, a recolha teria de pedir também o texto de hoje. Falta decidir com que data fica essa versão, porque o DRE não dá nenhuma.

O número de palavras do acervo baixou de 2.076.779 para 2.076.237: são as etiquetas HTML que saíram.

## Os 35 duvidosos, a 16/12

A recolha passou a pedir também o texto de hoje (`db194544156`, `54ab5b6e40e`), por decisão do João:
- cada id de versão fica com o texto da última data pedida;
- uma versão com ids novos sem data na cronologia fica com a data da recolha e a nota `date_note`;
- se o texto de hoje for o de uma versão futura, não conta.

Os 9 diplomas dos 35 foram recolhidos de novo no checkout principal (`f9936679821`): CCP, CIRS, CPA, CPC, CIRC, Código da Estrada, LTFP, Código Cooperativo e CPI. O `recolher` e o `comparar` correram para 16/12, só nesses 9 (n = 9 diplomas, não os 38):

| | Unidades |
|---|--:|
| Iguais ao DRE | 4.337 de 4.347 |
| O DRE com uma versão que o acervo não tem | 0 (eram 27 nos 9) |
| O DRE mudou o texto sem nova versão | 0 (eram 8) |
| O acervo mostra outra versão que tem no histórico | 9, todas do CPC |
| HTML por converter (CIRC, art. 95.º) | 1 |

- **As 9 do CPC estão certas no acervo.** O DRE dá para 16/12 o texto do DL 222/2026, que só entra em vigor a 2027-06-10. O acervo guarda-o como versão futura.
- **No CCP**, a versão nova é a da Declaração de Retificação n.º 39-A/2026, de 3/11. Não tem data na cronologia do DRE, por isso fica com a data da recolha (2026-12-16).
- **Os 7 preâmbulos** ficam com o texto que o DRE dá hoje, sem o número e o sumário do diploma. Estes ficam no título do registo.
- **Ressalva:** os outros 29 dos 38 não se mediram outra vez a 16/12.

## Como se compara

1. **O conjunto.** A Constituição e os diplomas dos blocos dos códigos principais (`PILOTO` e `OUTROS_CODIGOS` em `rag/perguntas_por_artigo.py`), um por diploma. O IMI e o IMT estão os dois no DL 287/2003, o ISV e o IUC na Lei 22-A/2007, e o Código Civil e o arrendamento no DL 47344. O diploma inteiro conta: o articulado que aprova o código, o código e os anexos.
2. **O lado do DRE.** O `recolher` pede ao DRE, para cada diploma, o texto consolidado em vigor na data, pelos mesmos pedidos que o acervo usa (`DreClient.consolidated_snapshot`). Correu no Terminal, fora do sandbox, a 1/12, e guardou as respostas em bruto em `.cache/verificacao-dre/2026-12-01/` (fora do git).
3. **Unidades.** O DRE dá o texto em fragmentos, cada um com uma identidade (`FragmentoId`) e um id por versão (`FragmentoVersao.Id`). O histórico do acervo (`<diploma>.versoes.json`) guarda os mesmos ids. Uma unidade é um fragmento de um tipo com título (artigo, base, divisão, anexo) mais os fragmentos sem título que o seguem. O que vem antes do primeiro título é o preâmbulo. As unidades dos dois lados emparelham-se pelo `FragmentoId`.
4. **O texto de cada lado.**
   - DRE: o título (`Tituo`, ou o `Name` do fragmento), a epígrafe e o `Texto`. O HTML é lido com o BeautifulSoup e não com o conversor do acervo, para que um erro do conversor não se esconda.
   - Acervo: o corpo do `.md` publicado, repartido pelos fragmentos da versão que o `.md` mostra. Os blocos do `.md` alinham-se com os do histórico: os 38 alinham sem nenhum bloco por emparelhar.
5. **A normalização**, igual dos dois lados, e só de forma:
   1. Unicode NFC, e fora os invisíveis: o hífen condicional, os espaços de largura zero e o BOM;
   2. aspas tipográficas para as retas: « » “ ” „ ‟ passam a `"`, e ‘ ’ ‚ ‛ passam a `'`;
   3. todos os espaços (o rígido e os finos incluídos), as quebras de linha e os fins de linha `\r\n` contam como um só espaço;
   4. sai um marcador de lista no início da linha («- » ou «1. »), que é o que o conversor põe nas listas HTML;
   5. no acervo, sai a marcação Markdown: os `#` dos títulos e o primeiro « — » de cada título (o que junta o número à epígrafe), as linhas `> ` (as notas), as ligações (fica o texto), as imagens, `**` e `*` à volta de palavras, as barras e as linhas de separação das tabelas, e o `<br>` dentro das células;
   6. no DRE, sai o HTML: os blocos, as células e os `<br>` passam a espaços, e saem as imagens, os estilos e os scripts.

   Tudo o resto conta: a pontuação, as maiúsculas, os travessões, os algarismos.
6. **A causa de cada unidade diferente.** Decide-se pelos ids de versão dos dois lados e por três comparações à parte:
   - o `.md` contra o Markdown guardado no histórico (o que mudou depois da recolha);
   - o Markdown guardado contra o que o conversor do acervo faz hoje do mesmo fragmento do DRE (o que o DRE mudou sem nova versão);
   - os dois lados sem as etiquetas HTML, cortadas à letra (HTML por converter).

## As diferenças, por causa

| Causa | Unidades | Artigos | Palavras diferentes | De quem é |
|---|--:|--:|--:|---|
| O `.md` mostra a versão anterior à que o histórico do acervo já dá como em vigor | 21 | 20 | 1.796 | nosso (atualização) |
| O DRE tem uma versão do fragmento que o acervo não tem | 27 | 24 | 116 | nosso (atualização) |
| O DRE mudou o texto sem mudar o id da versão | 8 | 0 | 250 | do DRE; num caso deixa um artigo duplicado no acervo |
| HTML do DRE por converter no `.md` (as palavras estão todas) | 44 | 36 | 999 | nosso (conversão) |
| Parágrafo partido pelo conversor (as mesmas letras, pela mesma ordem) | 6 | 6 | 26 | nosso (conversão) |
| Palavras coladas pelo conversor | 1 | 0 | 10 | nosso (conversão) |
| Artigo que falta de um dos lados | 0 | 0 | 0 | |
| **Total** | **107** | **86** | **3.197** | |

As duas unidades a mais no acervo (16.941 contra 16.939) são divisões que a versão nova tira: o Título IV do CPTA e a Secção IV do CCP. Estão contadas nas duas primeiras linhas.

### Versões diferentes (48 unidades, 44 artigos)

- **O `.md` não passou para a versão que entrou em vigor hoje (21 unidades).** O Decreto-Lei n.º 164/2026 altera o CPC e o CPTA a partir de 2026-12-01. O histórico do acervo já tem essa versão, mas o `.md` foi escrito antes e continua a mostrar a anterior:
  - `data/portugal/leis/2013/lei-41-2013.md` (CPC), 15 artigos: 132.º, 170.º, 207.º, 259.º, 552.º, 558.º, 559.º, 560.º, 590.º, 643.º, 646.º, 724.º, 725.º, 750.º e 824.º;
  - `data/portugal/leis/2002/lei-15-2002.md` (CPTA), 5 artigos e uma divisão: 24.º, 78.º, 80.º, 82.º, 189.º e o Título IV.

  Nada no acervo volta a escrever o `.md` quando chega a data de uma versão futura que já está no histórico: o `.md` só muda quando o diploma se volta a recolher. Em todo o acervo, há 3 consolidados de 8.039 nesta situação a 1/12: estes dois e o DL 49/2014 (`.md` em 2022-01-04, histórico em vigor em 2026-11-28).
- **O DRE mudou o texto depois da nossa recolha (27 unidades).**
  - `data/portugal/decretos-leis/2008/decreto-lei-18-2008.md` (CCP), 26 unidades: 23 artigos e três secções. Na maior parte são correções de redação («as entidades devem» → «as entidades adjudicantes devem», «estabeleça» → «estabeleçam», «n.º 1» → «n.º 2»). Os artigos são o 1.º-B, 17.º, 24.º, 43.º, 54.º-A, 70.º, 127.º-A, 161.º-B, 161.º-C, 161.º-E, 164.º, 165.º-A, 188.º, 189.º, 208.º, 283.º, 312.º, 314.º-A, 319.º-A, 375.º, 385.º, 405.º e 409.º, e as secções II, III e IV, que a versão nova renomeia ou tira. A alteração mais recente que o DRE lista no diploma é a Declaração de Retificação n.º 39-A/2026/1, de 3/11. Não se confirmou, artigo a artigo, que ato deu cada versão nova.
  - `data/portugal/leis/2014/lei-82-e-2014.md` (CIRS), art. 78.º-A: o DRE tem outra versão com a mesma data de entrada em vigor (2026-11-05), que escreve «a) 300 € e 150 €» onde o acervo tem «(euro) 300 e (euro) 150».
  - **O sitemap do DRE não mudou** nestes dois diplomas: o `lastmod` continua o mesmo que o acervo guardou (2026-11-11 no CCP e 2026-11-16 no CIRS). A recolha com `--stale` não os apanha. E a atualização diária não recolhe a legislação consolidada.

### O que o DRE mudou sem nova versão (8 unidades)

O DRE mudou o `Texto` de 8 fragmentos sem lhes mudar o id da versão. O acervo tem o texto de quando os recolheu.

- **Em 7 preâmbulos o DRE tirou o número e o sumário do diploma**, ou parte deles. Por exemplo, «Lei n.º 41/2013 / de 26 de junho / Aprova o Código de Processo Civil / A Assembleia da República…» passou a «de 26 de junho / A Assembleia da República…». São os do CPC, CIRS, CIRC, Código da Estrada, LTFP, Código Cooperativo e Código da Propriedade Industrial. O acervo tem mais do que o DRE, e não é um erro.
- **No CPA o artigo 96.º está duas vezes** (`data/portugal/decretos-leis/2015/decreto-lei-4-2015.md`, linhas 1394 a 1402). O DRE tinha o texto do art. 96.º dentro do fragmento do Título II («Procedimento do regulamento e do ato administrativo»). Depois esvaziou esse fragmento e passou o artigo para um fragmento próprio, sem mudar o id da versão do Título II. O acervo guardou as duas formas.

### Erros de conversão do acervo (51 unidades, 42 artigos)

- **HTML por converter (44 unidades em 10 diplomas, 36 artigos).** Quando o `Texto` de um fragmento não tem parágrafos (`<p>`, `<br>`, `<div>`, tabelas), o conversor (`_body_text` em `src/leis_portugal/sources/dre/consolidated.py`) trata-o como texto simples e deixa as ligações do DRE como estão, por exemplo `<a href="eurlex.asp?ano=2011&id=311L0096" title="Link para Directiva da Comunidade Europeia">2011/96/UE</a>`. As palavras da lei estão todas, pela ordem, mas o leitor vê HTML.
  - No CIRC há 13 artigos: os arts. 2.º e 3.º da Lei n.º 2/2014 e os arts. 14.º, 43.º, 51.º-D, 53.º, 73.º a 78.º e 95.º do código. Nos outros diplomas: IEC 8, CCP 6, CIRE 6, IMI/IMT 5, CT 2 (arts. 2.º e 12.º do articulado), e 1 em cada um do ISV/IUC, CVM, Registo Comercial e Publicidade.
  - No CIRC, art. 95.º, é o próprio DRE que tem o HTML mal formado (um `title="…` sem aspas de fecho). Um leitor de HTML perde os n.os 4 e 5; o acervo tem-nos.
  - **Em todo o acervo**, 511 `.md` de Portugal e das regiões têm `<a href=` por converter, em 2.561 linhas (contado com `rg` a 1/12).
- **Parágrafo partido em três (6 unidades: CCP arts. 5.º, 34.º, 55.º, 131.º e 472.º, CVM art. 377.º-D).** Uma ligação `<a>` solta no meio do texto, fora de um `<p>`, passa a parágrafo próprio. Fica «…na aceção da / Diretiva 2014/65/UE / , do Parlamento Europeu…», em três linhas. As letras são as mesmas e pela mesma ordem; só a vírgula fica separada.
- **Palavras coladas (1 unidade: LTFP, anexo «Caracterização das carreiras gerais»,** `data/portugal/leis/2014/lei-35-2014.md`). Numa célula de tabela, um `<br>` no início de um `<span>` perde-se e duas frases colam-se: «decisão.Elaboração», «serviços.Funções», «qualificado.Representação». São 10 palavras.

Os três erros do conversor estão corrigidos desde `ee8a65a465f`, e os 14 diplomas foram reconvertidos em `dfea708aa98` (ver [Depois da correção](#depois-da-correção)).

## Conferido à mão

- **Todas as 107 unidades diferentes** foram lidas pelos troços do `diferencas.jsonl`. Em cada causa, um ou mais casos foram vistos no texto em bruto dos dois lados:
  - **CIRC, art. 95.º:** o `title` mal fechado no `Texto` do DRE;
  - **CPC, preâmbulo:** o `Texto` do DRE de hoje e o Markdown guardado no histórico;
  - **CPA, Título II:** o fragmento vazio no DRE, o art. 96.º num fragmento próprio, e as duas cópias no `.md`;
  - **LTFP, anexo:** o `<span><br>` no HTML do DRE;
  - **CCP, art. 5.º:** a ligação `<a><u>` solta no HTML, e as três linhas no `.md`;
  - **CPC e CPTA:** a versão de 2026-12-01 do Decreto-Lei n.º 164/2026 no histórico;
  - **CCP e CIRS:** as datas de entrada em vigor no DRE, e o `lastmod` no sitemap de 1/12.
- **Uma amostra das iguais:** 12 artigos de 6 diplomas ao acaso (semente 20261201): CJM, ISV/IUC, OCC, Imposto do Selo, CIVA e CIRS. Os dois lados têm o mesmo número de palavras (de 35 a 656), e o princípio e o fim do texto são os mesmos.
- **O que não se conferiu:** o texto contra a página do DRE vista num browser. A comparação usa os dados que a página do DRE carrega.

## Por diploma

| Diploma | Versão no `.md` | Artigos | Palavras (DRE) | Unidades iguais | Palavras diferentes | Causas |
|---|---|--:|--:|--:|--:|---|
| Constituição da República Portuguesa | 2005-08-17 | 296 | 32.059 | 346/346 | 0 | |
| Código Civil | 2026-07-01 | 2.405 | 155.061 | 2.893/2.893 | 0 | |
| Código do Trabalho | 2025-04-26 | 615 | 99.738 | 764/766 | 120 | HTML 2 |
| NRAU | 2023-10-07 | 185 | 31.072 | 239/239 | 0 | |
| Código Penal | 2026-08-24 | 445 | 68.864 | 547/547 | 0 | |
| Código de Processo Penal | 2026-09-01 | 581 | 88.193 | 698/698 | 0 | |
| Código de Processo Civil | 2025-10-22 | 1.154 | 134.572 | 1.358/1.374 | 1.290 | `.md` atrasado 15, DRE sem versão 1 |
| Código de Processo do Trabalho | 2024-11-10 | 253 | 28.577 | 330/330 | 0 | |
| Código da Execução das Penas | 2023-08-20 | 264 | 34.881 | 340/340 | 0 | |
| Código de Justiça Militar | 2004-09-14 | 148 | 16.242 | 189/189 | 0 | |
| Código do IRS | 2026-11-05 | 215 | 79.167 | 245/247 | 130 | DRE mais novo 1, DRE sem versão 1 |
| Código do IRC | 2026-01-01 | 186 | 93.616 | 217/231 | 442 | HTML 13, DRE sem versão 1 |
| Código do IVA | 2026-11-06 | 167 | 69.014 | 213/213 | 0 | |
| Códigos do IMI e do IMT | 2026-05-25 | 331 | 77.599 | 407/412 | 56 | HTML 5 |
| Código do Imposto do Selo | 2025-07-01 | 83 | 18.181 | 98/98 | 0 | |
| Códigos do ISV e do IUC | 2026-08-05 | 110 | 27.229 | 134/135 | 8 | HTML 1 |
| Código dos IEC | 2026-11-06 | 148 | 34.832 | 157/165 | 96 | HTML 8 |
| Lei Geral Tributária | 2025-07-01 | 140 | 23.532 | 175/175 | 0 | |
| Código de Procedimento e de Processo Tributário | 2025-07-01 | 327 | 45.950 | 408/408 | 0 | |
| Código dos Regimes Contributivos | 2026-01-01 | 310 | 31.612 | 392/392 | 0 | |
| Código do Procedimento Administrativo | 2023-02-11 | 212 | 30.202 | 263/264 | 27 | DRE sem versão 1 (art. 96.º duplicado) |
| Código de Processo nos Tribunais Administrativos | 2024-11-10 | 217 | 37.296 | 263/268 | 515 | `.md` atrasado 6 |
| Lei Geral do Trabalho em Funções Públicas | 2025-01-01 | 468 | 71.503 | 606/608 | 20 | palavras coladas 1, DRE sem versão 1 |
| Código dos Contratos Públicos | 2026-10-01 | 588 | 105.468 | 681/717 | 233 | DRE mais novo 26, HTML 6, parágrafo partido 5 |
| Código das Expropriações | 2026-08-09 | 104 | 16.521 | 122/122 | 0 | |
| Código da Estrada | 2025-04-11 | 211 | 45.394 | 277/278 | 30 | DRE sem versão 1 |
| Código das Sociedades Comerciais | 2026-09-01 | 651 | 106.394 | 761/761 | 0 | |
| Código da Insolvência | 2024-11-10 | 341 | 65.540 | 396/402 | 48 | HTML 6 |
| Código dos Valores Mobiliários | 2026-09-01 | 675 | 148.200 | 805/807 | 130 | HTML 1, parágrafo partido 1 |
| Código Cooperativo | 2026-07-29 | 122 | 14.076 | 142/143 | 21 | DRE sem versão 1 |
| Código do Registo Comercial | 2024-04-04 | 168 | 21.620 | 181/182 | 8 | HTML 1 |
| Código do Registo Predial | 2026-04-16 | 250 | 27.613 | 297/297 | 0 | |
| Código do Registo Civil | 2025-04-02 | 352 | 36.936 | 442/442 | 0 | |
| Código do Notariado | 2025-01-01 | 221 | 26.330 | 274/274 | 0 | |
| Código da Propriedade Industrial | 2026-09-30 | 391 | 56.924 | 483/484 | 7 | DRE sem versão 1 |
| Código do Direito de Autor | 2023-07-04 | 275 | 36.059 | 314/314 | 0 | |
| Código da Publicidade | 2026-09-21 | 51 | 6.355 | 64/65 | 16 | HTML 1 |
| Estatuto da Ordem dos Contabilistas Certificados | 2024-03-01 | 270 | 33.493 | 313/313 | 0 | |

«Versão no `.md`» é a data da versão consolidada que o `.md` mostra, e não a data da recolha. A Constituição mostra a de 2005, a da VII revisão.

## Como repetir

```bash
python scripts/verificar_texto_dre.py recolher --data 2026-12-01
```

```bash
python scripts/verificar_texto_dre.py comparar --data 2026-12-01
```

O `recolher` precisa de rede (no Terminal, fora do sandbox) e demora alguns minutos. Salta os diplomas já guardados. O `comparar` corre sem rede, em cerca de 35 s.
