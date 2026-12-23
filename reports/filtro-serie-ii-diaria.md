# Dados de particulares na recolha diária da 2.ª Série

Medido a 23/12/2026. A atualização diária passa a trazer portarias, resoluções, despachos normativos e declarações de retificação da 2.ª Série (e os extratos). Muitos destes atos têm nomes de pessoas. O ato aparece sempre, e sai só a parte que não pode ser pública.

## O que sai e o que fica

- **Sai:** os nomes de particulares passam a iniciais («A... C...»). Números de identificação, de militar, de funcionário e de inscrição profissional, moradas, telefones, e-mails pessoais, datas de nascimento e dados do prédio passam a «...». O texto de uma nota curricular passa a «[…]».
- **Fica:** as entidades públicas, os lugares, os contactos e as moradas dos serviços, e o nome de quem assina com o cargo indicado na linha da assinatura. As iniciais de uma pessoa ficam no lugar do nome, com o cargo ou o posto.
- O registo de um ato com cortes di-lo em `notes`.
- Um ato que o DRE só tem em PDF entra com os metadados, sem texto.
- Depois de cortar, o texto é lido outra vez. Se ainda houver alguma coisa por tirar, o ato fica por publicar e vai para `reports/dre-2serie-com-nomes.jsonl`, sem os nomes. Nos 1.568 atos de 2022 que estão no acervo não aconteceu.

O código está em `src/leis_portugal/services/atos_com_pessoas.py`. Usa as listas de nomes e apelidos do projeto e duas listas de palavras do Diário (`config/palavras-comuns.txt` e `config/palavras-institucionais.txt`), feitas por `scripts/vocabulario_dre.py`.

## O que se mediu

As regras foram afinadas em 4.500 atos de 2023 a 2025. Cada ronda foi feita em atos que ainda não tinham servido para nada. Quando aparecia uma falha, as regras eram corrigidas e a ronda seguinte usava outros atos.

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

## Ressalvas

- 1 em 225 é compatível com uma taxa real até cerca de 2,5 % dos atos (limite de 95 %). Espera-se por isso que, de vez em quando, passe um apelido ou um número.
- Foi um só leitor, e as frases repetidas entre atos foram lidas uma vez.
- Nesta amostra pesam mais os atos com cortes: 127 dos 225 foram escolhidos por os terem.
- 3 atos com mais de 9.000 caracteres ficaram fora da leitura.
- As listas de palavras vêm de atos de 2015 a 2025, que incluem 2022. Em atos novos o resultado pode ser um pouco pior.
- Quem tiver as iniciais e o número do ato encontra o nome no próprio Diário, que é público.
- Um texto que conta o percurso ou a situação de alguém fica, sem o nome, quando não vem como nota curricular.
- **Corta de mais:** algumas escolas, hospitais e prémios com nome de pessoa, expressões em inglês, marcas, arquitetos de edifícios classificados e, às vezes, quem assina quando a linha da assinatura vem fora do formato habitual.
- `collect dre --ref` traz o texto original e repõe os nomes.

## Ensaio com o DRE

A 23/12, numa pasta à parte, com os números de 21 e 22 de dezembro de 2026: 12 atos listados, 12 gravados, 4 deles com cortes, 0 por publicar, 0 falhas, em 72 segundos. Li os 12 e não ficou nenhum dado de particulares. Um tinha um corte a mais («Sem IVA», no cabeçalho de uma tabela), já corrigido. Com o filtro anterior, 5 destes 12 ficavam de fora.
