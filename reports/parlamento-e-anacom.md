# Assembleia da República e ANACOM: estudo, piloto e recolha (1/12/2026)

A 1/12/2026 comparou-se o projeto com os repositórios públicos concorrentes. A lexifina/portugal-law tem duas coisas que nós não tínhamos: os dados abertos da Assembleia da República (iniciativas, DAR e debates) e as decisões da ANACOM. Este relatório diz o que cada fonte publica, em que condições se pode reutilizar e o que se fez com cada uma.

## Resumo

- **Assembleia da República:** a reutilização é livre, com a menção da fonte, e não há `robots.txt`. Fez-se o coletor (`leis-portugal collect parlamento`), com testes, e um piloto de 300 iniciativas da XVI Legislatura. O piloto passou: 300 registos válidos, 0 falhas, texto em todas as 115 que têm ligação ao documento e ligações às leis conferidas uma a uma. **Recolha completa:** 13.756 iniciativas da XVII à II, das quais 5.678 com texto. As 4.559 ligações às leis do acervo conferem todas, e a validação dá 0 erros. A AR não liga o texto de 59 % das iniciativas, de nenhuma até à VII, e falta a 1.ª sessão da XIV.
- **ANACOM: parada na fase 1.**
  - O `robots.txt` de www.anacom.pt fecha o site a todos os agentes que não sejam seis motores de busca.
  - Os avisos legais só autorizam a cópia para fins pessoais e não comerciais, excluem as «utilizações derivadas» e exigem a notificação à ANACOM.
  - Sem autorização escrita não se recolhe nada. O pedido ([`pedido-anacom.md`](pedido-anacom.md)) foi enviado pelo João a 1/12/2026 para info@anacom.pt e está à espera de resposta.

## Assembleia da República

### O que há (lido a 1/12/2026)

A página dos dados abertos é <https://www.parlamento.pt/Cidadania/Paginas/DadosAbertos.aspx>. Cada conjunto tem a sua página (`…/Cidadania/Paginas/DA<conjunto>.aspx`), com uma pasta por legislatura, e cada pasta tem um ficheiro XML e um JSON (`…_json.txt`).

| Conjunto | Cobertura declarada | O que traz |
|---|---|---|
| Iniciativas | da II Legislatura à atual (há pastas da Constituinte e da I) | tipo, número, título, autores, fases com datas, votações por partido, comissões (relatores, pareceres, votações), intervenções no debate, publicações no DAR, ligação ao texto |
| Diplomas Aprovados | da II à atual | número da lei, publicação no DR (ELI do número do Diário) e iniciativas de origem |
| Diário da Assembleia da República | da XI (2009) à atual | o texto de cada número, página a página (JSON e XML), por série |
| Atividades, Intervenções | da II à atual | debates, interpelações, intervenções |
| Petições; Perguntas e Requerimentos | da VI à atual | inclui o nome do primeiro peticionário |
| Registo Biográfico, Composição de órgãos, Orçamento do Estado, Agenda e outros | vários | — |

As votações não são um conjunto à parte: vêm dentro das iniciativas.

**Formato e acesso.**
- Não há API. Os ficheiros saem de `app.parlamento.pt/webutils/docs/doc.<ext>?path=<token>&fich=<nome>`, e o `path` é um token que muda de página para página. O coletor parte sempre das páginas das pastas e escolhe o ficheiro pelo nome.
- O servidor não envia `Last-Modified` nem `ETag`.
- As respostas grandes cortam-se a meio com frequência: o coletor repete até 5 vezes.
- A página diz que os dados das legislaturas anteriores são atualizados uma vez por mês.

**Volume** (tamanho dos ficheiros JSON de Iniciativas, medido pelo `Content-Length` a 1/12/2026):

| Legislatura | Iniciativas (JSON) | Iniciativas contadas | Das quais propostas e projetos de lei, revisão constitucional e apreciações parlamentares |
|---|--:|--:|--:|
| X (2005–2009) | 44,2 MB | 2.073 | 1.341 |
| XV (2022–2024) | 99,0 MB | não contadas | — |
| XVI (2024–2025) | 65,1 MB | 1.548 | 680 |
| XVII (2025–) | 104,7 MB | não contadas | — |

### Condições de uso

- A página dos dados abertos diz que os dados «podem ser livremente reutilizados por qualquer instituição ou pessoa para a criação de novos conteúdos, devendo apenas ser mencionada a fonte (Assembleia da República)».
- Não nomeia uma licença e não pede autorização prévia.
- `robots.txt`: dá 404 em www.parlamento.pt e em app.parlamento.pt.
- Não se encontrou uma página de aviso legal ou de termos no site (o rodapé carrega por JavaScript), nem os conjuntos da AR no dados.gov.pt.

**Conclusão:** as condições permitem a reutilização, com a atribuição. Cada registo leva no bloco `reuse` a atribuição «Assembleia da República (www.parlamento.pt), dados abertos» e a frase da página.

### O que acrescenta ao produto

- **Trabalhos preparatórios.** A exposição de motivos de uma proposta ou de um projeto explica o problema que a lei quer resolver e a intenção do legislador. Na interpretação de uma norma (artigo 9.º do Código Civil), é a fonte mais direta do «pensamento legislativo».
- **A ligação lei ↔ iniciativa.** Pelos Diplomas Aprovados, cada iniciativa que deu origem a uma lei fica ligada ao registo dessa lei no acervo (relação `originated`). O passo seguinte é a ligação inversa: na lei, «foi aprovada a partir da Proposta de Lei n.º X, com esta votação».
- **A tramitação.** Votações por partido, pareceres das comissões e publicações no DAR, com as ligações para os debates.
- **Análise de casos:** ajuda pouco a prever o resultado de um caso. Ajuda a explicar porque é que uma norma diz o que diz, e se uma alteração recente foi pensada para situações como a narrada.

### Dados pessoais

- **Guardam-se** os deputados, os grupos parlamentares e os membros do Governo como autores, relatores e oradores. São titulares de cargos públicos no exercício de funções, e a AR publica-os como dados abertos.
- **Não se guardam:**
  - os convidados das audições e dos debates (`convidados`), que podem ser cidadãos privados;
  - os peticionários (`PetAutor`, nome completo do primeiro peticionário). As petições não são recolhidas.
  - Faz o mesmo que a lexifina/portugal-law.
- O texto das iniciativas fica como a AR o publica. Como na CNPD e no TC, não se reidentifica nem se cruza nada.

### Coletor

- `src/leis_portugal/sources/parlamento.py`: leitura das pastas e dos ficheiros, das iniciativas e dos diplomas, e o registo em Markdown.
  - **O texto vem do documento original, não da conversão para PDF.** A ligação dos dados abertos (`doc.pdf?…&fich=….docx`) dá um PDF convertido pela AR. Essa conversão repete o cabeçalho em cada página e cola o número da página à última linha. Também tira do sítio a numeração automática do Word («1 - », «a)») e junta-a no topo da página.
  - O coletor pede o original (`doc.docx?…`, ou `doc.doc?…`) e lê-o assim:
    - o `.docx` em Python, com a numeração do Word reconstruída a partir do `numbering.xml`;
    - o `.doc` com o `textutil` do macOS, como na CNPD.
  - Fica o PDF quando o original falha ou quando não há `textutil`, por exemplo no Linux. Nesse caso tiram-se o cabeçalho e o número da página.
- `services/decisions.py`, `ParlamentoIngestion`: retoma onde parou e guarda as falhas em `reports/parlamento_failures.jsonl`.
- Comando: `leis-portugal collect parlamento [--legislaturas XVI,XV] [--tipos …|todos] [--limit N] [--refresh] [--sem-texto]`. Por omissão recolhe todas as legislaturas, da mais recente para a mais antiga, e os tipos que mudam a lei: Proposta de Lei, Projeto de Lei, Projeto de Revisão Constitucional e Apreciação Parlamentar.
- **Onde fica:** `data/parlamento/iniciativas/<legislatura>/<tipo>/<tipo>-<n>-<legislatura>.md` (por exemplo, `…/xvi/propostas-de-lei/proposta-de-lei-12-xvi.md`), com o id `pt:ar:iniciativa:<IniId>`.
- **Fora do índice:** o `data/parlamento/` é uma coleção à parte, como as decisões da CNPD e do TC. Não entra no índice do RAG sem uma decisão e uma medição.
- **Testes:** `tests/test_parlamento.py` (18 testes).
- Registo no `config/sources.yml` (fonte `parlamento`).

### Piloto (XVI Legislatura, 300 iniciativas)

Feito a 1/12/2026 num acervo temporário, fora do repositório: `--root` numa pasta à parte, com o `data/portugal` do checkout principal só para ler as leis. Comando: `collect parlamento --legislaturas XVI --limit 300` (propostas de lei primeiro, depois os projetos de lei, por número). Foi seguido do `leis-portugal validate`.

**Resultado da recolha:** 300 iniciativas (56 propostas e 244 projetos de lei), em cerca de 6 minutos. 0 falhas, e a validação passou sem erros.

| | Registos |
|---|--:|
| Com ligação ao texto e com texto extraído | 115 (98 de `.docx` e 17 de `.doc`) |
| Com ligação ao texto e sem texto | 0 |
| Sem ligação ao texto nos dados abertos | 185 (41 das 56 propostas de lei; 144 projetos) |
| Com página do PDF sem texto | 0 (eram 4 quando se lia o PDF convertido) |

**Lacuna da fonte:** em toda a XVI, 247 das 674 propostas e projetos de lei não têm `IniLinkTexto`. Nem a fase «Entrada» tem publicação no DAR. Ficam com a tramitação completa, e o texto diz que a AR não o liga.

**Qualidade do texto** (n = 115, todas as que têm texto):
- **Tamanho:** mediana de 8.238 carateres, mínimo 2.067.
- **Lixo:** 0 com carateres trocados (U+FFFD) ou com menos de 60 % de letras.
- **Cabeçalhos repetidos:** 0. Com o PDF convertido havia, por exemplo, 13 «PRESIDÊNCIA DO CONSELHO DE MINISTROS» em 4 propostas, mesmo depois de tirar os cabeçalhos.
- **Estrutura:** 108 têm a exposição de motivos ou a nota justificativa, e 111 têm o «Artigo 1.º».
- **Numeração:** em 607 artigos com números, 598 começam em «1 -» pelo critério automático. Os outros 9 foram lidos à mão e estão certos: usam outro traço («1 —», «1-A», «1.»), não têm números, ou o número está dentro de texto citado.
- **Leitura à mão** da Proposta de Lei n.º 31/XVI (56 artigos) e da 30/XVI: números e alíneas no sítio («1 - A presente lei executa…», «a) O Regulamento (UE) 2019/1238…»).

**Ligações às leis:**
- **No piloto:** 48 das 300 iniciativas deram origem a um diploma publicado. As 48 ligam ao registo do DRE no acervo, sem nenhuma por número.
- **Em toda a XVI**, verificadas fora do coletor: 379 ligações iniciativa → diploma, para 283 diplomas distintos, todos no acervo e todos com o mesmo número e a mesma data de publicação no DR que o registo do acervo. 0 discrepâncias.
- **Erro achado e corrigido no piloto:** o número da lei vem em dois campos (`Numero` «45» e `Numero2` «A»). A Proposta de Lei n.º 26/XVI (Orçamento do Estado para 2025) ligava à Lei n.º 45/2024 em vez da 45-A/2024. Corrigido, com teste. As leis da XVI ligadas ao acervo passaram de 292 para 308.

**Ressalvas:**
- A qualidade foi medida só na XVI, onde quase tudo é `.docx`. As legislaturas antigas têm mais `.doc`, que só se leem bem no macOS.
- Não se comparou o texto da iniciativa com a publicação no DAR II-A.

### Recolha completa

Feita a 1/12/2026 no checkout principal, no Terminal, das 12:14 às 14:31 (2 h 17 min), com `collect parlamento` e os quatro tipos que mudam a lei, da XVII à II. Depois repetiram-se 416 iniciativas com `--ids` (ver «Correções durante a recolha») e correu o `--religar`.

**Resultado:**
- 13.756 iniciativas em `data/parlamento/iniciativas/` (219 MB):
  - 2.337 propostas de lei;
  - 10.556 projetos de lei;
  - 87 projetos de revisão constitucional;
  - 776 apreciações parlamentares.
- 0 falhas de recolha nas legislaturas que têm dados.
- As 2 falhas em `reports/parlamento_failures.jsonl` são a I Legislatura, cuja pasta não tem ficheiros JSON. Estão marcadas com `nota` como lacuna da fonte.
- Validação dos 13.756 registos contra o esquema: 0 erros, sem ids repetidos nem corpos vazios. O registo de fontes também valida.

| Legislatura | Iniciativas | Com texto | Sem ligação ao texto nos dados abertos | Ligações a leis do acervo |
|---|--:|--:|--:|--:|
| XVII (2025–) | 984 | 782 | 202 | 142 |
| XVI | 680 | 433 | 247 | 101 |
| XV | 1.129 | 809 | 320 | 168 |
| XIV | 623 | 224 | 399 | 190 |
| XIII | 1.142 | 379 | 763 | 480 |
| XII | 1.548 | 875 | 673 | 530 |
| XI | 794 | 415 | 379 | 171 |
| X | 1.341 | 706 | 635 | 489 |
| IX | 792 | 508 | 284 | 305 |
| VIII | 707 | 547 | 160 | 282 |
| VII | 1.066 | 0 | 1.066 | 586 |
| VI | 757 | 0 | 757 | 336 |
| V | 957 | 0 | 957 | 472 |
| IV | 501 | 0 | 501 | 137 |
| III | 188 | 0 | 188 | 76 |
| II | 547 | 0 | 547 | 94 |
| **Total** | **13.756** | **5.678** | **8.078** | **4.559** |

**Texto:**
- Das 13.756 iniciativas, 5.678 (41 %) têm texto:
  - 1.763 de `.docx`;
  - 3.824 de `.doc`;
  - 91 de PDF.
- Não há nenhuma com ligação ao documento e sem texto.
- 3 têm uma ou duas páginas do PDF sem texto.
- As outras 8.078 não têm ligação ao texto nos dados abertos: ficam com a tramitação e uma frase que o diz.
- Da VII para trás (até 1999) os dados abertos não ligam o texto de nenhuma iniciativa.
- **Leitura automática:** em 5.678 textos, mediana de 8.294 carateres.
  - 4.510 têm exposição de motivos, nota justificativa ou preâmbulo.
  - 9 foram marcados como suspeitos (carateres de controlo ou menos de 60 % de letras). Lidos à mão: 7 eram tabelas de coordenadas e listas de assinaturas, e estavam certos. Os outros 2 eram lixo binário do `textutil` e foram corrigidos (ver abaixo).

**Ligações às leis:**
- 4.562 ligações iniciativa → diploma publicado. 4.559 ligam ao registo da lei no acervo.
- As 4.559 foram conferidas uma a uma contra o `official_number` do registo do acervo: 0 discrepâncias.
- 3 ficam só pelo número (`pt:numero:…`) porque o acervo não tem a lei: a Lei Orgânica n.º 1/2000 (2 iniciativas) e a Lei Orgânica n.º 1-B/2009. É uma falta na recolha do DRE, não da AR.

**Lacunas dos dados abertos da AR (conferidas):**
- **XIV:** o ficheiro de iniciativas, tanto o JSON como o XML, não tem a 1.ª sessão legislativa. Só traz as sessões 2 e 3 (1.574 iniciativas). Faltam, por exemplo, os projetos de lei 1 a 505 e 55 das 120 propostas de lei.
- **I Legislatura:** a pasta não tem ficheiros.
- **Ligação ao texto:** falta em 59 % das iniciativas, e em todas até à VII.

**Correções durante a recolha** (cada uma com teste, no `main`):
- **Leis até 1999:** o acervo grava-as com o ano de dois algarismos (`leis/1999/lei-165-99.md`). Da VII para trás quase nenhuma ficava ligada (na VII, 2 leis). A procura passou a experimentar os dois anos, e o `--religar` trocou 1.702 dos 1.705 alvos por número pelo registo da lei.
- **Códigos de campo do Word nos `.doc`:** o `textutil` deixava as instruções das ligações (`HYPERLINK "url"`, também sem aspas) e o `\* MERGEFORMAT`. Tiram-se, e fica o texto que se vê. Foram 378 registos.
- **Números dos artigos em campos do Word** (`Artigo AUTONUMLGL º`): o `textutil` não os calcula. Nesses `.doc` usa-se a conversão da AR para PDF, que os traz. Foram 23 registos.
- **Lixo binário do `textutil`:** em 2 `.doc` (o Projeto de Lei n.º 380/VIII e o 113/X, que tinha 8,6 MB de «ˇˇˇˇ») passou a usar-se o PDF.
- **Descargas cortadas a meio** (`IncompleteRead`) em `.docx` grandes: 13 iniciativas da XVII, que se repetiram.
- As opções `--refazer-sem-texto`, `--ids` e `--religar` ficam para as próximas recolhas.

**Ressalvas:**
- A qualidade do texto foi lida à mão só em algumas iniciativas da XVI (piloto), da XII e da IX. Os números acima são critérios automáticos.
- Não se comparou o texto das iniciativas com o DAR.
- O `.doc` só se lê bem no macOS (`textutil`). Numa recolha no Linux, os `.doc` ficam com o PDF da AR, com o cabeçalho e o número da página tirados.

## ANACOM

### O que há

Por pedidos ao Portal Digital da ANACOM (digital.anacom.pt) e pela cópia da concorrência. Não se fez nenhum pedido às listagens de www.anacom.pt: o `robots.txt` não o permite.

- **Decisões** (`www.anacom.pt/render.jsp?categoryId=377595`) e **decisões em processos de contraordenação** (`categoryId=393199` e `384412`), com uma página por decisão (`render.jsp?contentId=<id>`) e o PDF anexo (`/streaming/<ficheiro>.pdf?contentId=<id>&field=ATTACHED_FILE`).
- **Deliberações e regulamentos:** os que são publicados no Diário da República já entram no acervo pelo DRE.
- **Volume:**
  - **Contado:** 3.429 páginas de decisão de 1991 a 2024, na cópia da lexifina/portugal-law (`reguladores/anacom/decisoes/<ano>/<contentId>/`). São só o texto da página HTML, sem o texto dos PDF. Desde 2007 há entre 117 e 232 por ano.
  - **Estimativa:** com 2025 e 2026, cerca de 3.700 a 3.900.
  - **Não contadas:** as contraordenações. Nos 6 `contentId` de contraordenações procurados, nenhum está na cópia da concorrência.
- **dados.gov.pt:** a ANACOM tem 4 conjuntos, todos de cobertura de redes. Não tem nenhum de decisões.

### Condições de uso

- **`robots.txt` de www.anacom.pt** (lido a 1/12/2026):
  - seis motores de busca (Googlebot, Bingbot, DuckDuckBot, YandexBot, Baiduspider, archive.org_bot) só têm fechados `/pdf`, `/download`, `/rss`, `/form` e outros;
  - para todos os outros agentes: `User-agent: *` e `Disallow: /`.
- **Avisos legais do Portal Digital** (<https://digital.anacom.pt/pt-PT/Avisos-Legais/>; não se encontraram avisos próprios do www.anacom.pt):
  - a ANACOM autoriza a cópia e distribuição desde que:
    - haja referência ao documento original;
    - se inclua o aviso de direitos de autor;
    - o uso se destine «exclusivamente a fins informativos e pessoais, e não comerciais»;
  - a autorização «não contempla modificações ou utilizações derivadas e requer a notificação à ANACOM da sua utilização»;
  - qualquer outro uso tem de ser autorizado por escrito.
- **Enquadramento por confirmar por um jurista:** o artigo 8.º do Código do Direito de Autor exclui da proteção os textos das decisões de órgãos administrativos. Não se sabe se isso prevalece sobre os avisos, e o `robots.txt` é uma barreira à parte.

**Conclusão:** é preciso um pedido à ANACOM, e a tarefa pára aqui. Falar com entidades é de quem mantém o projeto (COMO-DECIDIMOS). O João enviou o pedido a 1/12/2026; o texto está em [`pedido-anacom.md`](pedido-anacom.md).

### O que acrescentaria, e os dados pessoais

- **O que mais serve são as contraordenações.** São casos concretos (faturação, fidelização, portabilidade, livro de reclamações, serviço postal), com a norma violada e a coima, e servem de casos práticos para a análise de casos.
- **Pouco valor:** as inscrições no registo de empresas, que parecem ser uma grande parte das 3.429.
- **Dados pessoais:** as arguidas vistas são pessoas coletivas (MEO, NOS, CTT, IBM). Não se verificou se há pessoas singulares, por exemplo em processos de radioamadores. Antes de um piloto, rever uma amostra; tratar como na CNPD: o texto como vem, sem reidentificar nem cruzar.
- **Piloto proposto, depois da autorização:** 50 decisões de contraordenação de 2022 a 2026, com a página e o PDF de cada uma, para medir a camada de texto e ver se há pessoas singulares.

## Fontes consultadas

- <https://www.parlamento.pt/Cidadania/Paginas/DadosAbertos.aspx>, `DAIniciativas.aspx`, `DADiplomasAprovados.aspx` e `DAdar.aspx` (cerca de 40 pedidos no estudo, mais os do piloto).
- <https://www.anacom.pt/robots.txt>; <https://digital.anacom.pt/pt-PT/Avisos-Legais/>; <https://digital.anacom.pt/pt-PT/Contactos_Sede/>.
- <https://dados.gov.pt/api/1/datasets/?q=anacom> e pesquisas por «assembleia» e «parlamento».
- O repositório lexifina/portugal-law (README, LICENSE e árvore, pela API do GitHub), só como referência.
