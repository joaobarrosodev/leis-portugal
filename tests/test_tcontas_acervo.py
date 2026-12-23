from __future__ import annotations

from pathlib import Path

import pytest

from leis_portugal.infrastructure.markdown import read_markdown_record
from leis_portugal.infrastructure.repository import Acervo
from leis_portugal.services.tcontas_acervo import NotCleaned, save_all, to_record


def item(**overrides) -> dict:
    # Nomes inventados.
    base = {
        "id": "pt:tcontas:sentencas-3s:77",
        "colecao": "sentencas-3s",
        "tribunal": "Tribunal de Contas",
        "item_id": 77,
        "url": "https://www.tcontas.pt/pt-pt/ProdutosTC/Sentencas/3s/Documents/2019/st005-2019-3s.pdf",
        "tipo": "Sentença",
        "numero": "5/2019",
        "processo": "3/2018-JRF",
        "relator": "Albertina Quaresma Vilar",
        "data": "2019-03-14",
        "seccao": None,
        "entidade": "Município de Vila Nova de Exemplo",
        "categoria": None,
        "titulo_original": "Sentença nº 5/2019 - 3ª Secção<br>de 2019-03-14",
        "texto": "O demandado F... T... C..., residente em [morada], era vereador.",
        "sha256": "a" * 64,
        "modificado_na_fonte": "2019-04-01T10:00:00Z",
        "recolhido_em": "2026-12-20T10:00:00+00:00",
        "anonimizacao": {"corte_duro": 3},
    }
    base.update(overrides)
    return base


def test_um_registo_por_limpar_e_recusado() -> None:
    with pytest.raises(NotCleaned):
        to_record(item(anonimizacao={"substituicoes": 2}))


def test_grava_na_pasta_da_colecao_com_o_pdf_ligado(repo_root: Path) -> None:
    acervo = Acervo(repo_root)
    summary = save_all(acervo, [item(), item(id="pt:tcontas:sentencas-3s:78", item_id=78, texto="  ")])
    assert summary.read == 2 and summary.without_text == 1 and summary.written == 1
    path = repo_root / "data/jurisprudencia/tribunal-contas/sentencas-3s/2019/sentenca-5-2019-77.md"
    metadata, body = read_markdown_record(path)
    assert metadata["document_type"] == "sentenca-tribunal-contas"
    assert metadata["source"]["official_url"].endswith("st005-2019-3s.pdf")
    assert "Relator: Albertina Quaresma Vilar" in metadata["notes"]
    assert any("Dados de particulares cortados" in note for note in metadata["notes"])
    assert body.lstrip().startswith("# Sentença do Tribunal de Contas n.º 5/2019")
    assert "F... T... C..." in body and "[morada]" in body


def test_o_mesmo_numero_em_coleccoes_diferentes_nao_colide(repo_root: Path) -> None:
    acervo = Acervo(repo_root)
    other = item(id="pt:tcontas:sentencas-1s:77", colecao="sentencas-1s", url="https://www.tcontas.pt/x.pdf")
    summary = save_all(acervo, [item(), other])
    assert summary.written == 2
    assert len({result.path for result in summary.results}) == 2
