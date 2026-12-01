# Verificar o texto de um diploma tirado por OCR

Cada linha de `lote-NN.jsonl` é um diploma do Diário do Governo (1910 a 1959) com:
- `id`, `titulo` e `numero`;
- `pdf`: o caminho do PDF oficial (as páginas do Diário em que o diploma vem publicado);
- `texto`: o caminho do texto que o sistema tirou do PDF por OCR.

O PDF tem quase sempre outros diplomas na mesma página. O texto devia ter **só este diploma**: do que vem logo a seguir ao título («Decreto-Lei n.º …») até à última linha dele (a assinatura, ou «Para ser publicado…»), sem o título, sem o cabeçalho do ministério e sem nada do diploma anterior ou seguinte.

Para cada diploma, abre o PDF (lê as páginas como imagem) e o texto, e compara-os com cuidado. Lê o texto todo; no PDF, procura o diploma pelo título.

Responde com estes campos:

- `corte`:
  - `certo`: começa e acaba onde deve;
  - `falta_inicio` ou `falta_fim`: falta texto do diploma no princípio ou no fim;
  - `sobra_inicio` ou `sobra_fim`: entra texto de outro diploma ou do cabeçalho;
  - `outro_diploma`: o texto é de outro diploma.
- `ordem`:
  - `certa`;
  - `trocada`: há partes fora de ordem (por exemplo, a 2.ª coluna antes da 1.ª, ou frases de colunas diferentes misturadas).
- `falta_meio`: `sim` se faltam frases ou parágrafos a meio (não conta uma linha de pontos, nem um quadro que não se lê); senão `nao`.
- `quadros`: `nao_ha`, `legiveis` ou `ilegiveis` (os quadros ou mapas do diploma, se os houver).
- `erros`:
  - `poucos`: erros de letras que não atrapalham a leitura;
  - `alguns`: há palavras estragadas, mas o sentido lê-se;
  - `graves`: há passagens que não se percebem, ou um número, uma data ou um valor do texto das normas está errado.
- `numeros_errados`: lista dos números, datas ou valores do texto que estão diferentes no PDF (no máximo 5), como «PDF: 20:619 / texto: 20199»; lista vazia se não houver.
- `nota`: uma frase com o problema principal, ou vazia.

Sê exigente: o texto vai ser pesquisado e citado por um advogado. Não corrijas o texto nem adivinhes.

Grava uma linha JSON por diploma em `verificacao-NN.jsonl`, pela ordem do lote, com o campo `id` e os campos acima. Não abras outros ficheiros além do lote, dos PDF e dos textos indicados. Temporários só na pasta indicada no pedido.
