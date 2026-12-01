# A aplicação Leis de Portugal (Mac e Windows)

A página de perguntas (`rag/web.py` e `rag/pagina/`) numa janela própria, empacotada com o PyInstaller. Quem a usa não precisa do Terminal, do git nem do repositório:

1. **Passo a passo da primeira vez:**
   - boas-vindas, com o aviso de sigilo;
   - escolher a IA: Claude (o único modelo medido, Claude Opus 5.5), OpenAI ou Gemini;
   - criar a chave na conta dessa IA;
   - colar a chave. A aplicação testa-a sem gastar créditos e guarda-a no cofre do sistema (`rag/definicoes.py`, `rag/provedores.py`).
2. **Descarregar os dados:** o índice pronto (`rag/dados.py`), com barra de progresso e retoma, e os modelos de pesquisa da primeira vez. As atualizações fazem-se nas Definições.
3. **Perguntar e avaliar:** como o `./perguntar`, com as fontes, os avisos, a jurisprudência e "Está certo?".

**A pesquisa, desde a 0.1.2** (`rag.pesquisa.abrir`): o reranker lê também as perguntas de leigo de cada artigo, que vêm no índice, e dá a cada texto uma nota que não depende dos outros candidatos. Sem chave, a aplicação diz «não sei» quando a nota do melhor artigo fica abaixo de 3,5; com chave, o limiar é 1 e é a IA que lê os artigos e recusa. Num índice sem perguntas por artigo, o limiar sem chave é 3, como na 0.1.1. Os números estão no [`rag/README.md`](../rag/README.md), «Aplicação 0.1.2: o que se ligou».

Tudo fica na pasta da aplicação: `~/Library/Application Support/Leis de Portugal` no Mac e `%APPDATA%\Leis de Portugal` no Windows. Nas variáveis do sistema não se mexe.

## Construir

```bash
pip install -e '.[rag,app]'
```

```bash
python app/leis_portugal_app.py --verificar "Qual o prazo para pagar uma coima?"
```

```bash
pyinstaller app/leis-portugal.spec --noconfirm
```

O resultado fica em `dist/Leis de Portugal.app` no Mac (cerca de 210 MB com chip Apple, 231 MB em Intel) ou em `dist/Leis de Portugal/` no Windows. Os dados não vão dentro da aplicação. O ícone gera-se com `python app/icone.py`.

O workflow `.github/workflows/aplicacao.yml` constrói três versões:

| Runner | Para | Ficheiro |
|---|---|---|
| `macos-latest` (ARM) | Mac com chip Apple | `Leis-de-Portugal-mac.zip` |
| `macos-26-intel` | Mac com Intel | `Leis-de-Portugal-mac-intel.zip` |
| `windows-latest` | Windows 10 e 11 de 64 bits | `Leis-de-Portugal-windows.zip` |

- **Porquê um runner Intel:** o PyInstaller constrói para a arquitetura do Python que corre, por isso a versão Intel precisa de um runner Intel. A etiqueta `macos-26-intel` é a dos runners padrão para repositórios públicos na documentação do GitHub (30/11/2026). Também existe a `macos-15-intel`. Quando o GitHub deixar de ter runners Intel, este trabalho falha, e os outros dois continuam (`fail-fast: false`).
- **Dependências em Intel:**
  - o pip fica com o `onnxruntime` 1.23.2, a última versão com wheel para macOS x86_64, que o `fastembed` aceita;
  - o `cryptography` (pedido pelo `google-auth`) não tem wheel x86_64 desde a versão 49. Sem limite, o pip compilava-o com o OpenSSL do runner, e a aplicação levava um `libcrypto.3.dylib` que exige o macOS 26 e que também é carregado pelo `_ssl` do Python. Por isso, em Intel instala-se com `"cryptography<49"`: a 48.0.1 tem wheel `universal2` com o OpenSSL lá dentro.
- **macOS mínimo:** o passo «Confirmar o macOS mínimo» (`app/macos_minimo.py`) lê os cabeçalhos Mach-O de todos os ficheiros da `.app` e falha se algum exigir um macOS mais recente do que o 14 (Sonoma). Hoje, as duas versões para Mac exigem exatamente o 14.0, por causa do numpy (wheel `macosx_14_0`).
- **Arquitetura:** o passo «Arquitetura» escreve no registo a arquitetura do Python e as versões do `onnxruntime` e do `cryptography`.
- **Limite de tempo:** cada construção tem 40 minutos. Normalmente leva entre 3 e 10, e a Intel é a mais lenta. Na execução 46438458073 (30/11/2026), o trabalho Intel ficou mais de 30 minutos no passo «Instalar». Foi cancelado, e o GitHub não guardou o registo, por isso a causa não se sabe. Se voltar a acontecer, basta repetir esse trabalho.

Com uma etiqueta `app-v*`, o workflow põe os `.zip` numa Release, que é de onde o site os descarrega:

```bash
git tag app-v0.1.0 && git push origin app-v0.1.0
```

## Publicar os dados

O índice está no Hugging Face, em [`joaobarrosodev/leis-portugal-indice`](https://huggingface.co/datasets/joaobarrosodev/leis-portugal-indice) (`rag/dados.py`). Lá ficam:
- a versão completa;
- os **deltas** desde ela, com os diplomas novos, alterados e removidos, que são poucos MB numa semana normal;
- a versão completa anterior, para poder voltar atrás.

Uma aplicação atualizada descarrega só os deltas. Uma aplicação nova, ou parada há muito tempo, descarrega a versão completa.

Para publicar, depois de reconstruir o índice (`python -m rag.indice`) e com a sessão do Hugging Face iniciada (`hf auth login`):

```bash
python -m rag.dados publicar --versao 2026-11-20 --enviar
```

- **2.ª Série só pela referência (desde 16/11/2026):** o índice tem a tabela `so_referencia`, que a aplicação 0.1.0 não conhece (punha a 2.ª Série na pesquisa geral). O `publicar` só aceita este índice com `--com-so-referencia`, que o `scripts/publicar_indice.sh` já passa. A versão de 16/11 foi publicada assim porque ainda ninguém usava a aplicação; a próxima versão da aplicação (o código do main) já a conhece.
- **Delta ou versão completa:** se o delta passar de 30% da versão completa, publica-se uma completa nova (para forçar, usar `--completo`).
- **Ordem do envio:** os ficheiros vão primeiro e o `versao.json` depois, para nunca apontar para um ficheiro que ainda não lá está. Só no fim se apagam os ficheiros que já não fazem falta e se limpa o histórico (`super_squash_history`), para o espaço não crescer.
- **Privacidade:** o caminho local do export sai da cópia publicada, porque tinha o nome do utilizador da máquina.
- **Base do próximo delta:** fica em `dist/dados/publicado.sqlite`. Não a apagues.
- **Descrição do repositório:** é o `rag/dados_cartao.md`, com a licença (as condições de cada fonte oficial).

**Toda a semana, sozinho:** `scripts/publicar_indice.sh` faz o `git pull`, o export, o índice e a publicação. Para o agendar no Mac (domingo às 04:00, ou quando o Mac acordar), corre uma vez:

```bash
scripts/agendar_publicacao.sh
```

O registo fica em `rag/resultados/privado/publicacao.log`. Para deixar de agendar, usa `scripts/agendar_publicacao.sh --tirar`. Se a base local do delta faltar (por exemplo, noutro computador), o `publicar` reconstrói-a a partir do próprio Hugging Face.

Os deltas dão o mesmo índice que uma reconstrução de raiz. Isso é testado nos índices pequenos de `tests/test_dados.py` e no índice inteiro com `rag/navegador/equivalencia.py`.

## Site

O site está em `pages/` e é publicado pelo workflow `.github/workflows/site.yml` no GitHub Pages. É preciso ativar uma vez: Settings → Pages → Source: GitHub Actions.

- **`index.html`** é a página de descarga da aplicação. Os botões apontam para os ficheiros da última Release.
- **`dados/index.html`** apresenta os dados abertos, e **`mcp/index.html`** o servidor MCP. Existem para o site ser encontrado por quem procura essas duas coisas, e não só a aplicação.
- **`estilo.css` e `site.js`** são comuns às três páginas.
- **`sitemap.xml`** tem uma entrada por página. Uma página nova junta-se lá, e leva o seu `<title>`, a sua descrição e o seu `rel="canonical"`.
- **`fontes/`** tem as duas fontes do site (Newsreader e IBM Plex Mono, subconjunto latino) e as licenças. O site não carrega nada de terceiros: quem o visita não é comunicado a mais ninguém.
- **Contagens do acervo** (página inicial e `dados/`): vêm do [`reports/COBERTURA.md`](../reports/COBERTURA.md) e levam o atributo `data-conta`. A página dos dados diz a data das contagens no cabeçalho.
- **[`tests/test_site.py`](../tests/test_site.py)** confere essas contagens, as da imagem de partilha e as do `COMUNICACAO.md` com o relatório. Falha quando um número passa do real ou fica mais de 2 % para trás. Confere também o título, a descrição, o canonical e o sitemap de cada página, e que nada vem de fora.
- **A tabela «Quanto acerta»** diz a data em que foi medida. Ao medir outra vez as respostas, mudam-se os valores e a data.
- **Dados estruturados:** cada página tem um bloco `application/ld+json` (a aplicação, o conjunto de dados, o código do servidor). Não levam o número da versão, para não haver mais um sítio a atualizar em cada lançamento.
- **Ícone:** as páginas usam `pages/icone-pequeno.png` (144 px, 11 kB), que o `python app/icone.py` gera a partir do ícone da aplicação (1024 px, 72 kB).
- **Acessibilidade (auditoria de 30/11/2026, à mão, nas três páginas):** nenhum texto abaixo do contraste 4,5:1 nos dois temas (n = 353 elementos de texto, a 375 px), e nenhuma página a transbordar a 375 nem a 320 px. Corrigido: as tabelas têm nome e `scope`, os blocos que rolam na horizontal (`<pre>`, `.rolar`) recebem o foco do teclado, a navegação do rodapé tem nome e as ligações dela passaram de 23 para 32 px de altura. O `tests/test_site.py` não deixa voltar atrás. Não foi testado com um leitor de ecrã.
- **Peso de uma primeira visita à página inicial:** cerca de 315 kB, dos quais 273 kB são as duas fontes Newsreader (direita e itálica, variáveis). Reduzi-las pede fixar o eixo do tamanho ótico, o que muda o desenho dos títulos; não foi feito.
- **Vigia:** o workflow `vigia-site.yml` corre o `scripts/vigia_site.sh` todos os dias. Falha se uma página do sitemap não responder ou se um botão de descarga não chegar ao ficheiro.
- **Motores de pesquisa:** o site não tem `robots.txt` porque, num endereço `github.io/leis-portugal`, só conta o da raiz do domínio. O sitemap entrega-se à mão no Google Search Console e no Bing Webmaster Tools.

## Lançar uma versão nova

1. Subir a versão em `app/leis-portugal.spec` (`CFBundleShortVersionString`) e no site (`pages/index.html`, no cabeçalho e no rodapé).
2. Pôr a etiqueta e enviá-la: `git tag -a app-v0.1.2 -m "…" && git push origin app-v0.1.2`.
3. O workflow constrói as três versões e publica a Release, marcada como «última»; o site descarrega sempre a última (`releases/latest/download/…`).
   - A Release dos dados (`exportacao.yml`) cria-se com `--latest=false`. Se outra Release ficar como «última», os botões do site dão 404, como aconteceu de 27/11 a 30/11/2026. Repõe-se com `gh release edit app-vX.Y.Z --latest`.
4. Confirmar os tamanhos dos `.zip` e, se mudaram, acertá-los na caixa de descarga do site. Na execução manual 46446004790 (30/11/2026, código da 0.1.1), os `.zip` tinham: Mac com chip Apple 81 MB (81 266 625 bytes), Mac com Intel 90 MB (89 876 772 bytes) e Windows 87 MB (86 735 325 bytes).

Não se repõe uma etiqueta já publicada: o GitHub passa a Release a rascunho. O workflow volta a publicá-la (`gh release edit --draft=false`), mas é melhor usar sempre uma etiqueta nova.

## O que falta

- **Assinatura:** a aplicação não é assinada. O macOS (Gatekeeper) e o Windows (SmartScreen) avisam da primeira vez, e o site e o `COMO-USAR.md` explicam como passar esse aviso. Para assinar é preciso uma conta Apple Developer (99 USD por ano, com notarização) e um certificado de assinatura de código para Windows.
- **Mac com Intel no site:** o workflow constrói a versão Intel desde 30/11/2026, mas ela só fica numa Release na próxima etiqueta (0.1.2). Até lá, o site e o `COMO-USAR.md` não lhe fazem referência: um botão para um ficheiro que ainda não está na Release daria 404, e o `vigia-site.yml` falhava. Depois de a 0.1.2 sair, é preciso:
  - pôr o botão no site para `releases/latest/download/Leis-de-Portugal-mac-intel.zip`;
  - pôr o macOS 14 nos requisitos do site e do `COMO-USAR.md`, para as duas versões para Mac.
- **Testado:**
  - a versão 0.1.0 para Mac, descarregada da Release: arranca, leva a janela, o cofre, as três IAs, o reranker e a página, e responde a uma pergunta com o índice verdadeiro;
  - a construção para Windows, incluindo o passo `--verificar` (as importações);
  - a construção para Mac com Intel (execução manual 46446004790, de 30/11/2026, sem etiqueta): o `--verificar` passa em x86_64, os 114 ficheiros Mach-O da `.app` são todos x86_64, e nenhum exige um macOS mais recente do que o 14.0;
  - a página da aplicação, percorrida com respostas simuladas (passo a passo, "não sei", resposta com fonte);
  - os pedidos da página (`tests/test_web.py`) e a descarga dos dados a partir do Hugging Face;
  - o código da 0.1.2 (01/12/2026), fora do pacote: o `--verificar` sobre o índice descarregado do Hugging Face (versão `2026-11-27`), sem chaves, responde com o art. 88.º do Decreto-Lei n.º 433/82. A pesquisa da 0.1.2 foi medida sobre esse índice (`rag/README.md`, «Aplicação 0.1.2: o que se ligou»). A aplicação 0.1.2 empacotada ainda não foi construída nem aberta: só o é com a etiqueta.
- **Não testado:**
  - a versão Intel num Mac com Intel: ninguém a abriu nem a correu. O macOS 14 como mínimo foi lido nos cabeçalhos, e não confirmado numa máquina com o macOS 14;
  - abrir a janela de facto (pywebview), no Mac e no Windows;
  - o `.exe` a correr num Windows;
  - as chamadas reais às três IAs, que precisam de chaves.
