# Estes diplomas antigos ainda têm efeito hoje?

Cada linha de `lote-N.jsonl` é um diploma de 1910 a 1959 que o DRE dá como «em vigor» e que não tem nenhuma revogação total registada. Tens:
- `titulo`;
- `registo`: a ficha do diploma no acervo (o cabeçalho YAML tem o sumário, as datas e as `relationships` do DRE: alterações e revogações registadas);
- `rascunho`: o texto do diploma, tirado por OCR (pode ter erros de letras, mas lê-se).

Queremos saber, para decidir se vale a pena gastar tempo a pôr o texto de cada um no acervo, se o diploma **ainda pode ter efeito hoje (dezembro de 2026)**. É uma estimativa para uso interno, não uma consulta jurídica. Não inventes leis posteriores: se não tens a certeza de qual lei substituiu o diploma, diz «incerto».

Lê o registo e o texto todo de cada diploma e responde:

- `natureza`:
  - `efeito_unico`: um ato que se esgota quando se cumpre (abrir um crédito, transferir uma verba, autorizar um pagamento ou uma despesa, nomear, conceder uma pensão ou um subsídio a uma pessoa, aprovar um contrato concreto, expropriar um prédio, dar um nome a uma rua, desanexar uma freguesia);
  - `temporaria`: regras para um período que já passou (um ano económico, uma campanha, «durante a guerra», um prazo);
  - `organica`: cria, extingue ou organiza um serviço, um quadro de pessoal, uma circunscrição;
  - `norma_geral`: regras gerais e abstratas, que se aplicam a quem esteja na situação, sem fim marcado.
- `vigencia_provavel`:
  - `pode_ter_efeito`: ainda se pode aplicar hoje, ou ainda produz efeitos que alguém possa invocar (por exemplo, uma delimitação de freguesia ou um direito concedido que se mantém);
  - `caducado`: o efeito esgotou-se ou o período passou;
  - `substituido_provavel`: a matéria é hoje regulada por lei posterior (diz qual, se souberes com certeza);
  - `incerto`.
- `interesse_hoje`: `alto` se um advogado ou um cidadão de hoje pode precisar de o ler (ainda se aplica, ou é preciso para perceber um direito ou uma situação atual); `baixo` se só tem interesse histórico; `medio` entre os dois.
- `lei_posterior`: a lei que o substituiu, se `substituido_provavel` e souberes com certeza; senão vazio.
- `motivo`: uma frase.

Grava uma linha JSON por diploma em `classificacao-N.jsonl`, pela ordem do lote, com o campo `id` e os campos acima. Não abras outros ficheiros além do lote, dos registos e dos rascunhos indicados. Temporários só na pasta indicada no pedido.
