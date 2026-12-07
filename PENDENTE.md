# Pendente para segunda-feira (16/11/2026)

O plano semanal do Claude estava a 98 % no sábado (14/11) e renova-se na segunda, por volta das 4h.
Por ordem: primeiro o que gasta pouco, depois o que precisa de modelos.

## 1. Três diplomas consolidados por confirmar: feito (16/11)

Os três estão certos no texto, e o parser lê bem. Os pormenores estão no `consolidacao/README.md`.
A chave «212.º» do DRR 2/2005/M é uma gralha do próprio DRE.

**Gralhas do DRE na numeração dos artigos: corrigidas (16/11).** Eram 138 suspeitas em 119
diplomas. Ficaram corrigidos 78 títulos em 73 diplomas: 44 gralhas isoladas e 34 números
repetidos. Cada um tem uma nota em `notes` com o número que o DRE escreve. A lista está em
`reports/numeracao_artigos_corrigidos.jsonl`. As regras estão em `consolidacao/README.md`.
- A recolha do DRE já corrige as gralhas isoladas dos registos novos, mas não os repetidos. Se um
  dos 34 repetidos voltar a ser recolhido, perde a correção: corre-se outra vez
  `scripts/corrigir_numeracao.py --repetidos --escrever`.
- Sobram 56 suspeitas, todas com o motivo em `reports/numeracao_artigos_suspeitas.jsonl`. Quase
  todas são artigos citados de outros diplomas, números de anexos diferentes ou atos de alteração,
  e não gralhas. Das 10 da UE, nenhuma é uma gralha do EUR-Lex.
- **Artigos com a letra separada: feito (16/11).** Os dois leitores de artigos passaram a ler
  «Artigo 78.º A» e «Artigo 292.º ‐A» (hífen U+2010 do EUR-Lex) como o artigo 78.º-A. São eles o
  `domain/articles.py` e o `avaliacao/comum.py`, que é o do índice do RAG. Antes, o texto destes
  artigos colava-se ao artigo anterior.
  - Com o `articles.py`, ganham-se 144 artigos em 45 registos: 80 de Portugal e 64 da UE.
  - Com o leitor do RAG, ganham-se 140 artigos em 39 registos.
  - Nenhum registo perde artigos. No Aviso n.º 17262/2018, as três unidades «1.º, 2.º, 3.º» davam
    lugar ao art. 82.º-B, que as contém.
  - O `data/` não mudou: só a leitura.
- **Os dois leitores de artigos alinhados: feito (16/11).** Em 1.751.984 títulos `###### Artigo`, os dois
  leitores dão agora o mesmo número em 1.748.096. Antes, divergiam em cerca de 38 mil.
  - **No RAG, 62.402 artigos mudam de chave em 12.516 registos** (55.598 da UE e 6.804 de Portugal). Passam à
    forma das perguntas: «1o», «1g.», «1º.», «1°», «1.», «1», «3. º», «12.ºA» e «3.º–EA» ficam «1.º», «12.º-A»
    e «3.º-EA». A pesquisa procura o artigo pelo número exato, por isso uma pergunta pelo «artigo 1.º» não
    encontrava, por exemplo, os 17 mil artigos «1o» dos atos antigos do EUR-Lex.
  - **No RAG, entram 2.805 artigos** com números compostos dos regulamentos («A/1 - 5.º», «C - 1/4.º») ou
    sem espaço («Artigo12.º»). Saem 4 títulos (como «Artigo Anexo I»), cujo texto passa para o artigo
    anterior.
  - **O `articles.py` lê mais 35.131 artigos** (21.803 da UE): os «1o», «1g.», os aditados com a letra junta e
    os compostos. 3.708 registos que não tinham nenhum artigo passam a tê-los. Só 6 se perdem, nos
    Editais 510/2017 e 790/2018: os números 1.º–5.º eram os n.ºs do artigo D-4/24.º, que agora os contém. Só no Edital 189/2011 mudam ids de forma relevante: os 243 «art-c-N»
    passam a «art-c-1-N-o».
  - Ficam diferentes 2.117 títulos. 1.055 só o RAG lê, e com a chave de antes: são títulos estranhos
    como «Artigo Segundo», «Artigo A» ou «1쨘» (com a codificação errada). 1.056 só o `articles.py` lê:
    quase todos têm a epígrafe depois de um hífen («Artigo 87.º - Ensaios.»), e o RAG continua a não a
    ler. Nos decretos antigos com essa forma, os outros artigos estão em texto corrido antes do título,
    e o índice perdê-los-ia.
  - Nas perguntas da avaliação da UE, 25 chaves passaram à forma nova («1º» → «1.º»). Todas existem no
    registo com o leitor novo.
- O índice e o relatório do `structure` (`--dry-run`) foram refeitos a 16/11: ver o ponto 3.

## 2. Atos da UE em vigor: feito (16/11)

Lista do CELLAR refeita a 16/11: 34.213 atos em vigor, todos no acervo (32.969 com versão
portuguesa oficial e 1.244 em tradução não oficial). Os 30 que faltavam, caso a caso, em
`reports/eurlex_em_vigor_30.md`:

- **23 sem versão portuguesa** no CELLAR, que não estavam no relatório de 11/11: traduzidos como
  os 1.218 (o 3481/80 a partir do italiano, porque o texto inglês do CELLAR é o do 3479/80).
- **3 com a expressão portuguesa sem ficheiros** (só `print`): traduzidos do inglês ou do francês
  (o 30/65/CEE a partir do PDF francês).
- **4 com o número oficial repetido:** gravados com o CELEX no nome do ficheiro.

Verificação às cegas das 26 traduções: 2 erros graves, corrigidos antes de gravar.

**Número oficial errado do CELLAR: corrigido (16/11).** Corrige-se o `official_number`, e o caminho
fica onde está, porque o repositório encontra os registos pelo id (o CELEX). Só se corrige quando
duas fontes concordam contra o CELLAR. Foram 13 decisões, listadas em
`reports/eurlex_numero_oficial_corrigido.jsonl`, cada uma com uma nota em `notes`:
- 10 do BCE com o ano da adoção em vez do ano do Jornal Oficial (2006/48 → 2007/48, 2018/47 →
  2019/47…). O título e o ano da publicação concordam.
- A Decisão (UE) 2016/1717 do BCE, que estava com o número interno (BCE/2016/27).
- A 2016/775 (o CELLAR dava 2016/776) e a 85/269/CEE (dava 1985/1519). O título e o CELEX concordam.

Os outros 40 atos em que o título discorda do número ficam como estão: aí a gralha é do título, e o
CELEX confirma o número (por exemplo, a «Directiva 2010/45/UE» é a 2010/53/UE). A recolha do EUR-Lex
aplica a mesma regra (`official_number` em `sources/eurlex/mapper.py`), por isso a correção não se
perde quando um registo volta a ser recolhido. **Na pesquisa, só conta a partir da próxima
reconstrução do índice:** o de 16/11 ainda tem os números antigos.

## 3. RAG: feito (16/11)

Os números estão no `rag/README.md`, «Tipos novos».

- **Índice reconstruído (16/11)** com o export de 16/11: 267.084 diplomas e 1.576.082 pedaços (eram
  246.506 e 1.484.508). À noite, outra vez, com a 2.ª Série só pela referência (abaixo). Os
  inteiros estão todos na forma «N.º», e nenhuma chave tem o hífen U+2010.
  Teste: «artigo 1.º da Diretiva 88/361/CEE» dá o artigo certo em primeiro lugar (no registo, o
  título é «Artigo 1g.»).
- **Medido no índice novo:** a pesquisa fica igual nas 1.298 perguntas, com os mesmos totais por tipo,
  e só 3 mudam de posição abaixo do 1.º lugar. Nenhum ato traduzido aparece em 1.º lugar, nem
  nessas nem nas 167 da UE.
- **As traduções ficam no índice**, e a resposta avisa quando cita uma (`AVISO_TRADUCAO`).
- **As 11 traduções que faltavam já estão no índice** (1.244). Eram os atos cujo original só existia
  em PDF e que guardavam o aviso da recolha «liga apenas ao PDF oficial». O aviso saiu dos 11
  registos (2b0de97), e o passo da tradução já não o grava.
- **TC 1983–2026:** a avaliação BM25 foi repetida. Entram 2 avisos novos, ambos certos, e nada piora.
  O aviso passou a dizer «ilegal» nas 17 declarações que são só de ilegalidade.
- **2.ª Série:** 54 perguntas verificadas às cegas (`avaliacao/perguntas-serie-ii.jsonl`).
  - Fora do índice, dão 0 %. Dentro, o artigo certo vem em 1.º lugar em 65 % só com BM25 e em 89 %
    com o reranker.
  - Mas, só com BM25, as perguntas reais pioram um pouco: 200 → 192 com o artigo nos 10 primeiros.
  - Com o reranker, as reais pioram: 120 → 115 no 1.º lugar. Em 12 delas, o 1.º lugar passa a ser um
    regulamento ou acordo coletivo da 2.ª Série sobre o mesmo tema.
  - **Só pela referência** (hoje a omissão do `rag.indice`): os atos entram, mas só se encontram
    quando a pergunta os cita. Com o reranker, as 54 dão 91 % em 1.º lugar, e as reais ficam como sem
    a 2.ª Série: 120 no 1.º lugar e 105 certas (eram 101). Só com BM25, as reais perdem um pouco
    (200 → 193 nos 10 primeiros), pelas estatísticas do BM25.
  - **Decisão: o índice de uso passa a ser assim.** Reconstruído na noite de 16/11: 357.148 diplomas, dos
    quais 90.053 só pela referência.
  - **Antes de publicar no Hugging Face, lançar a aplicação nova.** A 0.1.0 não conhece a tabela
    `so_referencia` e poria a 2.ª Série na pesquisa geral. `rag.dados publicar` recusa este índice sem
    `--com-so-referencia`.
  - A perda só com BM25 foi medida outra vez a 18/11: 10 respostas certas em 1.298 (4 reais no
    1.º lugar). A aplicação usa sempre o reranker, onde a perda não aparece, por isso fica como está,
    sem tabela de pesquisa à parte (mudaria o formato do índice).
- **Candidatos ao reranker e pesquisa semântica (19/11):** nas 1.298 perguntas, 15, 30 e 50 candidatos dão
  617, 614 e 608 certas, e a semântica 611 contra 613. Tudo dentro do ruído do reranker: a nota de um texto muda até 0,6
  com os outros textos do mesmo lote (o modelo é int8), e duas medições da mesma configuração diferem em 8 perguntas.
  **Fica 30 candidatos e a semântica desligada.** Antes de decidir limiares (como o de 3,35 das perguntas por artigo),
  tornar as notas estáveis. Ver «Candidatos ao reranker e pesquisa semântica» no `rag/README.md`.
- **CNPD:** não está no índice nem no RAG. O TC chega às respostas pelo `normas-julgadas.jsonl`.
- **Modo sem IA (17/11):** mostra os 3 artigos mais prováveis, cada um com o âmbito («Função
  pública», «Regime geral»…). Numa pergunta que não fala da função pública, a lei geral passa à
  frente dos regimes da função pública, e as portarias e despachos de antes de 1990 ficam atrás.
  Com o reranker, as reais passam de 108 para 112 certas, e nada piora. Também passaram a contar
  como em vigor os artigos repostos depois de revogados (159, entre eles o arrendamento do Código
  Civil). Ver «Modo sem IA» no `rag/README.md`.

## Compostas: mais artigos no contexto do LLM (medido a 19/11: fica 8)

Os números estão no `rag/README.md`, em «Compostas: 8 contra 16 artigos no contexto, com o LLM e os juízes».

- **Medido** com uma só pesquisa por pergunta (índice de 17/11 numa cópia fixa), o LLM e os quatro juízes às cegas. Certas
  pelos juízes, com 8 e com 16 artigos:
  - compostas (100): 72 → **79**, com 7 ganhos e 0 perdas; erradas 5 e 5; fiabilidade 94 % nos dois;
  - premissa errada (50): 45 → 46, com 1 ganho e 0 perdas; mais uma incompleta com 16 (2 contra 1);
  - sem resposta (80): recusa 79 → 78 (com 16 responde à sem-076).
- **Reais (100, semente 16), medidas a pedido do João:** certas 91 e 91; não certas 2 → 4; fiabilidade 98 % → 96 %.
  Há 3 ganhos (artigo em 10.º ou 11.º) e 3 perdas. Duas das perdas têm o artigo em 1.º lugar e são, provavelmente, variação.
- **Decisão: fica 8** (`ARTIGOS_NO_CONTEXTO`). A regra era mudar se as reais não piorassem mais do que 1 em 100, e pioraram 2.
  Se se quiser voltar a isto, o passo seguinte é medir a variação: repetir as mesmas 100 reais com 8 artigos e ver quantas
  mudam sozinhas. Sem isso, não se sabe se os 2 erros a mais são do contexto.
- **À parte, para a pesquisa:** ~~subir o `maximo` do reranker~~. Medido a 19/11: com 50 candidatos, as compostas com
  os artigos nos 10 primeiros vão de 64 para 61, e as certas no total descem de 614 para 608. Fica 30 (`rag/README.md`,
  «Candidatos ao reranker e pesquisa semântica»).

## Última milha nas reais: o que falta ligar na aplicação (medido a 20/11, ligado na 0.1.2)

Os números estão no `rag/README.md`, em «Última milha nas reais: as peças que faltam ligar».

- **Medido** nas 281 reais, no índice final, com uma só pesquisa por pergunta. Certas / respondidas:
  - A, a aplicação 0.1.1: 115 / 185, com o artigo certo em 1.º em 140 e nos 8 primeiros em 233;
  - B, A com as notas estáveis do reranker: 108 / 186 (4 ganhos, 11 perdas);
  - C, B com o reranker a ler as perguntas do artigo: **149 / 211** (50 ganhos, 16 perdas), com o artigo em 1.º em 173. «Sem resposta» respondidas: 7 de 80, contra 5;
  - D, C com o LLM a escrever a partir dos 8 primeiros artigos (limiar 1, quatro juízes): **231 / 241** (124 ganhos, 8 perdas). «Sem resposta» respondidas: 2;
  - B com o LLM (medido a 23/11, sobre a pesquisa da B porque a da A não ficou gravada): **206 / 214** (97 ganhos, 6 perdas). Separa o efeito: o LLM leva de 115 para 206 e as perguntas no reranker de 206 para 231 (31 ganhos, 6 perdas);
  - D com a pergunta reescrita (`reescrita2`), como a aplicação faz com chave: **249 / 257** (144 ganhos, 10 perdas), com o artigo certo nos 8 primeiros em 263. «Sem resposta» respondidas: 4;
  - B com o LLM e a pergunta reescrita (23/11): **244 / 253** (138 ganhos, 9 perdas), com o artigo certo nos 8 primeiros em 262. «Sem resposta» respondidas: 2. Com chave e reescrita, as perguntas no reranker valem só +5 (244 → 249, 11 ganhos e 6 perdas).
- **Das 93 perguntas com o artigo certo do 2.º ao 8.º lugar,** ficam certas 35 na C, 85 na D e 86 na D com reescrita. Das 115 certas da A, perdem-se 16 na C, 8 na D e 10 na D com reescrita.
- **Confirmado nas 1.298 perguntas:** a C dá 747 certas contra 619 da A (152 ganhos, 24 perdas). Reais 115 → 149, coloquiais 23 → 109 (inflacionado: partilham vocabulário com as perguntas dos artigos), e os outros tipos ficam iguais (7 ganhos e 5 perdas em 506).
- **O que compensa:** o reranker a ler as perguntas (sem chave) e o LLM com a reescrita (com chave). Com chave, as perguntas quase não somam à reescrita. As notas estáveis sozinhas não melhoram o número; servem para a medição ser repetível.
- **Limiar da C, decidido a 27/11 (o João deixou a decisão comigo): 3,5.** Fica com as mesmas 5 «sem resposta» da A, 145 certas e 51 erradas, contra 70 com o limiar 3. É a escolha da qualidade: menos respostas erradas por 4 certas a menos. Só sem LLM; com LLM o limiar continua 1.
- **Ligado na aplicação 0.1.2 a 01/12** (`rag.pesquisa.abrir`): o reranker lê as perguntas do artigo, as notas são estáveis e o limiar sem LLM é 3,5. O índice publicado no HF (`2026-11-27`) tem as perguntas de 14.453 artigos. Medido sobre esse índice, como a aplicação corre (`rag/README.md`, «Aplicação 0.1.2: o que se ligou»):
  - nas 221 da UE e da 2.ª Série, que não afinaram nada: 189 → 189 certas, 0 ganhos e 0 perdas;
  - nas 1.298: 641 → 784 certas (175 ganhos, 32 perdas), reais 128 → 177, «sem resposta» respondidas 6 → 5. Fora das compostas, as erradas ficam em 123;
  - das 32 perdas, 11 são o custo do limiar 3,5 (nota entre 3 e 3,5). Nenhuma vem do código das revogações de 30/11;
  - ressalvas: o limiar foi escolhido nas reais e nas «sem resposta» deste conjunto; as coloquiais estão inflacionadas; com chave não se voltou a medir.
- **Por fazer:**
  - **o HF e a aplicação não levam a `vigencia-revista.jsonl` nem a `revogados-por-prova.jsonl`.** Copiá-las para a pasta do índice ao publicar não chega: o `rag.dados` não as envia nem as descarrega, e o `nomes_a_manter` apagá-las-ia do repositório do HF na publicação seguinte. Sem elas, a aplicação não dá os avisos de vigência revista nem conta como revogados os 37 artigos da lista por prova. A medição da 0.1.2 foi feita sem elas, como a aplicação corre. Há dois caminhos: o `rag.dados` publicar e descarregar os dois ficheiros com o índice, ou a aplicação levá-los no pacote (`app/leis-portugal.spec` e o sparse-checkout do `aplicacao.yml`). Qualquer deles pede medir outra vez;
  - o servidor MCP (`mcp/servidor.py`) continua com o reranker da 0.1.1: lotes de 16, sem ler as perguntas.

## Leitura do índice e nomes: o que ficou por corrigir (20/11)

Das sessões do texto corrido (`rag/corrido.py`, 45c59705eac) e dos nomes e ligações (0f0ac113a32), já arquivadas.

**Leitura (`rag/indice.py`, `avaliacao/comum.py`):**
- ~~**CPT (Código de Processo do Trabalho):** o nome do anexo vem colado ao primeiro título («CÓDIGO DE PROCESSO DO TRABALHO Disposições fundamentais»), por isso o nome do código não o encontra.~~ Feito a 23/11 (`avaliacao/comum.py`, `_sem_titulo_colado`): a parte passa a «Anexo — CÓDIGO DE PROCESSO DO TRABALHO» e o nome resolve para ela, e não para os 3 artigos do decreto. Era o único caso no acervo.
- ~~**DL 48/95:** o articulado do decreto e o Código Penal ficam na mesma parte, com chaves repetidas.~~ Feito a 23/11: um `## CÓDIGO …` (ou `ESTATUTO`, `REGULAMENTO`, `REGIME`) no articulado do decreto, com a numeração a recomeçar, abre a parte «Anexo — CÓDIGO PENAL». Muda em 6 registos: Código Penal (DL 48/95), de Processo Penal (DL 78/87), do Registo Predial (DL 224/84), CIRS de 2001 (DL 198/2001), REBAP (DL 349-C/83) e DL 272/90. Os três estatutos das ordens de 2015 ficam como estão: o `## ESTATUTO` está dentro do anexo de republicação. Depois da reconstrução, correr `python -m rag.jurisprudencia` e `python -m rag.uniformizacao`: as normas do CP, do CPP e do CRP passam para as partes novas (ver `rag/README.md`).
- **Bases soltas (passo 4 do texto corrido, ficou de fora):** os 242 registos misturam a redação nova citada com a republicação no anexo, muitas vezes com várias numerações; não se encontrou uma regra segura para as separar. Nos decretos de concessões de 2010–2015, a maior parte das bases fica para lá dos 30.000 caracteres do último artigo e não entra no índice. A Lei n.º 95/2019 (Lei de Bases da Saúde) é um dos casos.
- ~~**Erro latente em `aplicar_redacoes`:** uma marca sem artigos e sem ponto de início dava `TypeError`. Nenhuma das 565 marcas atuais é assim; falta a guarda e um teste.~~ Feito a 23/11: não fecha nenhum pedaço; teste em `tests/test_copias.py`.

**Nomes e estado:**
- ~~**Registo Civil:** o nome resolve para o DL 47678, de 1967, que o DRE dá como em vigor. O Código do Registo Civil em vigor é o do DL 131/95: confirmar o estado do DL 47678 e pôr o nome a resolver para o DL 131/95.~~ Feito a 23/11, por prova manual (`reports/vigencia-manual.jsonl`): o DL 47678 foi substituído pelo novo Código do Registo Civil do DL 51/78 (em vigor a 1/4/1978), que o DL 131/95 revogou depois. Nenhum dos dois o revoga por extenso; o DRE dá-o como em vigor, sem relação. Fica `not_in_force` no próximo `structure`, e o nome passa a resolver para o DL 131/95, que é o único em vigor.
- ~~**DR 31/83:** os dois registos têm estados contraditórios; ver qual é o certo.~~ Feito a 23/11: revogado pela Lei n.º 14/2015 (art. 37.º, alínea b)), a partir de 15/8/2015. O DRE já o dá no registo pt:dre:312835 («Revogado, a partir de 15.08.2015»); o outro (pt:dre:297783, o do 1.º Suplemento) fica `repealed` por prova manual no próximo `structure`.
- **Código Comercial (linha 10 do inventário da camada 1): por fechar.** Procurado de novo a 23/11. No DRE só está a Carta de Lei de 28/6/1888 que o aprova (já no acervo); o articulado não está nem no Diário do Governo n.º 203, de 6/9/1888, nem na legislação consolidada. Não encontrei outra fonte oficial portuguesa com o texto. A Procuradoria-Geral Distrital de Lisboa publica o código consolidado, mas não é uma fonte registada e as condições de reutilização não estão confirmadas: é decisão do João.

## Sem solução por agora (23/11)

Três falhas da camada 1 que ficam como estão, com o motivo. Nenhuma tem regra segura nem fonte oficial hoje; voltam a abrir-se se isso mudar.

- **Código Comercial:** não há fonte oficial com o articulado. O DRE só tem a Carta de Lei de 28/6/1888 que o aprova (já no acervo); o texto não está no Diário do Governo n.º 203, de 6/9/1888, nem na legislação consolidada. A Procuradoria-Geral Distrital de Lisboa publica o código consolidado, mas não é uma fonte registada do projeto e as condições de reutilização não estão confirmadas. **Decisão do João:** usar ou não a PGDL, e pedir-lhe as condições se sim. Pormenor acima, em «Leitura do índice e nomes», e em `reports/camada-1-falhas-de-dados.md`, «Linha 10».
- **Bases soltas:** 242 registos com bases fora de títulos (a Lei n.º 95/2019, Lei de Bases da Saúde, entre eles). Misturam a redação nova citada com a republicação no anexo, muitas vezes com várias numerações, e não se encontrou regra que as separe sem erro. Nos decretos de concessões de 2010–2015 a maior parte das bases fica para lá dos 30.000 caracteres do último artigo e não entra no índice. Pormenor acima e em `reports/leitura-texto-corrido-amostra.md`.
- **Estatuto Judiciário (DL 44278, de 1962; vista 039 da ronda 117):** não se consolida. Ficaram 322 trechos em dúvida e 3 instruções em falta porque os dois alteradores principais, o DL 202/73 e o DL 414/73, misturam os artigos deles com os do Estatuto que redigem, com a numeração a recomeçar a meio; o leitor de texto corrido recusa-os, como deve. Destravá-lo pedia uma ronda própria com o texto inteiro dos alteradores (a vista já tem 1,2 milhões de caracteres), e o Estatuto foi em grande parte substituído pela legislação posterior de organização judiciária e pelos estatutos das magistraturas, embora o DRE o dê como em vigor: não compensa, por agora. O motivo está em `consolidacao/auditoria/camada1-estado.jsonl`.

## Direção do produto (João, 27/11)

- **O produto trabalha com o LLM do próprio cliente:** o Claude, o ChatGPT ou o Gemini que ele já paga, pelo servidor MCP ou com a chave dele. Assim não tem custo para nós. As peças sem LLM (o reranker, o limiar) servem a pesquisa.
- **O reranker por passagens fica desligado**, e as melhorias continuam por este caminho.
- **Nada vai a um advogado, nem os casos, enquanto o produto não responder bem**, mesmo quando o advogado escreve de forma simples.
- **Ordem a seguir:** fechar a auditoria (a sessão retomou a 27/11), depois reconstruir o índice com o lote 121 em diante e as perguntas por artigo, e depois publicá-lo.
- **À espera de terceiros, sem mudança:** IGFEJ e CSM, TC e CNPD, e a chave da API. Para medir, usam-se sessões do Claude.
- **Código Comercial:** continua à espera; não bloqueia.

## Histórico git das versões: feito (01/12)

As versões dos 11 070 diplomas com histórico estão num histórico git: um ficheiro por artigo, um commit por versão, com a data de entrada em vigor e o ato que a produziu como autor. `git blame` diz que ato escreveu cada parágrafo. O gerador é o `scripts/historico_git.py`, e os números e as ressalvas estão em [`reports/historico-git.md`](reports/historico-git.md).
- **Feito:** 32 330 commits; o `.git` tem 386 MB depois do `repack`. A verificação dá o texto e o autor certos nas 31 315 versões. Em Portugal, 95,1 % das alterações têm o ato que as produziu; o resto fica atribuído ao editor, por falta de dados.
- **Atribuição medida numa amostra aleatória:** das linhas que o `git blame` dá a um ato de alteração, 53 em 69 (77 %) têm o texto no próprio ato publicado. As outras 16 não estão em nenhum ato do diploma no acervo: ato sem texto, outra redação do DRE ou erro da fonte, causas não separadas. 77 % é um mínimo.
- **Ressalvas:** uma versão por data e não por ato (os atos do mesmo dia só se separam pelas notas do DRE); o editor fica com 2 831 versões, por falta de dados; na UE, 23 % das versões ficam com o editor, e 2 549 só igualam o `version-at` a menos da formatação.
- **Publicação (decisão do João, 01/12):** ramo órfão `historico` deste repositório, abaixo de 1 GB, por push normal: `git -C historico-git push https://github.com/joaobarrosodev/leis-portugal.git main:refs/heads/historico`.
- **Por decidir:** de quanto em quanto tempo se gera de novo. Os commits mudam a cada geração, e por isso cada geração nova vai para um ramo novo, ou substitui o `historico` com a decisão do João.

## Rastreabilidade e distribuição: decisões do João (27/11)

Das sugestões de 27/11, ficaram feitos:
- o diferencial e os exemplos no topo do README;
- a tabela dos metadados para RAG, com a cobertura real do `legal_status` e do ELI;
- o índice mestre leve (`exports/catalogo.jsonl.gz`, 12 MB);
- o workflow manual de exportação para Releases;
- o servidor MCP (`mcp/`).

Decisões do João a 27/11:
- **Commits por diploma: não.** O commit diário fica como está.
- **Ligações dentro dos ficheiros:** o João volta a explicar o que quer. Até lá, ficam nas exportações e no MCP.
- **Releases:** à mão, quando fizer falta. O primeiro correu a 27/11.

O que estava proposto:

- **Commits por diploma na atualização diária.** Hoje há um commit por dia («Atualização diária: …»). A alternativa é um commit por diploma, com o número e a data no título: por exemplo «Decreto-Lei n.º 98/2026 (DR 1.ª Série de 2026-11-26): publicação», ou «: consolidação pelo DRE».
  - Custo: 50 a 300 commits por dia no `main`.
  - Ganho: `git log -- <ficheiro>` passa a mostrar o diploma que mudou cada ficheiro.
  - **Não dá `git blame` por artigo como «este decreto alterou este artigo».** A versão consolidada entra quando o DRE a publica, muitas vezes com várias alterações juntas, e não uma alteração de cada vez. Para isso era preciso reconstruir o histórico de cada diploma a partir das versões (`.versoes.json`), uma versão por commit com a data da alteração, num ramo ou repositório à parte. É um trabalho grande.
  - Decisão: mudar o commit diário? Fazer o histórico por versões? (O histórico por versões ficou feito a 01/12: ver «Histórico git das versões».)
- **Ligações cruzadas dentro dos ficheiros.** As relações já existem: 1,42 milhões, em `relacoes` no SQLite, no Parquet e na ferramenta `relacoes` do MCP. Escrevê-las nos ficheiros, como ligações relativas nas citações do texto ou como uma lista «Diplomas relacionados» no fim de cada ficheiro, mexe nos 460 mil ficheiros de `data/`. Isso vai contra «base sólida primeiro» enquanto a auditoria da camada 1 não fechar.
  - Decisão: escrever as ligações nos ficheiros, ou deixá-las nas exportações e no MCP?
- **Publicar.** O workflow `exportacao.yml` só corre à mão, e o índice de pesquisa já está no Hugging Face.
  - Decisão: correr o primeiro Release, e de quanto em quanto tempo correr os seguintes?

## Usar sem instalar: preparado, não ligado (decisão do João, 1/12)

O estudo, as medições e a recomendação estão em [`reports/usar-sem-instalar.md`](reports/usar-sem-instalar.md). Os limites oficiais dos alojamentos estão no anexo, com as fontes.

Feito, com o interruptor desligado:
- **`mcp/servidor_http.py`:** o servidor MCP por HTTP e uma API REST de pesquisa, com testes. Por omissão só escuta em 127.0.0.1. Para escutar fora, é preciso `LEIS_PORTUGAL_HTTP_PUBLICO=1`.
- **`rag/navegador/catalogo/`:** uma pesquisa de diplomas toda no browser, sem servidor. Procura por título e número (10,5 MB, ~45 ms por consulta) ou também pelo sumário (45 MB, ~170 ms). Não está ligada a partir do site.

Não há deploy, conta, chave nem domínio, e nada no site, no README ou na aplicação o anuncia.

**O que as medições mostraram (n e ressalvas na proposta):**
- **Sem o reranker:** a pesquisa usa 86 MB e 1,3 s de CPU por pergunta.
- **Com o reranker:** usa 1,4–1,5 GB e ~60 s de CPU por pergunta. Num alojamento barato de 2 vCPU, isso dá meio minuto ou mais.

**Decisões do João, para ligar:**
- **Pesquisa de diplomas no site:** não custa nada e não recebe perguntas. Pô-la no site, e com que variante? A do sumário ainda ordena por data e não por relevância.
- **Servidor MCP remoto e API:** o servidor recebe as consultas de pesquisa (não as guarda), o que muda o princípio 6 do `COMO-DECIDIMOS.md`. Há duas escolhas:
  - **sem o reranker:** ~6 € + IVA ou 9 USD por mês, mas a pesquisa é pior (nas reais, 59 % contra 78 % nos 5 primeiros);
  - **com o reranker:** uma máquina de ~8 vCPU, ~31 USD por mês.

  Em ambos os casos, um preço fixo, onde o abuso dá «ocupado» e não fatura. Os passos estão na secção 6 da proposta.

## Atualização diária a vermelho: causas e correção (30/11)

O workflow «Atualização diária» acabou em falha em 16 das 17 execuções de 13 a 29/11 (a de 14/11 passou). São as execuções feitas desde que entraram na rotina o TC e a CNPD (12/11) e os cinco tipos da 2.ª Série (13/11). Os registos das 17 foram lidos (`gh run view <id> --log`). Há três causas, e nenhuma é um erro de leitura do código:

- **O site do TC recusa a ligação aos servidores do GitHub** em 8 das 17 execuções (13, 16, 20, 21, 22, 25, 27 e 28/11; no máximo 3 seguidas).
  - Registo (execução 46160550936, 28/11): «TC 2026: falha na listagem: Falha de acesso a https://www.tribunalconstitucional.pt/tc/acordaos/20260001-0100.html: … Failed to establish a new connection: [Errno 111] Connection refused».
  - Nessas execuções falham as quatro listagens (acórdãos e sumárias, 2025 e 2026); nas outras nove não falha nenhuma. A recusa é da execução inteira, por isso repetir o pedido na mesma execução não resolve (o cliente já tenta 4 vezes em 14 s). Deste computador, as mesmas listagens responderam a 30/11.
  - Não se perde nada: a recolha seguinte traz o que faltou (10, 16, 1, 24 e 3 acórdãos nas execuções de 17, 18, 19, 23 e 24/11).
- **Quatro decisões sumárias sem texto na fonte** (191/2026, 726/2026, 10/2025 e 224/2025), tentadas todos os dias.
  - Registo (46279356449, 29/11): «TC decisões sumárias 2026 pt:tc:decisao-sumaria:2026:191: falha: Página sem o texto do acórdão (sem secções WordSection nem Section).» e «…460 na listagem; já no acervo: 456; recolhidos: 0 …; falhas: 4».
  - Conferido a 30/11: as páginas vêm com o bloco do texto (`#dsimport`) vazio. O mesmo nas outras 11 de `reports/tc_sumarias_failures.jsonl`, de anos que a rotina não relê.
- **Um regulamento que o DRE lista no sitemap e devolve vazio** (Regulamento n.º 470-A/2015).
  - Registo (46279356449): «[1/1] falha: /dr/detalhe/regulamento/470-a-2015-69901100: published_detail devolveu um registo vazio para /dr/detalhe/regulamento/470-a-2015-69901100.»
  - Conferido a 30/11: o detalhe devolve a ficha por omissão (Id 0, datas 1900-01-01).
- **Porque só ficava a vermelho em certos dias:** o comando só dava código 1 quando havia falhas e nada recolhido. As duas lacunas repetiam-se todos os dias, mas só contavam nos dias sem documentos novos. Foi por isso que a execução de 14/11 passou, com 14 sumárias e 6 documentos da 2.ª Série novos.

**Decisão (30/11):** a execução só fica a vermelho quando há uma falha a tratar.
- **Lacuna conferida:** uma entrada com `nota` nas listas de falhas (`reports/*_failures.jsonl`) é uma lacuna da fonte conferida à mão. A recolha volta a tentar o documento todos os dias (a fonte pode vir a publicá-lo), mas a falha não conta. Ficaram com nota as 15 decisões sumárias e o regulamento.
  - Uma falha nova não tem nota: a execução fica a vermelho até alguém abrir a página, confirmar que é a fonte e escrever a nota. É de propósito. Se a nota se pusesse sozinha, uma mudança no HTML do Tribunal passava por «sem texto na fonte» sem ninguém ver.
- **TC a recusar a ligação:** fica um aviso na execução e a data em `reports/tc_failures.jsonl` (campo `desde`). Só é falha ao 8.º dia seguido (`collect tc --access-grace 7`).
  - O 7 não é uma medição. Vem de o máximo visto ser 3 dias seguidos, em 17 execuções, e de os acórdãos não terem urgência de um dia. Se o Tribunal passar a recusar sempre, vê-se ao fim de uma semana.
- **Execução manual 46401776277 (30/11): verde.** Apanhou os dois casos reais. O TC recusou a ligação: «falhas: 2 (de acesso, dentro da tolerância: 2)» e o aviso «a fonte não respondeu (2 falha(s) de acesso, desde 2026-11-30)». O regulamento falhou como lacuna conferida: «Diplomas: 4; gravados: 4; ignorados: 0; falhas: 1 (lacunas da fonte já conferidas: 1)». Publicou o commit `328a18b7440`. As decisões sumárias não foram tentadas, porque o TC não respondeu.
- Testes em `tests/test_collect_failures_to_treat.py`. O comando real das sumárias, numa raiz temporária com os 456 registos de 2025 e 2026, deu código 1 com a lista do `main` e 0 com as notas.

**Dias por recuperar: nenhum.** Nas 17 execuções, a recolha por data (`collect dre --from/--to` e `collect eurlex`) correu sem falhas, e todas publicaram (há o `HEAD -> main` em cada registo). O TC, a CNPD e a 2.ª Série não se recolhem por data. Na execução de 29/11 estavam completos, menos as lacunas: TC 2216 de 2216, sumárias 456 de 460, CNPD 148 de 148, 2.ª Série 109.721 de 109.722.

**As outras 27 referências com «registo vazio» (conferidas a 30/11).** Em `reports/dre_missing_failures.jsonl` havia 28, com o regulamento. Todas devolvem a ficha por omissão (Id 0, datas 1900-01-01), e todas ficaram com `nota`:
- **21 são chaves repetidas** de diplomas que o acervo tem com outro identificador do DRE. Exemplo: a Lei n.º 109-A/2001 está no sitemap como `…-229151` (vazia) e como `…-229150`, que é a do acervo. 15 são de março e abril de 2022.
- **3 decretos do Presidente da República faltavam no acervo:** os n.ºs 17/2021 (22/02/2021), 19/2021 e 20/2021 (23/02/2021). O DRE dá-os na lista do dia, com o sumário (uma exoneração e duas prorrogações de mandato), mas o detalhe vem vazio.
  - **Gravados a 30/11** (decisão do João), só com o que a lista do dia dá: número, data de publicação, emissor e sumário, mais o número do Diário da República e o PDF desse número completo. Commit `42516dd2d1f`, em `data/portugal/decretos-presidente-republica/2021/`.
  - Comando novo, só para uso à mão: `collect dre --ref CAMINHO --listed-on AAAA-MM-DD` (commit `57987520e8c`, com testes). Sem `--listed-on`, a página vazia continua a ser um erro. Não substitui um registo que já exista.
  - **Texto tirado do PDF a 30/11** (pedido do João): cada decreto ocupa uma página e tem PDF próprio no DRE (`…/1s/2021/02/03600/0000300003.pdf`, `…/03700/0000300003.pdf` e `…/03700/0000400004.pdf`). O PDF tem camada de texto, não foi preciso OCR. O texto está em `reports/textos-manuais/`, com a prova em `reports/textos-manuais.jsonl`, como o do Decreto-Lei n.º 41561. Commits `e7da169fe73` (textos e código) e `be39868dd7e` (registos, com `leis-portugal textos-manuais`).
    - Conferência: a camada de texto do PDF de cada decreto é igual à da página do número completo (n = 3), a transcrição é igual à camada de texto depois de normalizados hífenes, travessão e maiúsculas (n = 3), e as 3 páginas foram vistas desenhadas.
    - A nota «Fonte sem texto» sai destes registos; o motivo fica na nota «Texto transcrito do PDF oficial».
  - **Metadados do PDF a 30/11** (pedido do João): data de assinatura («Assinado em 8 de fevereiro de 2021» no n.º 17, 16 de fevereiro nos n.ºs 19 e 20), página (3, 3 e 4, do cabeçalho) e PDF do próprio decreto. Ficam no campo novo `metadados` de `reports/textos-manuais.jsonl`, para uma nova recolha não os tirar. Commits `7f0e32fc4b3` (código e lista) e `36849aa9fcf` (registos). O aviso de validação e o `derived_material.notes` passam a dizer de onde vem cada coisa.
    - Os outros decretos do Presidente da República do acervo têm `official_date` vazio, porque o DRE não a dá (visto nos n.ºs 16 e 18/2021). Estes 3 têm-na porque veio do PDF.
  - **ELI a 30/11** (pedido do João): `https://data.dre.pt/eli/decpresrep/N/2021/02/DD/p/dre/pt/html`, a forma de 130 dos 132 decretos do Presidente da República de 2021 que têm ELI (os outros 2 são versões consolidadas). O DRE encaminha os 3 para a página de cada decreto, com o identificador certo; com o dia ou o número trocados (2 tentativas), encaminha para a página de erro. Commits `3dc9aa1adc7` (lista e código) e `63fb51d8a77` (registos).
  - **Vigência: fica `unknown`, que é o que os decretos comparáveis têm.** Nos decretos do Presidente da República de 2019 a 2023, as exonerações estão como `unknown` em 122 de 123 e as prorrogações em 6 de 6. Em 2021, 117 dos outros 134 decretos estão como `unknown`; o n.º 18/2021, do mesmo dia, está como `not_in_force` porque o DRE o diz. Não se preenche a vigência à mão.
  - A referência da publicação fica com a forma da lista do dia («Diário da República n.º 36/2021, de 22 de fevereiro de 2021»), diferente da dos outros registos («…, Série I de 2021-02-22»).
- **1 é uma chave com o número errado:** `regimento/0-2010-31944875`. O mesmo identificador está em `regimento/1-2010-31944875`: o Regimento n.º 1/2010 do Conselho Coordenador do Sistema Educativo, do Jornal Oficial dos Açores (2.ª série, n.º 86/2010, de 05/05/2010). O DRE só tem os metadados, sem texto nem PDF. O acervo não o tinha; tem-no desde 30/11, só com os metadados (`pt:dre:31944875:por`).
  - Causa: a cobertura pelos sitemaps (`services/coverage.py`) fica com a primeira chave de cada identificador. Quando essa falha, a segunda nunca é tentada.
  - **Corrigido a 30/11:** a cobertura guarda as outras chaves de cada identificador em falta (`TypeCoverage.alternatives`), e `collect dre --missing` tenta-as, pela ordem dos sitemaps, quando a primeira devolve o registo vazio. Um identificador com uma só chave dá o mesmo resultado de antes: as contagens, a lista do que falta e a falha com o primeiro caminho (e a nota) não mudam. Testes em `tests/test_dre_sitemap_alternatives.py`.
  - **Medição a 30/11, só a ler** (os 111 ficheiros de sitemap dos tipos do vocabulário, do índice desse dia; 23 descarregados de novo, os outros da cópia local, com a mesma data de alteração do índice; e o detalhe de cada chave no DRE): 1.084.106 identificadores; **17 têm mais de uma chave** (todos com 2). **Em 15 a primeira vem vazia**; nos outros 2 a vazia é a segunda. Em todos os 17 há exatamente uma chave que serve.
    - 7 dos 17 já estão no acervo (o regimento, 5 resoluções de 2019 e 2020 e o Despacho Normativo n.º 48/2019). Ficam 10 fora do acervo: 8 com a primeira vazia (o decreto abaixo e 7 despachos da 2.ª Série) e 2 com a primeira certa (o Despacho (extracto) n.º 66/2022 e a Declaração de Rectificação n.º 86/2026, que só ainda não foram recolhidos).
    - Os 7 despachos são da 2.ª Série, que só se recolhe a pedido (a contagem de 27/10 dá 319.023 despachos em falta); não se recolheram.
    - Ressalva: o sitemap muda de dia para dia, e as 17 contam só chaves com o mesmo identificador. As 21 «chaves repetidas» desta lista têm identificadores diferentes e não entram.
  - **O Decreto n.º 2069-D/1916 (lista abaixo, «só existem no sitemap») tem outra chave:** `decreto/2609-d-1916-626034`, com o mesmo identificador, responde com o Decreto n.º 2609-D (1916). Não há outra chave com o número 2069-D, mas há com o mesmo identificador. A nota não foi mudada à mão.
    - **Recolhido a 30/11** no checkout principal, com `leis-portugal collect dre --missing --types decreto`: «A recolher: 1 (1 com outra chave no sitemap)» e «written: data/portugal/decretos/1916/decreto-2609-d.md (pela chave /dr/detalhe/decreto/2609-d-1916-626034; …2069-d-1916-626034 vem vazia)». É o Decreto n.º 2609-D de 04/09/1916 (Diário do Govêrno n.º 179, 1.º suplemento), sem texto eletrónico; o registo liga ao PDF oficial (pág. 848C, responde), como o 2609-C ao lado. Commit `24964a2ffca`.
    - A entrada do 2069-D saiu da lista de falhas, com mais 152 entradas «sem texto na fonte» de decretos que o acervo já tem (com `--types`, a recolha tira as falhas desse tipo que já não estão em falta). Conferido: os 153 identificadores estão todos no `data/`. Dos «3 só existem no sitemap» ficam 2.
  - `collect dre --ref` dava erro num diploma sem texto nem PDF («sem texto e sem PDF no DRE»), ao contrário de `--missing` e da recolha por datas. **Corrigido a 30/11:** grava o registo só com os metadados, com teste. Numa raiz temporária, o comando real gravou `data/regional/acores/serie-ii/regimentos/2010/regimento-1-2010.md`.
  - **Recolhido a 30/11** no checkout principal, com `leis-portugal collect dre --ref /dr/detalhe/regimento/1-2010-31944875`: `data/regional/acores/serie-ii/regimentos/2010/regimento-1-2010.md` (commit `7cb74990474`). O registo passa no esquema; a validação do acervo inteiro fica para a próxima atualização diária.
- **3 só existem no sitemap:** o Decreto n.º 2069-D/1916, o Regulamento n.º 470-A/2015 e uma Declaração de Rectificação n.º 7/2022 (`…-180477395`). Não há outra chave com o mesmo número, e não se sabe se os diplomas existem. O acervo tem duas declarações n.º 7/2022, e a chave pode ser de uma delas.

**Horário do workflow: passou das 06:15 para as 01:23 UTC (30/11).**
- **O que se viu:** o GitHub arranca as execuções agendadas com horas de atraso. Nas 38 execuções de 23/10 a 29/11, o atraso foi de 4h49 a 11h58 (mediana 8h22), e cresceu: 5h59 de média nas primeiras 7, 10h37 nas últimas 7. A execução lançada à mão arrancou logo.
- **Porque importa:** o script recolhe «ontem em Lisboa» à hora a que arranca. Se uma execução arrancar depois da meia-noite de Lisboa, recolhe o dia errado e o dia anterior fica por recolher. Com as 06:15, a folga era de 17h45 no inverno e 16h45 no verão; com as 01:23, é de 22h37 e 21h37.
- **O dia anterior já está completo à 01:23 UTC** (medido a 30/11):
  - Diário da República: os 45 PDF da 1.ª Série de 19/10 a 27/11 (30 números e 15 suplementos) têm a data de modificação do próprio dia. O mais tardio é um suplemento de 22/10, às 21:10 UTC.
  - Jornal Oficial: os 273 atos de 19/10 a 27/11 (29 dias) entraram no CELLAR no próprio dia, o último às 11:15 UTC.
  - Ressalvas: a data do PDF é a da última modificação, não a da primeira publicação. E um suplemento publicado depois da meia-noite com a data da véspera continuaria a escapar, a qualquer hora.
- **O que não está medido:** se o atraso do GitHub é o mesmo de madrugada. Ver as horas de arranque ao fim de uma semana (`gh run list --workflow atualizacao-diaria.yml`). Também não se sabe se a hora muda a frequência das recusas do TC.

## Recolha do DRE por `--url` apaga a data do sitemap (27/11)

- `collect dre-consolidated --url …` escreve `version_history.source_lastmod: null` e `source.source_modified_at: null`, porque a entrada não vem do sitemap.
  - Consequência: perde-se a data, e o `--stale` seguinte volta a recolher esses diplomas.
  - Visto ao recolher os 100 da linha 9 «dre» da auditoria. O texto e a data de consolidação eram iguais em todos, por isso a recolha foi reposta sem commit.
- **Corrigido a 27/11:** com `--url`, a recolha vai buscar o `lastmod` ao sitemap (`entries_for_urls`, com testes). Sem o sitemap, avisa.

## Casos de advogado: o conjunto de confirmação é o casos4 (1/12)

- **O `casos4` existe e é o conjunto de confirmação** das próximas mudanças ao fluxo de caso (`avaliacao/casos/casos4.jsonl`). Tem 24 casos novos, escritos às cegas e revistos, com a distribuição do `casos3`. Não se afina nada com ele. O `casos3` e os anteriores são conjuntos de desenho.
- **Medição de base, com o fluxo de hoje e sem mudar nada:**
  - 22 de 24 certas para os 2 juízes (n = 24; intervalo de 95 %: 74 % a 98 %);
  - 0 erradas;
  - 87 de 105 essenciais nos 8 primeiros.

  As 2 parciais (`caso4-arr-02` e `caso4-cons-01`) são leis pensadas afastadas por uma norma de âmbito, de exclusão ou transitória, que não chegou ao contexto. É um padrão por corrigir, descrito em `avaliacao/casos/README.md`.
- **Ressalvas:** n pequeno, tudo escrito e julgado por Opus, sem jurista. Com 22 certas, um ganho mal se vê neste conjunto. Não é número para dizer em público.
- **Quando o `casos4` servir para confirmar uma mudança,** passa a conjunto de desenho, e a mudança seguinte precisa de um `casos5`.

## Defeitos de dados vistos nos casos de advogado (26/11)

- **Lei n.º 24/96 (Lei de Defesa do Consumidor), art. 9.º-B «Entrega dos bens»:** no acervo aparece com o texto inteiro e `revogado: False`. Mas o DL 84/2021, art. 54.º, alínea a), revoga-o, e as notas do próprio artigo dizem isso. Foi encontrado por um dos subagentes que escreveram os casos novos (`caso2-cons-03`). É para a auditoria da camada 1 ver se a revogação por um diploma posterior não chegou ao artigo, e se há mais artigos da mesma lei no mesmo estado.
  - **Resolvido a 30/11** (`reports/revogacoes-por-ler-no-indice.md`). O acervo e o índice estavam certos: o DRE guarda o texto antigo com a nota de revogação, e a pesquisa avisa «Artigo revogado». Quem dizia `revogado: False` era a ferramenta dos casos (`avaliacao/casos/artigo.py`), que só lê o texto e não vê os 34.776 artigos do DRE revogados só pela nota. A troca de uma linha ficou com a sessão dos casos.

## Revogações por ler no índice (30/11)

O pormenor está em `reports/revogacoes-por-ler-no-indice.md`.

- **Feito (no `main`, com testes).** Nos 8.685 consolidados portugueses (220.997 artigos), a leitura do «revogado» passa a marcar mais 170 artigos e deixa de marcar 190:
  - **mais 126 com a marca «[Revogado]»** (a leitura só via «(Revogado.)»), sobretudo em anexos de republicação;
  - **mais 7 revogados número a número;**
  - **mais 37 da lista por prova:** artigos que o DRE dá como alterados depois da revogação, mas que continuam revogados. Os 182 casos destes foram todos lidos por dois leitores às cegas: 37 revogados, 123 em vigor, 19 parciais e 3 em desacordo. Entre os 37 estão o Código Penal (arts. 236.º a 239.º, 241.º e 242.º) e 7 artigos do CPT. A lista está em `consolidacao/auditoria/revogados-por-prova.jsonl`;
  - **menos 111 dos nossos consolidados:** a nota «Revogado pelo/a …, publicado em …» também se escreve quando só um número é revogado, e agora decide o texto;
  - **menos 79 e mais 11 no leitor de artigos (`avaliacao/comum.py`):** as notas dos títulos de secção iam para o artigo anterior.
  - **Perguntas:** saíram 62 perguntas de leigo de 18 artigos revogados (`rag/perguntas_artigo/`).
- **No índice de 27/11, sem reconstrução:** com o código novo, 376 pedaços em vigor passam a revogados e 115 deixam de o ser.
- **Falta:**
  - **reconstrução do índice:** só ela leva a correção do leitor (sessão coordenadora, no Terminal);
  - **medição:** depois da reconstrução, correr `python -m rag.avaliar` com esta mudança incluída. Não foi medida nas 1.298 perguntas; no detalhe da última medição, nenhum primeiro resultado está entre os pedaços que mudam;
  - **publicação no HF:** copiar `revogados-por-prova.jsonl` para a pasta do índice, como a `vigencia-revista.jsonl`;
  - ~~**sessão dos casos:** `avaliacao/casos/artigo.py` deve usar `rag.fontes.revogado`. Com isso, o `caso2-cons-03` passa a dar erro no `verificar`;~~ Feito a 30/11 (`b54345b246f`, `tests/test_artigo_casos.py`): o `artigo.py` usa a regra da pesquisa (notas à data de referência e lista por prova), e o `caso2-cons-03` marca o 9.º-B como revogado (`"revogado": true`), por isso os cinco conjuntos dão 0 erros;
  - **aplicação:** a nova leitura só chega a quem a usa com uma versão nova da aplicação, que é decisão do João.

## Texto em vigor contra o DRE, palavra a palavra (1/12)

O pormenor está em `reports/verificacao-dre.md` (script `scripts/verificar_texto_dre.py`, teste `tests/test_verificar_texto_dre.py`).

- **Medido:** na Constituição e em 37 diplomas dos códigos principais, comparou-se o texto do acervo com o texto consolidado que o DRE dava a 1/12 como em vigor.
  - **Antes:** 16.834 de 16.939 unidades e 13.844 de 13.930 artigos iguais palavra a palavra.
  - **Depois da correção do mesmo dia:** **16.904 de 16.939 unidades (99,8 %) e 13.905 de 13.930 artigos (99,8 %)**, em 2.075.915 palavras.
  - **Ressalvas:** o texto do acervo vem da própria consolidação do DRE. Isto mede se a recolha, a conversão e a atualização mantêm o texto do DRE, e não se o DRE consolidou bem. São só 38 dos 8.039 consolidados.
  - **Antes de ir para o README ou o site:** a amostra à mão está feita (todas as 107 diferentes e 12 iguais). A frase pública passa pelo `COMUNICACAO.md`, com as duas ressalvas.
- **Corrigido a 1/12:**
  - o conversor, nos três erros (`ee8a65a465f`, com testes): HTML por converter em texto sem parágrafos, frases partidas por uma ligação solta, e palavras coladas por um `<br>` no início de um `<span>`;
  - 14 diplomas recolhidos de novo no checkout principal (`dfea708aa98`): CT, CPC, CPTA, CIRC, IMI/IMT, ISV/IUC, IEC, CCP, CIRE, CVM, Registo Comercial, Publicidade, LTFP e DL 49/2014;
  - o CPC e o CPTA já mostram a versão do DL 164/2026, e o DL 49/2014 a de 2026-11-28.
  - **Índice:** estes 14 diplomas mudam de texto. A reconstrução fica com a sessão coordenadora.
- **Duvidosos, por decidir** (36 diferenças: 35 unidades do DRE e a Secção IV do CCP, que só o acervo tem):
  - **O DRE dá para hoje um texto que não dá para a data da última versão (35).** São 26 do CCP (`data/portugal/decretos-leis/2008/decreto-lei-18-2008.md`, 23 artigos e 3 secções; a lista está no relatório), o art. 78.º-A do CIRS (`data/portugal/leis/2014/lei-82-e-2014.md`), 7 preâmbulos (CPC, CIRS, CIRC, CE, LTFP, Código Cooperativo e CPI) e o art. 96.º do CPA.
    - O art. 96.º do CPA está duas vezes no `.md` (`data/portugal/decretos-leis/2015/decreto-lei-4-2015.md`, linhas 1394 a 1402).
    - A causa: `collect_history` pede o texto nas datas de entrada em vigor do histórico e guarda cada id de versão com o texto da primeira data. O DRE devolve, para o mesmo id, outro texto conforme a data pedida, e tem versões novas (CCP) sem data na cronologia.
    - Por isso a nova recolha não as apanha (o CPA e o CIRS ficaram iguais).
    - **Decisão em aberto:** pedir também o texto de hoje e guardar a versão com que data, se o DRE não dá nenhuma. A opção a recomendar: o texto do último id visto e, quando há ids novos sem data, uma versão com a data da recolha e uma nota a dizer que a data é da recolha.
  - **HTML mal formado no próprio DRE (1): CIRC, art. 95.º** (`data/portugal/leis/2014/lei-2-2014.md`). Um `title="…` sem aspas de fecho. O conversor deixa a linha como veio, porque tirar a etiqueta à força apagava «2011/96/CE».
- **Por fazer no código:**
  - Um passo que volte a escrever o `.md` quando chega a data de uma versão futura que já está no histórico. Hoje só uma nova recolha o faz.
  - A atualização diária não recolhe a legislação consolidada, e o `--stale` não vê mudanças que o DRE faz sem mudar o `lastmod`. Falta decidir com que frequência se recolhem os códigos todos, sem olhar para o `lastmod`.
  - A recolha por `--url` reescreve o `reports/dre_consolidated_failures.jsonl` só com as falhas dessa corrida (a 1/12 apagou as 276 linhas; foi reposto sem commit).
  - **Fora dos 38:** 511 `.md` do acervo têm `<a href=` cru (2.561 linhas). O conversor já está corrigido, mas só se resolvem com uma nova recolha desses diplomas. Não está medido quantos são do mesmo caso.
- **Repetir a medição** noutra data, com `recolher` e `comparar` e o mesmo conjunto.

## Assembleia da República e ANACOM (1/12)

O pormenor está em `reports/parlamento-e-anacom.md`.

- **AR: as condições permitem.** Os dados abertos «podem ser livremente reutilizados [...] devendo apenas ser mencionada a fonte (Assembleia da República)». Não há `robots.txt` nem pedido prévio.
  - Coletor `leis-portugal collect parlamento`, com testes, e a fonte `parlamento` no `config/sources.yml`.
  - As iniciativas vão para `data/parlamento/iniciativas/`. É uma coleção à parte, fora do índice do RAG.
  - Cada iniciativa que deu origem a uma lei liga-se a ela no acervo (`originated`).
  - Ficam de fora os peticionários e os convidados das audições.
- **AR, recolha completa:** feita a 1/12.
  - 13.756 iniciativas da XVII à II (2.337 propostas e 10.556 projetos de lei, 87 de revisão constitucional e 776 apreciações parlamentares).
  - 5.678 com texto. A AR não liga o texto das outras 8.078, de nenhuma até à VII.
  - 4.559 ligações às leis do acervo, todas conferidas.
  - Validação com 0 erros.
  - Lacunas da fonte: a 1.ª sessão da XIV e a I Legislatura. Não estão no acervo, e por isso ficam só com o número, a Lei Orgânica n.º 1/2000 e a n.º 1-B/2009 (para a auditoria do DRE).
- **AR, por fazer:**
  - **Ligação inversa:** na lei, a iniciativa de origem e a votação.
  - **Diário da Assembleia da República (debates):** tem texto página a página nos dados abertos, desde 2009.
  - **Texto das iniciativas sem ligação nos dados abertos:** na XVI são 247 das 674 propostas e projetos de lei. O texto está na página de cada iniciativa no site, não nos dados abertos, e a reutilização dessa página não foi verificada.
  - **Entrada no índice:** decidir se, e como, as iniciativas entram no índice, com medição.
- **ANACOM: parada.** O `robots.txt` fecha o site a agentes automáticos. Os avisos legais exigem notificação, fins não comerciais e nenhuma utilização derivada.
  - Pedido de autorização enviado pelo João a 1/12/2026 para info@anacom.pt, com o texto de `reports/pedido-anacom.md`.
  - Sem resposta, não se recolhe nada.

## OCR das leis do DRE só com PDF: ainda não serve (1/12)

São 10.514 diplomas em vigor, de 1910 a 1959, que o DRE só tem em PDF digitalizado. O código está no main (`collect dre-ocr`), mas nenhum registo foi escrito. O João mandou não correr os 10,5 mil sem ele pedir.

- **Piloto de 30/11 (n = 128, só em 128 dos 150 houve texto):** 24 totalmente certos. A ordem estava trocada em 50, faltava texto a meio em 64, havia erros graves em 79 e 192 números errados. O piloto foi desfeito no checkout principal.
- **Correções (1/12):** linhas partidas juntas por altura; releitura dos intervalos (linhas curtas perdidas) e das caixas altas; título ao centro com o tipo no início; fim no fecho do diploma («Paços do Governo…», «Publique-se…»), mas não nos subtítulos nem nos anexos; margens das colunas por percentis; mais leituras erradas do cifrão («10.0000», «5.000€», «1.044500»). Afinadas nos 128 do piloto, que passaram a conjunto de desenho.
- **Amostra nova, cega (n = 70 sorteados, sem nenhum dos vistos antes):**
  - 63 com texto (90 %): 7 rejeitados, 2 deles sem número oficial;
  - corte certo em 55 (87 %), ordem trocada em 2 (3 %), falta texto a meio em 19 (30 %);
  - erros graves em 36 (57 %), 107 números errados em 35 diplomas (27 deles com o cifrão);
  - **totalmente certos: 13 (21 %)**. As amostras são diferentes e pequenas, por isso a comparação com o piloto é só indicativa.
- **O que trava:** a ordem e o corte estão resolvidos. Ficam os erros de leitura do Vision: o cifrão lido como 5, 8 ou 0 sem separadores («1008» por «100$»), «50 por cento» lido «SU», números de artigos e datas trocados, e linhas curtas perdidas no fim dos parágrafos. Com 57 % de erros graves, o texto não pode ser citado por um advogado. Também não chega para pesquisar sem o aviso de OCR.
- **O Vision encrava ao acaso:** a mesma página leu-se uma vez em 4,9 s e outra em 238 s. O `boxes` tem um limite que cresce com o número de páginas (2 min + 30 s por página) e tenta mais uma vez. Na amostra, 2 de 70 precisaram da segunda tentativa.
- **Outros motores, nos mesmos 63 (1/12):**
  - **Vision sem a correção de linguagem:** na triagem automática fica igual nos números (33 contra 32 de 71) e pior nas palavras (93,5 % contra 94,9 % no léxico). Fica de fora.
  - **Tesseract 5.5.5 (por, tessdata_best, 300 dpi):** sozinho rejeita 10 dos 63, quase todos por ler mal o título («Ler n.º 812»). Combinado, com o texto do Tesseract e o do Vision quando o Tesseract não encontra o diploma (53 + 10), foi verificado às cegas por verificadores novos com as mesmas instruções:

    | | Vision | combinado |
    |---|---|---|
    | corte certo | 55 | 52 |
    | ordem trocada | 2 | 4 |
    | falta texto a meio | 19 | **6** |
    | erros graves | 36 | 32 |
    | números errados | 107 | 106 |
    | totalmente certos | 13 | 15 |

  - **Leitura:** o Tesseract quase não perde linhas, mas os números continuam errados (o cifrão lido como algarismo) e as diferenças de 2 a 4 diplomas cabem no ruído entre verificadores. Ainda não serve. Os veredictos estão em `avaliacao/ocr-dre/amostra-2026-12-01-tesseract.jsonl` e o código da experiência em `scripts/ocr/`. A tolerância do título a restos do OCR («Le! n.º», «Lei n.º 1:767 -») entrou no corte e tirou ao Vision uma portaria a mais no fim (o n.º 16 da amostra).
- **Modelo de visão (1/12): serve.** Um LLM (Claude Opus, por subagentes) corrigiu os 63 textos do Tesseract + Vision lendo a imagem das páginas, linha a linha, sem modernizar nem adivinhar (`avaliacao/ocr-dre/CORRIGIR.md`). Verificadores cegos novos, com as mesmas instruções:
  - **63/63 com corte certo, ordem certa, sem texto em falta a meio e erros poucos; 0 números errados** (antes 13 totalmente certos e 107 números errados);
  - verificação cruzada que não depende destes verificadores: os 71 valores que a 1.ª verificação leu no PDF estão todos no texto corrigido; dos 1.938 números do texto corrigido, só 28 não vêm de nenhum dos OCR, e os que vi à mão na imagem estão certos (036: «1:165.787$69» e o texto todo igual à página; 061: «26 de Novembro de 1925», que os OCR leram «º6» e «20»; 021: os valores somam o total);
  - ressalvas: n = 63; quem corrige e quem verifica é o mesmo modelo, e pode ler mal a imagem da mesma maneira. Uma verificação por pessoas, ou por outro modelo, numa parte da amostra tiraria essa dúvida;
  - custo medido: cerca de 1,75 milhões de tokens para os 63 (≈ 28 mil por diploma, com a leitura das imagens), cerca de 10 minutos com 8 agentes em paralelo. Para os 10,5 mil: na ordem de 290 milhões de tokens e um dia e pouco com 8 em paralelo. Um modelo mais barato (Sonnet, Haiku) não foi medido.
  - os 63 textos corrigidos estão em `avaliacao/ocr-dre/textos-visao/` e os veredictos em `amostra-2026-12-01-visao.jsonl`.
- **Sonnet nos mesmos 63 (1/12):** a mesma correção, verificada às cegas pelos mesmos verificadores (Opus). Resultado: 60/63 certos, 1 número errado («§ serventes» em vez de «8 serventes») e 1 corte errado (036: entra o «Art. 2.º» do diploma seguinte). Os verificadores e a comparação palavra a palavra com o texto do Opus apanharam também falhas de fidelidade que não chumbaram o diploma:
  - frases de enquadramento suas no meio dos mapas (022);
  - uma gralha do original corrigida («Avenida na Índia», 058);
  - «Ministro» por «Ministério» e «procederá» por «proceder-se-á» (DL 35969);
  - «Constituïção» onde o PDF tem «Constituição», em 2 diplomas.

  Os 71 valores da 1.ª verificação estão no texto dos dois modelos. Gastou cerca de 1,49 milhões de tokens, contra 1,75 milhões do Opus; o preço por token é menor, mas não está medido aqui. Veredictos em `avaliacao/ocr-dre/amostra-2026-12-01-visao-sonnet.jsonl`.
- **Decisão do João (1/12): o Sonnet não compensa.** Gasta só menos 15 % de tokens e erra muito mais, e falha da forma mais perigosa para um advogado: acrescenta texto que não está no diploma. A correção por visão faz-se com o Opus.
- **Decidido (João, 1/12): corre nos 10,5 mil com o Opus.** Primeiro o PDF, o OCR e o corte em local (`.cache/ocr-dre/`), depois a correção por visão em lotes de 8, e por fim os textos nos registos, no checkout principal, com o aviso de OCR. O estado da corrida fica aqui.
- **Estado a 7/12 (parado até ao fim da semana, decisão do João):**
  - preparo feito: 10.471 dos 10.473 com PDF e OCR; 9.585 com rascunho e 886 sem (o OCR não encontrou o título; 4.330 páginas);
  - corrigidos pelo Opus: 6.670 (11.996 páginas), em `.cache/ocr-dre/corrida/corrigido/` do worktree; faltam 2.915 com rascunho (7.481 páginas), ou seja, **292 lotes de 10**, e mais 89 lotes se se fizerem os 886 sem rascunho (não medido: transcrição de raiz);
  - consumo medido: 132 milhões de tokens nos 6.515 dos dois primeiros workflows (≈ 20 mil por diploma, ≈ 11 mil por página). O limite semanal bateu duas vezes (1–2/12). Um lote de medição a 7/12 passou o uso semanal de 2 % para 8 %, mas calhou-lhe 254 páginas (dois códigos de 100+ páginas, divididos por 22 subagentes) e a outra sessão estava a trabalhar ao mesmo tempo, por isso não serve como medida. Repetir com um lote normal e sem outra sessão a correr;
  - para retomar: libertar os lotes com saídas em falta, relançar o workflow (8 faixas, `scripts/ocr/lotes.py --reclamar`) e, no fim, `scripts/ocr/aplicar.py` (já ensaiado: os 6.653 de então passavam todos) no checkout principal, combinado com a sessão coordenadora, depois de uma verificação cega de uma amostra do resultado;
  - nada escrito no `data/`.

## Índice reconstruído a 1/12: local, não publicado

Os números estão no `rag/README.md`, secção «Índice reconstruído a 01/12/2026». O índice novo é o `rag/indice/indice-0212.sqlite` no checkout principal. Leva os 14 consolidados recolhidos de novo, a atualização até 30/11 e o leitor das revogações. As iniciativas da AR ficam fora.

- **Nas 221 da UE e da 2.ª Série, sem LLM:** os totais são iguais aos da 0.1.2 (189 certas em 193 respondidas).
- **Nas 1.298:** a medição está a correr (desde 07/12).
- **Por decidir (João), depois das 1.298:**
  - se passa a ser o índice de uso;
  - se vai para o Hugging Face. Não foi pedido, e a regra é não publicar enquanto a auditoria não fechar.

## Medir a pesquisa da lexifina: feito em local, sem aceitar os termos (1/12)

O relatório está em `rag/resultados/lexifina-2026-12-01.md` e o código em `avaliacao/lexifina/`. Não se fez nenhum pedido à API nem ao servidor MCP deles.

- **Os termos (lidos a 1/12):**
  - os termos de uso (`lexifina.com/terms-of-service`, de 6/5/2025) dizem que aceder ao serviço é aceitar um acordo vinculativo, regido pela lei de Inglaterra;
  - não proíbem o uso automático, a avaliação nem a comparação, mas a cláusula 5.2 proíbe tentar descobrir os «algorithms» do serviço;
  - a API REST e o MCP alojado não pedem conta nem chave;
  - os `robots.txt` não bloqueiam a API.
- **Decisão do João (1/12):** não aceitar os termos. Mede-se em local, com os repositórios públicos copiados como dados (CC0 no trabalho deles) e sem correr código deles. O que o código deles faz reproduz-se num script nosso.
- **Correções ao que aqui se escreveu antes de ler o código:**
  - a ordem pelos caminhos só vale para o código local; o servidor alojado ordena por relevância com um índice privado;
  - a lexifina tem 134 decretos legislativos regionais dos Açores (`portugal-azores-law`), mas não os decretos regulamentares regionais.
- **Resultado:**
  - com a pergunta tal como está, a pesquisa deles não acha o artigo em nenhuma das 790;
  - com um LLM a conduzir (n = 120, uma corrida), o artigo da fonte vem em 1.º em 24 das 105 com fonte (61 se contar o ato inteiro), contra 87 com as nossas ferramentas;
  - grande parte da diferença é cobertura: muitos atos deles estão como foram publicados, inteiros e sem o texto em vigor.

  As ressalvas estão no relatório: é uma reprodução, as perguntas foram escritas sobre o nosso acervo e o n é pequeno.
- **Por decidir (João):**
  - se e como isto se diz em público (`COMUNICACAO.md`). Nada foi para o site nem para o README principal;
  - se vale medir também o serviço alojado, o que obriga a aceitar os termos.

## 4. OCR da CNPD: feito (15/11)

36.197 decisões com texto por OCR; ficam 311 sem texto. Validação sem erros e commit no main.

A 30/11 refizeram-se as que ficaram sem texto: ficam 310, das quais 308 não têm documento na CNPD (a ligação devolve «não foi encontrado») e 2 são PDF em branco. Só a CNPD pode repor as 308.

## 5. À espera de terceiros

- **TC e CNPD:** a resposta ao pedido de confirmação da reutilização, notificados a 12/11/2026.
- **Chave da API:** para testar as respostas escritas com o LLM.
- **ANACOM:** autorização para recolher as decisões (sobretudo as contraordenações). Pedido enviado pelo João a 1/12/2026 para info@anacom.pt, com o texto de `reports/pedido-anacom.md`. Sem resposta, não se recolhe nada.
- **IGFEJ e CSM:** autorização para recolher os acórdãos do STJ e das Relações (dgsi.pt e o portal de jurisprudência do CSM). Pedidos enviados pelo João a 23/11/2026: ao CSM (csm@csm.org.pt) às 15h34 e ao IGFEJ (correio@igfej.mj.pt) às 15h35. Sem resposta, não se recolhe nada: ver `reports/jurisprudencia-tribunais-comuns.md`.

## 6. Perguntas de leigo por artigo (piloto, 16/11)

Os números estão no `rag/README.md`, «Perguntas por artigo».

- **Feito:**
  - 3.078 perguntas de leigo para os 765 artigos em vigor do Código do Trabalho, do NRAU e do arrendamento do Código Civil (`rag/perguntas_artigo/`), escritas por 22 sessões do Claude às cegas das perguntas de avaliação;
  - o código para as juntar ao índice (`rag.indice --com-perguntas`, desligado por omissão) e para as levar nos deltas, com testes.
- **Medido:** nas 155 perguntas do âmbito que nunca afinaram, o artigo certo em 1.º muda assim:
  - com BM25, 15 % → 55 %;
  - com o reranker, 26 % → 44 % (+18 pontos; 31 ganhos, 3 perdas), sem mudança fora do âmbito;
  - com o reranker a ler também as perguntas, 26 % → 71 %, com o «não sei» de 75 % para 28 %.
- **Medição completa (18/11), com o `fontes.revogado` corrigido:** com o reranker a ler as perguntas, 30 % → 76 % em 1.º e 54 % → 83 % de certas nas respondidas (21/39 → 99/120). Fora do âmbito não muda nada. Nas «sem resposta», responde em 8 de 105 em vez de 5: são 3 de arrendamento, com notas logo acima do limiar 3.
- **Decisão: alargar aos outros códigos** (critério de +10 pontos cumprido). Por fazer:
  - ~~medir a variante do reranker com perguntas fora do âmbito e nas «sem resposta»~~ (feito a 18/11); decidir se os artigos com perguntas levam um limiar mais alto (≈ 3,35 tira as 3 a mais e custa umas 7 certas no âmbito);
  - ~~rever a lista dos códigos principais~~ (feito a 19/11: 37 blocos em `OUTROS_CODIGOS`, 11.418 artigos, 327 lotes; ver `rag/README.md`, «Alargamento aos outros códigos principais»);
  - ~~gerar as perguntas dos outros códigos~~ (feito a 23/11): 327 lotes validados, 11.389 artigos e 42.392 perguntas em 37 blocos. Com o piloto, são 12.154 artigos e 45.470 perguntas. Um lote falhou a validação e foi repetido (o 280). A pasta de trabalho é `.cache/perguntas-codigos/`, no worktree `gigante-dec-45205-42125e`.
  - ~~**Para a reconstrução:** 30 artigos do decreto que aprova o Código Penal, o de Processo Penal e o do Registo Predial têm a chave de artigos do código e saíram do âmbito. Mas o `juntar_perguntas` junta as perguntas a todos os pedaços com essa chave, por isso o «Artigo 1.º» do decreto também as recebe.~~ Resolvido a 23/11: o código tem parte sua, e as chaves das perguntas destes três códigos e do CPT passaram para as partes novas (num índice de ensaio, 30 → 0 artigos com perguntas em mais de um pedaço).
  - pôr as perguntas no índice de uso;
  - publicar só depois de lançar a aplicação que sabe apagá-las nos deltas (`publicar --com-perguntas`).
- **Achado:** `fontes.revogado` dá como revogados 50 artigos em vigor do Código Civil (1064.º–1113.º), por causa de notas antigas «Revogado pelo…» seguidas de «Aditado/Alterado». Corrigido no main a 17/11.

## 7. Consolidação, bloco 3 (ronda 114): feito (19/11)

Os pormenores estão no `consolidacao/README.md`, «8. Repedir com os reparos e segunda leitura jurídica».

- **Feito:** dos 107 repedidos com os reparos, 51 chegaram à verificação às cegas e 36 passaram (um ficou igual ao original). A segunda leitura jurídica (Opus) dos 35 deu 10 certos, 20 com reparos e 5 em dúvida. **Entraram 6 no `data/`** (2.767 no total), no `main` a 19/11. Os outros 29 ficaram em `acervo.DE_FORA`; os 12 que saíram só por vigência voltaram a entrar a 19/11, com a marca.
- **Falta (fora desta sessão):**
  - export e reconstrução do índice com o bloco 3, a cargo da sessão coordenadora;
  - medir o texto alterado antes e depois.
- **Os dois achados, resolvidos a 19/11** (`reports/auditoria-consolidados.md`; `consolidacao/README.md`, secções 9 e 10):
  - **Retificações fora da cadeia, fechadas a 100 %.** Das 243, 166 estão aplicadas em 156 diplomas: 67 por regra e 99 com o LLM (rondas 1, r2 a r6, im e rc), todas verificadas às cegas. As outras 77 têm motivo final: 41 «nada a aplicar» e 36 «sem trabalho». Não fica nenhuma «por ver» (`python consolidacao/retificacoes_estado.py`; `consolidacao/auditoria/retificacoes-estado.jsonl`). As 6 «sem registo» foram recolhidas do DRE. A fuga está fechada: `corrected_by` conta como alterador nas próximas rondas.
  - **Anexos e plantas de alteradores, fechados a 100 % (problema novo, achado ao fechar):**
    - 113 alteradores que mudam anexos, mapas ou quadros e que a triagem deu «sem alteração textual», aplicados em 45 consolidados; os outros 93 dos 206 pares têm o motivo (`consolidacao/auditoria/anexos-estado.jsonl`);
    - 174 plantas de zonas de caça trocadas pela do alterador que reescreveu o n.º 1.º (`plantas-n1.jsonl`).

    Tudo com verificação às cegas (README, secção 11).
  - **Vigência, fechada a 100 %.** Não se tiram consolidações por vigência. A marca `consolidacao/auditoria/vigencia-revista.jsonl` tem 417 diplomas: 166 `nao_vigora`, 194 `regime_anterior` e 57 `por_confirmar` (marca branda). O RAG dá o aviso. Cada um dos 793 candidatos da leitura com o LLM (658 de certeza alta e os 135 incertos) acaba com marca ou com «revista, sem marca» e o motivo (`consolidacao/auditoria/vigencia-fecho.jsonl`). Os 12 do bloco 3 voltaram a entrar no `data/`. As «66 renovações de caça fora da cadeia» não estavam fora: 38 dos 40 pares já tinham sido vistos pela consolidação e não mudam o texto, e 2 eram números de processo trocados. Não havia nada a aplicar.
- **Falta:**
  - export e reconstrução do índice com os 358 consolidados mudados e os 6 registos recolhidos, a cargo da sessão coordenadora. Os consolidados são a união de `consolidacao/auditoria/retificacoes-aplicadas.jsonl`, `anexos-aplicados.jsonl` e `plantas-aplicadas.jsonl`, com os 14 das notas reparadas, e mais os 12 do bloco 3 de volta;
  - copiar `vigencia-revista.jsonl` para a pasta do índice ao publicar no HF;
  - depois da reconstrução, medir o aviso e, à parte, `RAG_VIGENCIA_PRIOR=1`. Com o índice das 15h27 não se mede, porque não tem os registos retificados nem os 12 do bloco 3, e as marcas mudaram.
