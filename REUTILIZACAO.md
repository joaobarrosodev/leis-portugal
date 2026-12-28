# Reutilizar os dados

Este guia resume o que se aplica a quem reutiliza os dados do acervo — num site, numa base de dados, num índice de pesquisa ou numa aplicação de IA. **Não é aconselhamento jurídico:** confirme sempre as condições em vigor em cada fonte.

## Duas licenças diferentes

| O quê | Condições |
|---|---|
| Código, scripts, esquemas, configuração e documentação do projeto | Licença MIT ([`LICENSE`](LICENSE)) |
| Textos e metadados recolhidos das fontes oficiais (`data/`, `exports/`) | As condições de cada fonte (abaixo); a licença MIT **não** se aplica |

## Enquadramento legal comum

É a leitura do projeto, não um parecer jurídico. Vale para todas as fontes, e as condições de cada uma (abaixo) somam-se a ela.

- **Os textos oficiais não são protegidos.** O artigo 8.º, n.º 1, do Código do Direito de Autor e dos Direitos Conexos (anexo ao Decreto-Lei n.º 63/85) diz que os textos de leis, regulamentos e decisões administrativas ou judiciais, e as suas traduções oficiais, não beneficiam de proteção.
- **A compilação pode ser protegida.** O artigo 3.º, n.º 1, alínea c), do mesmo Código equipara a obras originais as compilações sistemáticas ou anotadas desses textos. O texto de um acórdão é livre, mas a base que o publica pode não ser.
- **O direito sobre bases de dados** (Decreto-Lei n.º 122/2000) protege o fabricante contra a extração de uma parte substancial da base. A Lei n.º 26/2016, alterada pela Lei n.º 68/2021 (que transpõe a Diretiva (UE) 2019/1024), impede os organismos públicos que abrange de usar esse direito para travar a reutilização. Ainda não se confirmou se abrange as bases de decisões judiciais.
- **As condições publicadas por cada site contam.** Quando uma fonte publica termos (avisos legais, `robots.txt`), o projeto segue-os ou pede autorização antes de recolher.

Por isso, as fontes que publicam condições restritivas só se recolhem com autorização escrita, e as que não publicam condições recolhem-se com os cuidados indicados:

| Fonte | Estado |
|---|---|
| ANACOM | Não se recolhe. O `robots.txt` fecha o site a quem não é motor de busca, e os avisos legais pedem notificação e excluem utilizações derivadas. Pedido enviado a 1/12/2026, com lembrete a 18/12/2026. |
| Bases Jurídico-Documentais (dgsi.pt, IGFEJ) | Recolhe-se desde 19/12/2026, sem esperar pela resposta ao pedido (enviado a 23/11/2026, lembrete a 18/12/2026), ao abrigo do artigo 8.º, n.º 1, do CDADC e da Lei n.º 26/2016. O site não publica termos nem `robots.txt`. A recolha fica primeiro só em local, fora do `data/` e do git; só se publica depois de uma verificação de nomes próprios que tenham escapado à pseudonimização. A pseudonimização mantém-se tal como vem, e o que for pedido é retirado. |
| Tribunal de Contas (www.tcontas.pt) | Recolhe-se desde 19/12/2026 (decisão do João), com a mesma base e os mesmos cuidados da DGSI: acórdãos, sentenças e decisões, só em local (`collect tcontas`, em `recolhas/tcontas/`). O site não publica termos nem `robots.txt`. Nada se publica sem a limpeza de nomes, contactos e identificadores de pessoas singulares e sem medir quantos escapam. |
| Jornal Oficial da Madeira (joram.madeira.gov.pt) | Recolhe-se desde 19/12/2026 (decisão do João), as quatro séries e as separatas, série a série e só em local (`collect joram`, em `recolhas/joram/`). O `robots.txt` não proíbe nada. A II e a IV Séries têm muitos atos sobre pessoas (nomeações, licenças, sócios e gerentes). Tudo passa pela limpeza antes de qualquer publicação, e nada se publica sem medir o que escapa. |
| Sites das câmaras municipais | Cada câmara é uma fonte com as suas condições. A 23/12/2026 recolheram-se 58 câmaras da Wiremaze (`collect camaras`) e publicaram-se, com o sim do João, 4.520 documentos (`data/municipios/`), depois de cortados os dados de particulares. Lê-se o `robots.txt` em cada corrida e só se recolheu onde ele e as páginas lidas não o impediam. Não se recolhe onde as condições pedem autorização (Guimarães, Águeda, Bragança, Lagoa do Algarve, Murça, Penedono, Sabrosa e Santo Tirso), onde o `robots.txt` fecha o site aos agentes de IA (Figueira da Foz) nem onde há barreira a pedidos automáticos (Lisboa, Albergaria-a-Velha, Baião, Lousada e Mafra). Nenhuma câmara deu autorização expressa: se uma pedir para retirar os seus documentos, apaga-se a pasta dela. Ver `reports/camaras-levantamento.md`. |
| Comissão de Acesso aos Documentos Administrativos (CADA) | Recolhida a 24/12/2026 e publicada com o sim do João a 28/12/2026: 11.548 pareceres, com os dados de particulares cortados (`data/entidades/cada/`). O site não tem condições de utilização e o `robots.txt` não os fecha. |
| Comissão para a Igualdade no Trabalho e no Emprego (CITE) | Recolhida a 24/12/2026 e publicada com o sim do João a 28/12/2026: a parte jurídica de 11.159 pareceres (`data/entidades/cite/`). Os termos do site deixam copiar e usar com a fonte, sem «finalidades lucrativas ou ofensivas». |

Um editor que queira algo corrigido ou retirado do acervo pode abrir uma *issue* no repositório.

## Condições por fonte

Cada registo traz as condições da sua fonte no bloco `reuse`:

```yaml
reuse:
  status: permitted                      # ou permitted_with_conditions
  attribution: Diário da República Eletrónico — Imprensa Nacional-Casa da Moeda
  reference: http://data.dre.pt/eli/dec-lei/83/2016/p/dr/pt/html
  notes: Acesso universal e gratuito ao Diário da República (…)
```

### Diário da República Eletrónico (DRE)

Inclui o catálogo do Jornal Oficial dos Açores que o DRE guarda. Onde o DRE não tem o texto, este vem dos números completos em `jo.azores.gov.pt`, e o registo di-lo; a edição do jornal é «um serviço público, de acesso universal e gratuito» (artigo 16.º do Decreto Legislativo Regional n.º 25/2003/A).

- **Base:** acesso universal e gratuito ao Diário da República ([artigo 3.º do Decreto-Lei n.º 83/2016](http://data.dre.pt/eli/dec-lei/83/2016/p/dr/pt/html)) e regime de dados abertos ([Lei n.º 68/2021](https://diariodarepublica.pt/dr/detalhe/lei/68-2021-170221042)).
- **Atribuição:** "Diário da República Eletrónico — Imprensa Nacional-Casa da Moeda".
- **Atenção:** a edição eletrónica do Diário da República é a que faz fé. O texto deste repositório é uma conversão para Markdown; os textos consolidados do DRE são instrumentos de consulta.

### EUR-Lex / CELLAR

- **Base:** o [aviso jurídico do EUR-Lex](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html), que permite a reutilização com indicação da fonte.
- **Atribuição:** "União Europeia, EUR-Lex / Publicações da União Europeia".
- **Atenção:** só os textos publicados no Jornal Oficial da União Europeia fazem fé. As versões consolidadas são instrumentos de documentação sem valor jurídico. Não apresente material editorial como texto oficial.
- **Jurisprudência da União:** os acórdãos, despachos e conclusões dos tribunais da UE recolhem-se desde 23/12/2026 (decisão do João) do mesmo CELLAR e com as mesmas condições, só em local (`collect tjue`, em `recolhas/tjue/`). O aviso do EUR-Lex diz que, na jurisprudência, só fazem fé as versões publicadas na Coletânea. Os textos trazem nomes de pessoas singulares, sobretudo os mais antigos: nada se publica sem a limpeza de nomes, contactos e identificadores e sem medir o que escapa.
- **Traduções não oficiais:** os 1.244 atos em vigor que o EUR-Lex não tem em português estão traduzidos para português europeu pelo leis-portugal (`version.kind: translation`). São obra derivada dos textos do EUR-Lex, cuja reutilização a [Decisão 2011/833/UE](https://eur-lex.europa.eu/eli/dec/2011/833/oj) permite com indicação da fonte e das alterações: cada registo diz que é uma tradução, de que língua, e liga ao original autêntico no EUR-Lex. Não têm valor jurídico e não devem ser apresentadas como texto oficial.

### Comissão Nacional de Proteção de Dados (CNPD)

Decisões em `data/entidades/cnpd/` (pareceres, deliberações, diretrizes, regulamentos, registos e autorizações).

- **Base:** os [avisos legais do site da CNPD](https://www.cnpd.pt/avisos-legais-e-outras-informacoes/). A reprodução total ou parcial é permitida se a distribuição for gratuita, os documentos se mantiverem íntegros e o site for citado com a menção de direitos reservados.
- **Limites:** só para fins pessoais, associativos ou profissionais. **Não são permitidos fins comerciais nem publicitários.**
- **Atribuição:** "Comissão Nacional de Proteção de Dados (www.cnpd.pt) — todos os direitos reservados".
- **Atenção:** são decisões de uma entidade administrativa independente, não legislação. Só a cópia certificada tem valor legal. O texto é extraído do PDF; os PDF digitalizados ficam só com os metadados e a ligação ao PDF.
- **Dados pessoais:** os registos e as autorizações anteriores ao RGPD identificam o responsável pelo tratamento, por vezes um empresário em nome individual.
- **Pedido à CNPD:** a CNPD foi notificada em 12/11/2026, com lembrete a 18/12/2026; à espera de resposta.

### Pareceres do Conselho Consultivo da PGR

Pareceres sem texto integral em `data/entidades/pgr/pareceres/`: conclusões, descritores e legislação citada.

- **Base:** o site do Ministério Público anuncia acesso livre e pede respeito pela propriedade intelectual; não tem licença de reutilização (verificado a 24/12/2026). O texto dos pareceres não é protegido pelo direito de autor (artigo 8.º, n.º 1, do CDADC) e reutiliza-se ao abrigo da Lei n.º 26/2016.
- **Atribuição:** "Ministério Público — Procuradoria-Geral da República (www.ministeriopublico.pt)".
- **Atenção:** são pareceres, não legislação. As conclusões antigas vêm da fonte quase sem acentos, e o campo «Entidade» traz às vezes o nome de um ministério atual num parecer antigo: fica como a fonte o publica.
- **Dados pessoais:** onde a fonte ainda tinha dados de particulares está «(...)». Os pareceres com texto integral não estão no acervo, porque a limpeza ainda deixa passar alguns.

### Comissão de Acesso aos Documentos Administrativos (CADA)

Pareceres em `data/entidades/cada/`.

- **Base:** o site não tem condições de utilização, e o texto dos pareceres não é protegido pelo direito de autor (artigo 8.º, n.º 1, do CDADC).
- **Atribuição:** "Comissão de Acesso aos Documentos Administrativos".
- **Atenção:** faz fé o PDF oficial, ligado em cada registo. Os pareceres até 2012 traziam nomes de particulares, que foram cortados por regra automática; pode ter escapado algum.

### Comissão para a Igualdade no Trabalho e no Emprego (CITE)

Pareceres em `data/entidades/cite/`, só com a parte jurídica.

- **Base:** os termos do site, que deixam copiar e usar a informação com indicação da fonte.
- **Limites:** **não são permitidas «finalidades lucrativas ou ofensivas».**
- **Atribuição:** "Comissão para a Igualdade no Trabalho e no Emprego".
- **Atenção:** a exposição do caso ficou de fora, para não se reconhecer a pessoa. Mesmo assim a análise fala do caso concreto, e nalguns pareceres pode ainda reconhecer-se quem lá está: não tentes identificar ninguém. Faz fé o PDF oficial.

### Tribunal Constitucional

Acórdãos em `data/jurisprudencia/tribunal-constitucional/`.

- **Base:** o site do Tribunal Constitucional declara todos os direitos reservados e autoriza a reprodução **para fins privados**, com citação da fonte e da natureza não autêntica do texto. Por isso, o bloco `reuse` destes registos tem `status: restricted`.
- **Atribuição:** "Tribunal Constitucional (www.tribunalconstitucional.pt) — todos os direitos reservados".
- **Atenção:** o texto do site não tem carácter autêntico. A versão oficial é a dos arquivos do Tribunal e, para os acórdãos publicados no Diário da República, a do DR (o registo liga-lhe com `published_in`). Antes de reutilizar estes textos fora do uso privado, confirme as condições com o Tribunal.
- **Pedido ao Tribunal:** o Tribunal foi notificado em 12/11/2026 e acusou a receção a 13/11; lembrete a 18/12/2026, à espera de resposta. Enquanto não houver resposta, o estado mantém-se `restricted`.

## Boas práticas

- **Mantenha a atribuição** e a ligação à fonte oficial (`source.official_url`) junto de cada texto que reutiliza — também em índices de pesquisa, embeddings e respostas geradas por IA.
- **Distinga publicação de consolidação:** `version.kind` diz se o texto é o publicado (`original`) ou uma consolidação (`consolidated`, com `consolidation_date`).
- **Mostre a qualidade do texto:** um registo pode ter só o PDF oficial ou só os metadados (`text_quality` na exportação; nota "Fonte sem texto" no registo).
- **Não apresente o conteúdo como aconselhamento jurídico** nem como a versão oficial.
- **Indique a data da recolha** (`source.retrieved_at`) quando a atualidade importa.

## Dados pessoais

A legislação publicada pode mencionar pessoas (nomeações, louvores, acórdãos). Se reutilizar esses dados para outros fins, avalie as obrigações do RGPD aplicáveis ao seu caso.
