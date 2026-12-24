# Dados de particulares nas recolhas automáticas da 2.ª Série

Medido a 23/12/2026. Muitos atos da 2.ª Série têm nomes de pessoas. O ato aparece sempre, e sai só a parte que não pode ser pública.

A limpeza começou nas portarias, resoluções, despachos normativos e declarações de retificação da atualização diária. Passa agora a aplicar-se a **qualquer ato da 2.ª Série que a recolha do DRE grave**:

| Recolha | Tipos | Antes |
|---|---|---|
| Diária, pelo sumário do Diário | portarias, resoluções, despachos normativos, retificações | já limpava |
| Diária, pelos sitemaps | deliberações, editais, regulamentos, declarações, acordos coletivos | entravam com os nomes |
| Semanal, consolidados | despachos, avisos e outros, com o histórico das versões | entravam com os nomes |
| `collect dre` à mão | todos | repunha os nomes |

## O que sai e o que fica

- **Sai:** no lugar dos nomes de particulares fica `[nome]`. Os números de identificação, de militar, de funcionário e de inscrição profissional, os telefones, os e-mails pessoais e os dados do prédio passam a `[número]`, as moradas a `[morada]` e as datas de nascimento a `[data]`. São as marcas da limpeza do resto do acervo. O texto de uma nota curricular passa a «[…]».
- **Fica:** as entidades públicas, os lugares, os contactos e as moradas dos serviços, e o nome de quem assina, ou abre o ato, com o cargo indicado. A 1.ª Série fica como vem: os nomes são de quem assina, de quem é nomeado para cargos públicos ou de quem julga, e os números e as moradas já saem ao gravar.
- O registo de um ato com cortes di-lo em `notes`.
- Um ato que o DRE só tem em PDF entra com os metadados, sem texto.
- Depois de cortar, o texto é lido outra vez. Se ainda houver alguma coisa por tirar, o ato fica por publicar e vai para `reports/dre-2serie-com-nomes.jsonl`, sem os nomes. Nos 1.568 atos de 2022 que estão no acervo não aconteceu.

As regras estão em `src/leis_portugal/services/atos_com_pessoas.py`, e a ligação às recolhas em `src/leis_portugal/services/limpeza_serie2.py`. Usa as listas de nomes e apelidos do projeto e duas listas de palavras do Diário (`config/palavras-comuns.txt` e `config/palavras-institucionais.txt`), feitas por `scripts/vocabulario_dre.py`.

## Primeira medição: portarias, resoluções, despachos normativos e retificações

Feita com a versão que ainda punha iniciais e reticências no lugar das marcas. As regras foram afinadas em 4.500 atos de 2023 a 2025. Cada ronda foi feita em atos que ainda não tinham servido para nada. Quando aparecia uma falha, as regras eram corrigidas e a ronda seguinte usava outros atos.

| Ronda | Atos | Como se leram | Atos em que ficavam dados |
|---|--:|---|--:|
| 1.ª, 2026 | 97 | todos os que tinham cortes | houve falhas, corrigidas (não ficaram contadas) |
| 2.ª, 2022 | 115 | todos os que tinham cortes e cerca de 35 inteiros | 0 |
| 3.ª, 2022 | 60 | inteiros | 3 |
| 4.ª, 2022 | 140 | inteiros | 2 |
| 5.ª, 2022 | 129 | inteiros | 2 |
| **Final, 2022** | **225** | inteiros, menos 2 muito longos (só o início) | **1** |

- **Ronda final:** 170 dos 225 atos tinham cortes. Num deles ficava parte do apelido do presidente de um júri, um reitor que também assina o ato. A regra foi corrigida depois, e a correção não mudou nenhum outro dos 1.568 atos de 2022 e mudou 1 dos 4.500 de afinação.
- **Falhas das rondas 3 a 5:** números de militar, de funcionário e de inscrição profissional, um apelido isolado que também é uma palavra comum, um nome escrito sem espaço e um apelido que é nome de terra. A 5.ª levou a procurar o mesmo tipo de falha nos atos de afinação, onde apareceram listas de promoções com o número de cada funcionário.
- **Quanto se corta:** nos 1.568 atos de 2022, 645 (41 %) têm algum corte: 2.544 nomes, 458 números pessoais e 43 outros dados. Os outros 923 ficam iguais.

## Segunda medição: deliberações, editais, regulamentos, avisos, despachos e declarações

As regras foram afinadas nos 5.077 atos de 2025 e nos 3.764 de 2026 destes tipos que estão no acervo. Depois leram-se 150 atos ao acaso de cada ano, com mais peso das deliberações, dos editais e dos regulamentos.

| Leitura | Atos do ano | Lidos | Atos em que ficavam dados |
|---|--:|--:|--:|
| 1.ª, 2026 | 3.764 | 150 | 0 |
| 2.ª, 2024 | 5.146 | 150 | 3 |
| **3.ª, 2023** | 5.091 | **150** | **0** |

- **Como se leu:** as passagens à volta de nomes, números, moradas e marcas, e não o texto inteiro.
- **O acaso não chegou.** Depois da 1.ª leitura, uma busca em todos os atos de 2025 e 2026 encontrou dados em cerca de 8 listas grandes em tabela (aposentados, expropriações), onde ficavam nomes, partes de nomes e moradas. Corrigiu-se, e 2026 passou a contar como afinação.
- **2.ª leitura:** um nome completo e números de militar em listas de aposentados, e um primeiro nome estrangeiro isolado. Corrigido antes da 3.ª.
- **Busca em todos os 5.091 atos de 2023:** nenhum nome completo por cortar nas linhas e nas células. Em cerca de 8 atos sobrava um apelido que também é palavra comum, ao lado de uma marca. Foi corrigido **depois** da 3.ª leitura, e a correção mudou 33 atos de 2023, 28 de 2024, 40 de 2025 e 6 de 2026. Não houve nova leitura em atos por ver.
- **Barreira final:** nos quatro anos, nenhum ato ficou por publicar.
- **Históricos dos consolidados:** dos 485 da 2.ª Série que estão no acervo, 333 têm cortes (com as regras finais), e depois da limpeza as regras não encontram mais nada na última versão de cada um. Não foram lidos um a um.

### Correção dos cortes a mais

A regra destas leituras cortava a mais: num ensaio em 5.000 atos ao acaso, de todos os anos, cerca de 15 % tinham pelo menos um corte sem nome próprio conhecido (freguesias, classes de espaço dos planos, expressões com «Não», escolas, ruas, postos militares e algumas assinaturas). Passaram a ficar as terras com mais de uma palavra (`config/lugares-compostos.txt`), as listas de freguesias, os nomes de ruas e de equipamentos públicos e os titulares de cargos públicos. Nesses 5.000 atos, que serviram para afinar, os cortes de nomes desceram de 15.830 para cerca de 12.800.

Para ver se a correção deixava passar particulares, compararam-se as duas versões em todos os 19.078 atos de 2023 a 2026:

- Há 16.541 passagens que estavam cortadas e voltaram a aparecer.
- As que têm forma de nome e não estão ao pé de um cargo foram vistas uma vez cada, menos as que estão na lista de terras ou vêm a seguir a «Rua», «Escola», «freguesia» e palavras assim.
- As que estão ao pé de um cargo foram verificadas por programa (cargo público ou assinatura junto do nome). Leram-se as 135 que o programa não confirmou e 130 das outras, ao acaso.
- **Não se viu nenhum nome de particular.** São titulares de cargos públicos, lugares, ruas, escolas, unidades de saúde e autores citados.

Uma segunda correção deixou de cortar taxas («Cão de Companhia»), campos de formulários e escolas abreviadas em tabelas, com mais 3.594 passagens de volta. Ao vê-las apareceu uma **fuga**: um nome no fim da linha acima de quem abre ou assina o ato lia-se como parte desse nome e ficava à vista, numas execuções e noutras não. Foi corrigida e comparou-se outra vez: mudaram 36 dos 19.078 atos. Em pelo menos dois ficava um nome que não é de um titular de cargo público; os outros são sobretudo de titulares de cargos, prémios e equipamentos com nome de pessoa.

Atos com algum corte, por tipo, com as regras finais:

| Tipo | 2023 | 2024 | 2026 |
|---|--:|--:|--:|
| Deliberação | 490 de 618 | 660 de 824 | 731 de 882 |
| Edital | 1.568 de 2.091 | 1.337 de 1.852 | 401 de 583 |
| Regulamento | 360 de 1.335 | 400 de 1.476 | 450 de 1.685 |
| Aviso | 259 de 330 | 292 de 359 | 231 de 272 |
| Aviso (extrato) | 52 de 136 | 81 de 193 | 64 de 136 |
| Despacho | 257 de 466 | 167 de 283 | 52 de 97 |
| Despacho (extrato) | 46 de 52 | 61 de 63 | 64 de 65 |
| Declaração | 36 de 58 | 58 de 85 | 35 de 41 |

## Ressalvas

- 0 em 150 é compatível com uma taxa real até cerca de 2,5 % dos atos (limite de 95 %), e só para os tipos e a mistura lidos.
- A comparação das duas versões só mostra o que voltou a aparecer, não o que nenhuma das duas apanhou. Quantos cortes a mais ficam não foi medido.
- Os atos que já estão no acervo não mudam com esta alteração: só os que uma recolha voltar a gravar. A limpeza deles é feita à parte.
- Um ato cortado com regras antigas não melhora com regras novas: é preciso repor primeiro o original.
- Na primeira medição, 1 em 225 é compatível com uma taxa real até cerca de 2,5 % dos atos (limite de 95 %). Espera-se por isso que, de vez em quando, passe um apelido ou um número.
- Foi um só leitor, e as frases repetidas entre atos foram lidas uma vez.
- Na amostra da primeira medição pesam mais os atos com cortes: 127 dos 225 foram escolhidos por os terem.
- Na primeira medição, 3 atos com mais de 9.000 caracteres ficaram fora da leitura.
- As listas de palavras vêm de atos de 2015 a 2025, que incluem 2022. Em atos novos o resultado pode ser um pouco pior.
- Quem tiver o número do ato encontra o nome no próprio Diário, que é público.
- Um texto que conta o percurso ou a situação de alguém fica, sem o nome, quando não vem como nota curricular.
- **Corta de mais:** algumas escolas, hospitais e prémios com nome de pessoa, expressões em inglês, marcas, seguradoras estrangeiras, unidades de saúde, arquitetos de edifícios classificados e, às vezes, quem assina quando a linha da assinatura vem fora do formato habitual.

## Ensaio com o DRE

A 23/12, numa pasta à parte, com os números de 21 e 22 de dezembro de 2026: 12 atos listados, 12 gravados, 4 deles com cortes, 0 por publicar, 0 falhas, em 72 segundos. Li os 12 e não ficou nenhum dado de particulares. Um tinha um corte a mais («Sem IVA», no cabeçalho de uma tabela), já corrigido. Com o filtro anterior, 5 destes 12 ficavam de fora.

## Primeira atualização diária e cortes a mais

A 24/12/2026 a atualização diária gravou 39 atos da 2.ª Série, sem falhas nem atos retidos. Procurei neles nomes, números e moradas (por expressões, com um só leitor; os regulamentos não foram lidos por inteiro) e não encontrei nenhum dado de particulares. Em 6 dos 19 regulamentos havia cortes a mais: «Horta Comunitária», «Marina do Porto», terras em «Zona Industrial de …», uma freguesia, «residentes em» um concelho inteiro e o rótulo do Cartão de Cidadão num formulário.

A regra passou a deixar estas expressões. Comparei as duas versões nos 2.831 atos já cortados que as podiam ter (texto anterior à limpeza): mudam 131, que recuperaram o texto. Li as palavras que voltaram e nenhuma é de um particular. O `edital-950-2024` foi reposto depois, à parte: tinha cortado também a morada de dois serviços públicos. Os 333 históricos `.versoes.json` com cortes foram refeitos com esta versão da regra a partir do texto anterior à limpeza, e deram todos o mesmo que está gravado: nenhum precisou de mudar.
