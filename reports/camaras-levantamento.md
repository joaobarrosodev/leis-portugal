# Regulamentos nos sites das câmaras: levantamento (23/12/2026)

O que as câmaras municipais publicam nos seus sites e o acervo ainda não tem. Os textos recolhidos não estão no repositório.

## Endereços e plataformas

Endereço das 308 câmaras em [`camaras-sites.jsonl`](camaras-sites.jsonl). Foram vistos pela API de pesquisa do Arquivo.pt, em páginas arquivadas desde 2016, e a plataforma deduz-se da forma dos endereços. Nas 77 da Wiremaze abriram-se os sites, e pelo menos quatro (Arouca, Mêda, Melgaço e Penedono) já mudaram de plataforma; nas outras confirma-se quando se abrir cada site.

| Plataforma, pela forma dos endereços | Câmaras |
|---|--:|
| Wiremaze (`/uploads/document/file/`) | 77 |
| WordPress | 57 |
| Joomla | 55 |
| Plataforma com `/upload_files/` | 28 |
| Páginas `.aspx`, sem mais sinais | 15 |
| Drupal | 5 |
| Liferay | 3 |
| TYPO3 | 1 |
| Por identificar | 67 |

## Condições

Tentou-se abrir os 77 sites da Wiremaze e mais quatro (Lisboa, Porto, Sintra e Braga). Em cada um leu-se o `robots.txt`, a ficha técnica e as páginas de avisos legais, termos ou privacidade que a página inicial e essas páginas mostram, à procura de cláusulas sobre reprodução, reutilização ou recolha. Não se leu o site inteiro.

| Resultado, nas 77 da Wiremaze | Câmaras |
|---|---|
| Nada contra a recolha nas páginas lidas: recolhidas | 57, na lista `SITES` do coletor sem `impedimento`. Mirandela autoriza a cópia gratuita para uso público sem fins lucrativos, com indicação da fonte |
| O conteúdo não pode ser integrado noutro site sem autorização expressa | Guimarães, Lagoa (Algarve), Murça, Sabrosa, Santo Tirso |
| Os termos proíbem copiar ou publicar sem autorização escrita | Bragança; Águeda autoriza num ponto e exige autorização noutro; Penedono só permite o uso pessoal e já não usa a Wiremaze |
| O `robots.txt` fecha o site aos agentes de IA | Figueira da Foz |
| Recusa os pedidos automáticos, ou verifica o navegador | Albergaria-a-Velha (HTTP 403), Baião (página de verificação), Lousada e Mafra (cortam a ligação) |
| O certificado do site não se consegue validar | Tabuaço, Torre de Moncorvo |
| Mudou para um endereço que a rede usada não permite | Esposende |
| Já não usa a Wiremaze, fica para a vez da nova plataforma | Arouca, Mêda, Melgaço |
| Sem página única de regulamentos | Maia |

Fora da Wiremaze: Lisboa tem barreira da Cloudflare (HTTP 403); o Porto não fecha os regulamentos e tem o Código Regulamentar num sítio próprio; Braga estava em manutenção a 23/12/2026; Sintra reencaminha para um endereço que a rede usada não permitia.

## Recolha

`leis-portugal collect camaras` (`src/leis_portugal/sources/camaras.py`), um pedido a cada 2 segundos por câmara, a 23/12/2026: **4.625 documentos em 57 câmaras**, 4.481 ficheiros diferentes, e 5 ligações mortas (4 em Leiria, 1 em Ponta Delgada). Em 818 não há texto que chegue para comparar, quase sempre por serem digitalizações, que precisam de OCR.

A página de regulamentos de algumas câmaras traz também formulários, tabelas, projetos, planos e relatórios (Carregal do Sal junta os regulamentos e os planos). Só 3.168 dos 4.625 têm título de regulamento, código, norma, postura, regimento ou tabela de taxas e não são projetos nem anexos.

## Quanto já está no acervo

Comparou-se o texto de cada documento com os textos do DR do mesmo município (Série II, emissor «Município de» ou «Câmara Municipal de»), por sequências de 6 palavras. «Já temos»: 60 % ou mais das sequências estão num só diploma nosso. «Em parte»: de 20 % a 60 %, em geral outra versão. Os dados do DR são os do `main` em 050e5cb33c.

| | Título de regulamento | Tudo o que está nas páginas |
|---|--:|--:|
| Documentos | 3.168 | 4.625 |
| Comparáveis | 2.780 | 3.807 |
| Já temos | 1.215 (44 %) | 1.367 (36 %) |
| Temos em parte | 243 (9 %) | 351 (9 %) |
| Não temos | 1.322 (48 %) | 2.089 (55 %) |
| … dos quais o PDF é a própria página do DR | 254 | 352 |
| … o texto menciona o DR | 325 | 453 |
| … sem sinal do DR | 743 | 1.284 |

Antes da recolha tinha-se medido uma amostra das 308 câmaras, 1 PDF ao acaso por câmara entre os que o Arquivo.pt guardou (130 tirados, 120 comparáveis): 38 % já temos, 13 % em parte, 50 % não temos.

Ressalvas:
- As 57 câmaras são da mesma plataforma e não foram tiradas à sorte.
- Os limiares não foram validados a sério: leram-se só os títulos de 8 pares «já temos», todos certos, e de 8 «em parte», dos quais pelo menos 2 eram diplomas diferentes.
- «Não temos» não quer dizer «só existe no site»: falta-nos a maior parte dos avisos da 2.ª Série, e há câmaras que publicaram os regulamentos por aviso. Em Mirandela e Vila do Conde quase nada do que está no site coincide com o que temos.
- Um documento no site pode estar revogado. O site nem sempre o diz.

## Dados pessoais

1.020 dos 4.625 documentos têm pelo menos um alerta automático de contacto ou identificador, muitos deles provavelmente dos próprios serviços (não se leram). Os textos recolhidos não estão no repositório. Nada se publica sem a limpeza comum e sem medir o que escapa.
