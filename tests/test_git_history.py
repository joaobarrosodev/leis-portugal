"""Histórico git das versões (`services/git_history.py`): um ficheiro por artigo, um commit por versão."""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

from leis_portugal.services.git_history import (
    EDITOR_NAME,
    article_slug,
    diploma_commits,
    expected_text,
    generate,
    git_timestamp,
    keep_paragraph_numbers,
    rebuild_text,
    short_act_title,
    verify,
    version_author,
    version_tree,
)


def _fragment(heading, markdown, type_=11, fragment_id=None):
    return {"fragment_id": fragment_id, "type": type_, "heading": heading, "in_force_from": None, "changed_by": [], "markdown": markdown}


def _act(number, legis_id, published):
    return {"id": f"pt:dre:{legis_id}:por", "title": f"Lei n.º {number}", "published": published, "dre_path": f"/dr/detalhe/lei/{legis_id}"}


def _history():
    # As chaves são números, como as do DRE: as repetidas na mesma versão são um defeito da fonte.
    fragments = {
        "101": _fragment("Diploma", "A Assembleia da República decreta o seguinte:", 15),
        "102": _fragment("Capítulo I — Disposições gerais", "### Capítulo I — Disposições gerais", 1),
        "103": _fragment("Artigo 1.º — Objeto", "###### Artigo 1.º — Objeto\n\nA presente lei regula X."),
        "104": _fragment("Artigo 2.º — Prazo", "###### Artigo 2.º — Prazo\n\nO prazo é de 10 dias."),
        "105": _fragment("Artigo 2.º — Prazo", "###### Artigo 2.º — Prazo\n\nO prazo é de 15 dias.\n\n> Alterado pelo/a Lei n.º 2/2001"),
        "106": _fragment("Artigo 2.º-A — Exceção", "###### Artigo 2.º-A — Exceção\n\nNão se aplica a Y."),
        "107": _fragment("Anexo — CÓDIGO", "## Anexo — CÓDIGO", 14),
        "108": _fragment("Artigo 1.º — Âmbito", "###### Artigo 1.º — Âmbito\n\nO código aplica-se a Z."),
        "109": _fragment("Artigo 9.º — Fim", "###### Artigo 9.º — Fim\n\nRevogado."),
        "110": _fragment("Assinatura", "Aprovada em 1 de janeiro de 1960.", 7),
    }
    return {
        "schema": "leis-portugal/versoes/1",
        "id": "pt:dre:100:por",
        "consolidated_url": "https://diariodarepublica.pt/dr/legislacao-consolidada/lei/2000-100",
        "versions": [
            {"date": "1960-01-10", "future": False, "acts": [], "changes": [], "fragments": ["101", "102", "103", "104", "110", "107", "108", "109"]},
            {
                "date": "2001-03-01",
                "future": False,
                "acts": [_act("2/2001", 200, "2001-02-01")],
                "changes": ["Altera Artigo 2.º", "Adita Artigo 2.º-A"],
                # O DRE às vezes devolve cada fragmento repetido: os repetidos ficam de fora.
                "fragments": ["101", "101", "102", "102", "103", "103", "105", "106", "110", "107", "108"],
            },
            {
                "date": "2099-01-01",
                "future": True,
                "acts": [_act("9/2099", 900, "2098-12-01")],
                "changes": [],
                "fragments": ["101", "103"],
            },
        ],
        "fragments": fragments,
    }


def _write_diploma(data_root: Path, history: dict, *, folder: str = "portugal/leis/2000/lei-100-2000", title: str = "Lei n.º 100/2000") -> Path:
    path = data_root / f"{folder}.versoes.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(history, ensure_ascii=False), encoding="utf-8")
    record = data_root / f"{folder}.md"
    record.write_text(f"---\nid: {history['id']}\ntitle: {title}\nsummary: Regula X\nrelationships: []\n---\n\n# {title}\n", encoding="utf-8")
    return path


@pytest.mark.parametrize(
    ("label", "slug"),
    [
        ("Artigo 1.º", "artigo-0001"),
        ("Artigo 12.º-A", "artigo-0012-a"),
        ("Artigo 2334.º", "artigo-2334"),
        ("Artigo único", "artigo-unico"),
        ("Base XII", "base-xii"),
        ("Artigo 5", "artigo-0005"),
        ("Artigo 5ºD", "artigo-0005-d"),
        ("Artigo 5.º-D", "artigo-0005-d"),
        ("Artigo 5.ºD", "artigo-0005-d"),
    ],
)
def test_nome_do_ficheiro_de_cada_artigo(label, slug):
    assert article_slug(label) == slug


def test_titulo_curto_dos_atos_da_ue():
    assert short_act_title("REGULAMENTO (UE) 2024/1157 DO PARLAMENTO EUROPEU E DO CONSELHO de 11 de abril de 2024") == "REGULAMENTO (UE) 2024/1157"
    assert short_act_title("Lei n.º 23/2012") == "Lei n.º 23/2012"


def test_versao_dividida_por_artigos_com_os_do_anexo_numa_subpasta():
    history = _history()
    tree = version_tree(history, history["versions"][1], title="Lei n.º 100/2000")
    assert sorted(tree.files) == ["anexo/artigo-0001.md", "artigo-0001.md", "artigo-0002-a.md", "artigo-0002.md", "assinatura.md", "preambulo.md"]
    assert tree.files["artigo-0002.md"].startswith("###### Artigo 2.º — Prazo\n\nO prazo é de 15 dias.")
    assert tree.repeated == 3
    assert "### Capítulo I — Disposições gerais" in tree.index
    assert "[Artigo 1.º — Âmbito](anexo/artigo-0001.md)" in tree.index


def test_indice_e_ficheiros_refazem_o_texto_da_versao():
    history = _history()
    for version in history["versions"]:
        tree = version_tree(history, version, title="Lei n.º 100/2000")
        assert rebuild_text(tree.index, tree.files.__getitem__) == expected_text(history, version, title="Lei n.º 100/2000")


def test_dois_artigos_com_o_mesmo_rotulo_nao_se_sobrepoem():
    history = _history()
    history["fragments"]["a1bis"] = _fragment("Artigo 1.º — Outro", "###### Artigo 1.º — Outro\n\nTexto.")
    version = {"date": "2000-01-01", "acts": [], "fragments": ["103", "a1bis"]}
    tree = version_tree(history, version, title="T")
    assert sorted(tree.files) == ["artigo-0001-2.md", "artigo-0001.md"]
    assert tree.collisions == 1


def test_autores_de_cada_versao():
    history = _history()
    versions = history["versions"]
    original = version_author(history, 0, versions[0], title="Lei n.º 100/2000")
    assert (original.name, original.email, original.kind) == ("Lei n.º 100/2000", "pt:dre:100:por", "original")
    amended = version_author(history, 1, versions[1], title="Lei n.º 100/2000")
    assert (amended.name, amended.email, amended.kind) == ("Lei n.º 2/2001", "pt:dre:200:por", "ato")
    two = dict(versions[1], acts=[_act("2/2001", 200, None), _act("3/2001", 300, None)])
    assert version_author(history, 1, two, title="T").name == "Lei n.º 2/2001 e mais 1 ato"
    # Sem atos numa versão posterior: o editor, não um ato inventado.
    assert version_author(history, 1, dict(versions[1], acts=[]), title="T").name == EDITOR_NAME
    # Primeira versão que já é uma alteração (o DRE não tinha o texto original): o editor.
    first = version_author(history, 0, dict(versions[0], acts=[_act("1/1999", 199, None)]), title="T")
    assert (first.name, first.kind) == (EDITOR_NAME, "inicio_consolidado")
    # UE: a primeira versão é uma consolidação (CELEX 0…), não o texto do Jornal Oficial.
    assert version_author(history, 0, dict(versions[0], celex="02013R1257-20180704"), title="T").kind == "inicio_consolidado"
    assert version_author(history, 0, dict(versions[0], celex="32013R1257"), title="T").kind == "original"


def test_datas_antes_de_1970_ficam_em_1970():
    assert git_timestamp("1966-11-25") == 12 * 3600
    assert git_timestamp("2012-08-01") == 1343822400


def test_commits_do_diploma(tmp_path):
    data_root = tmp_path / "data"
    path = _write_diploma(data_root, _history())
    result = diploma_commits(path, data_root, until="2026-12-01")
    assert [commit.date for commit in result.commits] == ["1960-01-10", "2001-03-01"]
    assert result.stats["versoes_futuras"] == 1
    assert result.stats["versoes_antes_de_1970"] == 1
    second = dict(result.commits[1].changes)
    folder = "portugal/leis/2000/lei-100-2000"
    assert second[f"{folder}/anexo/artigo-0009.md"] is None  # o artigo deixou de existir
    assert f"{folder}/artigo-0001.md" not in second  # não mudou
    assert "O prazo é de 15 dias." in second[f"{folder}/artigo-0002.md"]
    message = result.commits[1].message
    assert message.startswith("Lei n.º 100/2000: alteração pelo/a Lei n.º 2/2001\n")
    assert "https://diariodarepublica.pt/dr/detalhe/lei/200" in message
    assert f"Pasta: {folder}\nVersao: 2\nData: 2001-03-01\n" in message


def test_na_ue_uma_mudanca_so_de_formatacao_nao_muda_o_ficheiro(tmp_path):
    history = {
        "id": "eu:celex:32013R0001:por",
        "consolidated_url": "https://eur-lex.europa.eu/x",
        "versions": [
            {"date": "2013-01-01", "celex": "32013R0001", "acts": [], "changes": [], "fragments": ["a", "b"]},
            {
                "date": "2014-01-01",
                "celex": "02013R0001-20140101",
                "acts": [{"id": "eu:celex:32014R0002:por", "title": "Regulamento (UE) 2014/2", "celex": "32014R0002"}],
                "changes": ["Altera Artigo 2.º"],
                "fragments": ["a2", "b2"],
            },
        ],
        "fragments": {
            "a": _fragment("Artigo 1.º", "###### Artigo 1.º\n\nTexto  do *artigo* 1.", "artigo"),
            "a2": _fragment("Artigo 1.º", "###### Artigo 1.º\n\nTexto do artigo 1.", "artigo"),
            "b": _fragment("Artigo 2.º", "###### Artigo 2.º\n\nPrazo de 10 dias.", "artigo"),
            "b2": _fragment("Artigo 2.º", "###### Artigo 2.º\n\nPrazo de 20 dias.", "artigo"),
        },
    }
    data_root = tmp_path / "data"
    path = _write_diploma(data_root, history, folder="european_union/regulations/2013/regulamento-ue-2013-1", title="Regulamento (UE) n.º 1/2013")
    result = diploma_commits(path, data_root, until="2026-12-01")
    changed = {name.rsplit("/", 1)[-1] for name, _ in result.commits[1].changes}
    assert "artigo-0002.md" in changed and "artigo-0001.md" not in changed
    assert result.stats["ficheiros_so_formatacao"] == 1


@pytest.mark.skipif(shutil.which("git") is None, reason="precisa do git")
def test_repositorio_gerado_responde_ao_blame_e_ao_log(tmp_path):
    data_root = tmp_path / "data"
    _write_diploma(data_root, _history())
    output = tmp_path / "historico"
    stats = generate(data_root, output, until="2026-12-01", workers=1, readme=lambda stats: f"# Histórico\n\n{stats['commits']} commits\n")
    assert stats["commits"] == 2
    folder = "portugal/leis/2000/lei-100-2000"

    def git(*args):
        return subprocess.run(["git", "-C", str(output), *args], check=True, capture_output=True, text=True).stdout

    blame = git("blame", "--line-porcelain", f"{folder}/artigo-0002.md")
    authors = {line[len("author ") :] for line in blame.splitlines() if line.startswith("author ")}
    assert authors == {"Lei n.º 100/2000", "Lei n.º 2/2001"}  # o título é do original; o prazo, da alteração
    prazo = blame.split("O prazo é de 15 dias.")[0].rsplit("\nauthor ", 1)[1].split("\n")[0]
    assert prazo == "Lei n.º 2/2001"
    log = git("log", "--follow", "--format=%an|%ad", "--date=short", "--", f"{folder}/artigo-0002.md").splitlines()
    assert log == ["Lei n.º 2/2001|2001-03-01", "Lei n.º 100/2000|1970-01-01"]
    assert (output / "README.md").read_text(encoding="utf-8").startswith("# Histórico")
    checked, failures = verify(output, data_root, until="2026-12-01")
    assert failures == []
    assert checked["texto_igual"] == 2 and checked["autor_certo"] == 2


def test_versao_com_varios_atos_separa_os_artigos_pelo_ato_das_notas(tmp_path):
    history = _history()
    retificacao = {"id": "pt:dre:201:por", "title": "Declaração de Retificação n.º 1/2001", "published": "2001-02-20",
                   "dre_path": "/dr/detalhe/declaracao-retificacao/201"}
    lei = _act("2/2001", 200, "2001-02-01")
    history["versions"][1]["acts"] = [retificacao, lei]
    history["fragments"]["105"]["markdown"] = (
        "###### Artigo 2.º — Prazo\n\nO prazo é de 15 dias.\n\n"
        "> Alterado pelo/a Artigo 1.º do/a [Lei n.º 2/2001](https://diariodarepublica.pt/dr/detalhe/lei/200), em vigor a partir de 2001-03-01"
    )
    data_root = tmp_path / "data"
    path = _write_diploma(data_root, history)
    result = diploma_commits(path, data_root, until="2026-12-01")
    assert [(commit.date, commit.author.name) for commit in result.commits] == [
        ("1960-01-10", "Lei n.º 100/2000"),
        ("2001-03-01", "Lei n.º 2/2001"),
        ("2001-03-01", "Declaração de Retificação n.º 1/2001 e mais 1 ato"),
    ]
    folder = "portugal/leis/2000/lei-100-2000"
    assert [name for name, _ in result.commits[1].changes] == [f"{folder}/artigo-0002.md"]
    assert f"{folder}/artigo-0002.md" not in dict(result.commits[2].changes)
    assert result.stats["commits_separados_por_ato"] == 1


def test_divisao_comum_com_o_tipo_de_anexo_nao_abre_subpasta():
    history = _history()
    history["fragments"]["pf"] = _fragment("Princípios fundamentais", "## Princípios fundamentais", 14)
    history["fragments"]["rg"] = _fragment("Regulamento — Do serviço", "## Regulamento — Do serviço", 14)
    tree = version_tree(history, {"date": "2000-01-01", "acts": [], "fragments": ["pf", "103", "rg", "108"]}, title="T")
    assert sorted(tree.files) == ["artigo-0001.md", "regulamento/artigo-0001.md"]


def test_artigo_fica_no_mesmo_ficheiro_quando_a_primeira_versao_nao_tem_o_anexo(tmp_path):
    """Na primeira versão de muitos diplomas o DRE não tem o fragmento «Anexo»: os artigos do
    anexo ficam com o nome que têm na versão mais recente, pelo identificador do DRE."""
    fragments = {
        "d1": _fragment("Artigo 1.º", "###### Artigo 1.º\n\nÉ aprovado o regulamento anexo.", fragment_id="10"),
        "d2": _fragment("Artigo 2.º", "###### Artigo 2.º\n\nEntra em vigor amanhã.", fragment_id="11"),
        "r3": _fragment("Artigo 3.º", "###### Artigo 3.º\n\nDefinições.", fragment_id="12"),
        "r3b": _fragment("Artigo 3.º", "###### Artigo 3.º\n\nDefinições novas.", fragment_id="12"),
        "anx": _fragment("Anexo", "## Anexo", 14, fragment_id="13"),
        "r1": _fragment("Artigo 1.º", "###### Artigo 1.º\n\nObjeto do regulamento.", fragment_id="14"),
    }
    history = {
        "id": "pt:dre:300:por",
        "versions": [
            {"date": "1960-01-01", "acts": [], "changes": [], "fragments": ["d1", "d2", "r3"]},
            {"date": "1980-01-01", "acts": [_act("1/80", 80, None)], "changes": [], "fragments": ["d1", "d2", "anx", "r1", "r3b"]},
        ],
        "fragments": fragments,
    }
    data_root = tmp_path / "data"
    path = _write_diploma(data_root, history, folder="portugal/decretos/1960/decreto-1")
    result = diploma_commits(path, data_root, until="2026-12-01")
    first = {name.rsplit("decreto-1/", 1)[1] for name, _ in result.commits[0].changes}
    assert "anexo/artigo-0003.md" in first and "artigo-0003.md" not in first
    second = dict(result.commits[1].changes)
    assert not [name for name, content in second.items() if content is None]  # nada apagado, nada renomeado
    assert result.stats["fragmentos_dre_em_mais_de_um_ficheiro"] == 0
    assert result.stats["fragmentos_com_o_nome_da_versao_recente"] == 1


def test_versao_em_que_aparecem_os_artigos_fica_do_editor(tmp_path):
    """O DRE às vezes dá o texto original num só bloco e as versões seguintes em artigos:
    o commit dessa passagem não pode atribuir o texto todo ao ato da versão."""
    fragments = {
        "bloco": _fragment(None, "Artigo 1.º Objeto.\n\nArtigo 2.º Prazo de 10 dias.", None),
        "a1": _fragment("Artigo 1.º", "###### Artigo 1.º\n\nObjeto.", fragment_id="1"),
        "a2": _fragment("Artigo 2.º", "###### Artigo 2.º\n\nPrazo de 20 dias.", fragment_id="2"),
    }
    history = {
        "id": "pt:dre:400:por",
        "versions": [
            {"date": "1990-01-01", "acts": [], "changes": [], "fragments": ["bloco"]},
            {"date": "2000-01-01", "acts": [_act("5/2000", 500, None)], "changes": ["Altera Artigo 2.º"], "fragments": ["a1", "a2"]},
        ],
        "fragments": fragments,
    }
    data_root = tmp_path / "data"
    path = _write_diploma(data_root, history, folder="portugal/leis/1990/lei-4-90")
    result = diploma_commits(path, data_root, until="2026-12-01")
    assert [commit.author.kind for commit in result.commits] == ["original", "mudanca_de_estrutura"]
    assert result.commits[1].author.name == EDITOR_NAME
    assert "Lei n.º 5/2000" in result.commits[1].message
    assert result.stats["mudanca_de_estrutura_em_vez_de_ato"] == 1


@pytest.mark.skipif(shutil.which("git") is None, reason="precisa do git")
def test_duas_versoes_na_mesma_data_conferem_cada_uma_com_o_seu_commit(tmp_path):
    """O original e uma retificação em vigor no mesmo dia: duas versões com a mesma data."""
    history = _history()
    history["versions"][1]["date"] = "1960-01-10"
    data_root = tmp_path / "data"
    _write_diploma(data_root, history)
    output = tmp_path / "historico"
    generate(data_root, output, until="2026-12-01", workers=1)
    checked, failures = verify(output, data_root, until="2026-12-01")
    assert failures == []
    assert checked["texto_igual"] == 2 and checked["autor_certo"] == 2


def test_na_ue_dois_fragmentos_iguais_em_sitios_diferentes_ficam_os_dois():
    history = {
        "id": "eu:celex:32000R0001:por",
        "fragments": {
            "h1": _fragment("ANEXO I", "## ANEXO I", "divisao"),
            "h2": _fragment("ANEXO II", "## ANEXO II", "divisao"),
            "nota": _fragment("Notas", "## Notas\n\nVer o ponto 1.", "divisao"),
        },
    }
    version = {"date": "2000-01-01", "fragments": ["h1", "nota", "h2", "nota"]}
    tree = version_tree(history, version, title="T")
    assert sorted(tree.files) == ["anexo-i/notas.md", "anexo-ii/notas.md"]
    assert tree.repeated == 0
    assert rebuild_text(tree.index, tree.files.__getitem__) == expected_text(history, version, title="T")


def test_paragrafo_que_so_muda_na_forma_do_numero_fica_como_estava():
    old = "###### Artigo 578.º\n\n1. Os requisitos da cessão.\n\n2. A cessão de créditos hipotecários."
    new = "###### Artigo 578.º\n\n1- Os requisitos da cessão.\n\n2 - A cessão de créditos hipotecários, registada.\n\n> Alterado"
    text, kept = keep_paragraph_numbers(old, new)
    assert kept == 1
    assert text == "###### Artigo 578.º\n\n1. Os requisitos da cessão.\n\n2 - A cessão de créditos hipotecários, registada.\n\n> Alterado"
    # A pontuação do texto conta: uma vírgula nova é uma alteração.
    assert keep_paragraph_numbers("1. A, B e C.", "1 - A B e C.") == ("1 - A B e C.", 0)
