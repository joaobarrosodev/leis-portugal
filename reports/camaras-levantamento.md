# Regulamentos nos sites das câmaras: levantamento (23/12/2026)

O que as câmaras municipais publicam nos seus sites e o acervo ainda não tem. Os textos recolhidos na experiência não estão no repositório.

## Endereços e plataformas

Endereço das 308 câmaras em [`camaras-sites.jsonl`](camaras-sites.jsonl). Foram vistos pela API de pesquisa do Arquivo.pt, em páginas arquivadas desde 2016, e a plataforma deduz-se da forma dos endereços. Nas dez câmaras Wiremaze abertas diretamente a plataforma confirmou-se; nas outras confirma-se quando se abrir cada site.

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

Tentou-se abrir diretamente os sites de 14 câmaras. Em cada um dos dez da Wiremaze leram-se o `robots.txt` e uma página de condições, privacidade ou ficha técnica, e não o site inteiro.

| Câmara | Resultado |
|---|---|
| Caminha, Leiria, Maia, Montalegre, Odivelas, Palmela, Ponta Delgada, Vinhais | `robots.txt` sem proibições; nada contra a recolha na página lida |
| Águeda | `robots.txt` sem proibições. As condições autorizam a reprodução com indicação da fonte, mas noutro ponto exigem autorização escrita: não se recolhe sem perguntar |
| Guimarães | `robots.txt` sem proibições. O conteúdo não pode ser integrado noutro site sem autorização expressa: não se recolhe sem autorização |
| Lisboa | Barreira anti-robôs da Cloudflare (HTTP 403): não se recolhe |
| Porto | `robots.txt` não fecha os regulamentos; tem o Código Regulamentar num sítio próprio |
| Braga | Site em manutenção a 23/12/2026 |
| Sintra | Não se abriu: reencaminha para um endereço que a rede usada não permitia |

## Experiência do coletor

`leis-portugal collect camaras` (`src/leis_portugal/sources/camaras.py`), um pedido a cada 2 segundos por câmara, em Caminha, Montalegre, Palmela e Vinhais: 262 documentos, 0 falhas, 209 com texto suficiente para comparar. Os outros 53 são PDF sem texto extraível, à partida digitalizações, que precisam de OCR.

No mesmo dia recolheram-se também Leiria (122 documentos, 4 ligações mortas no site), Odivelas (87) e Ponta Delgada (136, 1 falha): 607 documentos em sete câmaras. A comparação abaixo é só das quatro primeiras. A Maia não tem uma página única de regulamentos, e fica por recolher.

## Quanto já está no acervo

Comparou-se o texto de cada documento com os textos do DR do mesmo município (Série II, emissor «Município de» ou «Câmara Municipal de»), por sequências de 6 palavras. «Já temos»: 60 % ou mais das sequências estão num só diploma nosso. «Em parte»: de 20 % a 60 %, em geral outra versão. Os limiares não foram validados por leitura. Os dados do DR são os do `main` em 575dfba744, antes da entrada dos 432 diplomas soltos de 23/12.

| | 4 câmaras, tudo o que está na lista | Amostra: 1 PDF por câmara |
|---|--:|--:|
| Comparáveis | 209 | 120 |
| Já temos | 75 (36 %) | 45 (38 %) |
| Temos em parte | 14 (7 %) | 15 (13 %) |
| Não temos | 120 (57 %) | 60 (50 %) |
| … dos quais o PDF é a própria página do DR | 6 | 13 |
| … o texto menciona o DR | 32 | 19 |
| … sem sinal do DR | 82 | 28 |

Ressalvas:
- As 4 câmaras são da mesma plataforma e não foram tiradas à sorte. A lista inclui formulários, projetos e relatórios.
- A amostra são 130 PDF tirados ao acaso, um por câmara, entre os que o Arquivo.pt guardou e cujo nome ou título fala de regulamentos, posturas ou taxas. Dez não abriram. O PDF pode já não estar no site.
- «Não temos» não quer dizer «só existe no site»: o acervo tem 14 % da 2.ª Série do DR, e parte do que falta pode vir de lá.
- Um documento no site pode estar revogado. O site nem sempre o diz.

## Dados pessoais

67 dos 262 documentos têm pelo menos um alerta automático de contacto ou identificador, muitos deles provavelmente dos próprios serviços (não se leram). Nada se publica sem a limpeza comum e sem medir o que escapa.
