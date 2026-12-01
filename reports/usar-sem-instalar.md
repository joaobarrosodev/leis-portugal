# Usar o leis-portugal sem instalar: estudo, medições e protótipo (1/12/2026)

**Estado: preparado, não ligado.** O João decidiu a 1/12 que o uso sem instalar fica pronto mas desligado:
- nenhum serviço corre fora desta máquina;
- não há contas, chaves nem domínio;
- nada no site, no README ou na aplicação o anuncia.

O código está no repositório com o interruptor desligado por omissão. Ligá-lo é uma decisão do João, com os passos na secção 6 e no [`PENDENTE.md`](../PENDENTE.md).

## A pergunta

Hoje, para usar o leis-portugal, instala-se a aplicação (Mac e Windows) ou o servidor MCP local, e descarregam-se ~2 GB do índice do Hugging Face. Há quem sirva legislação portuguesa sem instalação: um servidor MCP alojado, uma API REST sem chave e pesquisa no site. O estudo responde a três perguntas:
1. Quanto custa servir o mesmo sem instalação, e onde?
2. Como fica o princípio de que o produto não custa nada ao projeto, porque o cliente usa o seu próprio LLM?
3. O que se pode ter no site sem servidor nenhum?

## Resumo

- **Pesquisa de diplomas no site, sem servidor:** é viável no browser, por número e título, e com o sumário também por tema.
  - A consulta não sai do browser, e não há custo nem servidor.
  - O catálogo dos 461.265 diplomas tem 10,5 MB comprimido sem o sumário e 45,4 MB com ele. No browser, cada consulta leva 45 ms ou 169 ms.
  - Não procura no texto dos artigos: a prova de conceito de 12/11 mostrou que o índice inteiro não serve no browser (`rag/README.md`).
  - Com o sumário, os resultados vêm por data e não por relevância. Isto ainda não está bom.
- **Servidor MCP remoto e API:** o protótipo está pronto (`mcp/servidor_http.py`), sem dependências novas.
  - Sem o reranker, é barato: 86 MB de memória e 1,3 s de CPU por pergunta. Mas a pesquisa é pior: nas reais, o artigo certo vem nos 5 primeiros em 59 % das perguntas, contra 78 % com o reranker.
  - Com o reranker, é caro em CPU: ~57–62 s de CPU por pergunta e 1,4–1,5 GB de memória. Num alojamento de 2 vCPU, dá meio minuto ou mais por pergunta.
  - Não há opção grátis sem riscos. Recomenda-se um preço fixo, onde o abuso dá «ocupado» (503) e não fatura.
- **Princípio 6** («o projeto não recebe nem guarda as perguntas das pessoas»): um servidor remoto **recebe** as consultas de pesquisa.
  - Não recebe a conversa: o LLM continua a ser o do cliente.
  - O protótipo não regista as consultas.
  - Mesmo assim, é uma mudança ao princípio, e é o João que a decide. A pesquisa no site não mexe nele.

## 1. O que a pesquisa precisa para correr (medido)

Medido com [`mcp/medir_servico.py`](../mcp/medir_servico.py) sobre o índice publicado de 27/11/2026: 6.420.451.328 bytes descomprimidos, 2.022.091.934 bytes comprimidos na versão completa e mais 236 MB de deltas.
- **Perguntas:** de `avaliacao/perguntas.jsonl`, tiradas ao acaso com a semente 20261201, cada uma com a sua data de referência. A primeira conta à parte.
- **Máquina:** Apple M1 Max (10 núcleos, 32 GB).

| Configuração | n | Memória do processo (pico) | Tempo por pergunta (mediana / p90) | CPU por pergunta (mediana) |
|---|--:|--:|--:|--:|
| BM25 sem reranker (`RAG_RERANKER=0`) | 39 | 85–86 MB | 3,1–3,5 s / 4,8–8,3 s | 1,3 s |
| Reranker como o servidor MCP de hoje (lotes de 16), 2 fios | 7 | 1.397 MB | 110 s / 120 s | 57 s |
| Reranker como a aplicação 0.1.2 (notas estáveis, lê as perguntas por artigo), 2 fios | 7 | 1.498 MB | 155 s / 158 s | 62 s |

- **Primeira pergunta:** 38–41 s sem o reranker, e 132 a 211 s com ele. É a lista dos códigos e o disco frio. O servidor HTTP faz este trabalho ao arrancar, antes de aceitar pedidos.
- **Arranque:** abrir o índice leva 1,5 s, e 7,5 a 12 s com o reranker.

**Ressalvas:**
- **A máquina estava muito carregada.** Outras três sessões do projeto corriam ao mesmo tempo, e a carga média (`uptime`) esteve entre 105 e 250 durante as medições, numa máquina de 10 núcleos. Por isso:
  - os tempos de relógio do reranker (110 a 155 s) não dizem quanto demora com a máquina livre;
  - o tempo de CPU é a melhor medida do trabalho, mas também pode estar inflacionado, porque os fios do ONNX Runtime esperam a girar quando não têm núcleo.
  - O `rag/README.md` mediu antes 7 a 8 s por pergunta com o reranker e o CPU livre, em todos os núcleos. Isto bate com ~60 s de CPU repartidos por ~8 núcleos.
- **Para o reranker, o n é pequeno (7)**, porque com esta carga cada pergunta levava minutos. Os números servem para a ordem de grandeza, não para comparar as duas variantes.
- **O tempo é mais do que a CPU** também sem o reranker: a pesquisa lê o índice do disco. O índice pode estar quente na cache do sistema, por causa de outras sessões. Com o disco frio não se mediu; a prova de 12/11 deu ~150 MB lidos por pergunta.
- **Um núcleo do M1 Max é mais rápido do que um vCPU partilhado de um alojamento barato.** Num alojamento, conta-se com tempos maiores do que os daqui.
- **Memória:** é o pico do processo. A cache do disco do sistema é à parte. Para o índice não ir sempre ao disco, a máquina precisa de memória livre para a parte do índice que as pesquisas leem. Com 4 GB a cache fica com uma parte; com 12 a 16 GB fica com quase tudo.
- **O modelo do reranker** carrega da cache local. Sem acesso ao Hugging Face, é preciso `HF_HUB_OFFLINE=1`, ou o fastembed fica à espera da rede (aconteceu aqui, no sandbox).

**O que se perde sem o reranker** (`rag/README.md`, «Pesquisa: o artigo certo nos k primeiros»; medido num índice anterior, 543 perguntas com fonte):

| | 1.º | 5 primeiros | 10 primeiros | Reais nos 5 primeiros (n=136) |
|---|--:|--:|--:|--:|
| BM25 | 66 % | 87 % | 92 % | 59 % |
| BM25 + reranker | 84 % | 94 % | 95 % | 78 % |

O servidor MCP manda 8 artigos ao LLM do cliente, por isso conta sobretudo o «nos 5 e nos 10 primeiros». As perguntas reais são as que mais perdem. A configuração exata do servidor remoto sem o reranker não se mediu nas 1.298 perguntas.

## 2. Onde alojar (limites oficiais lidos a 1/12/2026)

O pormenor, com o URL oficial de cada número, está no anexo [`usar-sem-instalar-alojamentos.md`](usar-sem-instalar-alojamentos.md). Os preços mudam: confirma-se na página antes de decidir.

| Opção | Custo por mês | Cabe o índice em disco local? | Com o reranker (~60 s de CPU por pergunta) | Adormece? | Riscos |
|---|--:|---|---|---|---|
| **Oracle Always Free** (A1: 2 OCPU, 12 GB, 200 GB) | 0 | Sim | Lento: meio minuto ou mais por pergunta (cálculo) | Não | Pede cartão e telemóvel. A Oracle pode recuperar a instância se, em 7 dias, a CPU (P95), a rede e a memória ficarem abaixo de 20 %, e um servidor com pouco uso fica abaixo. Pode faltar capacidade na região |
| **Hetzner CX23** (2 vCPU, 4 GB, 40 GB NVMe) | 5,99 € + IVA | Sim | Lento, como acima; os 4 GB chegam para o processo, mas a cache do disco fica pequena | Não | A página mostrava «indisponível» a 1/12; está por confirmar. Exige um domínio e o HTTPS (Caddy) |
| **Hugging Face Spaces**, PRO + CPU basic (2 vCPU, 16 GB, 50 GB) | 9 USD | Só em disco efémero: descarrega 2 GB a cada reinício | Lento, como acima | Ao fim de 48 h sem pedidos | Desde 2026, um Space Docker exige o PRO. O arranque a frio leva minutos (descarga, descompressão e aquecimento). O URL fica em `*.hf.space`, sem domínio |
| **Hugging Face Spaces**, PRO + CPU Upgrade (8 vCPU, 32 GB) | ~31 USD | Idem | Perto dos 7 a 8 s do `rag/README.md`, se os vCPU forem comparáveis (por medir) | Configurável | Idem, e o custo é ~3× |
| **Fly.io** (shared, 2 GB + volume de 10 GB) | ~14 USD; ~26 USD com 4 GB | Sim (NVMe) | Lento | Opcional | Pagamento por uso: o abuso pode gerar fatura (saída a 0,02 USD/GB) |
| **Render** (1 CPU, 2 GB, disco de 10 GB) | ~27,50 USD | Sim (pago) | Lento, e 2 GB fica no limite | Não | O grátis (512 MB, sem disco) não serve |
| **Google Cloud Run** | Quota grátis, depois por uso | Só em disco efémero, a cada arranque a frio | Sim, com até 8 vCPU | Escala até zero | Arranques a frio de minutos; sem teto de instâncias, o abuso dá fatura |
| **Cloudflare Workers + D1** | 5 USD + linhas lidas (por medir) | Só no pago (até 10 GB), com o FTS5 reconstruído | Não (128 MB por Worker; o Workers AI só tem o reranker *base*, não medido) | Não | Obriga a reescrever a pesquisa em JavaScript. No grátis, são 50 consultas por pedido, e uma pesquisa faz centenas |

**Custo a partir de quantos pedidos.** Nas opções de preço fixo (Oracle, Hetzner, HF), o custo não cresce com os pedidos. O que cresce é a espera:
- O servidor corre uma pesquisa de cada vez, porque o reranker usa os fios todos e o SQLite é partilhado.
- **Sem o reranker, medido pelo HTTP:** 11,6 perguntas por minuto com 1 cliente e 10,6 com 4 clientes. A máquina estava com carga ~200. Pelo tempo de CPU (1,3 s), um núcleo livre dá ~45 por minuto (cálculo).
- **Com o reranker, num alojamento de 2 vCPU:** ~2 por minuto, contando ~60 s de CPU por pergunta repartidos por 2 vCPU (cálculo, não medido no alojamento).
- Acima disso, os pedidos esperam na fila (8 por omissão) e depois recebem 503 «ocupado». Não há fatura.

Nas opções por uso (Fly, Cloud Run, D1), cada pesquisa custa e o abuso paga-se.

## 3. Pesquisa de diplomas no site, só no browser (protótipo em `rag/navegador/catalogo/`)

- **`construir.py`:** escreve uma linha por diploma: id, título, número oficial, data, tipo, estado, ligação oficial e, com `--export`, o sumário. Junta uma chave já normalizada, para o browser não ter de a calcular.
- **`procurar.mjs`:** procura no browser.
  - Cada palavra tem de começar uma palavra da chave, e um número («7/2009») tem de aparecer inteiro.
  - Primeiro vêm os que têm as palavras todas no título ou no número. Depois, os em vigor e os mais recentes.
- **`index.html`:** a página de teste, com `noindex`, que não está ligada a partir do site.

**Medido no browser da aplicação Claude (Chromium)**, com os ficheiros servidos da própria máquina, por isso sem o tempo de rede. São 100 diplomas portugueses ao acaso (semente fixa), procurados pelo título até ao número («Lei n.º 7/2009»):

| Variante | Comprimido | Descomprimido | Descomprimir | Preparar | Por consulta (mediana / p90) | Diploma nos 10 primeiros |
|---|--:|--:|--:|--:|--:|--:|
| Título e número | 10,5 MB | 87 MB | 210 ms | 277 ms | 45 ms / 46 ms | 100/100 |
| Com o sumário | 45,4 MB | 232 MB | 720 ms | 387 ms | 169 ms / 178 ms | 100/100 |

- **Rede:** a descarga leva o que a ligação der. A 50 Mbit/s, seriam ~1,7 s e ~7,3 s (cálculo). Depois, o browser guarda o ficheiro em cache.
- **No Node** ([`medir.mjs`](../rag/navegador/catalogo/medir.mjs), 300 consultas por número e 300 por palavras) deu o mesmo, com tempos 2 a 4 vezes maiores, com a máquina com carga ~200. O diploma veio nos 10 primeiros em 300/300 sem o sumário e em 297/300 com ele, antes de os títulos passarem à frente dos sumários.
- **Sem o sumário, não encontra por tema.** «Arrendamento urbano», «código do trabalho» e «lei da nacionalidade» dão 0: os títulos portugueses são só «Lei n.º 6/2006, de 27 de fevereiro».
- **Com o sumário, encontra por tema, mas a ordem não é por relevância.** Em «código do trabalho» (224 diplomas), o primeiro é uma lei de 2025 que altera o código, e não a Lei n.º 7/2009. Precisa de uma ordem por relevância, ou dos nomes dos códigos (`rag.referencias.CODIGOS`) como sinónimos. Não se fez.

**Ressalvas:**
- **Não são perguntas de pessoas.** As consultas «por número» são fáceis, tiradas do próprio catálogo, e a qualidade com consultas reais não se mediu.
- **Não se mediu num telemóvel.** Com o sumário, os 232 MB descomprimidos devem pesar num telemóvel.
- **Para o publicar,** o catálogo tem de ir para o GitHub Pages, gerado pela atualização diária ou à mão. Cabe nos limites: 1 GB por site e 100 MB por ficheiro.

## 4. O protótipo do servidor MCP por HTTP (`mcp/servidor_http.py`)

**O que serve:**
- **`POST /mcp`:** o transporte Streamable HTTP do MCP (2025-06-18), sem sessões nem SSE. As ferramentas e as instruções (informação jurídica, não consulta) são as do servidor local, reutilizadas sem cópia.
- **`/api/pesquisar`, `/api/artigo`, `/api/diploma`, `/api/relacoes`, `/api/prazo`:** as mesmas ferramentas numa API REST de leitura, sem chave e com CORS aberto. O `POST` é preferível ao `GET`, para a pergunta não ficar nos registos de intermediários.
- **`GET /saude`:** o estado.

**Proteções:**
- um limite por IP: 30 pedidos por minuto, com uma rajada de 10;
- uma pesquisa de cada vez, com uma fila de 8 e 503 quando enche;
- no máximo 32 KB por pedido e 1000 caracteres por pergunta;
- a validação do `Origin` no `/mcp`, que o MCP exige contra o DNS rebinding;
- o IP do `X-Forwarded-For` só é usado com `--atras-de-proxy`;
- um erro de uma ferramenta dá 500, sem a pergunta na resposta nem no registo.

**Privacidade:** os registos levam o método, o caminho sem a query, o estado e o tempo, e nunca a pergunta. Há testes que o confirmam.

**O interruptor:** por omissão, o servidor escuta só em 127.0.0.1. Para escutar noutro endereço, é preciso `LEIS_PORTUGAL_HTTP_PUBLICO=1`; sem isso, recusa-se a arrancar.

**Testes:**
- `tests/test_servidor_http.py`: 11 testes, sem o índice.
  - Cobrem o protocolo, os pedidos inválidos, a origem, o limite por IP, a fila cheia, a API, o erro interno, o interruptor e os registos sem a pergunta.
  - O de ponta a ponta pelo socket é saltado dentro do sandbox, que não deixa escutar em portas locais. Fora dele, passa.
- `tests/test_catalogo_navegador.py`: 4 testes. Incluem a normalização igual em Python e em JavaScript, e os testes do `procurar.mjs` no Node.

**Medido pelo HTTP,** com o servidor em 127.0.0.1 e sem o reranker (`RAG_RERANKER=0`), com 40 perguntas de cada vez e a máquina com carga ~200:

| Clientes ao mesmo tempo | Tempo por pergunta (mediana / p90 / máximo) | Perguntas por minuto |
|--:|--:|--:|
| 1 | 4,5 s / 7,8 s / 10,2 s | 11,6 |
| 4 | 21,5 s / 29,4 s / 36,7 s | 10,6 |

- **Arranque:** o servidor fica pronto em 29 s, com o aquecimento, e usa 91 MB. A primeira pergunta depois disso leva 3,8 s, em vez dos ~40 s sem aquecimento.
- **Com 4 clientes,** a capacidade fica igual e o tempo de cada um cresce, porque a fila serializa. É o esperado: a fila protege a máquina.
- **O servidor com o reranker não se mediu pelo HTTP.** Com esta carga, 40 perguntas levariam mais de uma hora, e a secção 1 já dá o custo por pergunta.

**Diferença por resolver:** o servidor MCP local usa o reranker em lotes de 16 e sem as perguntas por artigo. A aplicação 0.1.2 usa notas estáveis e lê as perguntas (`rag.pesquisa.abrir`), e é essa a configuração com a qualidade medida. O servidor HTTP herda a do servidor local. Alinhar os dois é um passo à parte.

## 5. Recomendação

1. **Pesquisa de diplomas no site:** a primeira a ligar, quando o João quiser. Não custa nada e não recebe perguntas.
   - Começar pela variante do título e do número (10,5 MB): é rápida e certa para quem procura um diploma pelo número.
   - A variante com o sumário (45 MB) só depois de ter uma ordem por relevância e de se medir num telemóvel.
2. **Servidor MCP remoto e API:** só se o João aceitar a mudança ao princípio 6 (o servidor recebe as consultas de pesquisa, sem as guardar). Nesse caso:
   - **Preço fixo, sem o reranker, no início:** o Hetzner CX23 (~6 € + IVA, se houver) ou o HF PRO (9 USD, para não ter domínio nem servidor para manter). É rápido e barato, mas a pesquisa é pior (secção 1). Isso tem de se dizer a quem o usa, e de se medir nas 1.298 perguntas antes de se anunciar.
   - **Com o reranker:** só numa máquina com ~8 vCPU, como o HF CPU Upgrade (~31 USD/mês com o PRO), e depois de medir lá o tempo por pergunta.
   - **O Oracle grátis só como experiência,** por causa da recuperação das instâncias com pouco uso.
3. **Não** ao Cloudflare D1, nem ao pagamento por uso sem teto.

## 6. O que o João teria de fazer para ligar

Nada disto está feito, e cada passo é do João.

**Pesquisa de diplomas no site:**
1. Decidir pô-la no site, e com que variante.
2. Uma sessão gera o catálogo no workflow das Pages e põe a caixa de pesquisa no site. A base é `rag/navegador/catalogo/`.
3. Medir num telemóvel antes de a anunciar.

**Servidor remoto:**
1. Decidir a mudança ao princípio 6 e escrever no `COMO-DECIDIMOS.md` o que o servidor guarda: nada além do método, do caminho, do estado e do tempo.
2. Decidir com ou sem o reranker, o que fixa o tamanho da máquina e o custo (secção 5).
3. Escolher o alojamento e criar a conta: com cartão no Hetzner e no Oracle, com a subscrição PRO no HF.
4. Preparar o alojamento:
   - **Hetzner ou Oracle:** um domínio, ou um subdomínio grátis, apontado à máquina, com o Caddy à frente para o HTTPS. O servidor corre com `--atras-de-proxy` e `LEIS_PORTUGAL_HTTP_PUBLICO=1`, e o índice descarrega-se com `python -m rag.dados descarregar`.
   - **HF:** um Space Docker que descarrega o índice no arranque. O Dockerfile ainda não está escrito.
5. Medir na máquina escolhida o tempo por pergunta e a capacidade, e com a configuração escolhida as 1.298 perguntas, antes de anunciar.
6. Rever o `COMUNICACAO.md` e as instruções do servidor antes de pôr o URL no site e no README.
7. Testar com cada assistente que aceita um servidor MCP remoto por URL. Os requisitos de cada um (autenticação, planos) estão por confirmar.

## Como repetir as medições

```bash
export RAG_INDICE=~/leis-portugal-indice HF_HUB_OFFLINE=1 PYTHONPATH=src:.
python mcp/medir_servico.py --modo bm25 --n 40
python mcp/medir_servico.py --modo mcp --fios 2 --n 8
python mcp/medir_servico.py --modo aplicacao --fios 2 --n 8
RAG_RERANKER=0 python mcp/servidor_http.py --pedidos-por-minuto 100000 &   # noutra janela; só em 127.0.0.1
python mcp/medir_servico.py --http http://127.0.0.1:8765 --n 40 --clientes 4
python rag/navegador/catalogo/construir.py [--export exports/leis-portugal.sqlite]
node --expose-gc rag/navegador/catalogo/medir.mjs
```
