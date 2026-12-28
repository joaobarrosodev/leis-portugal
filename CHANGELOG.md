# Alterações

Alterações ao formato dos dados, aos comandos e aos ficheiros gerados que possam afetar quem reutiliza o acervo (por exemplo, pipelines de pesquisa ou de embeddings). As alterações de conteúdo do dia a dia (diplomas novos, recolhas) não entram aqui: estão no histórico do Git.

O esquema dos registos é [`schemas/legal_document.schema.json`](schemas/legal_document.schema.json) (`schema_version: '1.0'`). Uma alteração incompatível ao esquema muda a versão e fica assinalada aqui como **incompatível**.

## 2026-12-28

### 2.ª Série do DR: limpeza dos nomes de particulares
- Nos avisos de loteamentos e obras pedidos por um particular passam a sair também o lote, o sítio, os números do prédio e o número do processo. Se quem pede é uma empresa ou uma entidade, fica tudo.
- Deixam de ser cortados, na maior parte dos casos, os nomes de ruas, freguesias, planos, prémios, escolas e entidades, os contactos dos serviços e o nome de quem assina ou exerce um cargo.
- Vale para os atos que as recolhas gravarem daqui em diante. Os que já estão em `data/` não mudam com esta alteração.

## 2026-12-28

### Pareceres da PGR sem texto integral
- `scripts/gravar_pgr.py` (novo) grava em `data/entidades/pgr/pareceres/<ano>/` os pareceres do Conselho Consultivo da PGR de que o site só tem as conclusões ou os descritores (`document_type: parecer-pgr`, `source.id: pgr`). Ficam à parte da legislação, como as decisões da CNPD.
- Só aceita registos que passaram por `anonimizar-pgr` com o reconhecimento de nomes, e deixa de fora os que têm texto integral.
- Estão gravados 4.691 (3.576 com conclusões). Não entram no índice de pesquisa nem nas contagens públicas.

### Pareceres da CADA e da CITE
- Duas fontes novas em `data/entidades/`: `cada/<ano>/` (`document_type: parecer-cada`) e `cite/<ano>/` (`parecer-cite`). Não entram no índice de pesquisa nem nas contagens públicas.
- Os da CITE só têm a parte jurídica; `notes` di-lo e liga ao PDF oficial. Os dados de particulares estão cortados com `[nome]`, `[número]`, `[morada]`, `[data]` ou iniciais.
- `scripts/publicar_pareceres.py` (novo) grava-os a partir de um ficheiro já limpo, que não está no repositório.

## 2026-12-24

### Coletor dos pareceres do Conselho Consultivo da PGR
- `collect pgr` (novo) recolhe os cerca de 5.850 pareceres de www.ministeriopublico.pt para `recolhas/pgr/pareceres.jsonl`, fora do git. Não escreve no `data/`: antes de publicar falta a limpeza de nomes e a sua medição. Numa amostra ao acaso de 102, só 21 tinham texto integral, nenhum anterior a 1989.
- `anonimizar-pgr` (novo) limpa essa recolha com uma regra própria: um nome só fica se for de um magistrado do parecer, de um autor citado ou de quem fala com o cargo; os outros passam a «(...)». Mexe só nas conclusões e no texto. `--correcoes` aplica cortes feitos à mão em qualquer campo publicado, guardados num ficheiro local. `substituicoes.jsonl` tem os nomes originais e fica só na pasta local.

### 2.ª Série do DR: dias que o índice recusava
- `collect dre-serie2 indice` lê os dias com mais de dez números do Diário. A lista do dia só traz os primeiros dez; quando há mais, pedem-se todos à pesquisa avançada do DRE, e o dia continua a ser recusado se o total não bater certo.
- Um caminho do DRE com «???» no lugar do número do ato deixa de fazer recusar o dia.

## 2026-12-23

### Diário da República de 1910 a 1959: texto por OCR automático
- `scripts/ocr/aplicar_lidos.py` (novo) põe texto de OCR **sem correção** nos registos que só tinham o PDF. O corpo começa por «Texto obtido por OCR automático do PDF oficial, sem revisão»; nos que tinham nomes, moradas ou números de particulares, o aviso e a nota dizem que foram cortados (nomes em iniciais), e `article_structure.extraction_method` é «OCR automático do PDF oficial, sem revisão»: quem quiser só textos revistos filtra por aqui.
- `source.content_url` e `integrity.source_sha256` passam a ser os do PDF.
- `scripts/ocr/cortar_nomes.py` (novo) corta só o que é de particulares e deixa o resto do diploma. O `aplicar_lidos.py` recusa uma lista que não tenha passado por ele.
- `scripts/ocr/corte_duro.py` (novo) dá um segundo corte aos retidos: tudo o que tem forma de nome e não se prova público passa a iniciais.
- `cortar_partes.py`: a assinatura deixa de incluir o texto que o OCR lhe colou, onde podia haver nomes.
- Entraram no `data/` a 23/12 os textos de 62.383 dos 67.800 diplomas (92 %): 49.219 primeiro e os 13.164 que tinham nomes depois de um segundo corte (`reports/ocr-dre-1910-1959.md`). Os outros 5.417 continuam só com o sumário e a ligação ao PDF.

### Todos os atos da 2.ª Série recolhidos do DRE saem sem dados de particulares
- A limpeza que só servia as portarias, resoluções, despachos normativos e retificações aplica-se agora a qualquer ato da 2.ª Série gravado por `collect dre` (também com `--ref`), pela atualização diária e pela recolha semanal dos consolidados, incluindo os ficheiros `.versoes.json`.
- No lugar do que se corta ficam `[nome]`, `[número]`, `[morada]` ou `[data]`, em vez de iniciais e «...». `notes` diz que houve cortes.
- Os atos que já estão no `data/` só mudam quando voltarem a ser gravados. Medição e ressalvas em `reports/filtro-serie-ii-diaria.md`.
- A 24/12/2026 a regra deixou de cortar expressões como «Horta Comunitária», «Marina do Porto» ou o nome de uma zona industrial, e 137 atos recuperaram essas palavras.

### Atualização diária: mais quatro tipos da 2.ª Série
- `collect dre-serie2-diaria --from --to` (novo, também na atualização diária) junta ao `data/` as portarias, resoluções, despachos normativos e declarações de retificação da 2.ª Série. Lê o sumário de cada número do Diário, e não os sitemaps.
- O ato aparece sempre. Os dados de particulares são cortados (ver a entrada anterior), e o registo di-lo em `notes`. Medição e ressalvas em `reports/filtro-serie-ii-diaria.md`.
- Um ato em que ainda sobre algum dado depois do corte fica em `reports/dre-2serie-com-nomes.jsonl`, sem os nomes, e o `collect dre --missing` e o `--referenced` não o trazem. As falhas ficam em `reports/dre_serie2_diaria_failures.jsonl` (novo).
- `config/palavras-institucionais.txt` (novo) e `config/palavras-comuns.txt`: palavras do Diário que a limpeza usa, feitas por `scripts/vocabulario_dre.py`.

### Sumários sem dados de particulares
- `reports/sumarios-sem-particulares.jsonl` (novo) tem o sumário a gravar em 289 registos dos Açores, com `[nome]`, `[morada]` ou `[número]` no lugar do que se cortou. O `summary` destes registos deixa de ser igual ao da fonte, e o texto perde os mesmos dados. `notes` diz que houve cortes.
- A lista aplica-se a cada gravação: uma nova recolha não volta a pôr os dados. O `data/` só muda com `scripts/aplicar_sumarios_limpos.py`, no checkout principal.

### Portarias da 2.ª Série de 2015 a 2021
- 3.882 portarias que faltavam, porque os sitemaps do DRE não as listam. Em 7, os nomes de particulares passaram a iniciais e o registo di-lo em `notes`. Ficam de fora 1.546 (`reports/serie-ii-por-recolher.md`).

### 2.ª Série do DR: índice por número do Diário
- `collect dre-serie2 indice|contar|textos` (novo) lê o sumário de cada número da 2.ª Série e recolhe os textos por classe para `recolhas/dr-serie2/`, fora do git. Não escreve no `data/`.
- O README deixa de usar os sitemaps do DRE como total da legislação portuguesa, porque não listam muitos atos da 2.ª Série (`reports/serie-ii-por-recolher.md`).

### Contagens do site, do README e do COMUNICACAO.md
- `leis-portugal contagens` (novo) acerta-as pelo `reports/coverage.json`. Corre a seguir ao `reports` na atualização diária e na recolha semanal, que passam a publicar também estes ficheiros, e o site volta a ser publicado no fim de cada uma.

### Jornal Oficial dos Açores: texto dos números completos
- `collect joacores --aplicar FICHEIRO` (novo) põe o texto do número completo do jornal nos registos em que o DRE não tem texto nem PDF. `publication.pdf_url`, `source.content_url` e `integrity.source_sha256` passam a ser os do PDF **do número inteiro**, e não só do ato.
- Cada um destes registos diz de onde vem o texto, no corpo, em `notes` e em `validation.warnings`: «Texto obtido por OCR do PDF oficial» nos números digitalizados, «Texto tirado do PDF do número completo» nos outros.
- Uma recolha posterior do DRE que continue sem texto não o apaga; se o DRE passar a ter o texto, vale o do DRE.
- O `data/` só muda quando a lista for aplicada no checkout principal.

## 2026-12-22

### Atos da UE: a recolha por datas relê os dias anteriores
- `collect eurlex --from/--date` com `--reread-days N` relê a lista dos N dias anteriores e recolhe o que falta no acervo. A atualização diária usa 30 dias.
- As falhas ficam em `reports/eurlex_dates_failures.jsonl` (novo), com o primeiro dia em `desde`. Uma falha parcial passa a dar código de saída 1 (antes, só se falhassem todos os atos); com `--source-grace N`, só ao fim de N dias, e até lá é um aviso.
- `collect dre --missing`, `tc`, `cnpd` e `parlamento` avisam quando trazem documentos e deixam falhas por conferir. O código de saída não muda.

## 2026-12-18

### Histórico de versões do DRE: o texto de hoje e as versões futuras
- A recolha dos consolidados do DRE pede também o texto de hoje. Cada id de fragmento fica com o texto da última data pedida. Se o texto de hoje trouxer fragmentos novos sem data na cronologia do DRE, fica uma versão com a data da recolha e o campo novo `date_note` («Data da recolha: o DRE dá este texto como em vigor sem data de entrada em vigor na cronologia.»), também no `version_history` do `.md`. Recolher outra vez não muda essa data enquanto os fragmentos forem os mesmos.
- Se o texto de hoje for o de uma versão futura (o CPC com o DL 222/2026, em vigor a 2027-06-10), não conta: fica só a versão futura.
- Quando a cronologia do DRE dá datas de entrada em vigor anteriores à publicação do ato que altera, essas datas ficam em `suspect_dates` no `.versoes.json`, e o texto de hoje não conta (o CIRE, com o DL 222/2026).
- `leis-portugal versoes-futuras` (novo, também na atualização diária e na recolha semanal): nos consolidados do DRE com uma versão futura cuja data já chegou, o `.md` passa a mostrar essa versão, a partir do histórico, sem nova recolha.
- **Esquema** (compatível): campo opcional `date_note` nas versões de `version_history`.

### Consolidados do DRE: ligações reparadas e recolha semanal
- O conversor repara três estragos do HTML do DRE nos consolidados: o fecho `</a>` estragado, o `title` mal fechado e a ligação partida por linhas.
- `collect dre-consolidated --oldest N` recolhe os N recolhidos há mais tempo, com `--priority FICHEIRO` (os que passam à frente quando a última recolha tem mais de 7 dias) e `--max-minutes M`. Uma recolha parcial (`--url`, `--stale`, `--limit`) já não apaga as falhas dos outros diplomas.

### Texto do DRE: epígrafes que começam pela palavra de uma divisão
- Logo a seguir a um «Artigo N.º» sem epígrafe, a linha que começa por «Parte», «Livro», «Título», «Anexo», «Secção» ou «Divisão» sem o número da divisão passa a ser a epígrafe do artigo (antes ficava um título `## …` e o artigo perdia a epígrafe). Ficam divisões «TÍTULO II», «Capítulo II - …», «CAPÍTULO ÚNICO», «PARTE GERAL» e «ANEXO» em maiúsculas.
- Só muda o `data/` quando os registos forem recolhidos de novo: são 6.920 artigos em 2.010 registos (`reports/epigrafes-divisao-reconverter.jsonl`), com o novo `collect dre --refs FICHEIRO`. Até lá, esses registos ficam como estavam.

### Ids por artigo: o artigo depois de um anexo que continua a numeração
- Se o primeiro artigo depois do título de um anexo continua a numeração do diploma, fica no diploma e não no anexo. Muda a parte do id por artigo (`#anexo-…/art-N` passa a `#art-N`) em 1.152 dos 63.631 registos com títulos de artigo e um título de nível 2; o número de artigos não muda em nenhum.

## 2026-12-07

### Texto dos diplomas do DRE só com PDF, por OCR
- 6.642 diplomas de 1910 a 1959 que o DRE só tinha em PDF digitalizado passaram a ter texto (e mais 302 a 18/12): OCR (Tesseract) corrigido por um modelo de visão a ler as páginas. Cada registo diz o método numa nota em `notes`, em `derived_material.notes` e num aviso no topo do texto, e leva o aviso de OCR em `validation.warnings`. O `source.content_url` passa a ser o PDF e o `integrity.source_sha256` o do PDF. Quem quiser só texto convertido do HTML da fonte filtra por esse aviso.

## 2026-11-30

### Falhas da recolha: o que conta para o código de saída
- Em `reports/tc_failures.jsonl`, `reports/tc_sumarias_failures.jsonl`, `reports/cnpd_failures.jsonl` e `reports/dre_missing_failures.jsonl`, uma entrada com `nota` é uma lacuna da fonte conferida à mão. `collect tc`, `collect cnpd` e `collect dre --missing` voltam a tentar o documento, mas a falha deixa de dar código de saída 1.
- `collect dre --missing` passa a manter a `nota` de uma referência que volta a falhar (antes, perdia-a).
- As falhas de acesso (`motivo: erro_de_acesso`) do TC e da CNPD levam o campo novo `desde` (AAAA-MM-DD): o primeiro dia seguido em que a fonte não respondeu.
- `collect tc --access-grace DIAS`: uma falha de acesso só dá código de saída 1 quando dura há DIAS dias seguidos ou mais. A atualização diária usa 7.
- A linha final destes comandos diz quantas falhas não são coisa a tratar: «falhas: 4 (lacunas da fonte já conferidas: 4)».
- `collect dre --missing`: quando o mesmo identificador do DRE vem nos sitemaps com mais de uma chave e a primeira devolve o registo vazio, tenta as outras, pela ordem dos sitemaps (antes, só tentava a primeira). A falha, se nenhuma servir, continua com o primeiro caminho, e a nota mantém-se. A linha «A recolher» diz quantos têm outra chave.
- `collect dre --ref` de um diploma de que o DRE não tem texto nem PDF grava o registo só com os metadados, como `--missing` e a recolha por datas (antes, dava erro e não gravava nada).

### Diplomas com a página vazia no DRE: registo só com os dados da lista do dia (novo)
- `collect dre --ref CAMINHO --listed-on AAAA-MM-DD`: se a página do diploma vier vazia no DRE, grava o registo só com o que a lista do Diário da República desse dia dá dele (número, data, emissor e sumário). Não substitui um registo que já exista, e só se usa à mão, diploma a diploma.
- Estes registos não têm texto. Levam a nota «Fonte sem texto: a página deste diploma vem vazia no DRE; o registo tem só os dados da lista do Diário da República do dia», `legal_status: unknown`, e `publication.pages` e `identifiers.eli` vazios.
- **Atenção a quem reutiliza:** nestes registos, `publication.pdf_url` é o PDF do número completo do Diário da República, não só o do diploma, e `source.official_url` é a página desse número. O `derived_material.notes` di-lo. Deixa de ser assim quando o registo ganha os metadados do PDF do diploma (ponto seguinte).
- Os três registos gravados assim (Decretos do Presidente da República n.ºs 17, 19 e 20/2021) têm o texto transcrito do PDF de cada decreto, conferido à vista, em `reports/textos-manuais/`. Um registo com texto transcrito deixa de ter a nota «Fonte sem texto»: o motivo fica na nota «Texto transcrito do PDF oficial».
- `reports/textos-manuais.jsonl`: campo novo e opcional `metadados`, para o que o PDF dá e a fonte não. Só aceita `official_date`, `publication.pages`, `publication.pdf_url`, `identifiers.eli`, `source.metadata_url`, `derived_material.notes` e `validation.warnings`, que substituem os do registo a cada escrita. Os três decretos acima ficam com a data de assinatura, a página e o PDF do próprio decreto, e com o ELI, que o DRE resolve para a página de cada um.

## 2026-11-23

### Textos transcritos do PDF oficial (novo)
- Nalguns registos, o DRE serve o texto de outro diploma. No Decreto-Lei n.º 41561, de 1958, serve o do Decreto-Lei n.º 41560. Nestes casos, o texto certo é transcrito do PDF oficial, conferido à vista e guardado em `reports/textos-manuais/`.
- A lista, com a prova de cada registo, está em `reports/textos-manuais.jsonl`: PDF, sha256 do PDF, páginas, data da conferência, motivo e sha256 do texto.
- A recolha e as outras escritas no acervo (`Acervo.write` e `Acervo.save`) gravam sempre o texto transcrito destes registos. Uma nova recolha atualiza os metadados mas não volta a pôr o texto errado.
- O registo leva uma nota em `notes` que começa por «Texto transcrito do PDF oficial». Perde também a relação `cites` para o diploma cujo texto o DRE servia.
- `leis-portugal textos-manuais` grava a lista nos registos.
- Os casos conferidos que não entram ficam em `reports/textos-manuais/conferidos-sem-mudanca.jsonl`, com o motivo. Ou o Diário da República publicou mesmo o mesmo texto duas vezes, ou não há PDF oficial para os provar.

## 2026-11-20

### Em vigor por inferência (novo)
- O DRE deixou de preencher a vigência nos diplomas de 2014 em diante: ficavam `legal_status: unknown`. `leis-portugal structure` passa a dar como `in_force` os diplomas legislativos da 1.ª Série (leis, leis orgânicas e constitucionais, decretos-leis, decretos regulamentares e decretos legislativos regionais) publicados de 2014 em diante, com texto, sem nenhuma prova de revogação ou caducidade (nem parcial), sem vigência limitada no sumário ou no texto e já em vigor (os 5 decretos-leis de 2026 com a entrada em vigor ainda por chegar ficam `unknown` até essa data).
- **É uma inferência, não uma prova, e fica marcada:** `legal_status_basis.source: sem_revogacao_conhecida`, `inferred: true`, `dre_status: unknown`, a regra em `rule` e `evidence` vazio. Quem só quer o estado que a fonte dá lê `legal_status_basis.dre_status`.
- Desfaz-se sozinha quando aparece uma revogação, uma caducidade ou um estado do DRE. `leis-portugal structure --sem-vigencia-inferida` devolve todos os inferidos a `unknown`.
- A lista dos diplomas fica em `reports/vigencia-inferida.jsonl`; a regra, as contagens e a amostra conferida, em `reports/estrutura.md`.
- **Esquema** (compatível): `legal_status_basis.source` aceita `sem_revogacao_conhecida`; campos opcionais `inferred` e `rule`.
- O export e o índice do RAG só levam `legal_status`: para eles, estes diplomas passam a `in_force`.

## 2026-10-27

### Texto em vigor consolidado pelo leis-portugal (novo)
- 45 diplomas que o DRE dá como alterados mas não consolida passam a ter o texto em vigor, com as alterações publicadas aplicadas por regra (25) ou com um LLM (20) e verificadas às cegas artigo a artigo (piloto da fase 2, [`consolidacao/README.md`](consolidacao/README.md)).
- Ficam como os consolidados do DRE: `version.kind: consolidated`, `consolidation_date` (a data em que a alteração entrou em vigor), notas "> Alterado pelo/a …" nos artigos alterados e `<registo>.versoes.json` com a versão original e a alterada (`leis-portugal version-at` funciona).
- Distinguem-se pelo rótulo `version.label` ("Versão consolidada pelo leis-portugal, sem valor oficial: …", que diz se as alterações foram aplicadas por regra ou com um LLM), por `source.consolidated_url: null` e, no histórico, por `consolidated_by: leis-portugal` e fragmentos sem `fragment_id` nem `type`. Quem só quiser texto oficial deve filtrar pelo rótulo.
- Uma nova recolha do texto publicado não os substitui; uma versão consolidada do DRE substitui.

### Artigos, entrada em vigor e vigência (novo)
- `leis-portugal structure` lê os registos portugueses e regionais, escreve em `reports/` um relatório de cobertura (`estrutura.md`, `estrutura.json`) e as propostas de vigência com as provas (`vigencia-proposta.jsonl`), e grava nos registos a entrada em vigor e a vigência provada. `--dry-run` só mede, sem alterar registos.
- **Entrada em vigor nos registos:** `entry_into_force` (data, regra em texto, método, artigo, produção de efeitos e fim de vigência) quando há cláusula ou se aplica a regra supletiva; `entry_into_force_dates` recebe a data quando estava vazio. Em 2026-10-27: 87.382 registos.
- **Vigência provada nos registos:** nos diplomas de vigência desconhecida com prova de revogação total ou caducidade, `legal_status` muda e `legal_status_basis` guarda a fonte e as provas. Em 2026-10-27: 371 registos. Um estado gravado assim volta a avaliar-se em cada execução e é retirado se a prova deixar de existir. Uma etiqueta do DRE em que o revogado é outro diploma ("o Dec Lei 139/2012, com a redação dada pelo presente", "alterado" ou "aprovado pelo presente") não conta como revogação deste.
- Uma nova recolha preserva `entry_into_force` e, enquanto a fonte não indicar outro estado, a vigência provada.
- **Id por artigo** (`leis-portugal/artigos/1`): `<id do registo>#<parte>/<artigo>`, p. ex. `pt:dre:602073:por#art-14` (artigo do diploma) e `pt:dre:602073:por#anexo-codigo-do-trabalho/art-3` (artigo do Código do Trabalho, anexo da Lei n.º 7/2009). A parte é o slug do título do anexo (`anexo-ii` quando o anexo é numerado); o artigo é `art-<número>` (`art-10-a`, `art-unico`), `base-<número>`, `clausula-<número>` ou, nos diplomas sem artigos, `n-<número>` (números do dispositivo, `1.º`, `1 -`). O id calcula-se a partir do corpo do registo (`leis_portugal.domain.articles`), por isso não precisa de ser guardado.
- **Esquema** (compatível; os registos atuais continuam válidos): campos opcionais `entry_into_force` (data, regra em texto, método `clausula`/`supletiva`/`sem_clausula`, artigo, produção de efeitos e fim de vigência), `legal_status_basis` (a proveniência de `legal_status` quando não vem do DRE, com as provas) e, em `article_structure`, `unit`, `annex_count` e `id_scheme` (estes três ainda não se gravam: os ids por artigo calculam-se do corpo).

### Histórico de versões em blocos (alteração de formato)
- Um `<registo>.versoes.json` que passe de 50 MB (o máximo recomendado pelo GitHub) é gravado dividido: os fragmentos vão para blocos `<registo>.versoes/001.json`, `002.json`… de até 20 MB, e o `<registo>.versoes.json` fica um índice com os mesmos campos, mas com `fragment_blocks` (a lista dos blocos, com caminhos relativos à pasta do índice) no lugar de `fragments`. O `schema` do índice continua `leis-portugal/versoes/1`.
- Cada bloco tem `schema: leis-portugal/versoes-bloco/1`, `id` e `fragments` (uma parte do dicionário `fragments`, pela ordem original). Para obter o histórico completo, junta-se o `fragments` de todos os blocos, pela ordem de `fragment_blocks`.
- Os históricos abaixo de 50 MB não mudam. Quem lê os ficheiros diretamente deve tratar os dois casos: `fragments` no próprio ficheiro ou `fragment_blocks`. O `leis-portugal version-at` e a recolha (`collect dre-consolidated`, `collect eurlex-consolidated`) já o fazem; um histórico que volte a caber num ficheiro deixa de ter blocos.
- Ficaram em blocos `regulamento-ue-2014-269` (83 MB) e `regulamento-ue-2005-396` (810 MB, que deixa de estar fora do git).

## 2026-10-26

### Varredura por datas
- `collect dre --from/--to --only-missing`: lista os dias (em paralelo com `--workers`) e recolhe só os diplomas que ainda não estão no acervo. Os sitemaps do DRE não listam tudo (p. ex. muitas Resoluções do Conselho de Ministros); a lista diária da 1.ª Série é a fonte mais completa.
- A recolha por datas passa a recolher uma só vez um diploma listado em mais de um dia, e um dia que o DRE não liste fica registado como falha em vez de interromper a recolha.

### Sitemaps do DRE
- Cópia local em `.cache/dre-sitemaps/` (fora do git): só se descarregam os ficheiros cuja data de alteração no índice mudou.
- Um ficheiro que o DRE recuse (p. ex. HTTP 403 em `geral-sitemap`) é ignorado com um aviso; as famílias sem páginas de documentos deixam de ser descarregadas.
- `collect dre --referenced` procura os ids em todos os sitemaps do DRE (não só nos tipos do vocabulário).

### Ligações "sem diploma"
- As ligações da análise jurídica do DRE ao marcador "sem diploma" passam a referência por número quando a nota indica o ato (`pt:numero:decreto-lei:189/90`) e deixam de existir quando não indica. O conector deixa de as criar.

### Relações
- `leis-portugal link` resolve as referências por ELI (`eli:…`) para o id do documento no acervo (`pt:dre:…`, `eu:celex:…`) quando ele existe, comparando o ELI exato, o mesmo diploma noutra versão (publicada ou consolidada) e, para registos sem ELI, a numeração (tipo, número, ano, região e data). O URL original passa para `source`.
- As ligações partidas herdadas da importação inicial (`eli:h`, `eli:http://`, `eli:/application/external/tratado`, ELI truncados do DRE) são removidas.
- `config/document_types.yml`: cada tipo tem os códigos de tipo usados nos ELI do DRE (`eli: [dec-lei]`).

### Exportação (novo)
- `leis-portugal export` gera em `exports/` (fora do git) `relationships.jsonl`, `leis-portugal.sqlite`, `documentos.parquet` e `relacoes.parquet`.
- Cada relação tem `target` (como está no registo) e `target_id` (o id resolvido no acervo, ou vazio).
- A tabela `documentos` tem `text_quality`: `texto`, `pdf` (só a ligação ao PDF oficial) ou `metadados` (a fonte não tem texto nem PDF).
- O Parquet precisa do extra `export` (`pip install -e '.[export]'`).

### Recolha
- `collect dre --referenced`: recolhe os diplomas do DRE referidos por documentos do acervo (por id, ELI ou número) e ainda sem registo.
- `collect eurlex --referenced` passa a considerar as referências de todo o acervo (antes, só as da legislação portuguesa). O texto do progresso muda para "ato(s) da UE referidos no acervo ainda sem registo".
- Novo ficheiro de falhas `reports/dre_referenced_failures.jsonl`.

### Relatórios
- `COBERTURA.md` ganha a secção "Qualidade do texto"; `PROGRESSO.md` e as lacunas conhecidas foram atualizados.

## 2026-10-23

### Catálogo do Jornal Oficial dos Açores
- As entradas do catálogo do Jornal Oficial dos Açores que o DRE guarda (`TipoConteudo: DiplomaLegacor`) deixam de ser ignoradas e passam a registos regionais (`jurisdiction: regional`, `territory: acores`), com `publication.gazette: Jornal Oficial dos Açores`, série, número e páginas, e `version.label: Texto publicado no Jornal Oficial dos Açores`.

### Registos só com metadados
- Quando a fonte não tem texto nem PDF, o registo é gravado com os metadados, o corpo "este registo tem só os metadados" e a nota `Fonte sem texto: o DRE não tem texto eletrónico nem PDF deste diploma; o registo tem só os metadados (verificado em AAAA-MM-DD).` O `integrity.source_sha256` identifica, nesse caso, a resposta de metadados do DRE.
- Um registo que já tenha texto nunca é substituído por um sem texto: ganha só a nota.

### Cobertura pelos sitemaps do DRE (novo)
- `collect dre --missing` compara o acervo com os sitemaps públicos do DRE e recolhe o que falta; `--dry-run` só conta.
- `reports/dre_sitemap_coverage.json` (contagens por tipo) e `reports/dre_missing_failures.jsonl`.
- `config/document_types.yml`: `sitemap_optional` lista os tipos sobretudo da 2.ª Série, recolhidos só com `--all` ou `--types`.
- `collect dre --imported` aceita `--types`.

## 2026-10-22

### Estado de vigência
- `legal_status` passa a refletir só o que o DRE indica: sem indicação, fica `unknown` (a importação inicial preenchia `in_force` por omissão).

### Fonte sem texto
- Os ficheiros `reports/*_failures.jsonl` têm o campo `motivo` (`sem_texto_na_fonte`, `erro_de_acesso`, `metadados_em_falta`, `registo_invalido`, `armazenamento`, `resposta_inesperada`).
- Quando a fonte não tem o texto, o registo existente ganha a nota `Fonte sem texto: …`.

### Histórico de versões
- Diplomas portugueses (legislação consolidada do DRE) e atos da UE (consolidações do EUR-Lex) têm `<registo>.versoes.json` (formato `leis-portugal/versoes/1`): versões por data, atos que as produziram, modificações e fragmentos guardados uma só vez. O registo tem o resumo em `version_history` e o texto em vigor.
- `leis-portugal version-at <id> --date AAAA-MM-DD` reconstrói o texto numa data.

### Recolha direta
- O texto da importação inicial (`integrity.source_sha256_scope: imported_derived_markdown`) é substituído pela recolha direta do DRE (`collect dre --imported`).
