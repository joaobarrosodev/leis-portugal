# Assembleia da República e ANACOM: estudo, piloto e recolha (1/12/2026)

A 1/12/2026 comparou-se o projeto com os repositórios públicos concorrentes. A lexifina/portugal-law tem duas coisas que nós não tínhamos: os dados abertos da Assembleia da República (iniciativas, DAR e debates) e as decisões da ANACOM. Este relatório diz o que cada fonte publica, em que condições se pode reutilizar e o que se fez com cada uma.

## Resumo

- **Assembleia da República:** a reutilização é livre, com a menção da fonte, e não há `robots.txt`. Fez-se o coletor (`leis-portugal collect parlamento`), com testes, e um piloto de 300 iniciativas da XVI Legislatura. O piloto passou: 300 registos válidos, 0 falhas, texto em todas as 115 que têm ligação ao documento e ligações às leis conferidas uma a uma. A recolha completa está na secção «Recolha completa».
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
- **Testes:** `tests/test_parlamento.py` (12 testes).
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

Por fazer: todas as legislaturas, com os quatro tipos que mudam a lei, no checkout principal. Começa quando a outra sessão acabar de escrever no `data/`.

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
