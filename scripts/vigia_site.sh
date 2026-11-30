#!/usr/bin/env bash
# Confere o site publicado: cada página do sitemap responde 200, e cada ligação de descarga das
# páginas (releases/latest/download/…) chega a um ficheiro. Sai com 1 se alguma falhar.
# Corre no workflow «Vigia do site» e à mão: bash scripts/vigia_site.sh
set -u

raiz="$(cd "$(dirname "$0")/.." && pwd)"
falhas=0

codigo() {
  curl -s -o /dev/null -w '%{http_code}' -I -L --retry 2 --max-time 60 "$1"
}

conferir() {  # conferir <o que é> <endereço>
  local resposta
  resposta="$(codigo "$2")"
  if [ "$resposta" = "200" ]; then
    echo "200  $2"
  else
    echo "::error::$1 responde $resposta: $2"
    falhas=$((falhas + 1))
  fi
}

paginas="$(grep -o '<loc>[^<]*</loc>' "$raiz/pages/sitemap.xml" | sed -e 's/<loc>//' -e 's/<\/loc>//')"
descargas="$(grep -rho 'https://github.com/[^"]*/releases/latest/download/[^"]*' "$raiz/pages" --include='*.html' | sort -u)"

# Sem páginas ou sem botões, o que mudou foi o site: a vigia tem de ser revista, e não passar calada.
if [ -z "$paginas" ] || [ -z "$descargas" ]; then
  echo "::error::não encontrei páginas no sitemap ou ligações de descarga em pages/"
  exit 1
fi

for endereco in $paginas; do conferir "A página" "$endereco"; done
for endereco in $descargas; do conferir "A descarga" "$endereco"; done

if [ "$falhas" -gt 0 ]; then
  echo "$falhas ligação(ões) falharam. Se forem as descargas, vê qual é a Release «última»:"
  echo "  gh release list --limit 5        e        gh release edit app-vX.Y.Z --latest"
  exit 1
fi
echo "Tudo a responder."
