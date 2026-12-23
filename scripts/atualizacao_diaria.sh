#!/usr/bin/env bash
# Atualização diária do acervo: DRE (1.ª Série e nove tipos da 2.ª) e EUR-Lex (Jornal Oficial) de um
# intervalo de datas; acórdãos do Tribunal Constitucional e decisões da CNPD novos
# (do ano anterior e do atual, porque o site publica com atraso); ligação
# Portugal–UE, validação e relatórios.
#
# Uso: scripts/atualizacao_diaria.sh [DE] [ATÉ]
#   DE/ATÉ em AAAA-MM-DD. Por omissão, do dia a seguir ao último recolhido
#   (reports/atualizacao_ultimo_dia.txt) até ontem em Lisboa: uma execução atrasada ou perdida
#   é apanhada pela seguinte (scripts/atualizacao_intervalo.py).
#
# Códigos de saída:
#   0  tudo correu bem
#   1  alguma recolha tem uma falha a tratar, mas o acervo é válido (pode ser publicado)
#   2  a validação falhou (não publicar)
#
# Não são falhas a tratar (ficam no registo e em reports/, sem pôr a execução a vermelho):
#   - um documento que a fonte lista mas não tem (página do TC sem texto, ficha vazia no DRE),
#     depois de conferido à mão: a entrada em reports/*_failures.jsonl tem uma "nota";
#   - um ato da UE que o CELLAR lista e ainda não entrega, durante os primeiros 7 dias;
#   - o site do TC a recusar a ligação aos servidores do GitHub, enquanto não durar
#     TC_ACCESS_GRACE dias seguidos (fica um aviso na execução). Ver o PENDENTE.md.
set -uo pipefail

PYTHON="${PYTHON:-python3}"
HERE="$(cd "$(dirname "$0")" && pwd)"
ULTIMO_DIA=reports/atualizacao_ultimo_dia.txt

if [[ -n "${1:-}" ]]; then
  FROM="$1"
  TO="${2:-$FROM}"
  CORTADO=0
else
  read -r FROM TO CORTADO < <("$PYTHON" "$HERE/atualizacao_intervalo.py" intervalo "$ULTIMO_DIA")
  if [[ "${CORTADO:-0}" == "1" ]]; then
    echo "::warning::Faltam mais dias do que os que uma execução recolhe: recolhe-se de $FROM a $TO. Os dias depois de $(cat "$ULTIMO_DIA") e antes de $FROM recolhem-se à mão (workflow_dispatch com as datas); até lá, o último dia recolhido não avança."
  fi
fi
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
  return $code
}

echo "Atualização de $FROM a $TO"
# O último dia recolhido só avança se a recolha do DRE por datas correr sem falhas.
por_datas_ok=1
run leis-portugal collect dre --from "$FROM" --to "$TO" || por_datas_ok=0
# 2.ª Série: os cinco tipos mais prováveis de ter regras gerais (regulamentos,
# deliberações, ACT, editais e declarações; ~17 por dia útil em 2026) chegam pelos
# sitemaps do DRE, não pela lista diária da 1.ª Série. --limit trava a recolha se
# houver um atraso grande acumulado.
run leis-portugal collect dre --missing --types regulamento,deliberacao,acordo-coletivo-trabalho,edital,declaracao --limit 300
# Portarias, resoluções, despachos normativos e retificações da 2.ª Série: muitos trazem nomes de
# pessoas (louvores, nomeações, júris), por isso cortam-se os dados de particulares antes de gravar, e
# o ato aparece sempre (services/atos_com_pessoas.py). Lê-se o sumário de cada número do Diário, porque os sitemaps
# não listam tudo, e relê-se a última semana para apanhar o que falhou.
run leis-portugal collect dre-serie2-diaria --from "$FROM" --to "$TO" --reread-days 7 --source-grace 7
# O CELLAR lista atos ainda sem texto português ou sem metadados, e às vezes responde com a
# lista incompleta ou vazia sem dar erro: de 30/11 a 21/12/2026 ficaram 28 atos para trás. Por
# isso relê-se a lista dos 30 dias anteriores e pede-se o que falta. Um ato que falha fica em
# reports/eurlex_dates_failures.jsonl e volta a ser pedido todos os dias; ao fim de 7 dias a
# execução fica a vermelho até entrar ou alguém o conferir (a "nota"). Não trava o último dia
# recolhido, porque a releitura já apanha o que falhar.
run leis-portugal collect eurlex --from "$FROM" --to "$TO" --workers 4 --reread-days 30 --source-grace 7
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
# Consolidados com uma versão futura (já no histórico) cuja data de entrada em vigor chegou.
run leis-portugal versoes-futuras

echo "::group::leis-portugal validate"
if ! leis-portugal validate; then
  echo "::endgroup::"
  echo "::error::A validação do acervo falhou; os dados não devem ser publicados."
  exit 2
fi
echo "::endgroup::"
output valid true

if [[ $por_datas_ok -eq 1 ]]; then
  "$PYTHON" "$HERE/atualizacao_intervalo.py" registar "$ULTIMO_DIA" "$FROM" "$TO"
else
  echo "::warning::A recolha por datas falhou: o último dia recolhido fica em $(cat "$ULTIMO_DIA" 2>/dev/null || echo '(sem registo)'), e a próxima execução tenta de novo."
fi

run leis-portugal reports
# As contagens escritas no site, no README e no COMUNICACAO.md; sem isto o tests/test_site.py falha em todos os PR
# quando o acervo cresce mais de 2 %.
run leis-portugal contagens
exit $status
