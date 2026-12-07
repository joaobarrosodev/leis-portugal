"""Datas da atualização diária: do dia a seguir ao último recolhido até ontem (em Lisboa).

O GitHub arranca as execuções agendadas com horas de atraso (de 8 a 21 horas na semana de
1/12/2026), e houve um dia sem nenhuma (3/12). Como o script recolhia só «ontem» à hora a que
arrancava, o Diário da República de 2/12 ficou de fora sem nada a vermelho. Agora o último dia
recolhido fica em `reports/atualizacao_ultimo_dia.txt`, e a execução seguinte apanha os dias
que faltarem.

- Sem registo, ou com o registo já em ontem: recolhe ontem (recolher de novo não muda nada).
- Mais de `MAXIMO_DIAS` em falta: recolhe só os últimos `MAXIMO_DIAS` e avisa. Os anteriores
  recolhem-se à mão (`workflow_dispatch` com as datas).
- O registo só avança depois de a recolha do DRE e do EUR-Lex correr sem falhas e de a
  validação passar (`scripts/atualizacao_diaria.sh`), e só se os dias recolhidos vierem logo a
  seguir ao registado: uma recolha manual de um dia antigo não o faz recuar, e uma de um dia
  mais à frente não salta os que faltam.

Uso:
  python scripts/atualizacao_intervalo.py intervalo FICHEIRO      # escreve «DE ATÉ CORTADO»
  python scripts/atualizacao_intervalo.py registar FICHEIRO DE ATÉ   # guarda ATÉ, se continuar o registo
"""

from __future__ import annotations

import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo


MAXIMO_DIAS = 14
LISBOA = ZoneInfo("Europe/Lisbon")


def ontem_em_lisboa(agora: datetime | None = None) -> date:
    agora = agora or datetime.now(LISBOA)
    return agora.astimezone(LISBOA).date() - timedelta(days=1)


def intervalo(ultimo: date | None, ontem: date, maximo: int = MAXIMO_DIAS) -> tuple[date, date, bool]:
    """(de, até, cortado): os dias a recolher, e se ficaram dias de fora por passarem de `maximo`."""
    if ultimo is None or ultimo >= ontem:
        return ontem, ontem, False
    de = ultimo + timedelta(days=1)
    if (ontem - de).days + 1 > maximo:
        return ontem - timedelta(days=maximo - 1), ontem, True
    return de, ontem, False


def ler(caminho: Path) -> date | None:
    try:
        return date.fromisoformat(caminho.read_text(encoding="utf-8").strip())
    except (FileNotFoundError, ValueError):
        return None


def registar(caminho: Path, de: date, ate: date) -> bool:
    """Guarda `ate` como último dia recolhido, se for mais recente e se `de` continuar o registo."""
    atual = ler(caminho)
    if atual is not None and (atual >= ate or de > atual + timedelta(days=1)):
        return False
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(ate.isoformat() + "\n", encoding="utf-8")
    return True


def main(argv: list[str]) -> int:
    if len(argv) == 2 and argv[0] == "intervalo":
        de, ate, cortado = intervalo(ler(Path(argv[1])), ontem_em_lisboa())
        print(de.isoformat(), ate.isoformat(), int(cortado))
        return 0
    if len(argv) == 4 and argv[0] == "registar":
        if not registar(Path(argv[1]), date.fromisoformat(argv[2]), date.fromisoformat(argv[3])):
            print(f"O último dia recolhido continua em {ler(Path(argv[1]))}.")
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
