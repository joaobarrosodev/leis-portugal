#!/usr/bin/env bash
# Recolha semanal da legislação consolidada do DRE (8 mil diplomas; a atualização diária não a
# recolhe, porque já leva 40 a 64 minutos dos 120 que tem).
#
#   1. os diplomas cuja data no sitemap do DRE mudou (--stale);
#   2. em rotação, os recolhidos há mais tempo (--oldest): o DRE muda textos consolidados sem
#      mudar a data do sitemap (27 dos 38 códigos medidos a 16/12/2026). A Constituição e os
#      códigos de config/consolidados-prioritarios.txt passam à frente quando a última recolha
#      tem mais de 7 dias;
#   3. as versões futuras que entretanto entraram em vigor, a ligação, a validação e os relatórios.
#
# Cada recolha para de começar diplomas novos ao fim de MAX_MINUTOS; os que faltam ficam para a
# semana seguinte.
#
# Códigos de saída: 0 tudo bem; 1 alguma recolha falhou (o acervo é válido); 2 a validação falhou.
set -uo pipefail

ROTACAO="${ROTACAO:-300}"
MAX_MINUTOS="${MAX_MINUTOS:-110}"

output() {
  if [[ -n "${GITHUB_OUTPUT:-}" ]]; then
    echo "$1=$2" >> "$GITHUB_OUTPUT"
  fi
}
output valid false

status=0
run() {
  echo "::group::$*"
  "$@"
  local code=$?
  echo "::endgroup::"
  if [[ $code -ne 0 ]]; then
    echo "::error::Falhou (código $code): $*"
    status=1
  fi
  return $code
}

run leis-portugal collect dre-consolidated --stale --max-minutes "$MAX_MINUTOS"
run leis-portugal collect dre-consolidated --oldest "$ROTACAO" --priority config/consolidados-prioritarios.txt --max-minutes "$MAX_MINUTOS"
run leis-portugal versoes-futuras
run leis-portugal link

echo "::group::leis-portugal validate"
if ! leis-portugal validate; then
  echo "::endgroup::"
  echo "::error::A validação do acervo falhou; os dados não devem ser publicados."
  exit 2
fi
echo "::endgroup::"
output valid true

run leis-portugal reports
# As contagens escritas no site, no README e no COMUNICACAO.md; sem isto o tests/test_site.py falha em todos os PR
# quando o acervo cresce mais de 2 %.
run leis-portugal contagens
exit $status
