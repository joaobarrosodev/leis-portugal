# Alojamentos para usar o leis-portugal sem instalar: limites oficiais (1/12/2026)

Anexo de [`usar-sem-instalar.md`](usar-sem-instalar.md). Lido por um agente nas páginas oficiais a 1/12/2026, sem criar contas nem aceitar termos. Os preços e os limites mudam: confirmar na página citada antes de decidir. Os números da pesquisa (memória, tempo por pergunta) estão na proposta, medidos na máquina.

Serviço: servidor Python (stdlib + `py-rust-stemmers`, opcionalmente `fastembed`/ONNX com o bge-reranker-v2-m3 int8, ~571 MB), SQLite FTS5 de ~6,3 GB (1,9 GB em gzip, do dataset `joaobarrosodev/leis-portugal-indice`), centenas de consultas SQL por pesquisa e ~150 MB lidos com a cache fria, por isso em disco local. Serve MCP (Streamable HTTP) e uma API REST de leitura.

Método: só li páginas públicas, com o WebFetch (e o WebSearch quando a página não se deixava ler). Não criei contas nem aceitei termos. Quando a página tem data de modificação, indico-a. «Não encontrei» quer dizer que a página oficial que li não traz o número. Os cálculos marcados com «(cálculo)» são meus e partem dos preços citados.

---

## 1. Hugging Face Spaces

**Mudança importante:** um Space Docker ou Gradio **já não se cria numa conta grátis**. O CPU basic não tem custo à hora, mas criar um Space que corra em computação exige um plano pago: o PRO, para contas pessoais.
- «Static Spaces are free for everyone. Gradio and Docker Spaces run on compute and require a paid plan to create: PRO for personal accounts…» — https://huggingface.co/docs/hub/spaces-overview
- Sem subscrição, «creating, duplicating or moving a Gradio or Docker Space on `cpu-basic` fails with a payment error (HTTP 402)» — https://huggingface.co/docs/huggingface_hub/guides/manage-spaces
- Exceção: uma conta grátis «in good standing (verified email, account older than 30 days)» pode alojar até 2 Spaces ZeroGPU, que **só aceitam o SDK Gradio** — https://huggingface.co/docs/hub/spaces-zerogpu. Não encontrei a CPU, a RAM nem o disco do contentor ZeroGPU fora das chamadas à GPU, e a plataforma foi feita para modelos PyTorch em GPU. Não a conto como opção verificada.

| Item | Valor | Fonte |
|---|---|---|
| CPU basic | 2 vCPU, 16 GB de RAM, 50 GB de disco, «FREE» (com PRO) | https://huggingface.co/docs/hub/spaces-gpus |
| Disco | Efémero: «This disk space is ephemeral… lost if your Space restarts or is stopped» | https://huggingface.co/docs/hub/spaces-storage |
| Persistência | Storage Buckets montados como volumes, ou modelos e datasets montados só para leitura | idem |
| Como se monta | Via hf-mount (NFS/FUSE): «Files are fetched lazily — only the bytes your code reads hit the network». Ou seja, **não é disco local**: com a cache fria, cada leitura vai à rede. O melhor é copiar o .db para o disco efémero no arranque | https://huggingface.co/docs/hub/storage-buckets-access |
| Ler o dataset no arranque | Sim: com o `huggingface_hub` (`hf_hub_download`) ou montando o dataset como volume só de leitura | manage-spaces (acima) |
| Adormecimento (CPU basic) | Adormece com mais de 48 h de inatividade e não se pode mudar. Acorda com a próxima visita | https://huggingface.co/docs/hub/spaces-gpus |
| Tempo de arranque | Não encontrei. Na prática: o build mais a descarga de 1,9 GB e a descompressão, a cada reinício | — |
| API pública por HTTP | Sim. Um Space Docker expõe uma porta (7860 por omissão, `app_port`) e aceita qualquer servidor (FastAPI, por exemplo). Um Space público responde em `https://<subdominio>.hf.space`. Rede de saída só pelas portas 80, 443 e 8080 | https://huggingface.co/docs/hub/spaces-sdks-docker, spaces-overview |
| Limites de pedidos/tráfego | Não encontrei limites publicados para os Spaces | — |
| Conta | O PRO custa 9 USD/mês («Everything included for $9/month»). A página não diz se pede cartão, mas é uma subscrição paga | https://huggingface.co/pro |
| Upgrade de CPU | CPU Upgrade: 8 vCPU, 32 GB, 50 GB de disco, 0,03 USD/h (22 USD/mês na página de preços). Não adormece por omissão, e o tempo de adormecimento é configurável. Para hardware pago é preciso «a payment method and prepaid credits» | https://huggingface.co/pricing, spaces-gpus, manage-spaces |
| Armazenamento | Conta grátis: público «best-effort», 100 GB privados. PRO: até 10 TB públicos e 1 TB privado. Limite rígido por ficheiro de 500 GB, recomendado <200 GB | https://huggingface.co/docs/hub/storage-limits |
| Uso aceitável | A política de conteúdo não fala de uso como API de produção. Proíbe «Abuse or interference with Hugging Face services» e «Hosting excessive or irrelevant data» (em vigor desde 10/4/2025) | https://huggingface.co/content-policy |

**Custo útil:** 9 USD/mês (PRO + CPU basic, adormece ao fim de 48 h). Para não adormecer: 9 + 22 = cerca de 31 USD/mês (cálculo). O índice de 6,3 GB cabe nos 50 GB de disco efémero, mas tem de voltar a ser descarregado em cada reinício. A RAM de 16 GB chega para a cache de páginas e para o reranker.

---

## 2. Cloudflare Workers + D1 (+ R2, Workers AI, Containers)

### D1
| Item | Grátis | Pago (Workers Paid) | Fonte |
|---|---|---|---|
| Tamanho máximo de uma base | **500 MB** | **10 GB** | https://developers.cloudflare.com/d1/platform/limits/ (modificada a 30/11/2026) |
| Armazenamento por conta | 5 GB | 1 TB | idem |
| Consultas por invocação do Worker | **50** | **1000** | idem |
| Duração máxima de uma consulta | 30 s | 30 s | idem |
| Outros limites relevantes | Instrução SQL até 100 KB; 100 parâmetros por consulta; padrão `LIKE`/`GLOB` até 50 bytes; **até 5 termos `SELECT` numa instrução composta**; resultado até 50 MB (em vigor desde 4/11/2026); linha até 2 MB | igual | idem |
| Linhas lidas | 5 milhões/dia | 25 mil milhões/mês incluídas, depois 0,001 USD por milhão | https://developers.cloudflare.com/d1/platform/pricing/ (modificada a 30/10/2026) |
| Linhas escritas | 100 mil/dia | 50 milhões/mês incluídas, depois 1,00 USD por milhão | idem |
| Armazenamento | 5 GB no total | 5 GB incluídos, depois 0,75 USD por GB-mês | idem |

- **FTS5:** suportado. D1 «supports a subset of SQLite extensions… FTS5 module for full-text search, including `fts5vocab`» — https://developers.cloudflare.com/d1/sql-api/sql-statements/. Não encontrei a lista de tokenizadores, e não há forma de carregar extensões nossas. A lematização do `py-rust-stemmers` teria de ser feita antes, no texto já guardado e nas consultas (num Worker em JS, sem a biblioteca Python).
- **Importação:** «You cannot import a raw SQLite database (.sqlite3 files) directly». O caminho é `.dump` para SQL, ficheiros de até 5 GiB (dividir), instruções de até 100 KB. As tabelas virtuais não se exportam: «Export is not supported for virtual tables» — https://developers.cloudflare.com/d1/best-practices/import-export-data/ (modificada a 20/11/2026). O índice FTS5 tem de ser reconstruído dentro do D1.
- **Como se contam as linhas lidas:** pelas linhas percorridas e não pelas devolvidas. Uma leitura completa de uma tabela conta todas as linhas. Não encontrei como contam as leituras das tabelas-sombra do FTS5. Isto teria de ser **medido** antes de qualquer conta de custo.
- **Cabe?** No grátis, não (500 MB). No pago, 6,3 GB fica abaixo dos 10 GB, mas o tamanho que o índice terá depois de reconstruído no D1 está por medir. As «centenas de consultas por pesquisa» ultrapassam as 50 por invocação do grátis. No pago (1000) cabem, se forem menos de 1000.

### Workers
| Item | Grátis | Pago | Fonte |
|---|---|---|---|
| Pedidos | 100 000/dia (depois, erro 1027) | sem limite; 10 milhões/mês incluídos, depois 0,30 USD por milhão | https://developers.cloudflare.com/workers/platform/limits/ (25/11/2026), https://developers.cloudflare.com/workers/platform/pricing/ (18/11/2026) |
| CPU por pedido | **10 ms** | 30 s por omissão, até 5 min; 30 milhões de CPU-ms/mês incluídos, depois 0,02 USD por milhão | idem |
| Memória | 128 MB | 128 MB | idem |
| Tamanho do Worker | 64 MiB | 64 MiB | idem |
| Subpedidos | 50 | 10 000 | idem |
| Preço | 0 | **mínimo de 5 USD/mês** por conta | pricing |

Com 128 MB por isolate, o reranker de 571 MB não pode correr dentro de um Worker.

### R2
- Grátis por mês: 10 GB-mês, 1 milhão de operações de classe A e 10 milhões de classe B. Pago: 0,015 USD por GB-mês, 4,50 USD por milhão (A) e 0,36 USD por milhão (B). **Egress grátis:** «There are no charges for egress bandwidth for any storage class» — https://developers.cloudflare.com/r2/pricing/ (30/10/2026). Não li o tamanho máximo de objeto (página de limites do R2).
- Uso possível: distribuir o `.gz` de 1,9 GB a quem instala. Não serve para as consultas, porque o R2 é armazenamento de objetos lido por HTTP.

### Workers AI (reranker)
- O catálogo tem `@cf/baai/bge-reranker-base`. **O `bge-reranker-v2-m3` não está no catálogo.** O `bge-m3` (embeddings multilingues) está — https://developers.cloudflare.com/workers-ai/models/
- Preço: 10 000 Neurons/dia grátis; acima disso, 0,011 USD por 1000 Neurons. O bge-reranker-base custa 283 Neurons por milhão de tokens de entrada — https://developers.cloudflare.com/workers-ai/platform/pricing/ (18/11/2026).
- (cálculo) A quota grátis dá cerca de 35 milhões de tokens/dia. Ordenar 50 passagens de 300 tokens (15 mil tokens) por pesquisa daria cerca de 2300 pesquisas/dia sem custo, e cerca de 0,003 USD por milhão de tokens a seguir. Ressalva: o bge-reranker-base é outro modelo, e a qualidade em português não está medida. Teria de passar pela avaliação antes de substituir o v2-m3.

### Cloudflare Containers (alternativa que vale a pena)
- Tipos: standard-2 (1 vCPU, 6 GiB, 12 GB de disco), standard-3 (2 vCPU, 8 GiB, 16 GB), standard-4 (4 vCPU, 12 GiB, 20 GB). Tamanho máximo da imagem: «Same as instance disk space». Até 50 GB de imagens por conta — https://developers.cloudflare.com/containers/platform-details/limits/ (30/11/2026). A página não diz se o disco é efémero.
- Preço (Workers Paid): incluídos 375 vCPU-min, 25 GiB-h e 200 GB-h por mês. Depois, 0,000020 USD por vCPU-s, 0,0000025 USD por GiB-s e 0,00000007 USD por GB-s. Egress na Europa a 0,025 USD/GB, com 1 TB incluído — https://developers.cloudflare.com/containers/pricing/ (13/11/2026).
- (cálculo) Um standard-2 ligado 24 horas por dia, 30 dias: cerca de 51 + 39 + 2 = ~92 USD, mais os 5 USD do plano. Se só correr quando há pedidos, o custo desce à proporção do tempo ligado. Não verifiquei se a vCPU se cobra pelo uso real ou pelo tempo alocado. O índice pode ir dentro da imagem (6,3 GB < 12 GB).

---

## 3. Fly.io

| Item | Valor | Fonte |
|---|---|---|
| Plano grátis para contas novas | Existe o «Free plan». Sem cartão: 1 USD de crédito único, que expira em 7 dias. Com cartão: 5 USD de uso por mês. Limites: até 3 máquinas, nenhuma «performance», **volumes de até 5 GB cada** | https://docs.fly.io/about/free-trial |
| Ao passar os 5 USD | A organização passa automaticamente a Pay As You Go, e «the whole month's usage is billed at standard rates from the first cent». Os limites do Free deixam de se aplicar | idem |
| Cartão | «All organizations (except for Linked Organizations) require a credit card on file» (a mesma página fala do crédito de 1 USD sem cartão, e as duas coisas não batem certo) | https://docs.fly.io/about/pricing (sem data) |
| Máquinas (iad/ewr, as mais baratas) | shared-cpu-1x: 1 GB a 6,70 USD/mês. shared-cpu-2x: 2 GB a 13,39 USD/mês. RAM extra a 6,00 USD por GB-mês. Frankfurt é mais caro (1 GB: 7,73 USD contra 6,70) | idem |
| (cálculo) 2–4 GB | shared-cpu-1x com 2 GB ≈ 12,70 USD; com 4 GB ≈ 24,70 USD (iad). Na Europa, cerca de 15 % mais. A página não tem estas linhas | — |
| Volume | 0,15 USD por GB-mês provisionado → **10 GB = 1,50 USD/mês**. Snapshots a 0,08 USD por GB-mês, com 10 GB grátis | idem |
| Disco | O volume é NVMe local de um servidor, persistente entre reinícios, ligado a uma só máquina. Máximo de 500 GB. O rootfs é efémero | https://docs.fly.io/volumes/overview |
| Adormecimento | Opcional (`auto_stop_machines` = stop/suspend). Arranque de uma máquina parada: «about 2 seconds or more». Retoma de uma suspensa: centenas de ms. Parada, não paga CPU nem RAM, mas paga o rootfs (0,15 USD/GB) e o volume inteiro | https://docs.fly.io/launch/autostop-autostart |
| Tráfego | Saída a 0,02 USD/GB na América do Norte e na Europa | pricing |
| Cabe o índice? | **No Free, não** (volumes até 5 GB). Em Pay As You Go, sim: volume de 10 GB, e o índice fica no disco local entre reinícios | — |

**Primeiro preço útil (cálculo):** shared-cpu-1x com 2 GB e um volume de 10 GB dão cerca de 14 USD/mês sempre ligado (iad), ou bastante menos com auto-stop, porque o volume continua a pagar-se. Com 4 GB para o reranker, cerca de 26 USD/mês.

---

## 4. Render

| Item | Valor | Fonte |
|---|---|---|
| Free web service | 0,1 CPU, 512 MB de RAM. Adormece ao fim de 15 min sem tráfego e o arranque «takes about one minute». 750 horas grátis por mês e por workspace. Sistema de ficheiros efémero. **«Free web services cannot use persistent disks»**. **«Do not use them for production applications»** | https://render.com/docs/free (sem data) |
| Cartão | A página de Free não o exige. Sem forma de pagamento, ao passar os limites de banda o serviço fica suspenso até ao fim do mês | idem |
| Tamanho do disco efémero no Free | Não encontrei | — |
| Planos pagos | 0.5c-512mb a 7 USD; **1c-2g (1 CPU, 2 GB) a 25 USD**; 2c-4g a 85 USD; 2c-8g a 135 USD | https://render.com/pricing.md (sem data; os IDs dos planos mudaram em agosto de 2026, «no pricing changes», segundo https://render.com/docs/compute-plans) |
| Disco persistente | 0,25 USD por GB-mês, só em serviços pagos. Com disco, só há uma instância e não há deploy sem interrupção | pricing.md, https://render.com/docs/disks |
| Workspace | Hobby: 0 USD + computação, 5 GB de banda/mês. Pro: 25 USD/mês, 25 GB. Excesso a 0,15 USD/GB | pricing.md |
| Cabe o índice? | Free: não (512 MB de RAM, disco efémero e um minuto de arranque contra uma descarga de 1,9 GB). Pago: sim, com disco | — |

**Primeiro preço útil (cálculo):** 1c-2g (25) + 10 GB de disco (2,50) = **27,50 USD/mês**. Com o 0.5c-512mb (9,50 USD/mês com disco), o reranker não cabe e a cache de páginas fica mínima. Atenção à banda do Hobby (5 GB/mês).

---

## 5. Oracle Cloud Always Free

| Item | Valor | Fonte |
|---|---|---|
| Ampere A1 | «1,500 OCPU hours and 9,000 GB hours per month… equivalent to **2 OCPUs and 12 GB of memory**». A página diz hoje 2/12 e não 4/24, como se repetia antes | https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm (sem data, © 2026) |
| AMD Micro | 2 VMs E2.1.Micro (1/8 de OCPU, 1 GB) | idem |
| Armazenamento em bloco | 200 GB no total (boot + block) e 5 backups. Boot mínimo de 47–50 GB (a página dá os dois valores) | idem |
| Saída | 10 TB/mês | idem |
| Balanceadores | 1 Flexible Load Balancer de 10 Mbps e 1 Network Load Balancer | idem |
| Disco persistente | Sim (block volume) | — |
| Adormecimento | Não adormece, mas **pode ser recuperada**: uma instância conta como inativa se, em 7 dias, o P95 da CPU < 20 %, a rede < 20 % e a memória < 20 % (este último só no A1). A página não diz se a instância é parada ou apagada | idem |
| Conta | «most users need a mobile phone number and a credit card… will not be charged unless you upgrade». Recursos só na home region. Erro «out of host capacity» possível. Crédito de teste de 300 USD por 30 dias | https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier.htm |
| Risco no fim do teste | Com mais A1 do que o limite Always Free, «all existing… A1… instances are disabled and then deleted after 30 days, unless you upgrade» | idem |
| Cabe o índice? | Sim: 6,3 GB num volume de até 200 GB e 12 GB de RAM (cabem o reranker e uma boa parte da cache) | — |

**Preço:** 0 dentro dos limites. Não li os preços de Pay As You Go.

---

## 6. Google Cloud Run

| Item | Valor | Fonte |
|---|---|---|
| Camada grátis | Faturação por pedido: 2 milhões de pedidos, 360 000 GB-s de memória e 180 000 vCPU-s por mês, mais 1 GB de saída a partir da América do Norte | https://docs.cloud.google.com/free/docs/free-cloud-features |
| Faturação por instância | 240 000 vCPU-s e 450 000 GiB-s grátis/mês. Tier 1: 0,000018 USD por vCPU-s e 0,000002 USD por GiB-s. Por pedido: 0,000024 USD por vCPU-s, 0,0000025 USD por GiB-s e 0,40 USD por milhão de pedidos. **Confiança mais baixa:** a página https://cloud.google.com/run/pricing não se deixou ler (é feita em JS), e estes números vêm de um resumo de pesquisa sobre ela | — |
| Conta | «A Google Cloud billing account is required to access the Google Cloud Free Tier». O teste (300 USD, 90 dias) pede cartão | free-cloud-features |
| RAM máxima | 32 GiB por instância e 8 vCPU. Mais de 4 GiB pede pelo menos 2 vCPU, mais de 8 GiB pede 4 | https://docs.cloud.google.com/run/docs/configuring/services/memory-limits, https://docs.cloud.google.com/run/quotas |
| Sistema de ficheiros | O que se escreve no sistema de ficheiros fica em memória e conta para o limite de RAM. Perde-se quando a instância para. Não encontrei se os ficheiros que vêm na imagem contam para a memória. A imagem não tem limite direto de tamanho | https://docs.cloud.google.com/run/docs/container-contract, quotas |
| Como montar 6 GB | (a) **Disco efémero**, GA desde 4/11/2026 para serviços: volumes de 1 a 100 Gi, 10 GiB por instância por omissão, só no gen2, perde os dados quando a instância para; cobra-se pelo tamanho provisionado × tempo de vida, mas não encontrei o preço. (b) Cloud Storage FUSE: rede, não é POSIX, mau para SQLite (inferência minha; a página não fala de SQLite). (c) NFS/Filestore: exige VPC, sem locks («no-lock mode»), e não encontrei o tamanho mínimo nem o preço do Filestore. (d) Meter o índice na imagem. | https://docs.cloud.google.com/run/docs/configuring/services/ephemeral-disk, https://docs.cloud.google.com/run/docs/release-notes, …/cloud-storage-volume-mounts, …/nfs-volume-mounts |
| Adormecimento | Escala até zero por omissão. Com o disco efémero, cada arranque a frio tem de voltar a descarregar os 1,9 GB (ou a imagem de 6+ GB) | — |
| (cálculo) Grátis útil | Com 8 GiB e 2 vCPU por pedido: 360 000/8 = 45 000 s ≈ 12,5 h de tempo ativo por mês. Com 1 s por pesquisa, dá para muitas pesquisas, mas só dentro dos pedidos, e os arranques a frio pesam | — |

---

## 7. Outras (uma linha cada)

- **Koyeb:** a instância grátis tem 0,1 vCPU, 512 MB e 2 GB de SSD, adormece ao fim de 1 h e não aceita volumes (uma por organização). O `medium` standard (2 vCPU, 2 GB, 20 GB) custa 21,43 USD/mês e o `large` (4 vCPU, 4 GB) 42,85 USD. Volumes de até 10 GB, só em fra/was e só em instâncias standard — https://www.koyeb.com/docs/reference/instances, https://www.koyeb.com/docs/reference/volumes (atualizadas a 27/5/2026). Não encontrei o preço por GB dos volumes.
- **Railway:** o Free (1 USD/mês de crédito, 0,5 GB de RAM, adormece ao fim de 5–10 min) e o Hobby (5 USD/mês) têm volumes de **500 MB e 5 GB**, e o índice não cabe. O Pro custa 20 USD/mês (com 20 USD de uso), com volumes de até 1000 GB. Preços de uso: ~10 USD por GB de RAM/mês, ~20 USD por vCPU/mês, 0,15 USD por GB de volume/mês e 0,05 USD/GB de saída — https://railway.com/pricing (sem data).
- **Hetzner Cloud (VPS de referência):** CX23 (2 vCPU, 4 GB, 40 GB NVMe, 20 TB) a 5,99 EUR/mês sem IVA; CAX11 (Arm, 2 vCPU, 4 GB, 40 GB) a 6,49 EUR; CPX12 (1 vCPU, 2 GB, 40 GB) a 11,99 EUR na Alemanha e 9,99 EUR na Finlândia — https://www.hetzner.com/cloud/cost-optimized/, https://www.hetzner.com/cloud/regular-performance/ (sem data). As páginas, tal como as li, mostravam «This product is currently unavailable» em todos os planos da UE. Pode ser falta de stock ou um efeito da forma como as li: está por confirmar. Não li os requisitos da conta.
- **Cloudflare Containers:** ver a secção 2. É a forma de ter Python com disco dentro da Cloudflare (a partir de ~5 USD mais o uso).

## GitHub Pages (uma linha)

Site publicado de até 1 GB, banda «soft» de 100 GB/mês, não serve para SaaS comercial (https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits). Ficheiros de até 100 MiB num repositório git (https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github). Não encontrei documentação oficial sobre os pedidos Range nem sobre o CORS. Relatos da comunidade dizem que o Pages envia `Access-Control-Allow-Origin: *` em GET simples, mas não responde a preflight nem deixa definir cabeçalhos. Fica por testar. Para o índice não serve de qualquer forma (6,3 GB > 1 GB).

---

## Tabela-resumo

| Opção | Grátis? | RAM | Disco persistente | O índice de 6,3 GB cabe? | Adormece? | Primeiro preço útil | Cartão para a conta? |
|---|---|---|---|---|---|---|---|
| HF Spaces (Docker, CPU basic) | Não para Docker/Gradio novos (só Static, e ZeroGPU com Gradio) | 16 GB | Não (efémero, 50 GB; buckets pela rede) | Sim, no disco efémero, descarregado a cada reinício | Sim, ao fim de 48 h | 9 USD/mês (PRO); ~31 USD com CPU Upgrade sempre ligado | Não diz para o PRO; hardware pago exige forma de pagamento e créditos |
| Cloudflare Workers + D1 | Sim, mas D1 ≤ 500 MB e 50 consultas por invocação | 128 MB por isolate | Sim (D1) | Não no grátis; no pago, ≤ 10 GB, com o FTS5 reconstruído e o tamanho por medir | Não (serverless) | 5 USD/mês + ~1 USD de armazenamento (+ linhas lidas por medir) | Não verifiquei |
| Cloudflare Containers | Não (Workers Paid) | 6–12 GiB | Não indicado | Sim, na imagem (≤ 12–20 GB) | Sim (configurável) | 5 USD + uso (~92 USD/mês sempre ligado, standard-2) | Não verifiquei |
| Fly.io | Free com 5 USD/mês (com cartão), volumes ≤ 5 GB | à escolha (2–4 GB) | Sim (NVMe local) | Só em Pay As You Go | Opcional (arranque ~2 s) | ~14 USD/mês (1x, 2 GB, 10 GB); ~26 USD com 4 GB | Sim (exceto 1 USD/7 dias sem cartão) |
| Render | Sim (512 MB, 0,1 CPU) | 512 MB grátis / 2 GB a 25 USD | Só pago (0,25 USD/GB) | Não no grátis; sim no pago | Grátis: 15 min, ~1 min a arrancar | 27,50 USD/mês (1c-2g + 10 GB) | Não para o Free |
| Oracle Always Free (A1) | Sim | 12 GB (2 OCPU) | Sim (200 GB) | Sim | Não, mas pode ser recuperada se ficar inativa 7 dias | 0 | Sim (cartão + telemóvel, sem cobrança) |
| Google Cloud Run | Sim (quota mensal) | até 32 GiB | Não (disco efémero ≤ 100 Gi) | Sim, recarregado a cada arranque a frio | Sim (escala até zero) | Quota grátis; acima disso, por uso | Sim (conta de faturação) |
| Koyeb | Sim (512 MB, sem volumes) | 2–4 GB pagos | Volumes ≤ 10 GB (standard) | Só pago | Grátis: 1 h | 21,43 USD/mês (+ volume) | Não verifiquei |
| Railway | Free/Hobby, volumes ≤ 0,5/5 GB | por uso | Sim | Só no Pro | Free: 5–10 min | 20 USD/mês (Pro) + uso | Free Trial sem cartão |
| Hetzner (VPS) | Não | 4 GB | Sim (40 GB NVMe) | Sim | Não | 5,99 EUR/mês + IVA (CX23), disponibilidade por confirmar | Não verifiquei |

---

## Riscos de abuso (o que cada plataforma oferece para limitar pedidos)

- **HF Spaces:** não encontrei rate limiting nem WAF documentados para os Spaces. A política de conteúdo proíbe o abuso do serviço, mas a defesa tem de ser feita na aplicação (limitador por IP no FastAPI, tamanho máximo do pedido, tempo máximo por pesquisa). Num Space pago sem tempo de adormecimento, o custo é fixo (por hora) e não cresce com o abuso.
- **Cloudflare:** regras de rate limiting do WAF no plano Free: 1 regra, só por IP, período de 10 s, bloqueio de 10 s (https://developers.cloudflare.com/waf/rate-limiting-rules/, 25/8/2026). Há também o binding Rate Limiting dos Workers: período de 10 ou 60 s, por localização, aproximado, «Requests can exceed this threshold»; para um limite estrito, Durable Objects (https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/, 12/11/2026). No Free, o teto de 100 000 pedidos/dia e de 5 milhões de linhas lidas/dia funciona como travão natural de custo. No Paid não há teto de pedidos, e no D1 cada pesquisa abusiva gasta linhas lidas. A Cloudflare (proxy com domínio próprio) também pode ficar à frente de qualquer outra opção (Fly, Oracle, Hetzner).
- **Fly.io:** a página que li não fala de rate limiting, WAF nem DDoS. Há o `soft_limit` de concorrência no `fly.toml` e o número máximo de máquinas, e o auto-stop limita o custo. O resto fica na aplicação ou numa Cloudflare à frente. Com cartão, passar os 5 USD muda para Pay As You Go sem parar nada: o abuso pode gerar fatura (sobretudo a saída, a 0,02 USD/GB).
- **Render:** todo o tráfego passa pela rede da Cloudflare. Há proteção DDoS ao nível da rede e filtragem heurística de inundações HTTP, mas «API abuse» passa e a Render recomenda rate limiting na aplicação. Os serviços grátis têm limites de pedidos de entrada mais baixos (devolvem 429). Fontes: https://render.com/articles/how-render-handles-ddos-attacks e https://render.com/docs/troubleshooting-deploys, vistas através de um resumo de pesquisa; não as li diretamente. Sem forma de pagamento, passar a banda suspende o serviço, não gera fatura.
- **Oracle:** o balanceador Always Free de 10 Mbps é um teto natural de banda, e há um NLB. Não encontrei o WAF na lista Always Free. A defesa faz-se no nginx (`limit_req`) ou na aplicação, com a Cloudflare à frente. Os 10 TB/mês de saída tornam pouco provável uma fatura por abuso, desde que a conta não seja promovida a paga.
- **Google Cloud Run:** o número máximo de instâncias funciona como teto de custo: 100 por omissão, e a Google sugere começar com 3 (https://docs.cloud.google.com/run/docs/configuring/max-instances-limits). Os pedidos recusados pelo IAM não se cobram. O Cloud Armor (rate limiting por cliente) aplica-se a serviços de backend de balanceadores externos, o que implica pôr um Load Balancer pago à frente (inferência a partir de https://docs.cloud.google.com/armor/docs/security-policy-overview). Sem teto, o abuso transforma-se em fatura.
- **GitHub Pages:** banda «soft» de 100 GB/mês. Não há controlos configuráveis.

## Leitura rápida (sem números novos)

- **Grátis e com o índice inteiro em disco local:** só a **Oracle A1** (12 GB de RAM, 200 GB), com o risco de recuperação por inatividade, de falta de capacidade na região e do cartão para verificação.
- **Barato e simples:** **Hetzner** (~6 EUR, se houver stock), **Fly.io** (~14–26 USD) ou **HF PRO** (9 USD, mas disco efémero e adormecimento ao fim de 48 h).
- **D1:** só no pago. Exige reconstruir o FTS5 e lematizar fora do SQLite, respeitar o limite de 1000 consultas por invocação, e **medir** as linhas lidas por pesquisa antes de dizer quanto custa. O reranker da Workers AI é outro modelo (base, não v2-m3) e teria de passar pela avaliação.
