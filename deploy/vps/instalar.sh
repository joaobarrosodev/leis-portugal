#!/usr/bin/env bash
# Prepara uma máquina Ubuntu 24.04 acabada de criar para servir o MCP do leis-portugal em HTTPS.
# Corre como root, uma vez:  bash instalar.sh
# Antes: o registo DNS de leis-portugal.joaobarroso.dev tem de apontar para o IP da máquina (o Caddy pede o
# certificado ao arrancar). Com RERANKER=1 instala também o fastembed e descarrega o modelo (~571 MB).
set -euo pipefail

RERANKER="${RERANKER:-0}"
CODIGO=/opt/leis-portugal
DADOS=/var/lib/leis-portugal

apt-get update
apt-get install -y --no-install-recommends git python3-venv python3-pip caddy ufw unattended-upgrades

# Firewall: só SSH e HTTP(S). O servidor Python escuta em 127.0.0.1 e não precisa de porta aberta.
ufw allow OpenSSH
ufw allow 80/tcp
ufw allow 443/tcp
ufw --force enable

id leis >/dev/null 2>&1 || useradd --system --home-dir "$DADOS" --shell /usr/sbin/nologin leis
mkdir -p "$DADOS/indice" "$DADOS/cache"
chown -R leis:leis "$DADOS"

# Só o código, sem o data/ (cerca de 120 MB).
if [ ! -d "$CODIGO/.git" ]; then
	git clone --depth 1 --filter=blob:none --sparse https://github.com/joaobarrosodev/leis-portugal.git "$CODIGO"
	git -C "$CODIGO" sparse-checkout set rag mcp avaliacao src deploy
fi
python3 -m venv "$CODIGO/.venv"
"$CODIGO/.venv/bin/pip" install --quiet -e "$CODIGO[mcp]" requests
if [ "$RERANKER" = "1" ]; then
	"$CODIGO/.venv/bin/pip" install --quiet "fastembed>=0.9"
fi

# O índice do Hugging Face: ~2 GB comprimidos, ~6 GB no disco.
runuser -u leis -- env PYTHONPATH="$CODIGO/src:$CODIGO" "$CODIGO/.venv/bin/python" -m rag.dados descarregar --pasta "$DADOS/indice"

if [ "$RERANKER" = "1" ]; then
	# O modelo vai para a cache uma vez; o serviço corre com HF_HUB_OFFLINE=1.
	runuser -u leis -- env HF_HOME="$DADOS/cache" RAG_INDICE="$DADOS/indice" PYTHONPATH="$CODIGO/src:$CODIGO" \
		RAG_RERANKER=1 "$CODIGO/.venv/bin/python" -c "import sys; sys.path.insert(0, '$CODIGO/mcp'); import servidor_http; print(servidor_http.aquecer())"
	sed -i 's/^Environment=RAG_RERANKER=0/Environment=RAG_RERANKER=1/' "$CODIGO/deploy/vps/leis-portugal-mcp.service"
fi

install -m 644 "$CODIGO/deploy/vps/leis-portugal-mcp.service" /etc/systemd/system/
install -m 644 "$CODIGO/deploy/vps/leis-portugal-indice.service" /etc/systemd/system/
install -m 644 "$CODIGO/deploy/vps/leis-portugal-indice.timer" /etc/systemd/system/
install -m 644 "$CODIGO/deploy/vps/Caddyfile" /etc/caddy/Caddyfile
systemctl daemon-reload
systemctl enable --now leis-portugal-mcp leis-portugal-indice.timer
systemctl restart caddy

echo "Pronto. Confirmar: curl https://leis-portugal.joaobarroso.dev/saude"
