# O servidor MCP numa máquina própria (VPS)

Para quem quer usar o leis-portugal no seu assistente sem instalar nada: liga-o por um endereço, `https://leis-portugal.joaobarroso.dev/mcp`. **Ainda não está ligado.** Criar a máquina, pagar e apontar o DNS são decisões do João (`COMO-DECIDIMOS.md`, «O que precisa de quem mantém o projeto»).

## Como fica

```
assistente da pessoa ──HTTPS──▶ Caddy (:443, certificado automático) ──▶ mcp/servidor_http.py (127.0.0.1:8765) ──▶ índice SQLite
```

- **O servidor Python nunca escuta fora da máquina.** Fica em 127.0.0.1, por isso não precisa do interruptor `LEIS_PORTUGAL_HTTP_PUBLICO`. Só o Caddy está virado para fora, nas portas 80 e 443.
- **Nada fica registado sobre quem pergunta** (princípio 6):
  - o Caddyfile não tem a diretiva `log`, por isso o Caddy não escreve registos de acesso;
  - o servidor regista só o método, o caminho sem a query, o estado e o tempo. Desde 21/12 também nos pedidos mal formados, que antes levavam o IP e a linha do pedido (com teste);
  - o IP de quem pede só existe em memória, para o limite por IP (30 pedidos por minuto, com uma rajada de 10).
- **Quando há abuso, a resposta é «ocupado» (503), não uma fatura:** o preço da máquina é fixo, e o servidor corre uma pesquisa de cada vez, com uma fila de 8.
- **O índice atualiza-se sozinho.** Todos os dias às 04:20, o `leis-portugal-indice.timer` vê se o Hugging Face tem uma versão nova. Se tiver, para o servidor, aplica os deltas e volta a ligá-lo. Sem versão nova, não mexe em nada.

## Ficheiros

| Ficheiro | O que faz |
|---|---|
| [`instalar.sh`](instalar.sh) | Prepara um Ubuntu 24.04 novo: firewall, utilizador `leis`, código (clone esparso), índice, serviços e Caddy. `RERANKER=1 bash instalar.sh` instala também o reranker. |
| [`Caddyfile`](Caddyfile) | HTTPS e proxy só para `/mcp`, `/saude` e `/api/*`, sem registos de acesso. |
| [`leis-portugal-mcp.service`](leis-portugal-mcp.service) | O servidor, com o systemd a endurecer o processo (só lê o código e o índice). |
| [`leis-portugal-indice.service`](leis-portugal-indice.service), [`.timer`](leis-portugal-indice.timer), [`atualizar-indice.sh`](atualizar-indice.sh) | A atualização diária do índice. |

## Ligar (passos do João)

1. Criar a máquina: Ubuntu 24.04, pelo menos 4 vCPU, 8 GB de RAM e 40 GB de disco. O índice ocupa ~6 GB.
2. No Porkbun, criar no `joaobarroso.dev` um registo `A` (e um `AAAA`, se houver IPv6) com o nome `leis-portugal` e o IP da máquina. O `.dev` obriga a HTTPS, e o Caddy trata disso.
3. Na máquina, como root:
   ```bash
   git clone --depth 1 --filter=blob:none --sparse https://github.com/joaobarrosodev/leis-portugal.git /opt/leis-portugal
   git -C /opt/leis-portugal sparse-checkout set rag mcp avaliacao src deploy
   bash /opt/leis-portugal/deploy/vps/instalar.sh
   ```
   A descarga do índice leva alguns minutos.
4. Confirmar: `curl https://leis-portugal.joaobarroso.dev/saude`.
5. **Antes de anunciar,** medir na máquina:
   - o tempo por pergunta e a capacidade (`mcp/medir_servico.py --http`);
   - a configuração escolhida (com ou sem o reranker) nas 1.298 perguntas;
   - rever o `COMUNICACAO.md` e as instruções do servidor.

## Usar

- **Claude (claude.ai e Claude Desktop):** Definições, Conectores, Adicionar conector personalizado, com o URL `https://leis-portugal.joaobarroso.dev/mcp`.
- **Claude Code:** `claude mcp add --transport http leis-portugal https://leis-portugal.joaobarroso.dev/mcp`.
- **API REST, sem chave:** `POST https://leis-portugal.joaobarroso.dev/api/pesquisar` com `{"pergunta": "…"}`. As rotas estão no [`mcp/servidor_http.py`](../../mcp/servidor_http.py).

## Manutenção

- **Código novo:** `git -C /opt/leis-portugal pull && systemctl restart leis-portugal-mcp`.
- **Ligar o reranker depois:**
  1. `/opt/leis-portugal/.venv/bin/pip install 'fastembed>=0.9'`;
  2. descarregar o modelo uma vez, como no `instalar.sh`;
  3. mudar `RAG_RERANKER=1` em `/etc/systemd/system/leis-portugal-mcp.service`;
  4. `systemctl daemon-reload && systemctl restart leis-portugal-mcp`.

  Com o reranker são ~60 s de CPU por pergunta (`reports/usar-sem-instalar.md`). Mede-se na máquina antes de o deixar ligado.
- **Estado:** `systemctl status leis-portugal-mcp` e `journalctl -u leis-portugal-mcp -u leis-portugal-indice`.
- **Desligar tudo:** `systemctl disable --now leis-portugal-mcp caddy` e apagar o registo DNS.
