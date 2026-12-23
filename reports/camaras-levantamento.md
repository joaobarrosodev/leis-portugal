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
| Nada contra a recolha nas páginas lidas: recolhidas | 58, na lista `SITES` do coletor sem `impedimento`. Mirandela autoriza a cópia gratuita para uso público sem fins lucrativos, com indicação da fonte |
| O conteúdo não pode ser integrado noutro site sem autorização expressa | Guimarães, Lagoa (Algarve), Murça, Sabrosa, Santo Tirso |
| Os termos proíbem copiar ou publicar sem autorização escrita | Bragança; Águeda autoriza num ponto e exige autorização noutro; Penedono só permite o uso pessoal e já não usa a Wiremaze |
| O `robots.txt` fecha o site aos agentes de IA | Figueira da Foz |
| Recusa os pedidos automáticos, ou verifica o navegador | Albergaria-a-Velha (HTTP 403), Baião (página de verificação), Lousada e Mafra (cortam a ligação) |
| O certificado do site não se consegue validar | Tabuaço, Torre de Moncorvo |
| Já não usa a Wiremaze, fica para a vez da nova plataforma | Arouca, Mêda, Melgaço |
| Sem página única de regulamentos | Maia |

Fora da Wiremaze: Lisboa tem barreira da Cloudflare (HTTP 403); o Porto não fecha os regulamentos e tem o Código Regulamentar num sítio próprio; Braga estava em manutenção a 23/12/2026; Sintra reencaminha para um endereço que a rede usada não permitia.

## Recolha

`leis-portugal collect camaras` (`src/leis_portugal/sources/camaras.py`), um pedido a cada 2 segundos por câmara, a 23/12/2026: **4.678 documentos em 58 câmaras**, 4.534 ficheiros diferentes, e 5 ligações mortas (4 em Leiria, 1 em Ponta Delgada). Em 824 não há texto que chegue para comparar, quase sempre por serem digitalizações, que precisam de OCR.

A página de regulamentos de algumas câmaras traz também formulários, tabelas, projetos, planos e relatórios (Carregal do Sal junta os regulamentos e os planos). Só 3.217 dos 4.678 têm título de regulamento, código, norma, postura, regimento ou tabela de taxas e não são projetos nem anexos.

## Quanto já está no acervo

Comparou-se o texto de cada documento com os textos do DR do mesmo município (Série II, emissor «Município de» ou «Câmara Municipal de»), por sequências de 6 palavras. «Já temos»: 60 % ou mais das sequências estão num só diploma nosso. «Em parte»: de 20 % a 60 %, em geral outra versão. Os dados do DR são os do `main` em 050e5cb33c.

| | Título de regulamento | Tudo o que está nas páginas |
|---|--:|--:|
| Documentos | 3.217 | 4.678 |
| Comparáveis | 2.825 | 3.854 |
| Já temos | 1.247 (44 %) | 1.400 (36 %) |
| Temos em parte | 244 (9 %) | 352 (9 %) |
| Não temos | 1.334 (47 %) | 2.102 (55 %) |
| … dos quais o PDF é a própria página do DR | 255 | 353 |
| … o texto menciona o DR | 331 | 460 |
| … sem sinal do DR | 748 | 1.289 |

Antes da recolha tinha-se medido uma amostra das 308 câmaras, 1 PDF ao acaso por câmara entre os que o Arquivo.pt guardou (130 tirados, 120 comparáveis): 38 % já temos, 13 % em parte, 50 % não temos.

Ressalvas:
- As 58 câmaras são da mesma plataforma e não foram tiradas à sorte.
- Os limiares não foram validados a sério: leram-se só os títulos de 8 pares «já temos», todos certos, e de 8 «em parte», dos quais pelo menos 2 eram diplomas diferentes.
- «Não temos» não quer dizer «só existe no site»: falta-nos a maior parte dos avisos da 2.ª Série, e há câmaras que publicaram os regulamentos por aviso. Em Mirandela e Vila do Conde quase nada do que está no site coincide com o que temos.
- Um documento no site pode estar revogado. O site nem sempre o diz.

## Digitalizações e dados pessoais

A 23/12/2026 passaram-se a texto as digitalizações e cortaram-se os dados de particulares nos 4.678 documentos. Estão em `data/municipios/` desde esse dia, com o sim do João, os 3.700 limpos e 820 dos retidos, já corrigidos; os restantes não estão no repositório.

**Digitalizações.** Dos 815 documentos com menos de 86 palavras, leram-se 756 por OCR (Tesseract, português; 8.042 páginas) e 49 eram ficheiros Office. Ficaram 10 por ler: 5 PDF estragados na origem e 5 desenhos, vídeos ou arquivos. Releram-se também 150 em que o PDF trazia o texto estragado. A medida da qualidade é só a parte das palavras que também aparecem noutras câmaras: mediana de 93 % (n = 701). Não se comparou o OCR com o original, e os números podem ter erros.

**Corte.** Usaram-se as regras da 2.ª Série (`services/atos_com_pessoas.py`), com três acrescentos: juntar as linhas partidas do PDF, não cortar terras nem contactos de serviços que se provem públicos, e assinalar no fim tudo o que tenha maiúscula e não se prove público. Ficam os nomes de presidentes, vereadores e dirigentes que assinam, e os das ruas e dos equipamentos.

| Grupo | Documentos |
|---|--:|
| Limpos, sem nada para cortar | 1.885 |
| Limpos, com cortes | 1.815 |
| Retidos: cinco ou mais pessoas ou identificadores cortados | 618 |
| Retidos: mal lidos | 200 |
| Retidos: atos sobre pessoas (candidaturas, medalhas, participações) | 79 |
| Sem texto útil (plantas, formulários em branco) | 81 |

A tabela é a da primeira passagem.

**Os 3.700, antes de publicar.** Passou-se uma regra mais dura, que cortou ainda dois trabalhadores que a primeira tinha deixado (um deles em 28 documentos). Voltaram a listar-se todos os nomes completos com um nome próprio conhecido e sem cargo público à vista (133, em 158 documentos) e leram-se um a um: eram lugares, instituições e titulares de cargos. Há 83 documentos que repetem um ficheiro já presente com outro endereço.

**Os 897 retidos, corrigidos no mesmo dia.** Muitos eram páginas inteiras do DR, com avisos de pessoal de outras entidades ao lado do regulamento. Recortou-se só o que é da própria câmara, releram-se as páginas com texto estragado e voltou a cortar-se tudo a partir dos originais.

| Resultado | Documentos |
|---|--:|
| Corrigidos e publicados | 791 |
| Relidos ou cortados à parte, e publicados depois | 29 |
| Retidos: reclamações de munícipes (2) e registos de interesses de eleitos (2) | 4 |
| Sem texto útil (sobretudo plantas) | 73 |

Nos 791, leram-se os nomes completos sem cargo público à vista e os apelidos isolados que as regras assinalaram. Eram lugares, autores citados, figuras históricas e titulares de cargos, salvo restos de duas assinaturas mal lidas, que se cortaram. Em 30 excertos tirados à sorte não apareceu nenhum nome de particular.

Uma procura seguinte, só em endereços de email, achou nomes de funcionários que as regras não viam porque o OCR leu mal o `@`: em 7 documentos já publicados, corrigidos no mesmo dia, e nalguns dos 791, corrigidos antes de publicar. Achou-se também um particular num quadro de lotes já publicado.

Antes de publicar os últimos 29, apareceu o nome de um trabalhador num aviso de outra câmara, com um nome próprio raro que as listas não tinham. Recortaram-se dois documentos para ficar só o regulamento da própria câmara. Procuraram-se depois, nos 4.520, nomes completos pelo apelido (cerca de 180 apelidos comuns) e leram-se os que sobraram dos filtros, perto de 220: eram lugares, figuras públicas e titulares de cargos, mais uma técnica que assinava um aviso já publicado, cujo nome se cortou.

Nos que estavam mal lidos, releu-se cada página de quatro formas e ficou a melhor. As páginas em que menos de 65 % das palavras são conhecidas não se publicam: levam uma nota a remeter para o original. Tirou-se por inteiro o que só identificava pessoas, como um quadro de trabalhadores e um organograma com nomes.

Ressalvas:
- Isto não prova que a taxa seja zero. A lista só vê nomes próprios conhecidos: um nome raro, um apelido sozinho ou um nome mal lido pelo OCR pode ter ficado, e os apelidos isolados só se procuraram por regras.
- Ficaram alguns nomes próprios sozinhos.
- Em alguns dos 791 ainda há bocados de atos de outras entidades, já sem os nomes, quando o recorte não era seguro.
- Corta-se a mais: algumas terras, plantas e programas com nome de pessoa saíram como `[nome]`. Não se mediu quanto.
