#!/usr/bin/env bash
# Atualização diária do acervo: DRE (1.ª Série e cinco tipos da 2.ª) e EUR-Lex (Jornal Oficial) de um
# intervalo de datas; acórdãos do Tribunal Constitucional e decisões da CNPD novos
# (do ano anterior e do atual, porque o site publica com atraso); ligação
# Portugal–UE, validação e relatórios.
#
# Uso: scripts/atualizacao_diaria.sh [DE] [ATÉ]
#   DE/ATÉ em AAAA-MM-DD; por omissão, o dia anterior em Lisboa.
#
# Códigos de saída:
#   0  tudo correu bem
#   1  alguma recolha tem uma falha a tratar, mas o acervo é válido (pode ser publicado)
#   2  a validação falhou (não publicar)
#
# Não são falhas a tratar (ficam no registo e em reports/, sem pôr a execução a vermelho):
#   - um documento que a fonte lista mas não tem (página do TC sem texto, ficha vazia no DRE),
#     depois de conferido à mão: a entrada em reports/*_failures.jsonl tem uma "nota";
#   - o site do TC a recusar a ligação aos servidores do GitHub, enquanto não durar
#     TC_ACCESS_GRACE dias seguidos (fica um aviso na execução). Ver o PENDENTE.md.
set -uo pipefail

yesterday() {
  TZ=Europe/Lisbon date -d yesterday +%F 2>/dev/null || TZ=Europe/Lisbon date -v-1d +%F
}

FROM="${1:-$(yesterday)}"
TO="${2:-$FROM}"
for value in "$FROM" "$TO"; do
  if [[ ! "$value" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]]; then
    echo "Data inválida: $value (esperado AAAA-MM-DD)" >&2
    exit 2
  fi
done

output() {
  # Valores para os passos seguintes do GitHub Actions (ignorado fora do Actions).
  if [[ -n "${GITHUB_OUTPUT:-}" ]]; then
    echo "$1=$2" >> "$GITHUB_OUTPUT"
  fi
}

output from "$FROM"
output to "$TO"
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
}

echo "Atualização de $FROM a $TO"
run leis-portugal collect dre --from "$FROM" --to "$TO"
# 2.ª Série: os cinco tipos mais prováveis de ter regras gerais (regulamentos,
# deliberações, ACT, editais e declarações; ~17 por dia útil em 2026) chegam pelos
# sitemaps do DRE, não pela lista diária da 1.ª Série. --limit trava a recolha se
# houver um atraso grande acumulado.
run leis-portugal collect dre --missing --types regulamento,deliberacao,acordo-coletivo-trabalho,edital,declaracao --limit 300
run leis-portugal collect eurlex --from "$FROM" --to "$TO" --workers 4
# O TC e a CNPD não se pesquisam por data de publicação: relê-se a listagem dos
# anos e recolhe-se só o que ainda não está no acervo.
FROM_YEAR=$(( 10#${FROM:0:4} - 1 ))
TO_YEAR=$(( 10#${TO:0:4} ))
# O site do TC recusa a ligação («Connection refused») em parte dos dias, na execução inteira:
# 8 das 17 execuções de 13 a 29/11/2026, no máximo 3 dias seguidos. Nada se perde, porque a
# recolha seguinte traz o que ficou por recolher; só é falha quando passa de uma semana.
TC_ACCESS_GRACE=7
run leis-portugal collect tc --from-year "$FROM_YEAR" --to-year "$TO_YEAR" --access-grace "$TC_ACCESS_GRACE"
run leis-portugal collect tc --sumarias --from-year "$FROM_YEAR" --to-year "$TO_YEAR" --access-grace "$TC_ACCESS_GRACE"
run leis-portugal collect cnpd --from-year "$FROM_YEAR" --to-year "$TO_YEAR"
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
exit $status
