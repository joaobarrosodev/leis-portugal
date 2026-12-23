# Fontes jurídicas que ainda não temos: levantamento de 23/12/2026

O João pediu a 23/12/2026 o mapa das fontes oficiais que o projeto ainda não tem nem contactou, para não se voltar a fazer este trabalho. Este relatório diz, fonte a fonte, o que publica, o que se verificou no site e o que se conclui. **Não se recolheu nada e não se enviou nenhum pedido.** Cada recolha nova e cada email precisam do sim do João.

## Como se verificou

- **Data:** todas as verificações são de 23/12/2026, entre a 1h30 e as 2h00 (hora de Lisboa), a partir do ambiente da nuvem.
- **Pedidos por site:** entre um e quatro (o `robots.txt`, a página inicial, a página de condições quando existe e uma página de listagem), identificados com um User-Agent do projeto. Onde o site recusou ou pôs uma verificação anti-robôs, não se insistiu nem se contornou.
- **O que já vem do Diário da República:** contou-se no `data/portugal/` em quantos registos a entidade aparece numa linha de lista, que é quase sempre a do emissor. É uma contagem aproximada: pode apanhar listas no corpo do texto, e os emissores com menos de 2 registos ficaram de fora. Diz quanto da entidade já temos pelo DR, não de que tipo são os atos.
- **O que não se verificou está escrito como «não verificado».** Em nenhuma fonte se leu uma amostra de documentos. Por isso, o que se diz sobre dados de particulares é o que se espera pelo tipo de documento, e tem de ser medido num piloto antes de qualquer recolha completa.

As conclusões usam três palavras:

- **Pode recolher-se:** o `robots.txt` não o proíbe e o site não publica condições que o limitem. Aplica-se a leitura do [`REUTILIZACAO.md`](../REUTILIZACAO.md) (artigo 8.º, n.º 1, do CDADC e Lei n.º 26/2016) e os mesmos cuidados da DGSI e do Tribunal de Contas: primeiro só em local, limpeza de nomes, nada publicado sem medir o que escapa.
- **É preciso pedir:** o site publica condições que limitam a reutilização, fecha os documentos no `robots.txt` ou recusa clientes automáticos.
- **Por ver:** não se conseguiu ler o site a partir da nuvem.

## O que já temos e o que já está decidido

Para este mapa não repetir o que está noutros sítios:

| Fonte | Estado | Onde está o pormenor |
|---|---|---|
| Diário da República (1.ª Série, consolidada, parte da 2.ª Série) | no acervo | `reports/COBERTURA.md` |
| Atos da União Europeia (EUR-Lex) | no acervo; faltam os que já não estão em vigor | `PENDENTE.md` |
| Tribunal Constitucional | no acervo; pedido de 12/11 sem resposta | `REUTILIZACAO.md` |
| CNPD | no acervo; pedido de 12/11 sem resposta | `REUTILIZACAO.md` |
| Assembleia da República (iniciativas) | no acervo; falta o Diário da Assembleia (debates) | `reports/parlamento-e-anacom.md` |
| Jornal Oficial dos Açores | no acervo | `reports/acores-texto.md` |
| DGSI (tribunais comuns e administrativos) | só em local; recolha suspensa pela barreira anti-robôs do site, à espera do IGFEJ | `reports/jurisprudencia-dgsi-recolha.md` |
| Tribunal de Contas | só em local | `REUTILIZACAO.md` |
| Jornal Oficial da Madeira | só em local, a meio | `REUTILIZACAO.md` |
| Tribunal de Justiça da UE | autorizado pelo João a 23/12, a começar | — |
| Sites das câmaras municipais | levantamento autorizado a 23/12 | — |
| ANACOM | proibido pelo `robots.txt` e pelos avisos legais; pedido de 1/12 sem resposta | `reports/pedido-anacom.md` |
| Conselho Superior da Magistratura | pedido de 23/11 sem resposta | `PENDENTE.md` |
| Banco de Portugal | os avisos vêm do DR; o site permite reutilizar com a fonte, mas tem verificação anti-robôs (visto a 19/12). Faltam as instruções e as cartas circulares, que não saem no DR | — |

## Primeira linha: direito e decisões que o interpretam

| Fonte | O que publica | Quantos e em que formato | `robots.txt` | Condições do site | Já vem do DR | Particulares | Conclusão |
|---|---|---|---|---|---|---|---|
| **CAAD** (caad.org.pt) | decisões de arbitragem tributária e administrativa | 11.018 tributárias e 357 administrativas («Registos encontrados» nas duas listagens); listagem e decisão em HTML | fecha o site todo, menos `/tributario/decisoes` e `/administrativo/decisoes`, que autoriza expressamente | não há página de condições pública (a página inicial pede autenticação) | nada | espera-se que venham sem a identificação das partes; não verificado | **pode recolher-se** |
| **Pareceres do Conselho Consultivo da PGR** (www.ministeriopublico.pt/pareceres-pgr) | pareceres a pedido do Governo e de outros órgãos | 234 páginas de 25, cerca de 5.850; HTML | o habitual de um site Drupal; não fecha os pareceres (fecha `/search/`) | «Todos os direitos reservados» no rodapé; sem condições para os pareceres | cerca de 300 registos da PGR no DR, de vários tipos; os pareceres homologados saem na 2.ª Série, não contados | pouco provável; não verificado | **pode recolher-se** |
| **Autoridade Tributária** (info.portaldasfinancas.gov.pt) | ofícios-circulados, circulares e informações vinculativas | uma página com cerca de 30 listas de ofícios por imposto; informações vinculativas por código; total não contado; PDF | não existe (404) | nenhuma encontrada nas páginas lidas | cerca de 700 registos da AT no DR, que são despachos e avisos, não estas instruções | as informações vinculativas respondem a um contribuinte; espera-se que venham sem o identificar; não verificado | **pode recolher-se** |
| **CADA** (www.cada.pt) | pareceres sobre acesso a documentos administrativos | total não contado (a lista por ano vem por um pedido interno do site que respondeu vazio); PDF em `/files/pareceres/` | só fecha três robôs (MJ12bot, bingbot, ia_archiver) | «© 2019 CADA», sem página de condições | 97 registos da CADA no DR, que não são os pareceres | os queixosos são muitas vezes particulares; não se verificou se vêm identificados | **pode recolher-se**, com a limpeza |
| **Boletim do Trabalho e Emprego** (DGERT) | convenções coletivas, portarias de extensão, acordos de adesão, decisões arbitrais, estatutos de sindicatos e associações | não contado; o endereço antigo (bte.gep.msess.gov.pt) remete para bte.dgcp.mtsss.gov.pt, que o ambiente da nuvem não deixa abrir | o de www.dgert.gov.pt só fecha `/wp-admin/` (lido pela pesquisa na web); o do site do boletim não foi lido | não lidas | no DR só saem as portarias de extensão e os acordos coletivos de empregador público; as convenções do setor privado só estão no BTE | os estatutos e as eleições trazem nomes de dirigentes | **por ver** |
| **Tribunal Europeu dos Direitos do Homem** (hudoc.echr.coe.int) | acórdãos e decisões contra Portugal | 2.300 (acórdãos e decisões com Portugal como Estado demandado); só 79 documentos em português; a pesquisa do site responde em JSON | não tem (devolve a página da aplicação) | estão em echr.coe.int, que não se leu | nada | o título traz o nome do requerente, salvo quando o Tribunal o ocultou | **por ver** as condições; pela regra do João para o que é europeu, usa-se o português quando existe e traduz-se o resto |
| **Provedor de Justiça** (www.provedor-jus.pt) | recomendações, pedidos de fiscalização da constitucionalidade e outras decisões | total não contado; listagem em HTML com a entidade visada e a data | aberto (fecha `/wp-admin/` e os plugins) | «Todos os direitos reservados» no rodapé; sem página de condições | cerca de 100 registos no DR, não vistos | espera-se que os queixosos não venham identificados; não verificado | **pode recolher-se**; é orientação, não direito |

## Reguladores

Os regulamentos dos reguladores saem na 2.ª Série do DR. O que falta é o que só está nos sites: decisões em processos, instruções, pareceres e orientações.

| Regulador | `robots.txt` | Condições do site | Já vem do DR (aprox.) | Conclusão |
|---|---|---|--:|---|
| **ERSE** (energia) | aberto, com sitemap | só política de privacidade | 456 | pode recolher-se |
| **ERSAR** (águas e resíduos) | fecha `/api/` e `/docs/Listas/` | os avisos legais deixam copiar e distribuir com a referência a www.ersar.pt e a nota «© ERSAR AAAA. Todos os direitos Reservados» | 25 | pode recolher-se, com essa atribuição |
| **ERS** (saúde) | não existe (404) | «todos os direitos reservados» no rodapé; deliberações publicadas por trimestre, em PDF | 108 | pode recolher-se; as deliberações nascem de queixas de utentes, por isso limpeza e medição |
| **AMT** (transportes) | não existe (404) | «Todos os direitos reservados» no rodapé; pareceres, pronúncias e decisões em PDF | 101 | pode recolher-se |
| **ERC** (comunicação social) | não existe (o pedido devolveu a página inicial) | só política de privacidade | 33 | pode recolher-se; as deliberações nomeiam jornalistas e queixosos |
| **CMVM** (valores mobiliários) | aberto a todos, menos a cinco robôs agressivos | não lidas: o site é uma aplicação que só carrega num browser | 365 | por ver |
| **AdC** (concorrência) | o habitual de um site Drupal | os termos dizem que o conteúdo e a estrutura do site estão protegidos por direitos de autor e que todos os direitos estão reservados; não falam de reutilização. As decisões estão noutro endereço (extranet.concorrencia.pt), não lido | 113 | é preciso pedir |
| **ANAC** (aviação civil) | o site respondeu 403 ao pedido | não lidas | 107 | é preciso pedir |
| **ASF** (seguros e fundos de pensões) | o site não respondeu a partir da nuvem | não lidas | 778, contando o Instituto de Seguros de Portugal | por ver |
| **ANACOM** | proibido | proibido | 187 | pedido enviado a 1/12, sem resposta |

## Segunda linha

Quase tudo aqui é orientação da administração, não direito: diz como um serviço lê a lei, e não vincula os tribunais. Vale para explicar a prática, e os registos teriam de o dizer.

| Fonte | O que publica | O que se verificou | Conclusão |
|---|---|---|---|
| **CITE** (cite.gov.pt) | pareceres sobre despedimento de grávidas e recusa de horário flexível, por ano | `robots.txt` aberto. Os termos deixam copiar e usar a informação com a fonte, desde que não haja «finalidades lucrativas ou ofensivas» | pode recolher-se com condições, como na CNPD; os pareceres tratam de trabalhadoras concretas, por isso limpeza e medição |
| **Comité Europeu para a Proteção de Dados** (www.edpb.europa.eu) | diretrizes, recomendações e pareceres | a página de direitos autoriza a reutilização para fins comerciais e não comerciais, com a fonte e sem distorcer o sentido | pode recolher-se |
| **Tribunal Arbitral do Desporto** | decisões arbitrais e pareceres | `robots.txt` normal. Os termos deixam copiar para uso pessoal ou público sem fins lucrativos, com a fonte, o logótipo e a ligação ao site | pode recolher-se com condições; as decisões nomeiam atletas e clubes |
| **IMPIC** (contratação pública) | circulares e orientações técnicas | `robots.txt` sem proibições úteis; sem página de condições (só privacidade) | pode recolher-se |
| **CNE** (eleições) | deliberações e atas | `robots.txt` com um intervalo de 10 segundos entre pedidos; só declaração de privacidade. Cerca de 420 registos no DR | pode recolher-se, a esse ritmo |
| **INFARMED** | circulares e deliberações | `robots.txt` aberto; «Todos os direitos reservados»; tem uma página de dados abertos, não lida. Cerca de 160 registos no DR | pode recolher-se |
| **DGAEP** (função pública) | circulares e orientações técnicas | `robots.txt` só fecha uma exposição antiga; a página «Privacidade e termos de utilização» não tem nenhuma cláusula sobre reprodução | pode recolher-se |
| **Ordem dos Advogados** (portal.oa.pt) | pareceres dos conselhos | `robots.txt` aberto; «© Ordem dos Advogados». Cerca de 5.800 registos da Ordem no DR, não vistos: é preciso saber se são editais disciplinares com nomes | pode recolher-se; ver primeiro o que já está no acervo |
| **DGS** (saúde) | normas e orientações clínicas | `robots.txt` pede 120 segundos entre pedidos e fecha `/upload/` e `/processos/`; não se verificou se os PDF das normas estão aí | é preciso pedir, se os PDF estiverem nas pastas fechadas |
| **IMT** (transportes e condução) | deliberações e instruções | o site responde com uma verificação anti-robôs (Incapsula). Cerca de 780 registos no DR | é preciso pedir |
| **Direção-Geral do Consumidor** e centros de arbitragem de consumo | decisões arbitrais | www.consumidor.gov.pt respondeu 403. Os centros são entidades privadas, cada um com o seu site, não vistos | é preciso pedir, centro a centro |
| **Segurança Social** | guias práticos e orientações | o site respondeu 503 | por ver |
| **ACT** (trabalho) | orientações e notas técnicas | o site não respondeu a partir da nuvem | por ver |
| **ASAE**, **AIMA** | orientações | os sites não responderam a partir da nuvem | por ver |
| **IRN** (registos e notariado) | pareceres do Conselho Consultivo | a 19/12 o site dava 502 a partir da nuvem; não se repetiu. Cerca de 260 registos no DR | por ver |
| **CCDR** e regiões autónomas | pareceres jurídicos às autarquias | cinco sites, não vistos | por ver |
| **Outras ordens profissionais**, **Conselho Superior dos Tribunais Administrativos e Fiscais** | pareceres e deliberações | não vistos | por ver |
| **Tratados internacionais** | convenções que vinculam Portugal | saem no DR (resoluções de aprovação e avisos de ratificação), por isso já vêm daí; não se contou quantos temos | sem recolha nova; falta contar |
| **Órgãos da ONU e do Conselho da Europa** | decisões e observações sobre Portugal | não vistos | por ver; pouco volume |

## O que não dá para ter

- **Sentenças dos tribunais de primeira instância:** não são publicadas. A DGSI só tem os tribunais superiores e os julgados de paz.
- **Normas técnicas (NP, EN, ISO):** são vendidas e têm direitos de autor, mesmo quando uma lei manda cumpri-las.
- **Doutrina, códigos anotados e revistas jurídicas:** têm direitos de autor. O artigo 3.º, n.º 1, alínea c), do CDADC protege também as compilações anotadas de textos oficiais.
- **Processos concretos** (Citius, registos, publicações de atos societários, contratos públicos): são dados sobre pessoas e empresas, não direito.

## Ordem que se recomenda

A ordem junta três coisas: quanto ajuda em casos reais, se as condições estão claras e quanto trabalho de limpeza traz.

1. **CAAD.** O `robots.txt` autoriza expressamente as duas listagens, são 11.375 decisões em HTML e não há outra fonte para a arbitragem fiscal. O João já tinha perguntado por ela a 19/12.
2. **Pareceres da PGR.** Cerca de 5.850, em HTML, sobre todas as áreas do direito público.
3. **Autoridade Tributária.** Ofícios-circulados e informações vinculativas são o que mais se cita em casos de impostos. Falta contar o total.
4. **CADA** e **CITE.** Pareceres curtos e muito práticos. As duas precisam da limpeza de nomes e de medição.
5. **Boletim do Trabalho e Emprego.** É a que mais falta faz em casos de trabalho, mas ainda não se leu o site. Passa para segundo lugar assim que se confirmarem as condições.
6. **Tribunal Europeu dos Direitos do Homem.** Precisa das condições lidas, da tradução de quase tudo e do corte dos nomes dos requerentes.
7. **Reguladores abertos** (ERSE, ERSAR, ERS, AMT, ERC), **EDPB**, **Provedor de Justiça** e o resto da segunda linha.
8. **Os que precisam de pedido** (AdC, ANAC, IMT, DGS, arbitragem de consumo) ficam à espera da resposta, como a ANACOM.

Antes de cada recolha: um piloto pequeno em local, com a limpeza e a medição do que escapa, e o sim do João.

## O que falta para fechar este mapa

- **Abrir no ambiente da nuvem** os endereços que faltam: `bte.dgcp.mtsss.gov.pt` (BTE), `www.echr.coe.int` (condições do TEDH) e `extranet.concorrencia.pt` (decisões da AdC).
- **Ler num browser** os sites que não responderam a partir da nuvem ou que só carregam com JavaScript: CMVM, ASF, DGERT, ACT, ASAE, AIMA, Segurança Social e IRN.
- **Contar os totais** que ficaram por contar: AT, CADA, Provedor de Justiça, reguladores e segunda linha.
- **Ler uma amostra de documentos** de cada fonte antes de decidir a recolha, para saber se trazem nomes de particulares.
- **Ver os cerca de 5.800 registos da Ordem dos Advogados** que já estão no acervo pelo DR.

## Pedidos de autorização

Os rascunhos para a AdC, a ANAC, o IMT e a DGS seguem o modelo do [`pedido-anacom.md`](pedido-anacom.md) e estão em [`pedidos-fontes-em-falta.md`](pedidos-fontes-em-falta.md). Nenhum foi enviado.
