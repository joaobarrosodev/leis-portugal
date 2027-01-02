# Pendente

Só o que está em aberto. O que já foi feito saiu daqui a 7/12/2026: fica no histórico do git e nos relatórios citados.

## Direção do produto (João, 27/11)

- **O produto trabalha com o LLM do próprio cliente:** o Claude, o ChatGPT ou o Gemini que ele já paga, pelo servidor MCP ou com a chave dele. Assim não tem custo para nós. As peças sem LLM (o reranker, o limiar) servem a pesquisa.
- **O reranker por passagens fica desligado**, e as melhorias continuam por este caminho.
- **Nada vai a um advogado, nem os casos, enquanto o produto não responder bem**, mesmo quando o advogado escreve de forma simples.
- **Ordem a seguir:** fechar a auditoria, depois reconstruir o índice e depois publicá-lo.

## Opus 5.6: passa a ser o modelo da aplicação (decisão do João, 23/12)

- **Decidido depois de medido** (n = 110 com fonte e 10 sem resposta, três juízes às cegas): 74 certas nos dois; não certas, 7 no 5.5 e 4 no 5.6. O 5.6 não ficou pior. As ressalvas estão no `rag/README.md`.
- **O Fable 5.2 também foi medido** nas mesmas perguntas, com os três modelos julgados de novo (n = 110 com fonte): certas / não certas, 70 / 7, contra 74 / 4 do 5.6 e 73 / 8 do 5.5. Custa o dobro por token. O João fica com o 5.6 para já (23/12).
- **Só chega às pessoas na próxima versão da aplicação.** Quem já gravou o modelo nas Definições fica com o que escolheu.
- **Os resultados publicados (cerca de 95%) continuam a ser do Opus 5.5** e dizem-no; não foram refeitos com o 5.6.
- **Retenção:** o 5.6 exige que a conta aceite guardar os pedidos 30 dias. Quem não aceita escolhe o 5.5, que continua ativo pelo menos até 22/9/2027.

## OCR das leis do DRE só com PDF: escrito no `data/` a 7/12 e a 18/12

São os diplomas em vigor de 1910 a 1959 que o DRE só tinha em PDF digitalizado. Método: OCR (Tesseract; o Vision quando falha o título), corte do diploma e correção pelo Claude Opus a ler as páginas (`avaliacao/ocr-dre/CORRIGIR.md`). Cada registo diz isto na nota, na ficha e no aviso do texto.

- **Escritos a 7/12 (`8af3e4d447e`): 6.642 diplomas.** Verificação às cegas: 63/63 na amostra de 1/12 e 40/40 numa amostra dos 6.642 (`avaliacao/ocr-dre/verificacao-final-2026-12-07.jsonl`), sem números errados. Ressalva: quem corrige e quem verifica é o mesmo modelo; num código de 110 páginas o verificador só conferiu amostras. Validação do acervo sem erros.
- **Índice:** o de 1/12 não leva estes textos. A reconstrução fica com a sessão coordenadora, quando o João decidir.
- **Parados a 7/12 (decisão do João): 289 lotes por corrigir (2.885 diplomas) e os 886 sem rascunho.** Numa amostra de 50 dos que faltavam, 47 estavam caducados ou substituídos e 2 podiam ter efeito (`avaliacao/ocr-dre/vigencia-amostra-2026-12-07.jsonl`).
- **Retomados a 18/12 com o filtro barato pela ficha e pelo sumário** (`avaliacao/ocr-dre/FILTRO.md`). Nos 50 da amostra, às cegas, o filtro apanhou os 5 positivos e escolheu 9 (n=50, só 5 positivos). Nos 3.765 escolheu 326 (`avaliacao/ocr-dre/filtro-2026-12-18.jsonl`):
  - **302 escritos no `data/`:** 248 corrigidos a partir do rascunho e 54 transcritos diretamente das páginas (método novo). Verificação às cegas numa amostra de 20, 10 de cada grupo (`avaliacao/ocr-dre/verificacao-2026-12-18.jsonl`): 20 com corte e ordem certos, nada em falta a meio e nenhum número errado. Ressalvas: n=20; quem corrige e quem verifica é o mesmo modelo; nos diplomas compridos (34 e 56 páginas) o verificador leu páginas por amostragem. Ficaram 5 «[ilegível]» nos 302;
  - **24 sem PDF ou sem número oficial:** ficam com a ligação ao PDF, ou sem nada;
  - **os 3.439 que o filtro saltou** ficam com a ligação ao PDF. O filtro pode deixar escapar algum com efeito: só se mediu em 50.
- **65 com «Revogado pelo …» na nota do DRE, embora a vigência diga em vigor** (`reports/ocr-dre-revogados-pela-nota.jsonl`): ficaram fora do OCR. Revistos a 7/12 contra o texto do diploma revogador, com o resultado de cada um no campo `revisao_2026_12_07`:
  - **27 com revogação total no texto do revogador:** a citação está letra a letra no acervo, e a prova vai para `reports/vigencia-manual.jsonl`. Passaram a «revogado» no `structure` de 7/12 (`0e36e3819dd`);
  - **12 com revogação só parcial no texto** (exceções, «na parte que for contrária», «no que se refere a centeio», ou outro diploma que ainda remete para eles): ficam como o DRE os dá;
  - **4 em que o DRE só regista revogações parciais ou condicionais:** ficam como estão;
  - **os outros 22 (8 condicionais, 13 com o revogador só em PDF e o Decreto n.º 3473), revistos a 16/12** (campo `revisao_2026_12_16`), lendo o revogador no acervo, no OCR da corrida ou no PDF do DRE:
    - **4 provados**, com a prova em `reports/vigencia-manual.jsonl`: Decreto n.º 17258, DL 37191, DL 41248 e Lei n.º 81. Passaram a «revogado» no `structure` de 16/12 (`1c8622f39ff`);
    - **3 revogados no PDF** (DL 28483, DL 29110 e DL 28749): os revogadores (DL 29301, Lei n.º 2086 e DL 29491) passaram a ter texto pelo OCR a 18/12 (`8b90f8ca41f`), com a prova em `reports/vigencia-manual.jsonl` (`32a3e445439`). Passaram a «revogado» no `structure` de 18/12 (`883987de3d2`);
    - **6 cartas orgânicas de 1917 voltaram a estar em vigor** (o Decreto n.º 5779, de 1919, declara-as em vigor e revoga o 4627): ficam;
    - **2 erros de relação no DRE** (o 3261 está no lugar do 3621, o 3473 no lugar do 3382): ficam;
    - **7 ficam como o DRE os dá, com o motivo no relatório:** 2 parciais (9306, 21702), 1 duvidoso (15798, art. 7.º tratado como vigente até 1996), 2 com a ressalva do art. 6.º do DL 347/81 (19281, 20944) e 2 cuja condição o acervo não confirma (Portaria 10134, Decreto 3026).
- **Todos os que faltavam lidos a 23/12 por OCR automático, sem correção** (João, 23/12): os 67.800 nacionais só com PDF, incluindo os 3.439 que o filtro saltou. O relatório é `reports/ocr-dre-1910-1959.md`. **Não se volta a fazer.** Em aberto:
  - os 49.219 prontos estão no `data/` desde 23/12, com os dados de particulares cortados. Tinham escapado nomes em 34 diplomas: corrigidos no mesmo dia, mas ficam no histórico do git. O João decidiu deixá-los públicos e corrigir cada nome que se encontre;
  - **os 13.164 retidos por nomes:** levaram um segundo corte, que tira tudo o que tem forma de nome e não se prova público, e leram-se os nomes que sobraram. Em amostras novas: 0 com apelido em 900 de 1915 a 1959 (9.807 diplomas) e 2 em 300 de 1910 a 1914 (3.357), já corrigidos. Cortaram-se ainda 438 localidades de residência. Publicados no `data/` a 23/12, com o sim do João. Pode ter escapado algum nome: corrige-se cada um que se encontre;
  - **os 775 com OCR mau** e os 4.642 sem texto: ficam com a ligação ao PDF;
  - **o índice não leva estes textos** sem uma medição.
- **O Sonnet não compensa** (João, 1/12): gasta só menos 15 % de tokens e acrescenta texto que não está no diploma.

## Índice reconstruído a 1/12: local, não publicado

Os números estão no `rag/README.md`, secção «Índice reconstruído a 01/12/2026». O índice novo é o `rag/indice/indice-0212.sqlite` no checkout principal. Leva os 14 consolidados recolhidos de novo, a atualização até 30/11 e o leitor das revogações. As iniciativas da AR ficam fora.

- **Nas 221 da UE e da 2.ª Série, sem LLM:** os totais são iguais aos da 0.1.2 (189 certas em 193 respondidas).
- **Nas 1.298:** não se mediu; ficou substituído pelo índice de 7/12, abaixo.

## Índice de 18/12 e aplicação 0.1.3: publicado no HF e em uso (19/12)

O `rag/indice/indice-1812.sqlite` é o índice em uso desde 19/12 (`rag/indice/indice.sqlite` é uma cópia dele) e está publicado no HF como versão `2026-12-18`, com os extras. O `indice-0712.sqlite` ficou ao lado, para se poder voltar atrás. Os números estão no `rag/README.md`, na secção «Índice de 18/12/2026 e aplicação 0.1.3»: nas 1.298 deu 858 certas contra 859 e o artigo em 1.º em 909 contra 909; nas 221 ficou igual.
- **A lit-144: corrigida no código, por medir no índice.** Não era um desempate. A consolidação de 2026-12-18 passou o art. 14.º do DL 99-A/2009 do articulado para o Anexo III, com o mesmo texto, e a leitura tomou a data da recolha pelo início de uma redação nova: para uma pergunta com data anterior, só a entrada antiga estava em vigor. O `rag/indice.py` passa a juntar as duas (`_mudados_de_parte`). Só entra no índice na próxima construção, e falta medir as 1.298 com ele. O pormenor está no `rag/README.md`, na secção «Índice de 18/12/2026 e aplicação 0.1.3».

## Perguntas coloquiais: léxico do dia a dia no ramo, limiar fica 3,5 (22/12)

O `rag.coloquial` (abreviaturas e `rag/termos-coloquiais.tsv`) está num PR por juntar. Números no `rag/README.md`, secção «Perguntas coloquiais e compostas: palavras do dia a dia»: certas 858 → 868 nas 1.298, +7 −1 nas coloquiais de fora da afinação, −1 nas reais (real-271).
- **Limiar do «não sei» sem LLM: fica 3,5 (João, 22/12).** Com 3,0 e o léxico, o total passava de 996 para 1.044 respondidas (+26 certas em 1.º, +34 em `certas@3`), e as «sem resposta» respondidas de 5 para 7: quase metade das respostas novas não tinha o artigo certo em 1.º.
- **Compostas sem LLM:** a medida é `certas@3` (45 em 100). Dividir a pergunta em partes não ajudou e não ficou.
- **A col-017 deixou de emparelhar** com o artigo esperado, porque o rótulo do anexo mudou no `main`. Falta corrigir o rótulo esperado ou o leitor das fontes.

## Índice de 7/12, com o OCR do DRE: substituído pelo de 18/12


O `rag/indice/indice-0712.sqlite` (checkout principal) leva o OCR do DRE e o `structure` de `0e36e3819dd`. Números no `rag/README.md`, secção «Índice de 07/12/2026».
- **Medido com a configuração da 0.1.2:** igual à `app012` nas 221 e nas 1.298 (784 certas em 986 respondidas, 75 das 80 «sem resposta» com «não sei»). Só uma composta perde o artigo nos 10 primeiros.
- **Publicado no Hugging Face a 7/12** como versão `2026-12-07` (delta de 53,5 MB), por decisão do João. A descarga como a aplicação faz dá o mesmo índice.
- **Foi o índice de uso local de 7/12 a 19/12;** o de 27/11 ficou em `rag/indice/indice-2711.sqlite`.
- **Por medir, depois:** o aviso de vigência e, à parte, `RAG_VIGENCIA_PRIOR=1`; o texto alterado pelo bloco 3 da consolidação, antes e depois (`consolidacao/README.md`).

## Aplicação, HF e MCP: o que falta ligar

- **A `vigencia-revista.jsonl` e a `revogados-por-prova.jsonl` já seguem com o índice (18/12, `8fef5cdec4e`):** o `rag.dados` publica-as no manifesto (`extras`) e descarrega-as quando o sha256 muda; `--sem-extras` publica sem elas. Foram publicadas no HF a 19/12 com a versão `2026-12-18`, e a aplicação 0.1.3 descarrega-as. As medições de 7/12 e de 18/12 já as leem.
- **O servidor MCP (`mcp/servidor.py`)** passou a usar o `rag.pesquisa.abrir()` (18/12): o mesmo reranker da aplicação, a ler as perguntas.
- **A leitura nova das revogações** só chega a quem usa a aplicação com uma versão nova, que é decisão do João (`reports/revogacoes-por-ler-no-indice.md`).

## Leis dadas como alteradas por quem só as cita (24/12)

`consolidacao/auditoria/alteracoes-por-prova.jsonl` tira o aviso «Texto original; alterado por …» a 70 dos 300 diplomas lidos (`rag/README.md`, secção com o mesmo nome). Por decidir ou fazer:

- **Medir com LLM antes de publicar:** `cmp-003`, `sem-070`, `sem-073` e `cc-lit-011`. Nas duas `sem`, o aviso errado garantia o «não sei».
- **Publicar:** a lista segue com a próxima publicação do índice, e só a lê quem tiver uma versão nova da aplicação. As duas são decisão do João.
- **Os outros 230** ficam com o aviso. Nos grupos `b` e `c` (193) o aviso acusa o diploma errado, mas o texto pode mesmo estar desatualizado: precisam de um aviso próprio («altera outra lei; confirma a redação atual»), por desenhar.

## Jornal Oficial dos Açores: 364 textos novos no DRE, o resto nos números completos do site oficial (22/12)

Está tudo em [`reports/acores-texto.md`](reports/acores-texto.md). O catálogo do DRE não tinha texto nem PDF em 20.150 dos 23.980 registos. O DRE pôs entretanto texto em 364.

- **Aplicados (23/12):** os 273 em que a limpeza de nomes não cortou nada (`collect dre --refs reports/acores-texto-novo-sem-cortes.jsonl`): 273 recolhidos, 0 falhas.
- **Por rever:** 91 atos em que a limpeza cortou nomes ou não reconheceu muitas palavras. Os cortes automáticos também estragam topónimos («Madalena»).
- **Recolhidos os números completos, desde 1977 (decisão do João, 22/12):** 17.364 dos 20.095 atos em falta estão cortados, 12.351 sem particulares à vista e 5.013 por rever. Os textos ficam em `recolhas/acores/`, fora do git. Até 2001 são OCR por corrigir, e os de 1977 a 1981 são os piores.
- **Decidido (João, 23/12):** publicar todos os prontos, de 1977 a 2025, com aviso de OCR nos que vêm de digitalização. Não se pede cópia ao Jornal Oficial (João, 22/12).
- **Aplicados (23/12):** 12.045 textos dos números completos (`collect joacores --aplicar FICHEIRO`; a lista está fora do git), 7.682 de OCR e 4.363 do próprio PDF. Saíram mais três depois de aplicados, por terem a morada de uma casa ligada a uma pessoa: voltaram a ter só os metadados. O acervo passou na validação sem erros.
- **Limpos (23/12):** 2.329 dos 5.013 por rever, com os nomes, números e moradas de particulares cortados. **Decidido (João, 23/12):** publicar só os 583 que não falam de particulares. Leram-se por inteiro (Claude, uma só leitura): entraram 575 (commit d7a5983020b), 3 já tinham o texto do DRE e 5 ficaram de lado na dúvida. Os outros 1.746 ficam guardados, fora do git, e só saem com novo sim. A limpeza também corta lugares e escolas com nome de pessoa.
- **Continuam retidos:** 2.451 com o OCR ilegível e 233 com currículos, mapas de proprietários, moradas de emigrantes ou nomes que a regra não consegue tirar.
- **Sumários com particulares (23/12):** o DRE publica sumários que dizem a quem foi dada uma casa, um empréstimo ou uma licença. São 289 nos Açores. A correção (`reports/sumarios-sem-particulares.jsonl`) está aplicada no `data/` desde 23/12, com `scripts/aplicar_sumarios_limpos.py`. **Por decidir (João):** o histórico do git, a exportação de 27/11 (tem os 289) e o Hugging Face (tem 84). Mais 765 da 1.ª Série de 1910 a 1959 foram corrigidos a 23/12 (`reports/ocr-dre-1910-1959.md`). O resto do acervo nacional, sobretudo a 2.ª Série, não foi visto.
- **Falta:** medir e só então mexer no índice e publicar no Hugging Face.

## Texto em vigor contra o DRE: o que ficou por resolver (1/12)

O pormenor está em `reports/verificacao-dre.md`. Medido a 1/12 na Constituição e em 37 códigos: 99,8 % dos artigos iguais palavra a palavra ao texto consolidado do DRE.

- **Antes de ir para o README ou o site:** a frase pública passa pelo `COMUNICACAO.md`, com as duas ressalvas (mede a recolha e a conversão, não a consolidação do DRE; só 38 dos 8.039 consolidados).
- **Os 35 duvidosos resolvidos a 16/12** (decisão do João, a opção recomendada). A recolha (`db194544156`, `54ab5b6e40e`) pede também o texto de hoje: cada id fica com o texto da última data pedida, e uma versão com ids novos sem data na cronologia fica com a data da recolha e a nota `date_note`. Se o texto de hoje for o de uma versão futura, não conta. Os 9 diplomas foram recolhidos de novo (`f9936679821`). Na verificação de 16/12, nesses 9, há 4.337 unidades iguais ao DRE em 4.347:
  - **9 do CPC:** o DRE já mostra como em vigor o DL 222/2026, que só entra em vigor a 2027-06-10. O acervo guarda-o como versão futura;
  - **o CIRC, art. 95.º:** o HTML mal formado vem do próprio DRE (`data/portugal/leis/2014/lei-2-2014.md`);
  - **os 7 preâmbulos** ficam com o texto que o DRE dá hoje, sem o número e o sumário do diploma, que estão no título do registo.
- **Por fazer no código:**
  - **a Lei 32-B/2002 (OE 2003) fora do `structure` de 18/12: leitor corrigido a 18/12 (no `main`, `40667ebb2d6`), falta correr o `structure`.** Na versão consolidada que o DRE dá hoje, o «QUADRO ANEXO» vem antes dos art. 75.º e 76.º, e o leitor de artigos punha-os no anexo e perdia a cláusula do art. 76.º. Agora, se o primeiro artigo depois do título de um anexo continua a numeração do diploma, fica no diploma (`src/leis_portugal/domain/articles.py`, com testes). Com o leitor novo o registo dá os 76 artigos no diploma e a entrada em vigor a 1 de janeiro de 2003. A regra muda a parte dos artigos em 1.152 dos 63.631 registos com títulos de artigo e um título de nível 2 (o número de artigos não muda em nenhum). Nos 142 em que a parte era um anexo, vi os títulos à volta do anexo em 30 (13 ao acaso, os 16 com mais artigos movidos e 1 com números repetidos): 29 são correções claras, um quadro ou um anexo citado a meio de uma alteração, e 1 é ambíguo (o Edital n.º 212/2008, que cita os artigos 3.º a 101.º com «[...]»). Ressalvas: os outros 112 não foram vistos um a um, e só vi os títulos, não o texto inteiro. Nos restantes 1.010 a parte vinha de uma epígrafe tornada título (ponto seguinte) ou de um título de divisão sem número. **O próximo `structure` (checkout principal) vai mexer nesses registos**, e não só na Lei 32-B/2002;
  - **epígrafes que o conversor do DRE transformou em título de divisão: conversor corrigido a 18/12 e no `main` desde 19/12 (PR #6), falta recolher os 2.010 registos (checkout principal).** O `html.py` fazia título de qualquer linha que comece por «Parte», «Livro», «Título», «Anexo», «Secção» ou «Divisão», e a epígrafe «Livro de reclamações» (DL 285/92, art. 7.º) ficava `## Livro de reclamações`, sem se juntar ao artigo. Agora, logo a seguir a um «Artigo N.º» sem epígrafe, essa linha é epígrafe, a não ser que tenha o número da divisão («TÍTULO II», «Capítulo II - …», «SECÇÃO A», «CAPÍTULO ÚNICO»), seja «PARTE GERAL»/«PARTE ESPECIAL» em maiúsculas ou a palavra sozinha em maiúsculas («ANEXO»). Um número seguido de minúscula é epígrafe («Título VI da lei de enquadramento orçamental»). Testes em `tests/test_dre_html.py`.
    - **Contagem em todo o `data/` (632.554 `.md`, `scripts/epigrafes_divisao.py`):** no texto publicado do DRE, **6.920 artigos em 2.010 registos**: «Divisão de…» 4.488 artigos (767 registos), «Secção de…» 1.186 (328), «Título…» 643 (567), «Livro…» 576 (539), «Anexo…» 21 (20) e «Parte…» 6 (6). Nos consolidados do leis-portugal (`consolidacao/`), 100 artigos em 27 registos (81 «Divisão», 10 «Secção», 5 «Livro», 3 «Título», 1 «Parte»). Nos consolidados do DRE, 0: a epígrafe vem no campo `Epigrafe` da API (`consolidated.py`). No EUR-Lex, 0: o caminho por classes usa `oj-sti-art`, e o caminho por texto (`xhtml.py`) junta sempre a linha seguinte ao artigo. Ficam divisões 198 títulos logo a seguir a um artigo sem epígrafe (104 «Capítulo», 44 «Secção», 30 «Anexo», 13 «Título», 6 «Subsecção», 1 «Parte»).
    - **Amostra lida à mão:** 40 ao acaso das 6.920: as 40 são epígrafes. Também as 15 com «Anexo» sozinho (todas epígrafes: «O anexo é parte integrante…»), as 3 com número ou em maiúsculas e cerca de 100 das 198 que ficam divisões (todas divisões; algumas têm outro defeito, um artigo colado ao título, «Secção II - Serviços — Artigo 6.º …»).
    - **Ressalvas:** a contagem é no Markdown, não no HTML: o DRE não se alcança do sandbox, e não confirmei a classe de cada linha no HTML de origem. O conversor só junta a linha com uma classe de título do DRE logo a seguir ao artigo, que é o caso de todas as que viraram `##`. Por isso, depois da recolha corre-se outra vez o script, e nos 2.010 recolhidos devem ficar 0. Uma regra assim pode errar numa divisão sem número em minúsculas logo a seguir a um artigo vazio (não há nenhuma no acervo). Os artigos com a epígrafe na mesma linha («Artigo 14.º - Férias») não entram. No EUR-Lex há outro defeito, fora deste ponto: 224 artigos em 137 atos com a epígrafe como título sem palavra de divisão (`##### Objeto e âmbito de aplicação`, Diretiva 96/71).
    - **Converter de novo:** o HTML de origem não está guardado (só o `source_sha256`), por isso é recolher. No checkout principal, fora do sandbox, uma vez: `.venv/bin/leis-portugal collect dre --refs reports/epigrafes-divisao-reconverter.jsonl --workers 4` (falhas em `reports/dre_refs_failures.jsonl`), e a seguir `PYTHONPATH=src .venv/bin/python scripts/epigrafes_divisao.py`. **O que muda no `data/`:** os 2.010 `.md` da lista, com os 6.920 artigos a ganhar a epígrafe e a perder o `## …`. Como em qualquer recolha, entra o que o DRE tiver mudado nesses diplomas desde a última. O `retrieved_at` só muda se os bytes da fonte mudaram; num ato da 2.ª Série recolhido antes de 12/11 isso tira-o do BM25 geral (`rag.indice.fora_por_omissao`), por isso confere-se no fim quantos passaram a `so_referencia`;
    - **Os 27 consolidados do leis-portugal** (`reports/epigrafes-divisao-consolidados.jsonl`) não mudam com a recolha, porque o consolidado tem precedência sobre o texto publicado. Precisam de um passo próprio, que junte a epígrafe no `.md` e no `.versoes.json`. Está por fazer;
    - **Efeito esperado no índice do RAG:** 6.920 pedaços de artigo ganham a epígrafe no rótulo e no cabeçalho do BM25: 3.516 em 824 registos da pesquisa geral e 3.404 em 1.186 que só entram pela referência (2.ª Série). Além disso, num `## Anexo` falso os artigos seguintes ficavam na parte «Anexo»: 116 artigos em 12 registos da pesquisa geral e 186 em 6 da 2.ª Série voltam ao diploma. Contado com `rag.fontes.ler_artigos` no `data/` de hoje, não no índice de 7/12. **Antes de o índice mudar:** reconstruir em local, correr as 1.298 para ver se nada se parte (não confirmam um ganho) e um conjunto de confirmação com perguntas sobre estes artigos (livro de reclamações, título executivo, competências de divisões e secções) escritas às cegas para a mudança. Só entra se as certas não descerem e as erradas não subirem;
  - **2 consolidados com `<a href=` cru no corpo** (DL 152/2009 e Lei 38/2012), onde o próprio DRE não fecha a ligação, e 38 nas notas do frontmatter (`notes:`), que vêm da ficha do DRE e não do texto.
- **Feito a 18/12:**
  - **o passo das versões futuras:** `leis-portugal versoes-futuras`, que também corre na atualização diária. Na primeira corrida, 2 portarias passaram ao texto de dezembro (`a9327f6501c`): a 10/2008, do acesso ao direito, e a 1386/2004, da tabela de honorários. Há 17 consolidados com versões futuras, entre eles o CPC a 2027-06-10;
  - **as falhas da recolha:** uma recolha parcial (`--url`, `--stale` ou `--limit`) já não apaga as falhas dos outros diplomas;
  - **a medição repetida nos 38 a 18/12:** 16.929 de 16.940 unidades iguais ao DRE. Das que sobram, 9 são do CPC e estão certas, 1 é o HTML do CIRC e a outra é o art. 164.º do CIRE;
  - **a recolha semanal dos consolidados** (`354a32c5aa5`): `.github/workflows/consolidados-semanais.yml`, ao domingo às 03:41 UTC (a primeira a 20/12), com `scripts/consolidados_semanais.sh`. Recolhe os `--stale` e depois roda os 300 mais antigos, com os 38 de `config/consolidados-prioritarios.txt` primeiro quando têm mais de 7 dias; `--max-minutes 110` adia o resto. Com 8.149 consolidados, os 38 voltam todas as semanas e os outros 262 lugares dão a volta completa em umas 31 semanas, se o tempo chegar;
  - **o HTML cru nos consolidados:** os 502 `.md` com `<a href=` cru foram recolhidos de novo (`981eb396c66`). O conversor passou a reparar três estragos do DRE: o fecho `</a>` estragado, o `title` mal fechado e a ligação partida por linhas (`331b00647d3`, `9867c5971a2`). Com mais duas recolhas (`a636f55434c`, `1e3a67850e0`) ficaram 2 com HTML cru no corpo;
  - **os números do site, do README e do `COMUNICACAO.md`** passaram a ~364 mil com texto e ~70 mil só com PDF, os do `reports/COBERTURA.md` (`b03e8f661a9`);
  - **o CIRE:** a cronologia do DRE dá ao DL 222/2026 a entrada em vigor a 2026-06-09, antes da publicação (2026-12-09). O art. 6.º desse DL diz seis meses depois da publicação. A recolha passou a guardar estas datas em `suspect_dates` e, com elas, a não aceitar o texto de hoje (`75250a82d5e`, `f781f50f894`). O texto em vigor fica o de 2024. O art. 164.º alterado entra quando chegar a data certa; por agora não entra por nenhum caminho automático, porque o DRE não a dá. **Rever o CIRE em junho de 2027.**
- **Repetir a medição** noutra data, com `recolher` e `comparar` e o mesmo conjunto.

## Assembleia da República e ANACOM

O pormenor está em `reports/parlamento-e-anacom.md`. A recolha da AR está feita (13.756 iniciativas, em `data/parlamento/`, fora do índice).

- **AR, por fazer:**
  - **ligação inversa:** na lei, a iniciativa de origem e a votação;
  - **Diário da Assembleia da República (debates):** tem texto página a página nos dados abertos, desde 2009;
  - **texto das iniciativas sem ligação nos dados abertos:** na XVI são 247 das 674 propostas e projetos de lei; o texto está na página de cada iniciativa no site, e a reutilização dessa página não foi verificada;
  - **entrada no índice:** decidir se, e como, as iniciativas entram, com medição.
- **ANACOM: parada** até haver resposta ao pedido (ver «À espera de terceiros»).

## Casos de advogado: o conjunto de confirmação é o casos4

- O `casos4` (`avaliacao/casos/casos4.jsonl`, 24 casos) é o conjunto de confirmação das próximas mudanças ao fluxo de caso; não se afina nada com ele. Medição de base: 22 de 24 certas, 0 erradas (n = 24, sem jurista; não é número para dizer em público).
- **Padrão por corrigir:** as 2 parciais (`caso4-arr-02` e `caso4-cons-01`) são leis pensadas afastadas por uma norma de âmbito, de exclusão ou transitória, que não chegou ao contexto (`avaliacao/casos/README.md`).
- Quando o `casos4` confirmar uma mudança, passa a conjunto de desenho, e a mudança seguinte precisa de um `casos5`.
- O `casos5` já existe (`avaliacao/casos/casos5.jsonl`, 24 casos, 19/12/2026): penal, processo penal e normas de âmbito e transitórias, ainda por medir. Serve para confirmar uma mudança que ataque o padrão acima, e não se afina nada com ele.

## Perguntas sobre jurisprudência: verificadas por outro modelo, por medir (22/12)

- `avaliacao/jurisprudencia/`: 57 perguntas do tipo «como é que os tribunais costumam decidir isto?», com 166 acórdãos do dgsi.pt confirmados no site, para medir o que a DGSI acrescenta ao índice.
- **Falta, por esta ordem:** a medição de base com o índice em uso; e a mesma medição, com as 1.298, quando houver um índice com a DGSI.
- **Verificação feita a 22/12** (Sonnet, às cegas e à procura de decisões contrárias): nenhuma resposta contrária em 57, e 26 perguntas corrigidas. Nenhum jurista as viu. Os pormenores estão no README da pasta.

## Histórico git das versões

Feito a 1/12 (`reports/historico-git.md`).

- **Publicação (decisão do João, 1/12):** ramo órfão `historico` deste repositório, por push normal: `git -C historico-git push https://github.com/joaobarrosodev/leis-portugal.git main:refs/heads/historico`.
- **Por decidir:** de quanto em quanto tempo se gera de novo. Os commits mudam a cada geração, e por isso cada geração nova vai para um ramo novo, ou substitui o `historico` com a decisão do João.

## Rastreabilidade e distribuição (João, 27/11)

- **Commits por diploma: não.** O commit diário fica como está.
- **Releases:** à mão, quando fizer falta.
- **Ligações dentro dos ficheiros:** o João volta a explicar o que quer. Até lá, ficam nas exportações e no MCP. Escrevê-las nos ficheiros mexe nos 460 mil ficheiros de `data/`, o que vai contra «base sólida primeiro» enquanto a auditoria da camada 1 não fechar.

## Usar sem instalar: preparado, não ligado (João, 1/12)

O estudo e a recomendação estão em [`reports/usar-sem-instalar.md`](reports/usar-sem-instalar.md). Feito, com o interruptor desligado: `mcp/servidor_http.py` (MCP por HTTP e API REST, só em 127.0.0.1) e `rag/navegador/catalogo/` (pesquisa de diplomas no browser). Não há deploy, conta, chave nem domínio.

**Decisões do João, para ligar:**
- **Pesquisa de diplomas no site:** não custa nada e não recebe perguntas. Pô-la no site, e com que variante? A do sumário ainda ordena por data e não por relevância.
- **Servidor MCP remoto e API:** decidido a 7/12 que pode haver um, em `leis-portugal.joaobarroso.dev`, sem guardar as consultas (princípio 6 do `COMO-DECIDIMOS.md`). **Parado a 8/12 por decisão do João:** não se faz nada por agora, nem alojamento nem DNS. Fica aqui o que estava por escolher, para quando se retomar, o alojamento e se leva o reranker:
  - **sem o reranker:** ~6 € + IVA ou 9 USD por mês, mas a pesquisa é pior (nas reais, 59 % contra 78 % nos 5 primeiros);
  - **com o reranker:** uma máquina de ~8 vCPU, ~31 USD por mês.

  Em ambos os casos, um preço fixo, onde o abuso dá «ocupado» e não fatura. Os passos estão na secção 6 da proposta.

  **Retomado a 21/12 (o João disse que sim a pô-lo acessível pela internet):** a configuração para uma máquina própria está em [`deploy/vps/`](deploy/vps/README.md), com o Caddy à frente para o HTTPS, sem registos de acesso, e o índice a atualizar-se sozinho. Os pedidos mal formados já não deixam o IP nem a linha do pedido nos registos (com teste). **Falta o João:** escolher o alojamento e se leva o reranker, criar a conta e a máquina, e o registo DNS `leis-portugal` no `joaobarroso.dev`. Depois, medir na máquina antes de anunciar.

## Usar sem instalar sem receber perguntas: páginas estáticas (7/12)

O João não quer tratar dados de clientes, e um servidor MCP ou uma API recebem a consulta. Protótipo sem servidor em `rag/navegador/estatico/`: o assistente da pessoa lê páginas estáticas ligadas entre si.
- **Medido** (n = 105 com fonte, agentes Opus 5.5 com o esforço alto, as 120 da comparação com a lexifina): o artigo da fonte em 1.º em 88, contra 87 da nossa pesquisa e 24 da lexifina, a 1/12. As ressalvas estão no `rag/README.md`: o Opus sabe que diploma procurar, e as perguntas foram escritas sobre o nosso acervo.
- **Por decidir (João):**
  - onde alojar 4,0 GB em 413 mil ficheiros, que não cabem no GitHub Pages. Pede uma conta, e as condições leem-se antes;
  - se se corta o tamanho, por exemplo sem as redações anteriores ou só com os diplomas em vigor, medindo antes.
- **Decidido (João, 7/12): não se mede com o Sonnet.** O número vale para o Opus 5.5 com o esforço alto, e em público diz-se assim.

## Medir a pesquisa da lexifina: por decidir (João)

O relatório está em `rag/resultados/lexifina-2026-12-01.md` (medido em local, sem aceitar os termos).

- se e como isto se diz em público (`COMUNICACAO.md`). Nada foi para o site nem para o README principal;
- se vale medir também o serviço alojado, o que obriga a aceitar os termos.

## Atualização diária: o que falta ver

- **Horário (passou para as 01:23 UTC a 30/11):** a primeira semana mostra que o atraso continua. As execuções arrancaram a 01/12 às 17:31, a 02/12 às 22:50, a 04/12 às 02:04, a 05/12 às 09:14, a 06/12 às 08:58 e a 07/12 às 09:56 (UTC). Também não se sabe se a hora muda a frequência das recusas do TC.
- **Um dia saltado (02/12), visto a 7/12:** nenhuma execução arrancou a 03/12, e o script recolhe «ontem» à hora a que arranca. Por isso o DR n.º 233, de 02/12, ficou sem a 1.ª Série e só com 7 documentos da 2.ª. A 01/12 é feriado e não há DR.
  - **Relançado à mão a 7/12** (execução 47813554681): acabou bem, e o commit «de 2026-12-02» está no main (`74f13358130`).
  - **Corrigido a 7/12** (`scripts/atualizacao_intervalo.py`, com testes). Por omissão, a recolha vai do dia a seguir ao último recolhido (`reports/atualizacao_ultimo_dia.txt`, começa em 2026-12-06) até ontem, no máximo 14 dias. O registo só avança se o DRE e o EUR-Lex correrem sem falhas, se a validação passar e se os dias vierem logo a seguir ao registado. Ensaiado com um coletor falso, mas ainda não numa execução verdadeira: conferir a primeira execução agendada depois de 7/12 (o commit deve trazer o `reports/atualizacao_ultimo_dia.txt`).
- **Atos da UE que ficavam para trás, visto a 22/12:** faltavam 28 atos publicados a 30/11 (6), 2/12 (1), 4/12 (14), 9/12 (6) e 21/12 (1). Comparou-se o acervo com o CELLAR nos 80 dias úteis de 1/9 a 21/12, com cada dia pedido duas vezes por dois campos de data; nos outros 75 não falta nenhum.
  - **Duas causas:** o CELLAR listava 12 atos ainda sem texto português ou sem metadados, e uma falha parcial dava código de saída 0; e a lista veio incompleta para os outros 16 (a de 4/12 veio com 0 atos, sem erro). A 22/12 a fonte ainda respondia de forma diferente a pedidos iguais, na lista e nos atos.
  - **Corrigido no código:** a execução diária relê os 30 dias anteriores e pede o que falta. Ensaiado a 22/12 numa pasta à parte, contra a fonte verdadeira: 18 dos 28 entraram à primeira e 27 ao fim de cinco corridas; o 32026R2711 ainda falhava. Depois do merge, entram nas primeiras execuções diárias, se a primeira for até 30/12; depois disso, recolhem-se com `workflow_dispatch` nas datas. Falta conferir essas execuções.
  - **As outras recolhas não têm este defeito.** O DRE por datas dá código 1 com qualquer falha e volta a tentar o dia (os números 1 a 245 da 1.ª Série de 2026 estão todos no acervo, o que não prova que cada número esteja completo). O TC, a CNPD e a 2.ª Série releem a listagem inteira. Nestes três, uma falha parcial só ficava na lista de falhas; agora sai também um aviso.
- **Lacunas conferidas:** uma falha nova não tem `nota`, e a execução fica a vermelho até alguém abrir a página, confirmar que é a fonte e escrever a nota (`reports/*_failures.jsonl`). É de propósito.
- **3 só existem no sitemap** (o Regulamento n.º 470-A/2015, uma Declaração de Rectificação n.º 7/2022 `…-180477395` e o Decreto n.º 2069-D/1916, que é o 2609-D): não se sabe se existem; ficam com nota.
- **Casos soltos, fechados a 23/12.** Dos 32 nacionais e 3 regionais que a comparação de 27/10 dava em falta, só a Declaração de Rectificação n.º 7/2022 `…-180477395` continua por identificar (ficha vazia no DRE, ver o ponto anterior). Os outros já estavam no acervo, quase todos com outra chave.
  - **Ourém, Pombal e Vila de Rei:** publicam os regulamentos como editais, avisos e extratos, e não com o tipo «Regulamento». Da pesquisa do DR por emitente, com um assunto de regulamento, taxas, postura ou código de conduta, 205 já estavam no acervo e entraram os 177 que faltavam (projetos e consultas públicas incluídos). Vila de Rei só anuncia: o texto dos regulamentos está no site do município.
  - **Os sitemaps do DRE não listam tudo:** 107 desses 177 não estão neles, entre eles o Edital n.º 242/2022 e a Deliberação n.º 129/2011, que são de tipos dados como completos. As percentagens de cobertura são face aos sitemaps, não face a tudo o que o DR publicou. Falta medir quanto falta no resto do país.
  - **Tribunal Constitucional:** dos 13 acórdãos sem texto no site, o 652/2021 (extrato) e o 405/2004 vieram da 2.ª Série do DR. Os outros 11 não têm texto no site nem nas cópias do arquivo.pt que se conseguiram abrir, e o DR não os dá na pesquisa.
- **2.ª Série na atualização diária:** as portarias, resoluções, despachos normativos e declarações de retificação passam a entrar todos os dias, com os dados de particulares cortados (`reports/filtro-serie-ii-diaria.md`). O catálogo dos Açores só entra com `collect dre --missing`. Falta aplicar o mesmo corte aos atos destes tipos que já estão no acervo e aos 104 que ficaram de fora a 23/12 por terem nomes (`reports/dre-2serie-com-nomes.jsonl`). Os outros tipos da 2.ª Série que a atualização diária e a recolha semanal trazem (deliberações, editais, regulamentos, avisos, despachos) passam pelo mesmo corte, incluindo os históricos dos consolidados. Os que já estão no acervo só mudam quando forem limpos à parte ou recolhidos de novo, e 333 dos 485 históricos da 2.ª Série têm dados a cortar.
- **Texto mudado por causa de dados pessoais (23/12):** o nome do recorrente no Acórdão n.º 405/2004 passou a iniciais, e saiu o endereço de correio de um trabalhador em avisos de Pombal. Cada registo di-lo em `notes`. Recolher outra vez estes registos repõe o original.

## Atos da UE já fora de vigor: 87.185 gravados, o resto fora do repositório (29/12)

Descarregaram-se 131.748 atos (`reports/eurlex-fora-de-vigor.md`): 72.053 em português, 44.481 em inglês, 15.213 em francês e um em alemão. Entraram no `data/` 71.880 em português, em duas vezes (64.926 e 6.954), e 15.305 em tradução nossa, não oficial (29/12). Os outros textos estão fora do repositório.

- **Regra do João (23/12):** português quando existe; senão, a versão inglesa, traduzida depois. Os que nem inglês têm ficaram em francês, à espera da palavra dele.
- **Nomes:** a primeira procura (4.325 atos retidos) deixou passar nomeações e particulares. Uma segunda, mais larga, só nos textos em português, reteve mais 3.579. Ficaram retidos 7.904 e gravaram-se 64.926. Nos sem português fez-se só nos 15.315 já traduzidos.
- **Decisão do João (23/12):** publicar os 64.926. Sabe que podem ter escapado alguns nomes, até cerca de 0,6 % dos atos, e que ficam no histórico.
- **Os retidos (23/12):** dos 7.904, só 7.056 têm versão em português; os outros 848 seguem com a tradução. Cortaram-se os nomes e gravaram-se 6.954, com o sim do João no cartão. Ficam de fora 102: listas longas de pessoas, listas de sanções, moradas ou datas de nascimento e textos estragados. O que se mediu está em `reports/eurlex-fora-de-vigor.md`.
- **Os traduzidos (29/12):** 15.305 atos gravados, com o sim do João no cartão. Ficam de fora 10, porque o texto que a fonte serve é de outro ato, e 21 que só têm o PDF.
- **Falta:** decidir o que fazer aos 102 e aos 10, e traduzir os 44.322 atos de gestão corrente, que só começam quando o João disser.
- **Imagem de partilha:** o `.github/social-preview.py` já tem os números novos (550 mil e 143 mil), mas o PNG só se gera no Mac, por causa das fontes. Falta correr o script lá.

## 2.ª Série do DR: faltam mais atos do que os sitemaps dizem (23/12)

- **O achado:** os sitemaps do DRE deixam de fora a maior parte dos avisos de 2000 a 2021 e muitos despachos de 2015 a 2021. Também faltam portarias e declarações de retificação da 2.ª Série. Números, amostra e ressalvas em `reports/serie-ii-por-recolher.md`.
- **Âmbito:** todos os atos da 2.ª Série desde 1977. O índice (`collect dre-serie2 indice`) está feito quando cada dia, fins de semana incluídos, estiver lido ou tiver o motivo registado.
- **Feito a 24/12:** o índice de 1977 a 22/12/2026, com fins de semana; faltam cerca de 1,30 milhões de atos e a medição da triagem em 200 atos de 2020, 2021 e 2026.
- **Por fazer:** medir a triagem nos anos anteriores a 2020; recolher os textos pela ordem do relatório, a seguir às portarias; limpar e medir os nomes antes de publicar.
- **Portarias de 2015 a 2021 (23/12):** 3.882 no acervo e 1.546 de fora (atos sobre pessoas, 36 retidas na revisão e 28 que identificam o prédio de um particular). Recolher outra vez as 7 com nomes em iniciais (`notes`) repõe os nomes.
- **Por decidir (João):** o que fazer aos atos sobre pessoas.

## Numeração dos artigos

- A recolha do DRE corrige as gralhas isoladas dos registos novos, mas não os números repetidos. Se um dos 34 repetidos (`reports/numeracao_artigos_corrigidos.jsonl`) voltar a ser recolhido, perde a correção: corre-se outra vez `scripts/corrigir_numeracao.py --repetidos --escrever`.

## Sem solução por agora (23/11)

Falhas da camada 1 que ficam como estão. Voltam a abrir-se se houver regra segura ou fonte oficial.

- **Código Comercial:** não há fonte oficial com o articulado. O DRE só tem a Carta de Lei de 28/6/1888 que o aprova (já no acervo, com 9 artigos). Revisto a 19/12 em `reports/codigo-comercial-e-bases-soltas.md`: a Procuradoria-Geral Regional de Lisboa (antiga PGDL) já não mostra o código pelos caminhos do site, e a Biblioteca Nacional Digital tem uma verificação anti-robô que não se contornou. O caminho só com fontes oficiais seria consolidá-lo aqui, sem valor oficial, a partir da edição de 1888 digitalizada e dos 40 alteradores que o DRE lista (incompletos por declaração do próprio DRE). **Decisão do João (20/12):** seguir esse caminho. Feito em `consolidacao/codigo-comercial/` (ver o README dessa pasta), a partir da 2.ª edição oficial (1896): 749 artigos e 39 alteradores confirmados no acervo, entre eles o DL 57/2021, que o DRE não lista. Os 139 artigos de registo, letras e falências, sem revogação no DRE, ficam revogados tacitamente, com nota (decisão do João, 21/12). Aplicado ao `data/` a 21/12. **Perguntas próprias (22/12):** 113 em `avaliacao/perguntas-codigo-comercial.jsonl`, verificadas às cegas. **Falta:** medir com elas, num índice que tenha o código; e uma segunda conferência da transcrição. Os 62 artigos revogados só em parte (transportes, corretores e bolsas) deixaram de contar como revogados por inteiro (22/12, PR 24): falta medir o efeito na pesquisa.
- **Bases soltas:** 242 registos com bases fora de títulos (a Lei n.º 95/2019, Lei de Bases da Saúde, entre eles). Levantamento de 19/12 em `reports/codigo-comercial-e-bases-soltas.md` (lista em `reports/bases-soltas/registos.jsonl`): a mistura da redação citada com a republicação no anexo é de 28 registos (3.156 bases); em 24 deles a republicação está num `## Anexo` com uma só numeração, e 139 registos não têm mistura nenhuma. Os grupos vêm de expressões regulares, com 18 registos lidos à mão; nada foi medido na pesquisa. Uma regra que saia daqui passa pelo ensaio de leitura e pela medição antes de entrar no índice. Nos decretos de concessões de 2010–2015 a maior parte das bases fica para lá dos 30.000 caracteres do último artigo e não entra no índice (`reports/leitura-texto-corrido-amostra.md`).
- **Estatuto Judiciário (DL 44278, de 1962):** não se consolida. Os dois alteradores principais (DL 202/73 e DL 414/73) misturam os artigos deles com os do Estatuto, com a numeração a recomeçar a meio; o leitor de texto corrido recusa-os, como deve. Não compensa, por agora (`consolidacao/auditoria/camada1-estado.jsonl`).

## Fontes que ainda não temos: levantamento de 23/12

O mapa está em [`reports/fontes-em-falta.md`](reports/fontes-em-falta.md): o que cada fonte publica, o que dizem o `robots.txt` e as condições, quanto já vem do DR e a ordem recomendada. Nada foi recolhido e nenhum pedido foi enviado.

- **Podem recolher-se, com o sim do João e um piloto com limpeza:** CAAD (11.375 decisões), pareceres da PGR (cerca de 5.850), Autoridade Tributária, CADA, Provedor de Justiça, CITE, ERSE, ERSAR, ERS, AMT, ERC, EDPB e outras da segunda linha.
- **É preciso pedir:** AdC, ANAC, IMT e DGS. Rascunhos em [`reports/pedidos-fontes-em-falta.md`](reports/pedidos-fontes-em-falta.md), por enviar.
- **Por ver:** Boletim do Trabalho e Emprego, condições do TEDH, CMVM, ASF e os sites que não responderam a partir da nuvem. A lista do que falta para fechar o mapa está no fim do relatório.

## À espera de terceiros

- **TC e CNPD:** a resposta ao pedido de confirmação da reutilização, notificados a 12/11/2026; lembrete a 18/12/2026. Só a CNPD pode repor as 308 decisões cuja ligação devolve «não foi encontrado».
- **Chave da API:** para testar as respostas escritas com o LLM.
- **ANACOM:** autorização para recolher as decisões (sobretudo as contraordenações). Pedido enviado pelo João a 1/12/2026 para info@anacom.pt, com o texto de `reports/pedido-anacom.md`. A 2/12 responderam só que o pedido foi encaminhado; lembrete a 18/12/2026. Sem resposta, não se recolhe nada.
- **IGFEJ e CSM:** autorização para recolher os acórdãos do STJ e das Relações (dgsi.pt e o portal de jurisprudência do CSM). Pedidos enviados pelo João a 23/11/2026; lembrete a 18/12/2026. **A 19/12/2026 o João decidiu avançar sem esperar pela resposta**, ao abrigo do art. 8.º, n.º 1, do CDADC e da Lei n.º 26/2016 (a mesma base que a lexifina invoca). A ANACOM fica à espera da resposta. O coletor está feito (`collect dgsi`) e grava fora do git, em `recolhas/dgsi/`; falta a decisão do que fica público e o piloto: ver `reports/jurisprudencia-dgsi-recolha.md`.
- **Tribunal de Justiça da UE:** a 23/12/2026 o João decidiu recolher a jurisprudência da UE, em português quando existe e em inglês quando não existe, para traduzir depois. O coletor está feito (`collect tjue`) e grava fora do git, em `recolhas/tjue/`. A recolha está completa (45.212 documentos, 13.943 deles sem texto completo em português). A tradução faz-se à parte, por decisão do João de 23/12/2026: guarda-se sempre o original, e a tradução fica marcada como automática e não oficial. A limpeza de nomes está feita (`anonimizar-tjue`), e nos acórdãos e conclusões do Tribunal de Justiça leram-se também à mão as listas de nomes que sobravam. Em 100 ao acaso, 1 ficou com um apelido de um particular (intervalo de 95 %: 0 a 5), tanto nas 4.546 traduções como nos 22.439 textos que já estavam em português; os casos encontrados foram cortados depois. Títulos e anexos não foram medidos. O João entendeu a 23/12/2026 que uma terra dita de passagem não identifica ninguém e pode ficar; as moradas saem. Nos 7.008 textos em português do Tribunal Geral, da Função Pública e dos despachos, lidos da mesma forma, foram 3 em 100 (intervalo de 95 %: 1 a 9) e 1 com a terra onde a pessoa vivia, também cortados depois. Falta limpar as traduções que ainda se estão a fazer, e o sim do João antes de publicar. Ver `reports/jurisprudencia-ue-recolha.md`.
- **Tribunal de Contas e JORAM:** a 19/12/2026 o João decidiu recolher também estas duas fontes, sem esperar por autorização e com a regra de que nenhum nome, contacto ou identificador de pessoas singulares chega a nada que se publique, mesmo que a fonte se tenha esquecido de o tirar. Os coletores estão feitos (`collect tcontas`: ~2.900 documentos em 14 coleções; `collect joram`: as quatro séries e as separatas, cada uma no seu ficheiro; tudo passa pela limpeza) e gravam fora do git, em `recolhas/`. Falta: a recolha completa no Mac, a limpeza comum da DGSI (`anonimizar`) com a medição do que escapa, e o sim do João antes de publicar.
- **Sites das câmaras:** a 23/12/2026 recolheram-se 4.678 documentos em 58 câmaras da Wiremaze (`reports/camaras-levantamento.md`). Estão publicados 4.520 em `data/municipios/`, fora do índice de pesquisa: 3.700 limpos e 820 dos 897 que tinham ficado retidos. Ficam retidos 4, e 154 não têm texto útil. Falta: decidir se se pede autorização às câmaras que a exigem, e as outras plataformas (WordPress e Joomla são as maiores).
- **CADA e CITE:** a 28/12/2026 o João decidiu publicar toda a CADA e só a parte jurídica da CITE. Estão em `data/entidades/cada/` (11.548) e `data/entidades/cite/` (11.159), fora do índice de pesquisa e do Hugging Face. Na última medição, antes das últimas correções e com um só leitor, escapava um dado de particular em 1 de 150 pareceres da CADA até 2012 e em 1 de 100 desde 2013; na parte jurídica da CITE ainda se reconhecia claramente a pessoa em 2 de 40. Falta: decidir o que fazer a 1.104 pareceres da CITE em que não se vê onde começa a parte jurídica, e a atualização periódica das duas fontes.
- **Pareceres da PGR:** a 28/12/2026 o João decidiu publicar os 4.691 que não têm texto integral, sabendo que em cerca de 1 em 100 ainda se pode reconhecer alguém pelo cargo ou pelas datas (numa última amostra de 200 ficheiros lidos inteiros, 1 caso claro e 5 duvidosos, corrigidos antes de publicar, e nenhum nome; um só leitor, sem nova amostra depois). Estão em `data/entidades/pgr/pareceres/`, fora do índice de pesquisa e do Hugging Face. Falta: decidir o que fazer aos 1.144 com texto integral, que ficaram de fora porque a limpeza ainda deixava dados de particulares em 3 de 20 lidos inteiros, e a atualização periódica.
