# Filtro pela ficha: vale a pena pôr o texto deste diploma no acervo?

Cada linha de `lote-N.jsonl` é um diploma de 1910 a 1959 que o DRE dá como «em vigor», sem nenhuma revogação total registada, e de que o acervo só tem o PDF digitalizado. Tens só a ficha:
- `titulo` e `data` (de publicação);
- `sumario`: o sumário oficial do Diário do Governo;
- `alterado_por`: quantas alterações o DRE regista.

O texto do diploma custa caro a pôr no acervo (OCR e correção a ler as páginas). Queremos gastar esse trabalho só nos que **ainda podem ter efeito hoje (dezembro de 2026)** ou que alguém de hoje possa precisar de ler. É uma triagem para uso interno, não uma consulta jurídica. Não inventes leis posteriores.

Para cada diploma, a partir do sumário e do título:

- `natureza`: `efeito_unico` (um ato que se esgota quando se cumpre: abrir um crédito, transferir uma verba, autorizar uma despesa, nomear, conceder uma pensão a uma pessoa, aprovar um contrato concreto, expropriar um prédio, dar um nome a uma rua), `temporaria` (regras para um período que já passou: um ano económico, um orçamento, uma campanha, a guerra, um prazo), `organica` (cria, extingue ou organiza um serviço, um quadro de pessoal) ou `norma_geral` (regras gerais e abstratas, sem fim marcado);
- `vigencia_provavel`: `pode_ter_efeito`, `caducado`, `substituido_provavel` ou `incerto`;
- `interesse_hoje`: `alto`, `medio` ou `baixo` (como em `VIGENCIA.md`: `alto` se um advogado ou um cidadão de hoje pode precisar de o ler; `baixo` se só tem interesse histórico);
- `decisao`: `ocr` ou `saltar`. **Na dúvida, `ocr`.** Escolhe `ocr` quando o diploma pode ter efeito hoje, ou o seu efeito ainda se vê hoje: cria ou delimita um concelho, uma freguesia, uma circunscrição; concede um direito, um estatuto, uma utilidade pública ou uma concessão que pode durar (águas, minas, terrenos, baldios); define regras gerais que talvez nenhuma lei posterior tenha substituído; ou é preciso para ler um direito ou um bem de hoje. Escolhe `saltar` só quando o sumário mostra que o efeito se esgotou (orçamentos, créditos, verbas, nomeações, pensões individuais, regras de um ano ou de uma campanha) ou que a matéria é certamente regulada hoje por lei posterior e o diploma não tem interesse para a ler;
- `motivo`: uma frase.

Grava uma linha JSON por diploma em `filtro-N.jsonl`, pela ordem do lote, com o campo `id` e os campos acima. Não abras outros ficheiros além do lote indicado. Temporários só na pasta indicada no pedido.
