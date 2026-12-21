#!/usr/bin/env bash
# Corre como root (pelo leis-portugal-indice.timer). Só para o servidor se o manifesto do Hugging Face tiver uma
# versão mais recente do que a da pasta; os deltas aplicam-se no próprio ficheiro, por isso não com o servidor a ler.
set -euo pipefail

PASTA=/var/lib/leis-portugal/indice
CODIGO=/opt/leis-portugal
PY="$CODIGO/.venv/bin/python"
como_leis() { runuser -u leis -- env PYTHONPATH="$CODIGO/src:$CODIGO" "$@"; }

if ! como_leis "$PY" -c "import sys; from pathlib import Path; from rag.dados import ha_atualizacao; sys.exit(0 if ha_atualizacao(Path('$PASTA')) else 1)"; then
	echo "Sem versão nova do índice."
	exit 0
fi

echo "Há versão nova: a parar o servidor para aplicar os deltas."
systemctl stop leis-portugal-mcp
trap 'systemctl start leis-portugal-mcp' EXIT
como_leis "$PY" -m rag.dados descarregar --pasta "$PASTA"
echo "Índice em $(cat "$PASTA/versao.json")."
