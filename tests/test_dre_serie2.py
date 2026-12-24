"""Índice da 2.ª Série do DR: classificação pelo sumário, resposta do DRE, retoma e paragem."""

from __future__ import annotations

import json
from datetime import date
from types import SimpleNamespace

import pytest

from leis_portugal.errors import FetchError, NoSourceText
from leis_portugal.sources.dre import serie2
from leis_portugal.sources.dre.client import DreApiError, DreClient
from leis_portugal.sources.recolha_local import JsonlStore


@pytest.mark.parametrize(
    ("summary", "expected"),
    [
        ("Aprova o Regulamento Municipal de Incentivo à Natalidade", serie2.RULES),
        ("Alteração ao Plano de Pormenor de Tourinhas", serie2.RULES),
        ("Aprova o tarifário mensal de água e de saneamento para 2024", serie2.RULES),
        ("Regulamento Interno de Carreiras, Retribuições e Contratações de Pessoal, em Regime de Contrato de Trabalho", serie2.RULES),
        ("Consulta pública do projeto de Regulamento da Feira", serie2.CONSULTATION),
        ("Projeto de Regulamento de Utilização do Auditório Municipal", serie2.CONSULTATION),
        ("Delegação de competências - Núcleo Jurídico", serie2.DELEGATION),
        ("Alteração do plano de estudos do mestrado em Contabilidade", serie2.STUDIES),
        ("Nomeação, em regime de substituição, no cargo de chefe de divisão", serie2.PEOPLE),
        ("Procedimento concursal comum, nos termos do regulamento de recrutamento", serie2.PEOPLE),
        ("Homologação da lista unitária de ordenação final", serie2.PEOPLE),
        ("Autoriza o exercício de funções no regime de 4 dias semanais", serie2.PEOPLE),
        ("Reconhece os donativos concedidos em 2015 (Estatuto dos Benefícios Fiscais)", serie2.OTHER),
        ("Alteração ao alvará de loteamento n.º 16/87, lote 2", serie2.OTHER),
        ("Regu\u00adlamento de taxas", serie2.RULES),
        ("", serie2.NO_SUMMARY),
        (None, serie2.NO_SUMMARY),
    ],
)
def test_classe_pelo_sumario(summary, expected):
    assert serie2.classify(summary) == expected


class FakeSession:
    def __init__(self, data):
        self.data = data

    def call(self, action, variables):
        return self.data


def _search(hits, total=None):
    found = [{"_source": {"dbId": i, "numero": "48", "conteudoTitle": f"DR {i}"}} for i in hits]
    return json.dumps({"timed_out": False, "hits": {"total": {"value": len(hits) if total is None else total}, "hits": found}})


def test_numeros_do_dia_nas_duas_formas_de_resposta():
    recent = {"DiarioByDiaList": {"List": [{"DiarioRepublicaId": "7", "Numero": "242", "Title": "DR 242"}]}, "Resultado": ""}
    assert DreClient(FakeSession(recent)).series2_issues("2026-12-16") == [{"id": "7", "numero": "242", "titulo": "DR 242"}]
    older = {"DiarioByDiaList": {"List": []}, "Resultado": _search([1, 2])}
    assert [issue["id"] for issue in DreClient(FakeSession(older)).series2_issues("2015-03-10")] == ["1", "2"]
    empty = {"DiarioByDiaList": {"List": []}, "Resultado": ""}
    assert DreClient(FakeSession(empty)).series2_issues("2025-06-10") == []


@pytest.mark.parametrize(
    "data",
    [
        {},
        {"DiarioByDiaList": {"List": []}, "ErrorMessage": "falhou"},
        {"DiarioByDiaList": {"List": []}, "Resultado": _search([1], total=12)},
        {"DiarioByDiaList": {"List": []}, "Resultado": "<html>"},
    ],
)
def test_resposta_incompleta_nao_passa_por_dia_vazio(data):
    with pytest.raises(DreApiError):
        DreClient(FakeSession(data)).series2_issues("2015-03-10")


class SupplementSession:
    """Um dia com mais números do que os que o motor de pesquisa devolve: os outros só têm ficha."""

    def __init__(self, total, details):
        self.total, self.details = total, details

    def call(self, action, variables):
        if action == "series2_by_date":
            return {"DiarioByDiaList": {"List": []}, "Resultado": _search([1, 2], total=self.total)}
        return {"DetalheConteudo": self.details.get(variables["Key"], {})}


def _supplement(issue_id, day="1996-12-31", series="II"):
    return {"Id": str(issue_id), "Numero": "48", "Titulo": f"DR {issue_id}", "DataPublicacao": day, "Serie": series}


def test_dia_com_mais_numeros_do_que_a_pesquisa_devolve():
    details = {f"48-1996-{i}": _supplement(i) for i in (3, 4)}
    issues = DreClient(SupplementSession(4, details)).series2_issues("1996-12-31")
    assert [issue["id"] for issue in issues] == ["1", "2", "3", "4"]
    assert issues[-1] == {"id": "4", "numero": "48", "titulo": "DR 4"}


@pytest.mark.parametrize("other", [{}, _supplement(4, day="1997-01-02"), _supplement(4, series="I")])
def test_suplementos_que_nao_perfazem_o_total_rejeitam_o_dia(other):
    details = {"48-1996-3": _supplement(3), "48-1996-4": other}
    with pytest.raises(DreApiError, match="3 número"):
        DreClient(SupplementSession(4, details)).series2_issues("1996-12-31")


def test_ato_sem_numero_no_caminho():
    entry = serie2.act_entry({"LinkSitemap": "/dr/detalhe/parecer/???-2003-3172837"})
    assert entry["id"] == "3172837"


def test_atos_do_numero_conferem_com_o_total():
    acts = [{"LinkSitemap": "/dr/detalhe/aviso/1-2015-9"}]
    assert DreClient(FakeSession({"DetalheConteudo": {"List": acts}, "Count": "1"})).issue_acts("7") == acts
    with pytest.raises(DreApiError):
        DreClient(FakeSession({"DetalheConteudo": {"List": acts}, "Count": "2"})).issue_acts("7")
    with pytest.raises(DreApiError):
        DreClient(FakeSession({})).issue_acts("7")


class FakeClient:
    def __init__(self, failing=()):
        self.failing = set(failing)
        self.asked: list[str] = []

    def series2_issues(self, iso_date):
        self.asked.append(iso_date)
        if iso_date in self.failing:
            raise FetchError("HTTP 503")
        return [{"id": iso_date, "numero": "1", "titulo": f"DR de {iso_date}"}]

    def issue_acts(self, issue_id):
        number = issue_id.replace("-", "")
        return [
            {
                "LinkSitemap": f"/dr/detalhe/aviso/1-2026-{number}1",
                "TipoDiploma": "Aviso",
                "Titulo": "Aviso n.º 1",
                "Sumario": "Regulamento de taxas",
            },
            {
                "LinkSitemap": f"/dr/detalhe/aviso/2-2026-{number}2",
                "TipoDiploma": "Aviso",
                "Titulo": "Aviso n.º 2",
                "Sumario": "Nomeação de A",
            },
        ]


def test_dias_uteis_e_fins_de_semana_completam_se():
    start, end = date(2026, 12, 7), date(2026, 12, 13)
    weekdays = list(serie2.publication_days(start, end))
    weekend = list(serie2.publication_days(start, end, weekend=True))
    assert weekdays[0] == date(2026, 12, 11) and len(weekdays) == 5
    assert sorted(weekdays + weekend) == [date(2026, 12, day) for day in range(7, 14)]


def test_indice_retoma_e_repete_o_dia_que_falhou(tmp_path):
    store = JsonlStore(tmp_path, key="dia")
    days = list(serie2.publication_days(date(2026, 12, 7), date(2026, 12, 9)))
    first = serie2.collect_index(FakeClient(failing={"2026-12-08"}), store, days)
    assert (first.saved, first.failed, first.acts, first.stopped) == (2, 1, 4, None)
    client = FakeClient()
    second = serie2.collect_index(client, store, days)
    assert client.asked == ["2026-12-08"] and (second.saved, second.skipped) == (1, 2)
    acts = list(serie2.read_index(store))
    assert len(acts) == 6 and [act["classe"] for act in acts[:2]] == [serie2.RULES, serie2.PEOPLE]


def test_indice_para_ao_fim_de_falhas_seguidas(tmp_path):
    days = list(serie2.publication_days(date(2026, 1, 1), date(2026, 3, 1)))
    client = FakeClient(failing={day.isoformat() for day in days})
    summary = serie2.collect_index(client, JsonlStore(tmp_path, key="dia"), days)
    assert summary.stopped and len(client.asked) == serie2.MAX_CONSECUTIVE_FAILURES


def test_indice_para_quando_a_fonte_fica_lenta(tmp_path):
    ticks = iter(range(0, 10_000_000, 1000))
    days = list(serie2.publication_days(date(2026, 1, 1), date(2026, 6, 1)))
    summary = serie2.collect_index(FakeClient(), JsonlStore(tmp_path, key="dia"), days, clock=lambda: next(ticks))
    assert "lento" in summary.stopped and summary.saved == serie2.SLOW_WINDOW


class FakeRecord:
    def to_dict(self):
        return {"title": "Aviso n.º 1"}


class FakeSource:
    def __init__(self, without_text=(), failing=()):
        self.without_text, self.failing = set(without_text), set(failing)
        self.asked: list[str] = []

    def collect(self, ref, *, with_relations, with_subjects):
        assert not with_relations and not with_subjects
        self.asked.append(ref)
        if ref in self.failing:
            raise FetchError("HTTP 503")
        document = SimpleNamespace(record=FakeRecord(), body="# Aviso n.º 1")
        if ref in self.without_text:
            raise NoSourceText("sem texto", document=document)
        return document


def test_textos_por_classe_com_retoma_e_atos_sem_texto(tmp_path):
    store = JsonlStore(tmp_path, key="id")
    acts = [{"id": str(n), "ref": f"/dr/detalhe/aviso/{n}", "classe": serie2.RULES, "dia": "2026-12-09"} for n in (1, 2, 3)]
    source = FakeSource(without_text={"/dr/detalhe/aviso/2"}, failing={"/dr/detalhe/aviso/3"})
    first = serie2.collect_texts(source, store, acts)
    assert (first.saved, first.without_text, first.failed) == (2, 1, 1)
    rows = [json.loads(line) for line in store.path("textos-regras-2026").read_text(encoding="utf-8").splitlines()]
    assert rows[0]["registo"] == {"title": "Aviso n.º 1"} and rows[0]["corpo"].startswith("# Aviso")
    again = FakeSource()
    second = serie2.collect_texts(again, store, acts)
    assert again.asked == ["/dr/detalhe/aviso/3"] and (second.saved, second.skipped) == (1, 2)


def test_textos_so_dos_tipos_e_classes_pedidos(tmp_path, monkeypatch, capsys):
    from leis_portugal import cli
    from leis_portugal.infrastructure.repository import Acervo

    acts = [("portaria/1-2021-11", "Fixa as regras"), ("aviso/2-2021-12", "Regulamento de taxas"), ("portaria/3-2021-13", "Nomeação de A")]
    issue = {"id": "1", "titulo": "DR", "atos": [serie2.act_entry({"LinkSitemap": f"/dr/detalhe/{ref}", "Sumario": text}) for ref, text in acts]}
    JsonlStore(tmp_path, key="dia").append("indice-2021", {"dia": "2021-03-01", "numeros": [issue]})
    monkeypatch.setattr(Acervo, "index", lambda self: {})
    asked: list[str] = []

    def fake(source, store, wanted, **options):
        asked.extend(act["ref"] for act in wanted)
        return serie2.RunSummary(saved=1)

    monkeypatch.setattr(serie2, "collect_texts", fake)
    assert cli.main(["collect", "dre-serie2", "textos", "--tipos", "portaria", "--classes", "regras", "--saida", str(tmp_path)]) == 0
    assert asked == ["/dr/detalhe/portaria/1-2021-11"]
