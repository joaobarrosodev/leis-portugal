"""Datas da atualização diária (`scripts/atualizacao_intervalo.py`): apanhar os dias saltados."""

import sys
from datetime import UTC, date, datetime, timedelta
from pathlib import Path

import pytest


PASTA = Path(__file__).resolve().parents[1] / "scripts"
if not (PASTA / "atualizacao_intervalo.py").exists():
    pytest.skip("scripts/ não está nesta cópia", allow_module_level=True)
sys.path.insert(0, str(PASTA))

from atualizacao_intervalo import intervalo, ler, main, ontem_em_lisboa, registar  # noqa: E402


def test_dia_seguido():
    assert intervalo(date(2026, 12, 6), date(2026, 12, 7)) == (date(2026, 12, 7), date(2026, 12, 7), False)


def test_dia_saltado_e_apanhado():
    # 7/12: a execução de 3/12 não houve; a de 4/12 recolheu só o dia 3 e o dia 2 ficou de fora.
    assert intervalo(date(2026, 12, 1), date(2026, 12, 3)) == (date(2026, 12, 2), date(2026, 12, 3), False)


def test_sem_registo_ou_ja_em_dia_recolhe_ontem():
    assert intervalo(None, date(2026, 12, 7)) == (date(2026, 12, 7), date(2026, 12, 7), False)
    # Uma execução atrasada que arranca depois da seguinte: nada em falta, repete ontem.
    assert intervalo(date(2026, 12, 7), date(2026, 12, 7)) == (date(2026, 12, 7), date(2026, 12, 7), False)
    assert intervalo(date(2026, 12, 9), date(2026, 12, 7)) == (date(2026, 12, 7), date(2026, 12, 7), False)


def test_muitos_dias_em_falta_corta_e_avisa():
    de, ate, cortado = intervalo(date(2026, 11, 1), date(2026, 12, 7), maximo=14)
    assert (de, ate, cortado) == (date(2026, 11, 24), date(2026, 12, 7), True)
    assert intervalo(date(2026, 11, 22), date(2026, 12, 6), maximo=14) == (date(2026, 11, 23), date(2026, 12, 6), False)


def test_ontem_em_lisboa_conta_a_hora_de_lisboa():
    # 00:30 UTC de 7/12 é 00:30 em Lisboa (inverno): ontem é 6/12.
    assert ontem_em_lisboa(datetime(2026, 12, 7, 0, 30, tzinfo=UTC)) == date(2026, 12, 6)
    # 23:30 UTC de 30/6 já é 1/7 em Lisboa (verão): ontem é 30/6.
    assert ontem_em_lisboa(datetime(2026, 6, 30, 23, 30, tzinfo=UTC)) == date(2026, 6, 30)


def test_registar_so_avanca(tmp_path):
    caminho = tmp_path / "reports" / "atualizacao_ultimo_dia.txt"
    assert ler(caminho) is None
    assert registar(caminho, date(2026, 12, 6), date(2026, 12, 6))
    assert ler(caminho) == date(2026, 12, 6)
    # Uma recolha manual de um dia antigo não faz recuar o registo.
    assert not registar(caminho, date(2026, 12, 2), date(2026, 12, 2))
    assert ler(caminho) == date(2026, 12, 6)
    assert registar(caminho, date(2026, 12, 7), date(2026, 12, 9))
    assert caminho.read_text(encoding="utf-8") == "2026-12-09\n"


def test_registar_nao_salta_dias_por_recolher(tmp_path):
    caminho = tmp_path / "ultimo.txt"
    registar(caminho, date(2026, 11, 30), date(2026, 11, 30))
    # Recolher à mão o dia 2 com o dia 1 por recolher: o registo fica no dia 30.
    assert not registar(caminho, date(2026, 12, 2), date(2026, 12, 2))
    assert ler(caminho) == date(2026, 11, 30)
    # Com o dia 1 recolhido, o registo avança; uma recolha que se sobrepõe também conta.
    assert registar(caminho, date(2026, 12, 1), date(2026, 12, 1))
    assert registar(caminho, date(2026, 11, 28), date(2026, 12, 3))
    assert ler(caminho) == date(2026, 12, 3)


def test_registo_ilegivel_conta_como_sem_registo(tmp_path):
    caminho = tmp_path / "ultimo.txt"
    caminho.write_text("lixo\n", encoding="utf-8")
    assert ler(caminho) is None


def test_linha_de_comandos(tmp_path, capsys):
    caminho = tmp_path / "ultimo.txt"
    # Relativo a hoje: com uma data fixa, o teste falhava quando passava de MAXIMO_DIAS.
    ultimo = (datetime.now(UTC) - timedelta(days=5)).date()
    assert main(["registar", str(caminho), ultimo.isoformat(), ultimo.isoformat()]) == 0
    assert main(["intervalo", str(caminho)]) == 0
    de, ate, cortado = capsys.readouterr().out.split()
    assert de == (ultimo + timedelta(days=1)).isoformat() and cortado in {"0", "1"}
    assert main(["outra"]) == 2
