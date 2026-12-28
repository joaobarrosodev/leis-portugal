"""collect dre | eurlex | eurlex-lista | eurlex-lote | eurlex-lote-gravar | eurlex-sem-pt | eurlex-traducao | dre-consolidated | dre-ocr | cnpd | tc | parlamento | dgsi | tcontas | joram | joacores | camaras | dre-serie2 | dre-serie2-diaria | tjue | pgr"""

from __future__ import annotations

import json
import sys
from datetime import date
from pathlib import Path

from leis_portugal.cli.output import acervo, progress, read_failures, warn, write_failures
from leis_portugal.domain.identifiers import pt_record_id
from leis_portugal.errors import NoSourceText
from leis_portugal.infrastructure.repository import ENTITIES_SCOPE, PARLIAMENT_SCOPE
from leis_portugal.infrastructure.sitemap_cache import CachedSitemapClient
from leis_portugal.services import dre_ocr, dre_serie2_diaria, eu_translation, eurlex_lote, joacores_registos, limpeza_serie2
from leis_portugal.services.common import carry_failures, confirmed_gap, failures_to_treat, within_access_grace, within_source_grace
from leis_portugal.services.coverage import TypeCoverage, sitemap_coverage, write_coverage
from leis_portugal.services.decisions import CnpdIngestion, DecisionRunSummary, ParlamentoIngestion, TcIngestion, ids_without_text
from leis_portugal.services.dre import DreIngestion, imported_references
from leis_portugal.services.eu_versions import collect_eu_versions
from leis_portugal.services.eurlex import EurLexIngestion
from leis_portugal.services.referenced import missing_references, referenced_refs
from leis_portugal.services.versions import collect_versions, entries_for_urls, merge_failures
from leis_portugal.sources import camaras, cnpd, dgsi, joacores, joram, parlamento, pgr, tc, tcontas, tjue
from leis_portugal.sources.dre import serie2 as dre_serie2
from leis_portugal.sources.dre.client import DreApiError, DreClient, DreEmptyRecord, dre_id_from_ref, split_sitemap_ref
from leis_portugal.sources.dre.consolidated import parse_sitemap
from leis_portugal.sources.pdftext import extractor_available


def register(commands) -> None:
    collect = commands.add_parser("collect", help="Recolher documentos de uma fonte oficial.")
    sources = collect.add_subparsers(dest="source", required=True)

    dre = sources.add_parser("dre", help="Recolher diplomas do Diário da República (por data, por caminho ou os que faltam no acervo).")
    target = dre.add_mutually_exclusive_group(required=True)
    target.add_argument("--date", type=date.fromisoformat, help="Data de publicação (AAAA-MM-DD).")
    target.add_argument("--from", dest="date_from", type=date.fromisoformat, help="Início do intervalo (AAAA-MM-DD); usar com --to.")
    target.add_argument("--ref", help="Caminho DRE de um diploma, por exemplo /dr/detalhe/lei/29-2026-1135578391.")
    target.add_argument(
        "--refs",
        type=Path,
        metavar="FICHEIRO",
        help="Recolher de novo os diplomas de uma lista: um caminho DRE por linha, ou JSONL com o campo dre_path.",
    )
    target.add_argument(
        "--imported", action="store_true", help="Recolher de novo do DRE os registos que ainda têm o texto da importação inicial."
    )
    target.add_argument(
        "--missing", action="store_true", help="Comparar o acervo com os sitemaps do DRE e recolher os documentos em falta."
    )
    target.add_argument(
        "--referenced", action="store_true", help="Recolher os diplomas do DRE referidos por documentos do acervo e ainda sem registo."
    )
    dre.add_argument("--to", dest="date_to", type=date.fromisoformat, help="Fim do intervalo (inclusive; por omissão: hoje).")
    dre.add_argument("--no-relations", action="store_true", help="Não recolher alterações e retificações (análise jurídica).")
    dre.add_argument("--no-subjects", action="store_true", help="Não recolher os descritores temáticos.")
    dre.add_argument("--workers", type=int, default=1, help="Sessões DRE em paralelo (por omissão: 1).")
    dre.add_argument(
        "--limit", type=int, default=None, help="Com --refs, --imported, --missing ou --referenced: recolher no máximo N diplomas."
    )
    dre.add_argument(
        "--types", default=None, help="Com --imported ou --missing: só estes tipos, separados por vírgulas (p. ex. lei,decreto-lei)."
    )
    dre.add_argument(
        "--all", action="store_true", help="Com --missing: recolher também os tipos sobretudo da 2.ª Série (despachos, avisos...)."
    )
    dre.add_argument("--dry-run", action="store_true", help="Com --missing ou --referenced: só contar, sem recolher.")
    dre.add_argument(
        "--only-missing",
        action="store_true",
        help="Com --date ou --from: recolher só os diplomas listados que ainda não estão no acervo (para varrer muitos anos).",
    )
    dre.add_argument(
        "--listed-on",
        type=date.fromisoformat,
        default=None,
        metavar="AAAA-MM-DD",
        help="Com --ref: se a página do diploma vier vazia no DRE, gravá-lo só com os dados da lista do Diário da República "
        "desse dia (número, data, emissor e sumário). Não substitui um registo que já exista.",
    )
    dre.set_defaults(handler=collect_dre)

    eurlex = sources.add_parser("eurlex", help="Recolher atos da UE via EUR-Lex/CELLAR.")
    eu_target = eurlex.add_mutually_exclusive_group(required=True)
    eu_target.add_argument("--celex", help="Identificador CELEX, por exemplo 32016R0679.")
    eu_target.add_argument(
        "--from", dest="date_from", type=date.fromisoformat, help="Atos publicados no JO a partir desta data (AAAA-MM-DD)."
    )
    eu_target.add_argument("--date", type=date.fromisoformat, help="Atos publicados no JO numa data (AAAA-MM-DD).")
    eu_target.add_argument("--referenced", action="store_true", help="Atos da UE referidos por documentos do acervo e ainda em falta.")
    eu_target.add_argument("--existing", action="store_true", help="Voltar a recolher todos os atos da UE já presentes no acervo.")
    eurlex.add_argument("--to", dest="date_to", type=date.fromisoformat, help="Fim do intervalo (inclusive; por omissão: hoje).")
    eurlex.add_argument(
        "--reread-days",
        type=int,
        default=0,
        help="Com --from ou --date: reler também a lista dos N dias anteriores e recolher o que falta no acervo, "
        "com os atos que ficaram em reports/eurlex_dates_failures.jsonl.",
    )
    eurlex.add_argument(
        "--source-grace",
        type=int,
        default=0,
        help="Com --from ou --date: um ato que falha há menos de N dias fica como aviso, e só depois dá código de saída 1.",
    )
    eurlex.add_argument("--types", default="RLD", help="Tipos CELEX: R (regulamentos), L (diretivas), D (decisões). Por omissão: RLD.")
    eurlex.add_argument("--limit", type=int, default=None, help="Com --referenced: recolher no máximo N atos (os mais referidos primeiro).")
    eurlex.add_argument("--min-references", type=int, default=1, help="Com --referenced: só atos referidos por pelo menos N diplomas.")
    eurlex.add_argument("--workers", type=int, default=1, help="Recolhas em paralelo (por omissão: 1; recomendado no máximo 4).")
    eurlex.add_argument("--no-consolidated", action="store_true", help="Usar sempre o texto do JO, mesmo que exista versão consolidada.")
    eurlex.add_argument("--language", default="por", help="Língua da expressão CELLAR (por omissão: por).")
    eurlex.set_defaults(handler=collect_eurlex)

    eu_list = sources.add_parser(
        "eurlex-lista", help="Listar os atos da UE que o CELLAR tem e o acervo não, com a vigência e a língua disponível."
    )
    eu_list.add_argument("--saida", type=Path, required=True, help="Ficheiro .jsonl a escrever; as respostas ficam ao lado, em <nome>.partes/, para retomar.")
    eu_list.add_argument("--de", type=int, default=1950, help="Primeiro ano (por omissão: 1950).")
    eu_list.add_argument("--ate", type=int, default=date.today().year, help="Último ano (por omissão: o atual).")
    eu_list.add_argument("--passagens", type=int, default=2, help="Vezes que se faz cada consulta (por omissão: 2).")
    eu_list.add_argument("--workers", type=int, default=1, help="Consultas em paralelo (no máximo 4).")
    eu_list.set_defaults(handler=collect_eurlex_list)

    eu_batch = sources.add_parser(
        "eurlex-lote", help="Descarregar em bruto os atos de uma lista de eurlex-lista, em grupos de 50. Retoma onde parou."
    )
    eu_batch.add_argument("--lista", type=Path, required=True, help="Ficheiro .jsonl de eurlex-lista.")
    eu_batch.add_argument("--destino", type=Path, required=True, help="Pasta fora do repositório: os textos podem trazer nomes de pessoas.")
    eu_batch.add_argument("--grupos", type=int, default=None, help="Tratar no máximo N grupos.")
    eu_batch.add_argument("--workers", type=int, default=1, help="Descargas em paralelo (no máximo 4).")
    eu_batch.set_defaults(handler=collect_eurlex_batch)

    eu_store = sources.add_parser("eurlex-lote-gravar", help="Gravar no acervo atos descarregados por eurlex-lote, depois da triagem de nomes. Sem rede.")
    eu_store.add_argument("--origem", type=Path, required=True, help="Pasta de destino de eurlex-lote.")
    eu_store.add_argument("--celex", type=Path, required=True, help="Ficheiro com os CELEX a gravar, um por linha: só os que passaram a triagem.")
    eu_store.add_argument("--workers", type=int, default=4, help="Processos em paralelo (por omissão: 4).")
    eu_store.set_defaults(handler=store_eurlex_batch)

    without_pt = sources.add_parser(
        "eurlex-sem-pt",
        help="Descarregar noutra língua (inglês, francês…) os atos da UE em vigor sem versão portuguesa, para tradução.",
    )
    without_pt.add_argument(
        "--celex",
        action="append",
        default=None,
        help="CELEX (repetível); por omissão, os 'sem_texto_na_fonte' de reports/eurlex_em_vigor_failures.jsonl.",
    )
    without_pt.add_argument("--workers", type=int, default=4, help="Sessões CELLAR em paralelo (por omissão: 4).")
    without_pt.set_defaults(handler=collect_eurlex_without_pt)

    translation = sources.add_parser(
        "eurlex-traducao",
        help="Gravar no acervo as traduções PT-PT (.cache/ue-traduzir/<CELEX>.pt.md) dos atos da UE sem versão portuguesa.",
    )
    translation.add_argument(
        "--tradutor", required=True, help="Quem traduziu, para a nota do registo (p. ex. 'Claude (claude-sonnet-5-6)')."
    )
    translation.set_defaults(handler=collect_eurlex_translation)

    eu_history = sources.add_parser(
        "eurlex-consolidated", help="Histórico de versões consolidadas dos atos da UE já presentes no acervo (EUR-Lex)."
    )
    eu_history.add_argument(
        "--celex", action="append", default=None, help="CELEX de um ato (repetível); por omissão, todos os atos da UE do acervo."
    )
    eu_history.add_argument("--limit", type=int, default=None, help="Verificar no máximo N atos.")
    eu_history.add_argument("--workers", type=int, default=4, help="Sessões CELLAR em paralelo (por omissão: 4).")
    eu_history.set_defaults(handler=collect_eurlex_consolidated)

    consolidated = sources.add_parser(
        "dre-consolidated", help="Histórico de versões consolidadas do DRE (uma versão por data de entrada em vigor)."
    )
    consolidated.add_argument(
        "--url", action="append", default=None, help="Ligação de legislação consolidada (repetível); por omissão, todo o sitemap do DRE."
    )
    consolidated.add_argument("--stale", action="store_true", help="Só os diplomas cuja data de atualização no sitemap mudou.")
    consolidated.add_argument("--limit", type=int, default=None, help="Recolher no máximo N diplomas.")
    consolidated.add_argument(
        "--oldest",
        type=int,
        default=None,
        help="Recolher os N diplomas recolhidos há mais tempo (rotação: apanha o que o DRE muda sem mudar o sitemap).",
    )
    consolidated.add_argument(
        "--priority",
        default=None,
        help="Com --oldest: ficheiro com caminhos de .md (um por linha, # para comentários) que passam à frente quando a última recolha tem mais de 7 dias.",
    )
    consolidated.add_argument(
        "--max-minutes",
        type=float,
        default=None,
        help="Parar de começar diplomas novos ao fim de M minutos (os que faltam ficam para a corrida seguinte).",
    )
    consolidated.add_argument("--workers", type=int, default=2, help="Sessões DRE em paralelo (por omissão: 2).")
    consolidated.set_defaults(handler=collect_consolidated)

    ocr_parser = sources.add_parser(
        "dre-ocr", help="Texto por OCR dos diplomas que o DRE só tem em PDF (digitalizações; macOS, fora de um sandbox)."
    )
    ocr_parser.add_argument(
        "--status",
        action="append",
        default=None,
        help="Só os registos com este estado de vigência (repetível; p. ex. in_force); por omissão, todos.",
    )
    ocr_parser.add_argument("--paths", type=str, default=None, help="Ficheiro com os caminhos dos registos a tratar (um por linha).")
    ocr_parser.add_argument("--limit", type=int, default=None, help="Tratar no máximo N registos.")
    ocr_parser.add_argument("--workers", type=int, default=4, help="Descargas e OCR em paralelo (por omissão: 4).")
    ocr_parser.add_argument("--retry-rejected", action="store_true", help=f"Tentar de novo os registos de {dre_ocr.REJECTED_FILE}.")
    ocr_parser.set_defaults(handler=collect_dre_ocr)

    cnpd_parser = sources.add_parser(
        "cnpd", help="Recolher decisões da CNPD (pareceres, deliberações, diretrizes, registos, autorizações...)."
    )
    cnpd_parser.add_argument(
        "--types",
        default=",".join(cnpd.TYPES),
        help=f"Tipos, separados por vírgulas, pela ordem de recolha (por omissão: {','.join(cnpd.TYPES)}).",
    )
    cnpd_parser.add_argument("--from-year", type=int, default=cnpd.FIRST_YEAR, help=f"Primeiro ano (por omissão: {cnpd.FIRST_YEAR}).")
    cnpd_parser.add_argument("--to-year", type=int, default=date.today().year, help="Último ano (por omissão: o atual).")
    cnpd_parser.add_argument("--limit", type=int, default=None, help="Recolher no máximo N decisões.")
    cnpd_parser.add_argument("--refresh", action="store_true", help="Descarregar de novo as decisões já gravadas.")
    cnpd_parser.add_argument(
        "--without-text",
        action="store_true",
        help="Só as decisões já gravadas sem texto (PDF digitalizado), para as tratar de novo com OCR.",
    )
    cnpd_parser.set_defaults(handler=collect_cnpd)

    tc_parser = sources.add_parser("tc", help="Recolher acórdãos do Tribunal Constitucional (do ano mais recente para o mais antigo).")
    tc_parser.add_argument(
        "--from-year",
        type=int,
        default=None,
        help=f"Ano mais antigo (por omissão: {tc.FIRST_YEAR}; {tc.SUMARIAS.first_year} nas decisões sumárias).",
    )
    tc_parser.add_argument("--to-year", type=int, default=date.today().year, help="Ano mais recente (por omissão: o atual).")
    tc_parser.add_argument("--limit", type=int, default=None, help="Recolher no máximo N acórdãos.")
    tc_parser.add_argument("--refresh", action="store_true", help="Descarregar de novo os acórdãos já gravados.")
    tc_parser.add_argument(
        "--sumarias",
        action="store_true",
        help="Recolher as decisões sumárias (desde 1998) em vez dos acórdãos; falhas em reports/tc_sumarias_failures.jsonl.",
    )
    tc_parser.add_argument(
        "--access-grace",
        type=int,
        default=0,
        metavar="DIAS",
        help="Uma falha de acesso ao site só dá código de saída 1 quando dura há DIAS dias seguidos ou mais "
        "(por omissão 0: conta logo). Na atualização diária, o site recusa por vezes a ligação aos servidores do GitHub.",
    )
    tc_parser.set_defaults(handler=collect_tc)

    ar_parser = sources.add_parser(
        "parlamento",
        help="Recolher iniciativas legislativas dos dados abertos da Assembleia da República, com o texto e a tramitação.",
    )
    ar_parser.add_argument(
        "--legislaturas",
        default=None,
        help="Legislaturas, em numeração romana e separadas por vírgulas (por omissão: todas, da mais recente para a mais antiga).",
    )
    ar_parser.add_argument(
        "--tipos",
        default=",".join(parlamento.LEGISLATIVE_TYPES),
        help=f"Tipos de iniciativa, separados por vírgulas, pela ordem de recolha, ou «todos» (por omissão: {','.join(parlamento.LEGISLATIVE_TYPES)}).",
    )
    ar_parser.add_argument("--limit", type=int, default=None, help="Recolher no máximo N iniciativas.")
    ar_parser.add_argument("--refresh", action="store_true", help="Descarregar de novo as iniciativas já gravadas.")
    ar_parser.add_argument("--sem-texto", action="store_true", help="Não descarregar o texto de cada iniciativa (só a tramitação).")
    ar_parser.add_argument(
        "--refazer-sem-texto",
        action="store_true",
        help="Só as iniciativas já gravadas cujo documento não deu texto (p. ex. uma descarga cortada a meio), para as tratar de novo.",
    )
    ar_parser.add_argument(
        "--ids",
        type=Path,
        default=None,
        metavar="FICHEIRO",
        help="Só as iniciativas cujo id (pt:ar:iniciativa:N) está no ficheiro, uma por linha, descarregadas de novo.",
    )
    ar_parser.add_argument(
        "--religar",
        action="store_true",
        help="Sem rede: ligar as iniciativas já gravadas (alvos pt:numero:…) aos registos das leis que entretanto existem no acervo.",
    )
    ar_parser.set_defaults(handler=collect_parlamento)

    dgsi_parser = sources.add_parser(
        "dgsi",
        help="Recolher acórdãos do dgsi.pt (IGFEJ) para uma pasta local fora do git; não escreve no data/.",
    )
    dgsi_parser.add_argument(
        "--tribunais",
        default=",".join(dgsi.COMMON_COURTS),
        help=f"Bases, separadas por vírgulas, ou «todas» (por omissão, o STJ e as Relações: {','.join(dgsi.COMMON_COURTS)}; "
        f"todas: {','.join(dgsi.BASES)}).",
    )
    dgsi_parser.add_argument("--desde", type=date.fromisoformat, default=None, help="Só os acórdãos desta data em diante (AAAA-MM-DD).")
    dgsi_parser.add_argument("--limit", type=int, default=None, help="Recolher no máximo N acórdãos nesta corrida.")
    dgsi_parser.add_argument(
        "--saida",
        type=Path,
        default=None,
        help="Pasta dos ficheiros JSONL (por omissão: recolhas/dgsi na raiz do repositório, que o git ignora).",
    )
    dgsi_parser.add_argument(
        "--intervalo",
        type=float,
        default=dgsi.MIN_INTERVAL,
        help=f"Segundos entre pedidos (por omissão {dgsi.MIN_INTERVAL:g}; não se recomenda menos).",
    )
    dgsi_parser.add_argument("--contar", action="store_true", help="Só mostrar quantos acórdãos tem cada base (um pedido por base).")
    dgsi_parser.set_defaults(handler=collect_dgsi)

    tcontas_parser = sources.add_parser(
        "tcontas",
        help="Recolher acórdãos, sentenças e decisões do Tribunal de Contas para uma pasta local fora do git; não escreve no data/.",
    )
    tcontas_parser.add_argument(
        "--colecoes", default="todas",
        help=f"Coleções, separadas por vírgulas, ou «todas» (válidas: {','.join(tcontas.COLLECTIONS)}).",
    )
    tcontas_parser.add_argument("--limit", type=int, default=None, help="Recolher no máximo N documentos nesta corrida.")
    tcontas_parser.add_argument(
        "--saida", type=Path, default=None,
        help="Pasta dos ficheiros JSONL (por omissão: recolhas/tcontas na raiz do repositório, que o git ignora).",
    )
    tcontas_parser.add_argument(
        "--intervalo", type=float, default=tcontas.MIN_INTERVAL,
        help=f"Segundos entre pedidos (por omissão {tcontas.MIN_INTERVAL:g}; não se recomenda menos).",
    )
    tcontas_parser.add_argument("--contar", action="store_true", help="Só mostrar quantos documentos tem cada coleção.")
    tcontas_parser.set_defaults(handler=collect_tcontas)

    pgr_parser = sources.add_parser(
        "pgr",
        help="Recolher os pareceres do Conselho Consultivo da PGR para uma pasta local fora do git; não escreve no data/.",
    )
    pgr_parser.add_argument("--limit", type=int, default=None, help="Recolher no máximo N pareceres nesta corrida.")
    pgr_parser.add_argument(
        "--saida", type=Path, default=None,
        help="Pasta do ficheiro JSONL (por omissão: recolhas/pgr na raiz do repositório, que o git ignora).",
    )
    pgr_parser.add_argument(
        "--intervalo", type=float, default=pgr.MIN_INTERVAL,
        help=f"Segundos entre pedidos (por omissão {pgr.MIN_INTERVAL:g}; não se recomenda menos).",
    )
    pgr_parser.add_argument("--contar", action="store_true", help="Só mostrar quantos pareceres tem a lista (dois pedidos).")
    pgr_parser.set_defaults(handler=collect_pgr)

    tjue_parser = sources.add_parser(
        "tjue",
        help="Recolher acórdãos, despachos e conclusões dos tribunais da UE para uma pasta local fora do git; não escreve no data/.",
    )
    tjue_parser.add_argument(
        "--tipos", default="CJ,TJ,FJ",
        help=f"Tipos, separados por vírgulas, ou «todos» (por omissão, os acórdãos; válidos: {','.join(tjue.KINDS)}).",
    )
    tjue_parser.add_argument(
        "--anos", default=None, help=f"Anos do processo, por exemplo 2026 ou 2000-2026 (por omissão, desde {tjue.FIRST_YEAR})."
    )
    tjue_parser.add_argument("--limit", type=int, default=None, help="Recolher no máximo N documentos nesta corrida.")
    tjue_parser.add_argument("--workers", type=int, default=4, help="Sessões CELLAR em paralelo (por omissão, e no máximo: 4).")
    tjue_parser.add_argument(
        "--saida", type=Path, default=None,
        help="Pasta dos ficheiros (por omissão: recolhas/tjue na raiz do repositório, que o git ignora).",
    )
    tjue_parser.add_argument("--contar", action="store_true", help="Só mostrar o que já está recolhido, por estado e língua.")
    tjue_parser.set_defaults(handler=collect_tjue)

    camaras_parser = sources.add_parser(
        "camaras",
        help="Recolher os regulamentos dos sites das câmaras municipais para uma pasta local fora do git; não escreve no data/.",
    )
    camaras_parser.add_argument(
        "--municipios", default="todos",
        help=f"Câmaras, separadas por vírgulas, ou «todos» (válidas: {','.join(camaras.SITES)}).",
    )
    camaras_parser.add_argument("--limit", type=int, default=None, help="Recolher no máximo N documentos por câmara nesta corrida.")
    camaras_parser.add_argument(
        "--saida", type=Path, default=None,
        help="Pasta dos ficheiros JSONL (por omissão: recolhas/camaras na raiz do repositório, que o git ignora).",
    )
    camaras_parser.add_argument(
        "--intervalo", type=float, default=camaras.MIN_INTERVAL,
        help=f"Segundos entre pedidos (por omissão {camaras.MIN_INTERVAL:g}; não se recomenda menos).",
    )
    camaras_parser.set_defaults(handler=collect_camaras)

    joram_parser = sources.add_parser(
        "joram",
        help="Recolher as séries e as separatas do JORAM (Madeira) para uma pasta local fora do git; não escreve no data/.",
    )
    joram_parser.add_argument(
        "--series", default=",".join(joram.SERIES),
        help=f"Séries, separadas por vírgulas (por omissão, todas: {','.join(joram.SERIES)}).",
    )
    joram_parser.add_argument(
        "--anos", default=None,
        help=f"Anos, por exemplo 2026 ou 2000-2026 (por omissão, todos os que o site lista, desde {joram.FIRST_YEAR}).",
    )
    joram_parser.add_argument("--limit", type=int, default=None, help="Recolher no máximo N números nesta corrida.")
    joram_parser.add_argument(
        "--saida", type=Path, default=None,
        help="Pasta dos ficheiros JSONL (por omissão: recolhas/joram na raiz do repositório, que o git ignora).",
    )
    joram_parser.add_argument(
        "--intervalo", type=float, default=joram.MIN_INTERVAL,
        help=f"Segundos entre pedidos (por omissão {joram.MIN_INTERVAL:g}; não se recomenda menos).",
    )
    joram_parser.add_argument("--contar", action="store_true", help="Só mostrar quantos PDF tem cada ano.")
    joram_parser.set_defaults(handler=collect_joram)

    serie2_parser = sources.add_parser(
        "dre-serie2",
        help="Ler o índice da 2.ª Série do DR e recolher os textos para uma pasta local fora do git; não escreve no data/.",
    )
    serie2_parser.add_argument(
        "fase", choices=("indice", "textos", "contar"),
        help="indice: os atos de cada dia, sem textos; textos: os atos das classes pedidas; contar: só conta o índice já lido.",
    )
    serie2_parser.add_argument("--from", dest="date_from", default=None, help=f"Primeiro dia (por omissão {dre_serie2.FIRST_DAY}).")
    serie2_parser.add_argument("--to", dest="date_to", default=None, help="Último dia (por omissão, hoje).")
    serie2_parser.add_argument("--fins-de-semana", action="store_true", help="No índice, ler só os sábados e domingos.")
    serie2_parser.add_argument(
        "--classes", default=dre_serie2.RULES,
        help=f"Nos textos, as classes a recolher, separadas por vírgulas (válidas: {','.join(dre_serie2.CLASSES)}).",
    )
    serie2_parser.add_argument(
        "--tipos", default=None,
        help="Nos textos, só estes tipos do vocabulário, separados por vírgulas (p. ex. portaria,declaracao-retificacao).",
    )
    serie2_parser.add_argument("--limit", type=int, default=None, help="No máximo N dias (índice) ou N atos (textos) nesta corrida.")
    serie2_parser.add_argument("--minutos", type=float, default=None, help="Acabar a corrida ao fim destes minutos; a seguinte retoma.")
    serie2_parser.add_argument(
        "--saida", type=Path, default=None,
        help="Pasta dos ficheiros JSONL (por omissão: recolhas/dr-serie2 na raiz do repositório, que o git ignora).",
    )
    serie2_parser.add_argument(
        "--intervalo", type=float, default=dre_serie2.MIN_INTERVAL,
        help=f"Segundos entre pedidos (por omissão {dre_serie2.MIN_INTERVAL:g}; não se recomenda menos).",
    )
    serie2_parser.set_defaults(handler=collect_dre_serie2)

    daily_parser = sources.add_parser(
        "dre-serie2-diaria",
        help="Juntar ao acervo as portarias, resoluções, despachos normativos e retificações da 2.ª Série de um intervalo de datas; "
        "os nomes, moradas, contactos e identificadores de particulares são cortados do texto antes de gravar.",
    )
    daily_parser.add_argument("--from", dest="date_from", type=date.fromisoformat, required=True, help="Primeiro dia (AAAA-MM-DD).")
    daily_parser.add_argument("--to", dest="date_to", type=date.fromisoformat, help="Último dia (inclusive; por omissão: hoje).")
    daily_parser.add_argument("--reread-days", type=int, default=0, help="Reler também os N dias anteriores e recolher o que falta.")
    daily_parser.add_argument(
        "--source-grace", type=int, default=0, help="Uma falha com menos de N dias fica como aviso, e só depois dá código de saída 1."
    )
    daily_parser.set_defaults(handler=collect_dre_serie2_daily)

    joacores_parser = sources.add_parser(
        "joacores",
        help="Descarregar os números do Jornal Oficial dos Açores com atos sem texto no acervo, para uma pasta local fora do git; não escreve no data/.",
    )
    joacores_parser.add_argument("--anos", default=None, help="Anos, por exemplo 2005 ou 1977-2001 (por omissão, todos).")
    joacores_parser.add_argument("--limit", type=int, default=None, help="Descarregar no máximo N números nesta corrida.")
    joacores_parser.add_argument(
        "--saida", type=Path, default=None, help="Pasta dos PDF (por omissão: recolhas/acores na raiz do repositório, que o git ignora)."
    )
    joacores_parser.add_argument(
        "--intervalo", type=float, default=joacores.MIN_INTERVAL,
        help=f"Segundos entre pedidos (por omissão {joacores.MIN_INTERVAL:g}; não se recomenda menos).",
    )
    joacores_parser.add_argument("--contar", action="store_true", help="Só mostrar quantos números e atos faltam em cada ano.")
    joacores_parser.add_argument(
        "--aplicar",
        type=Path,
        default=None,
        metavar="FICHEIRO",
        help="Não descarrega nada: põe nos registos sem texto os textos desta lista (scripts/joacores_preparar.py). Escreve no data/.",
    )
    joacores_parser.set_defaults(handler=collect_joacores)


def _refs_from_file(path: Path) -> list[str]:
    """Os caminhos DRE de uma lista: um por linha (# para comentários) ou JSONL com `dre_path`, sem repetidos."""
    refs: list[str] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        ref = json.loads(line).get("dre_path") if line.startswith("{") else line
        if ref:
            refs.append(ref)
    return list(dict.fromkeys(refs))


def collect_dre(args) -> int:
    repository = acervo(args)
    service = DreIngestion(repository, with_relations=not args.no_relations, with_subjects=not args.no_subjects)
    if args.listed_on is not None and not args.ref:
        raise ValueError("--listed-on só se usa com --ref.")
    if args.ref:
        try:
            result = service.ingest(args.ref)
        except NoSourceText as exc:
            # Como em --missing e na recolha por datas: se o DRE não tem o texto nem o PDF, um registo
            # novo fica só com os metadados, e um que já existe mantém o seu texto e ganha a nota.
            existing = repository.index().get(exc.record_id) if exc.record_id else None
            saved = service.keep_without_text(exc)
            if saved is not None:
                print(f"sem texto na fonte, só metadados: {repository.relative(saved.path)}")
            elif existing is not None:
                print(f"sem texto na fonte, mantém-se o texto anterior: {repository.relative(existing)}")
            else:
                raise
            return 0
        except DreEmptyRecord:
            if args.listed_on is None:
                raise
            saved = service.ingest_listed(args.ref, args.listed_on)
            if saved is None:
                existing = repository.index()[pt_record_id(dre_id_from_ref(args.ref))]
                print(f"página vazia no DRE, o acervo já tem o diploma: {repository.relative(existing)}")
            else:
                print(f"página vazia no DRE, só os dados da lista de {args.listed_on.isoformat()}: {repository.relative(saved.path)}")
            return 0
        print(f"{result.action}: {repository.relative(result.path)}")
        return 0
    if args.refs:
        refs = _refs_from_file(args.refs)
        progress(f"{len(refs)} diploma(s) da lista {args.refs}")
        summary = service.ingest_many(refs[: args.limit] if args.limit else refs, workers=args.workers, progress=progress)
        write_failures(repository.root / "reports" / "dre_refs_failures.jsonl", summary.failures)
        changed = sum(1 for result in summary.documents if result.changed)
        print(
            f"Diplomas: {len(summary.documents)}; atualizados: {changed}; ignorados: {len(summary.skipped)}; falhas: {len(summary.failures)}"
        )
        return 1 if summary.failures and not summary.documents else 0
    if args.imported:
        refs = imported_references(repository)
        types = _requested_types(args, repository)
        if types is not None:
            refs = [ref for ref in refs if repository.types.resolve(split_sitemap_ref(ref)[0]).slug in types]
        progress(f"{len(refs)} registo(s) com o texto da importação inicial")
        summary = service.ingest_many(refs[: args.limit] if args.limit else refs, workers=args.workers, progress=progress)
        write_failures(repository.root / "reports" / "dre_imported_failures.jsonl", summary.failures)
        changed = sum(1 for result in summary.documents if result.changed)
        print(
            f"Diplomas: {len(summary.documents)}; atualizados: {changed}; ignorados: {len(summary.skipped)}; falhas: {len(summary.failures)}"
        )
        return 1 if summary.failures and not summary.documents else 0
    if args.missing:
        return collect_missing(args, repository, service)
    if args.referenced:
        return collect_referenced(args, repository, service)
    start = args.date or args.date_from
    end = args.date or args.date_to or date.today()
    if args.workers > 1 or args.only_missing:
        summary = service.ingest_dates_parallel(start, end, workers=args.workers, only_missing=args.only_missing, progress=progress)
        write_failures(repository.root / "reports" / "dre_dates_failures.jsonl", summary.failures)
    else:
        summary = service.ingest_dates(start, end, progress=progress)
    for result in summary.documents:
        print(f"{result.action}: {repository.relative(result.path)}")
    for skipped in summary.skipped:
        print(f"Ignorado: {skipped}", file=sys.stderr)
    for failure in summary.failures:
        print(f"Falha: {failure['ref']}: {failure['error']}", file=sys.stderr)
    return 1 if summary.failures else 0


def _coverage_table(coverage: list[TypeCoverage]) -> None:
    print(f"{'Tipo':<48} {'No DRE':>9} {'No acervo':>10} {'Em falta':>9}")
    for entry in coverage:
        label = f"{entry.label} *" if entry.optional else entry.label
        print(f"{label:<48} {entry.listed:>9} {entry.present:>10} {len(entry.missing):>9}")
    print(
        f"{'Total':<48} {sum(entry.listed for entry in coverage):>9} {sum(entry.present for entry in coverage):>10} "
        f"{sum(len(entry.missing) for entry in coverage):>9}"
    )
    if any(entry.optional for entry in coverage):
        print("* sobretudo 2.ª Série: só recolhidos com --all ou --types.")


def _sitemaps(repository, service: DreIngestion) -> CachedSitemapClient:
    """Sitemaps do DRE com cópia local em `.cache/dre-sitemaps/` (só muda o que o índice diz que mudou)."""
    return CachedSitemapClient(service.source.client, repository.root / ".cache" / "dre-sitemaps")


def _requested_types(args, repository) -> set[str] | None:
    """Tipos canónicos pedidos em --types (None: todos)."""
    if not args.types:
        return None
    requested = [repository.types.resolve(item.strip()) for item in args.types.split(",") if item.strip()]
    unknown = [item.slug for item in requested if not item.known]
    if unknown:
        raise ValueError(f"Tipo(s) fora do vocabulário (config/document_types.yml): {', '.join(unknown)}")
    return {item.slug for item in requested}


def collect_missing(args, repository, service: DreIngestion) -> int:
    """Documentos que os sitemaps do DRE listam e o acervo não tem."""
    types = _requested_types(args, repository)
    sitemaps = _sitemaps(repository, service)
    coverage = sitemap_coverage(repository, sitemaps, types=types, progress=progress)
    progress(f"Sitemaps: {sitemaps.downloaded} descarregado(s), {sitemaps.reused} da cópia local")
    write_coverage(
        repository.root / "reports" / "dre_sitemap_coverage.json", coverage, checked=date.today().isoformat(), partial=types is not None
    )
    _coverage_table(coverage)
    refs = [ref for entry in coverage if args.all or types is not None or not entry.optional for ref in entry.missing]
    refs = limpeza_serie2.without_held(repository.root, refs)
    if args.limit:
        refs = refs[: args.limit]
    alternatives = {ref: others for entry in coverage for ref, others in entry.alternatives.items()}
    with_alternatives = sum(1 for ref in refs if ref in alternatives)
    print(f"A recolher: {len(refs)}" + (f" ({with_alternatives} com outra chave no sitemap)" if with_alternatives else ""))
    if args.dry_run or not refs:
        return 0
    summary = service.ingest_many(refs, workers=args.workers, progress=progress, alternatives=alternatives)
    path = repository.root / "reports" / "dre_missing_failures.jsonl"
    previous = read_failures(path)
    # Uma falha que se repete mantém a nota que lhe foi acrescentada à mão (a lacuna do DRE já conferida).
    notes = {item.get("ref"): item["nota"] for item in previous if item.get("nota")}
    failures = [{**item, "nota": notes[item["ref"]]} if item.get("ref") in notes else item for item in summary.failures]
    kept = _kept_failures(repository, previous, types, refs, coverage) if types is not None else []
    write_failures(path, kept + failures)
    changed = sum(1 for result in summary.documents if result.changed)
    to_treat = failures_to_treat(failures)
    print(
        f"Diplomas: {len(summary.documents)}; gravados: {changed}; ignorados: {len(summary.skipped)}; "
        f"falhas: {len(failures)}{_failure_detail(len(failures) - len(to_treat))}"
    )
    if to_treat and summary.documents:
        _warn_partial("DRE (sitemaps)", len(to_treat), path.name)
    return 1 if to_treat and not summary.documents else 0


def _failure_detail(confirmed: int, tolerated: int = 0) -> str:
    """O que, nas falhas, não é coisa a tratar (e por isso não conta para o código de saída)."""
    parts = []
    if confirmed:
        parts.append(f"lacunas da fonte já conferidas: {confirmed}")
    if tolerated:
        parts.append(f"de acesso, dentro da tolerância: {tolerated}")
    return f" ({'; '.join(parts)})" if parts else ""


def _kept_failures(repository, previous: list[dict], types: set[str], attempted: list[str], coverage: list[TypeCoverage]) -> list[dict]:
    """Com --types, as falhas do relatório anterior que esta recolha não substitui: as dos
    outros tipos e as dos pedidos ainda em falta que ficaram de fora (--limit)."""
    tried = set(attempted)
    still_missing = {ref for entry in coverage for ref in entry.missing}
    kept = []
    for item in previous:
        ref = item.get("ref", "")
        try:
            slug = repository.types.resolve(split_sitemap_ref(ref)[0]).slug
        except DreApiError:
            slug = None
        if slug not in types or (ref in still_missing and ref not in tried):
            kept.append(item)
    return kept


def collect_referenced(args, repository, service: DreIngestion) -> int:
    """Diplomas do DRE que o acervo refere (por id, ELI ou número) e ainda não tem."""
    missing = missing_references(repository)
    progress(f"Referidos e em falta: {len(missing.dre_ids)} diploma(s) do DRE pelo id e {len(missing.diplomas)} pela numeração")
    sitemaps = _sitemaps(repository, service)
    found = referenced_refs(repository, sitemaps, missing, progress=progress)
    progress(f"Sitemaps: {sitemaps.downloaded} descarregado(s), {sitemaps.reused} da cópia local")
    refs = limpeza_serie2.without_held(repository.root, found.refs)
    refs = refs[: args.limit] if args.limit else refs
    print(
        f"Nos sitemaps do DRE: {found.found_ids} de {len(missing.dre_ids)} pelo id e {found.found_diplomas} de "
        f"{len(missing.diplomas)} pela numeração. A recolher: {len(refs)}"
    )
    if args.dry_run or not refs:
        return 0
    summary = service.ingest_many(refs, workers=args.workers, progress=progress)
    write_failures(repository.root / "reports" / "dre_referenced_failures.jsonl", summary.failures)
    changed = sum(1 for result in summary.documents if result.changed)
    print(f"Diplomas: {len(summary.documents)}; gravados: {changed}; ignorados: {len(summary.skipped)}; falhas: {len(summary.failures)}")
    return 1 if summary.failures and not summary.documents else 0


def collect_eurlex(args) -> int:
    repository = acervo(args)
    service = EurLexIngestion(repository, language=args.language, consolidated=not args.no_consolidated)
    if args.celex:
        result = service.ingest(args.celex)
        print(f"Registo {'atualizado' if result.changed else 'inalterado'}: {repository.relative(result.path)}")
        for warning in result.warnings:
            print(f"Aviso: {warning}", file=sys.stderr)
        return 0
    if args.existing:
        summary = service.ingest_existing(workers=args.workers, progress=progress)
    elif args.referenced:
        counts = missing_references(repository).celex
        missing = [
            celex
            for celex, count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))
            if count >= args.min_references and celex[5] in args.types.upper()
        ]
        progress(f"{len(missing)} ato(s) da UE referidos no acervo ainda sem registo")
        summary = service.ingest_many(missing[: args.limit] if args.limit else missing, workers=args.workers, progress=progress)
        # Atos referidos que não puderam ser recolhidos (p. ex. sem versão portuguesa).
        write_failures(repository.root / "reports" / "eurlex_referenced_failures.jsonl", summary.failures, sort_key="celex")
    else:
        return _collect_eurlex_dates(args, repository, service)
    print(f"Atos recolhidos: {len(summary.results)}; alterados: {summary.changed}; falhas: {len(summary.failures)}")
    for failure in summary.failures:
        print(f"Falha: {failure['celex']}: {failure['error']}", file=sys.stderr)
    return 1 if summary.failures and not summary.results else 0


def _collect_eurlex_dates(args, repository, service: EurLexIngestion) -> int:
    """Os atos publicados num intervalo. Uma falha nunca passa em silêncio: fica na lista de falhas,
    com o primeiro dia, e dá código de saída 1 (ou um aviso, dentro de `--source-grace`)."""
    path = repository.root / "reports" / "eurlex_dates_failures.jsonl"
    previous = read_failures(path)
    today = date.today()
    summary = service.ingest_dates(
        args.date or args.date_from,
        args.date or args.date_to or today,
        types=args.types,
        reread_days=args.reread_days,
        pending=[item["celex"] for item in previous],
        workers=args.workers,
        progress=progress,
    )
    attempted = set(summary.attempted)
    if args.reread_days > 0:
        attempted.update(item["celex"] for item in previous)  # os que não se tentaram já estão no acervo
    entries = carry_failures(previous, summary.failures, key="celex", attempted=attempted, today=today)
    write_failures(path, entries, sort_key="celex")
    failures = [item for item in entries if item["celex"] in attempted]
    confirmed = [item for item in failures if confirmed_gap(item)]
    tolerated = [item for item in failures if not confirmed_gap(item) and within_source_grace(item, days=args.source_grace, today=today)]
    to_treat = len(failures) - len(confirmed) - len(tolerated)
    detail = f" (lacunas da fonte já conferidas: {len(confirmed)}; dentro da tolerância: {len(tolerated)})" if confirmed or tolerated else ""
    print(f"Atos recolhidos: {len(summary.results)}; alterados: {summary.changed}; falhas: {len(failures)}{detail}")
    for failure in failures:
        print(f"Falha: {failure['celex']}: {failure['error']}", file=sys.stderr)
    if tolerated:
        warn(
            f"EUR-Lex: {len(tolerated)} ato(s) que a fonte lista e ainda não se conseguiu recolher "
            f"({', '.join(item['celex'] for item in tolerated)}); a próxima recolha tenta de novo, e só são dados como "
            f"falha ao fim de {args.source_grace} dias."
        )
    return 1 if to_treat else 0


def collect_eurlex_list(args) -> int:
    present = {record_id.split(":")[2] for record_id in acervo(args).index() if record_id.startswith("eu:celex:")}
    found = eurlex_lote.list_missing(
        present,
        args.de,
        args.ate,
        passes=args.passagens,
        cache=args.saida.with_suffix(".partes"),
        workers=min(args.workers, 4),
        progress=progress,
    )
    args.saida.parent.mkdir(parents=True, exist_ok=True)
    args.saida.write_text("".join(json.dumps(item, ensure_ascii=False) + "\n" for item in found), encoding="utf-8")
    print(f"Atos da UE em falta: {len(found)}, em {args.saida}")
    return 0


def collect_eurlex_batch(args) -> int:
    root = acervo(args).root.resolve()
    if args.destino.resolve().is_relative_to(root):
        print("O destino tem de ficar fora do repositório: os textos ainda não passaram pela limpeza de nomes.", file=sys.stderr)
        return 2
    items = [json.loads(line) for line in args.lista.read_text(encoding="utf-8").splitlines() if line.strip()]
    summary = eurlex_lote.download(items, args.destino, limit_groups=args.grupos, workers=min(args.workers, 4), progress=progress)
    languages = ", ".join(f"{key}: {count}" for key, count in sorted(summary.languages.items())) or "—"
    print(f"Descarregados: {summary.done} ({languages}); já existiam: {summary.skipped}; falhas: {len(summary.failures)}")
    args.destino.mkdir(parents=True, exist_ok=True)
    write_failures(args.destino / "falhas.jsonl", summary.failures, sort_key="celex")
    return 1 if summary.failures else 0


def store_eurlex_batch(args) -> int:
    celex_list = args.celex.read_text(encoding="utf-8").split()
    summary = eurlex_lote.store(acervo(args), args.origem, celex_list, workers=args.workers, progress=progress)
    print(
        f"Gravados: {summary.written}; já existiam: {summary.present}; não descarregados: {len(summary.not_downloaded)}; "
        f"falhas: {len(summary.failures)}"
    )
    for item in summary.failures[:20]:
        print(f"  {item['celex']}: {item['error']}", file=sys.stderr)
    return 1 if summary.failures or summary.not_downloaded else 0


def collect_eurlex_without_pt(args) -> int:
    repository = acervo(args)
    celex_list = args.celex or eu_translation.pending_celex(repository.root)
    progress(f"{len(celex_list)} ato(s) da UE sem versão portuguesa a preparar")
    summary = eu_translation.prepare(celex_list, repository.root / eu_translation.CACHE, workers=args.workers, progress=progress)
    languages = ", ".join(f"{eu_translation.LANGUAGES[k][0]}: {n}" for k, n in sorted(summary.prepared.items()))
    print(
        f"Preparados: {sum(summary.prepared.values())} ({languages or '—'}); já na cache: {summary.skipped}; "
        f"só em PDF: {len(summary.only_pdf)}; falhas: {len(summary.failures)}"
    )
    write_failures(repository.root / "reports" / "eurlex_sem_pt_failures.jsonl", summary.failures, sort_key="celex")
    return 1 if summary.failures and not summary.prepared else 0


def collect_eurlex_translation(args) -> int:
    repository = acervo(args)
    summary = eu_translation.assemble(repository, repository.root / eu_translation.CACHE, translator=args.tradutor, progress=progress)
    print(
        f"Traduções gravadas: {summary.written}; inalteradas: {summary.unchanged}; ainda por traduzir: {len(summary.missing)}; "
        f"falhas: {len(summary.failures)}"
    )
    return 1 if summary.failures else 0


def consolidated_sitemap() -> list:
    """As entradas do sitemap da legislação consolidada do DRE, para dar a data de atualização às ligações dadas à mão."""
    try:
        return parse_sitemap(DreClient().consolidated_sitemap())
    except (DreApiError, OSError) as exc:
        print(f"Aviso: sem o sitemap do DRE ({exc}); as datas de atualização ficam por saber.", file=sys.stderr)
        return []


def collect_consolidated(args) -> int:
    repository = acervo(args)
    entries = entries_for_urls(args.url, consolidated_sitemap()) if args.url else None
    priority = frozenset()
    if args.priority:
        lines = (repository.root / args.priority).read_text(encoding="utf-8").splitlines()
        priority = frozenset(line.split("#", 1)[0].strip() for line in lines if line.split("#", 1)[0].strip())
    summary = collect_versions(
        repository,
        entries=entries,
        stale_only=args.stale,
        limit=args.limit,
        oldest=args.oldest,
        priority=priority,
        max_minutes=args.max_minutes,
        workers=args.workers,
        progress=progress,
    )
    failures_path = repository.root / "reports" / "dre_consolidated_failures.jsonl"
    # Uma corrida parcial (--url, --stale, --limit, --oldest, --max-minutes) não apaga as falhas dos diplomas que não pediu.
    partial = bool(args.url or args.stale or args.limit or args.oldest or args.max_minutes)
    previous = read_failures(failures_path) if partial else []
    write_failures(failures_path, merge_failures(previous, summary.failures, summary.urls if partial else None))
    print(
        f"Diplomas: {summary.total}; atualizados: {summary.written}; novos: {summary.created}; "
        f"inalterados: {summary.unchanged}; falhas: {len(summary.failures)}; adiados: {summary.postponed}"
    )
    return 1 if summary.failures and not (summary.written or summary.created or summary.unchanged) else 0


def collect_dre_ocr(args) -> int:
    import os
    from pathlib import Path

    tool = os.environ.get("LEIS_PORTUGAL_PDFTEXT")
    if not tool or not os.access(tool, os.X_OK):
        print(
            "Erro: falta o utilitário de OCR (compilar scripts/pdftext.swift e indicar o caminho em LEIS_PORTUGAL_PDFTEXT).",
            file=sys.stderr,
        )
        return 2
    repository = acervo(args)
    if args.paths:
        paths = [repository.root / line.strip() for line in Path(args.paths).read_text(encoding="utf-8").splitlines() if line.strip()]
    else:
        paths = dre_ocr.candidates(repository, statuses=set(args.status) if args.status else None)
    if args.limit is not None:
        paths = paths[: args.limit]
    summary = dre_ocr.run(repository, paths, tool=tool, workers=args.workers, retry_rejected=args.retry_rejected, progress=progress)
    print(
        f"Só com PDF: {summary.candidates}; com texto por OCR: {summary.written}; rejeitados: {len(summary.rejected)} "
        f"({dre_ocr.REJECTED_FILE}); falhas: {len(summary.failures)}"
    )
    return 1 if summary.failures and not summary.written else 0


def collect_eurlex_consolidated(args) -> int:
    repository = acervo(args)
    summary = collect_eu_versions(repository, celex_list=args.celex, limit=args.limit, workers=args.workers, progress=progress)
    write_failures(repository.root / "reports" / "eurlex_consolidated_failures.jsonl", summary.failures, sort_key="celex")
    print(
        f"Atos: {summary.total}; atualizados: {summary.written}; inalterados: {summary.unchanged}; "
        f"sem consolidações: {summary.skipped}; falhas: {len(summary.failures)}"
    )
    return 1 if summary.failures and not (summary.written or summary.unchanged) else 0


def _warn_partial(label: str, count: int, report: str) -> None:
    """Falhas por conferir numa recolha que também trouxe documentos: não mudam o código de saída, mas veem-se."""
    warn(f"{label}: {count} falha(s) por conferir, em reports/{report}; a próxima recolha tenta de novo.")


def _decision_report(summary: DecisionRunSummary, label: str, report: str, *, access_grace: int = 0) -> int:
    """Uma falha só conta para o código de saída se for coisa a tratar: nem uma lacuna da fonte já
    conferida (com `nota` na lista de falhas), nem uma falha de acesso dentro da tolerância pedida."""
    confirmed = [item for item in summary.failures if confirmed_gap(item)]
    to_treat = failures_to_treat(summary.failures, access_grace=access_grace)
    tolerated = len(summary.failures) - len(confirmed) - len(to_treat)
    print(
        f"{label}: {summary.listed} na listagem; já no acervo: {summary.skipped}; recolhidos: {len(summary.results)} "
        f"(gravados: {summary.changed}; sem texto: {summary.without_text}); falhas: {len(summary.failures)}"
        f"{_failure_detail(len(confirmed), tolerated)}"
    )
    if tolerated and not to_treat:
        since = min(item["desde"] for item in summary.failures if within_access_grace(item, days=access_grace, today=date.today()))
        warn(
            f"{label}: a fonte não respondeu ({tolerated} falha(s) de acesso, desde {since}); "
            f"só é dada como falha quando durar {access_grace} dias seguidos."
        )
    if to_treat and summary.results:
        _warn_partial(label, len(to_treat), report)
    return 1 if to_treat and not summary.results else 0


def collect_cnpd(args) -> int:
    repository = acervo(args)
    types = [item.strip() for item in args.types.split(",") if item.strip()]
    unknown = [item for item in types if item not in cnpd.TYPES]
    if unknown:
        raise ValueError(f"Tipos CNPD desconhecidos: {', '.join(unknown)} (válidos: {', '.join(cnpd.TYPES)})")
    if not extractor_available():
        progress("Aviso: sem extrator de PDF (pypdf ou LEIS_PORTUGAL_PDFTEXT): as decisões ficam só com os metadados.")
    only = ids_without_text(repository.data / ENTITIES_SCOPE / "cnpd") if args.without_text else None
    if only is not None:
        progress(f"Decisões sem texto a tratar de novo: {len(only)}")
    service = CnpdIngestion(repository, refresh=args.refresh, only=only, failures_path=repository.root / "reports" / "cnpd_failures.jsonl")
    years = list(range(args.to_year, args.from_year - 1, -1))
    summary = service.ingest(types=types, years=years, limit=args.limit, progress=progress)
    return _decision_report(summary, "CNPD", "cnpd_failures.jsonl")


def collect_parlamento(args) -> int:
    repository = acervo(args)
    only = ids_without_text(repository.data / PARLIAMENT_SCOPE) if args.refazer_sem_texto else None
    if args.ids:
        listed = {line.strip() for line in args.ids.read_text(encoding="utf-8").splitlines() if line.strip()}
        only = listed if only is None else only | listed
    if only is not None:
        progress(f"Iniciativas a tratar de novo: {len(only)}")
    service = ParlamentoIngestion(
        repository,
        refresh=args.refresh,
        with_text=not args.sem_texto,
        only=only,
        failures_path=repository.root / "reports" / "parlamento_failures.jsonl",
    )
    if args.religar:
        service.relink(progress=progress)
        return 0
    if args.legislaturas:
        legislatures = [item.strip().upper() for item in args.legislaturas.split(",") if item.strip()]
    else:
        legislatures = service.client.legislatures()
    types = None if args.tipos.strip().lower() == "todos" else [item.strip() for item in args.tipos.split(",") if item.strip()]
    if not args.sem_texto and not extractor_available():
        progress("Aviso: sem extrator de PDF (pypdf ou LEIS_PORTUGAL_PDFTEXT): as iniciativas em PDF ficam sem texto.")
    summary = service.ingest(legislatures=legislatures, types=types, limit=args.limit, progress=progress)
    return _decision_report(summary, "Assembleia da República", "parlamento_failures.jsonl")


def collect_tc(args) -> int:
    repository = acervo(args)
    collection = tc.SUMARIAS if args.sumarias else tc.ACORDAOS
    report = "tc_sumarias_failures.jsonl" if args.sumarias else "tc_failures.jsonl"
    service = TcIngestion(repository, refresh=args.refresh, failures_path=repository.root / "reports" / report)
    # Na atualização diária, um ano anterior ao início da coleção (1997 nas sumárias) não existe no site.
    from_year = max(args.from_year or collection.first_year, collection.first_year)
    years = list(range(args.to_year, from_year - 1, -1))
    summary = service.ingest(years=years, limit=args.limit, progress=progress, collection=collection)
    label = "Tribunal Constitucional (decisões sumárias)" if args.sumarias else "Tribunal Constitucional"
    return _decision_report(summary, label, report, access_grace=args.access_grace)


def collect_dgsi(args) -> int:
    from leis_portugal.infrastructure.http import HttpClient

    if args.tribunais.strip().lower() in ("todas", "todos"):
        bases = list(dgsi.BASES)
    else:
        bases = [item.strip().lower() for item in args.tribunais.split(",") if item.strip()]
    unknown = [item for item in bases if item not in dgsi.BASES]
    if unknown:
        raise ValueError(f"Bases do dgsi.pt desconhecidas: {', '.join(unknown)} (válidas: {', '.join(dgsi.BASES)})")
    client = dgsi.DgsiClient(HttpClient(min_interval=max(args.intervalo, 1.0)))
    if args.contar:
        total = 0
        for base in bases:
            count = client.total(base)
            total += count
            print(f"{base}\t{dgsi.BASES[base].court}\t{count}")
        print(f"total\t\t{total}")
        return 0
    folder = args.saida or Path(args.root) / "recolhas" / "dgsi"
    store = dgsi.JsonlStore(folder)
    summary = dgsi.collect(client, store, bases, since=args.desde, limit=args.limit, progress=progress)
    print(
        f"dgsi.pt: {summary.listed} na listagem; já gravados: {summary.skipped}; gravados: {summary.saved} "
        f"(com texto integral: {summary.with_text}; com alertas de dados pessoais: {summary.with_alerts}); "
        f"falhas: {summary.failed} (em {folder})"
    )
    return 1 if summary.failed and not summary.saved else 0


def _quiet_pdf_warnings() -> None:
    import logging

    # O pypdf avisa de cada tipo de letra que não lê por inteiro; o texto sai na mesma.
    logging.getLogger("pypdf").setLevel(logging.ERROR)


def collect_tcontas(args) -> int:
    from leis_portugal.infrastructure.http import HttpClient
    from leis_portugal.sources.recolha_local import JsonlStore

    if args.colecoes.strip().lower() in ("todas", "todos"):
        collections = list(tcontas.COLLECTIONS)
    else:
        collections = [item.strip().lower() for item in args.colecoes.split(",") if item.strip()]
    unknown = [item for item in collections if item not in tcontas.COLLECTIONS]
    if unknown:
        raise ValueError(f"Coleções do Tribunal de Contas desconhecidas: {', '.join(unknown)} (válidas: {', '.join(tcontas.COLLECTIONS)})")
    client = tcontas.TcontasClient(HttpClient(min_interval=max(args.intervalo, 1.0)))
    if args.contar:
        total = 0
        for collection in collections:
            count = client.total(collection)
            total += count
            print(f"{collection}\t{tcontas.COLLECTIONS[collection].name}\t{count}")
        print(f"total\t\t{total}")
        return 0
    if not extractor_available():
        progress("Aviso: sem extrator de PDF (pypdf ou LEIS_PORTUGAL_PDFTEXT): os documentos ficam só com os metadados.")
    _quiet_pdf_warnings()
    folder = args.saida or Path(args.root) / "recolhas" / "tcontas"
    store = JsonlStore(folder, key="item_id")
    summary = tcontas.collect(client, store, collections, limit=args.limit, progress=progress)
    print(
        f"Tribunal de Contas: {summary.listed} na listagem; já gravados: {summary.skipped}; gravados: {summary.saved} "
        f"(com texto: {summary.with_text}; com alertas de dados pessoais: {summary.with_alerts}); "
        f"falhas: {summary.failed} (em {folder})"
    )
    return 1 if summary.failed and not summary.saved else 0


def collect_pgr(args) -> int:
    from leis_portugal.infrastructure.http import HttpClient
    from leis_portugal.sources.recolha_local import JsonlStore

    client = pgr.PgrClient(HttpClient(min_interval=max(args.intervalo, 1.0)))
    if args.contar:
        print(f"pareceres da PGR\t{client.total()}")
        return 0
    folder = args.saida or Path(args.root) / "recolhas" / "pgr"
    try:
        summary = pgr.collect(client, JsonlStore(folder, key="node_id"), limit=args.limit, progress=progress)
    except pgr.BlockedError as exc:
        progress(f"Recolha parada: {exc}. Não se insiste; o que já está gravado fica em {folder}.")
        return 1
    print(
        f"Pareceres da PGR: {summary.listed} na listagem; já gravados: {summary.skipped}; gravados: {summary.saved} "
        f"(com texto integral: {summary.with_text}; com alertas de dados pessoais: {summary.with_alerts}); "
        f"falhas: {summary.failed} (em {folder})"
    )
    return 1 if summary.failed and not summary.saved else 0


def collect_camaras(args) -> int:
    from leis_portugal.infrastructure.http import HttpClient
    from leis_portugal.sources.recolha_local import JsonlStore

    if args.municipios.strip().lower() in ("todos", "todas"):
        slugs = list(camaras.SITES)
    else:
        slugs = [item.strip().lower() for item in args.municipios.split(",") if item.strip()]
    unknown = [item for item in slugs if item not in camaras.SITES]
    if unknown:
        raise ValueError(f"Câmaras desconhecidas: {', '.join(unknown)} (válidas: {', '.join(camaras.SITES)})")
    if not extractor_available():
        progress("Aviso: sem extrator de PDF (pypdf ou LEIS_PORTUGAL_PDFTEXT): os documentos ficam só com os metadados.")
    _quiet_pdf_warnings()
    client = camaras.CamarasClient(HttpClient(min_interval=max(args.intervalo, 1.0)))
    folder = args.saida or Path(args.root) / "recolhas" / "camaras"
    summary = camaras.collect(client, JsonlStore(folder, key="doc_id"), slugs, limit=args.limit, progress=progress)
    print(
        f"Câmaras: {summary.listed} na listagem; já gravados: {summary.skipped}; gravados: {summary.saved} "
        f"(com texto: {summary.with_text}; páginas do DR: {summary.from_gazette}; projetos: {summary.drafts}); "
        f"falhas: {summary.failed} (em {folder})"
    )
    return 1 if summary.failed and not summary.saved else 0


def _years(value: str | None, available: list[int]) -> list[int]:
    if not value:
        return available
    wanted: set[int] = set()
    for part in value.split(","):
        part = part.strip()
        if "-" in part:
            start, end = (int(item) for item in part.split("-", 1))
            wanted.update(range(min(start, end), max(start, end) + 1))
        elif part:
            wanted.add(int(part))
    return [year for year in available if year in wanted]


def collect_tjue(args) -> int:
    from leis_portugal.infrastructure.http import HttpClient
    from leis_portugal.sources.eurlex.client import CellarClient
    from leis_portugal.sources.recolha_local import JsonlStore

    if args.tipos.strip().lower() in ("todos", "todas"):
        kinds = list(tjue.KINDS)
    else:
        kinds = [item.strip().upper() for item in args.tipos.split(",") if item.strip()]
    unknown = [item for item in kinds if item not in tjue.KINDS]
    if unknown:
        raise ValueError(f"Tipos do Tribunal de Justiça da UE desconhecidos: {', '.join(unknown)} (válidos: {', '.join(tjue.KINDS)})")
    folder = args.saida or Path(args.root) / "recolhas" / "tjue"
    store = JsonlStore(folder, key="celex")
    if args.contar:
        print(json.dumps(tjue.report(store, kinds), ensure_ascii=False, indent=1))
        return 0
    if not extractor_available():
        progress("Aviso: sem extrator de PDF (pypdf ou LEIS_PORTUGAL_PDFTEXT): o que só existe em PDF fica como sem texto.")
    _quiet_pdf_warnings()
    years = _years(args.anos, list(range(tjue.FIRST_YEAR, date.today().year + 1)))
    summary = tjue.collect(
        lambda: tjue.TjueClient(CellarClient(HttpClient(timeout=120, min_interval=0.3, max_retries=7)), raw=folder / "bruto"), store, kinds, years,
        workers=min(max(args.workers, 1), 4), limit=args.limit, progress=progress,
    )
    states = "; ".join(f"{state}: {count}" for state, count in summary.states.most_common())
    print(
        f"Tribunal de Justiça da UE: {summary.listed} na listagem; já gravados: {summary.skipped}; gravados: {summary.saved} "
        f"({states or 'nenhum'}); falhas: {summary.failed} (em {folder})"
    )
    return 1 if summary.failed and not summary.saved else 0


def collect_joram(args) -> int:
    from leis_portugal.infrastructure.http import HttpClient
    from leis_portugal.sources.recolha_local import JsonlStore

    all_series = [item.strip().lower() for item in args.series.split(",") if item.strip()]
    unknown = [item for item in all_series if item not in joram.SERIES]
    if unknown:
        raise ValueError(f"Séries do JORAM desconhecidas: {', '.join(unknown)} (válidas: {', '.join(joram.SERIES)})")
    client = joram.JoramClient(HttpClient(min_interval=max(args.intervalo, 1.0)))
    plan = [(series, _years(args.anos, client.years(series))) for series in all_series]
    if not any(years for _, years in plan):
        raise ValueError(f"Nenhum ano do JORAM corresponde a «{args.anos}».")
    if args.contar:
        total = 0
        for series, years in plan:
            for year in years:
                count = len(client.files(series, year))
                total += count
                print(f"{series}\t{year}\t{count}")
        print(f"total\t\t{total}")
        return 0
    if not extractor_available():
        progress("Aviso: sem extrator de PDF (pypdf ou LEIS_PORTUGAL_PDFTEXT): os números ficam só com os metadados.")
    _quiet_pdf_warnings()
    folder = args.saida or Path(args.root) / "recolhas" / "joram"
    store = JsonlStore(folder, key="chave")
    summary = joram.RunSummary()
    for series, years in plan:
        left = None if args.limit is None else args.limit - summary.saved - summary.failed
        if left is not None and left <= 0:
            break
        part = joram.collect(client, store, series, years, limit=left, progress=progress)
        for name in vars(summary):
            setattr(summary, name, getattr(summary, name) + getattr(part, name))
    print(
        f"JORAM ({', '.join(joram.SERIES[item] for item in all_series)}): {summary.listed} na listagem; já gravados: {summary.skipped}; gravados: {summary.saved} "
        f"(com texto: {summary.with_text}; digitalizados: {summary.scanned}; com alertas de dados pessoais: "
        f"{summary.with_alerts}); falhas: {summary.failed} (em {folder})"
    )
    return 1 if summary.failed and not summary.saved else 0


def collect_dre_serie2(args) -> int:
    from collections import Counter

    from leis_portugal.domain.identifiers import pt_record_id
    from leis_portugal.infrastructure.http import HttpClient
    from leis_portugal.sources.dre.client import DreClient, DreSession, split_sitemap_ref
    from leis_portugal.sources.dre.source import DreSource
    from leis_portugal.sources.recolha_local import JsonlStore

    folder = args.saida or Path(args.root) / "recolhas" / "dr-serie2"
    start = date.fromisoformat(args.date_from) if args.date_from else dre_serie2.FIRST_DAY
    end = date.fromisoformat(args.date_to) if args.date_to else date.today()
    classes = [item.strip() for item in args.classes.split(",") if item.strip()]
    unknown = [item for item in classes if item not in dre_serie2.CLASSES]
    if unknown:
        raise ValueError(f"Classes desconhecidas: {', '.join(unknown)} (válidas: {', '.join(dre_serie2.CLASSES)})")
    registry = acervo(args).types
    kinds = {item.strip() for item in args.tipos.split(",") if item.strip()} if args.tipos else None
    if kinds and (unknown := sorted(item for item in kinds if not registry.resolve(item).known)):
        raise ValueError(f"Tipos desconhecidos: {', '.join(unknown)}")
    slugs = {registry.resolve(item).slug for item in kinds} if kinds else None
    seconds = args.minutos * 60 if args.minutos else None
    session = DreSession(HttpClient(min_interval=max(args.intervalo, 1.0), max_retries=3, max_backoff=30))
    if args.fase == "indice":
        summary = dre_serie2.collect_index(
            DreClient(session), JsonlStore(folder, key="dia"), dre_serie2.publication_days(start, end, weekend=args.fins_de_semana),
            limit=args.limit, max_seconds=seconds, progress=progress,
        )
        print(
            f"Índice da 2.ª Série: {summary.saved} dia(s) gravados, com {summary.acts} atos; já gravados: {summary.skipped}; "
            f"falhas: {summary.failed} (em {folder})"
        )
    else:
        index = JsonlStore(folder, key="dia")
        present = acervo(args).index()
        acts = (
            act for act in dre_serie2.read_index(index, years=set(range(start.year, end.year + 1)))
            if start.isoformat() <= act["dia"] <= end.isoformat()
        )
        if args.fase == "contar":
            counts: Counter[tuple[str, bool]] = Counter((act["classe"], pt_record_id(act["id"]) in present) for act in acts)
            for name in dre_serie2.CLASSES:
                print(f"{name}\tno acervo: {counts[name, True]}\tem falta: {counts[name, False]}")
            return 0
        wanted = (
            act for act in acts
            if act["classe"] in classes and pt_record_id(act["id"]) not in present
            and (slugs is None or registry.resolve(split_sitemap_ref(act["ref"])[0]).slug in slugs)
        )
        summary = dre_serie2.collect_texts(
            DreSource(registry, DreClient(session)), JsonlStore(folder, key="id"), wanted,
            limit=args.limit, max_seconds=seconds, progress=progress,
        )
        print(
            f"Textos da 2.ª Série: gravados: {summary.saved} (sem texto na fonte: {summary.without_text}); já gravados: {summary.skipped}; "
            f"falhas: {summary.failed} (em {folder})"
        )
    if summary.stopped:
        print(f"A recolha parou, para não sobrecarregar a fonte: {summary.stopped}")
        return 1
    return 1 if summary.failed and not summary.saved else 0


def collect_dre_serie2_daily(args) -> int:
    repository = acervo(args)
    path = repository.root / dre_serie2_diaria.FAILURES_REPORT
    previous = read_failures(path)
    today = date.today()
    summary = dre_serie2_diaria.DailySeries2(repository).run(
        args.date_from, args.date_to or today, reread_days=args.reread_days, pending=[item["ref"] for item in previous], progress=progress
    )
    entries = carry_failures(previous, summary.failures, key="ref", attempted=summary.attempted, today=today)
    write_failures(path, entries, sort_key="ref")
    open_failures = [item for item in entries if not confirmed_gap(item)]
    to_treat = [item for item in open_failures if not within_source_grace(item, days=args.source_grace, today=today)]
    print(
        f"2.ª Série: {summary.listed} ato(s) listados; já tratados: {summary.present}; gravados: {len(summary.saved)} "
        f"({summary.cut} com dados de particulares cortados); retidos por não se conseguirem limpar: {len(summary.held)}; falhas: {len(entries)}"
    )
    if open_failures and not to_treat:
        warn(f"2.ª Série: {len(open_failures)} falha(s), em {dre_serie2_diaria.FAILURES_REPORT}; a próxima recolha tenta de novo.")
    return 1 if to_treat else 0


def collect_joacores(args) -> int:
    from leis_portugal.infrastructure.http import HttpClient
    from leis_portugal.sources.recolha_local import JsonlStore

    if args.aplicar:
        entries = joacores_registos.load_entries(args.aplicar)
        outcome = joacores_registos.apply_entries(acervo(args), entries, today=date.today().isoformat())
        print(f"Jornal Oficial dos Açores: {len(entries)} textos na lista; " + "; ".join(f"{name}: {n}" for name, n in sorted(outcome.items())))
        return 1 if outcome["sem registo"] or outcome["id diferente"] else 0
    issues, unread = joacores.missing_issues(Path(args.root) / "data" / "regional" / "acores")
    years = set(_years(args.anos, sorted({issue.year for issue in issues})))
    issues = {issue: ids for issue, ids in issues.items() if issue.year in years}
    if args.contar:
        for year in sorted(years):
            of_year = [ids for issue, ids in issues.items() if issue.year == year]
            print(f"{year}\t{len(of_year)}\t{sum(map(len, of_year))}")
        print(f"total\t{len(issues)}\t{sum(map(len, issues.values()))}\t(sem número que se leia: {len(unread)})")
        return 0
    folder = args.saida or Path(args.root) / "recolhas" / "acores"
    client = joacores.JoAcoresClient(HttpClient(min_interval=max(args.intervalo, 1.0)))
    summary = joacores.collect(client, JsonlStore(folder, key="chave"), issues, limit=args.limit, progress=progress)
    print(
        f"Jornal Oficial dos Açores: {len(issues)} números pedidos; já gravados: {summary.skipped}; gravados: {summary.saved}; "
        f"falhas: {len(summary.failed)} (em {folder})"
    )
    if summary.blocked:
        print(f"A recolha parou, porque o site a bloqueou: {summary.blocked}")
        return 1
    return 1 if summary.failed and not summary.saved else 0
