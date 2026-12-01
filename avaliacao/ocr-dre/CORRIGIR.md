# Corrigir o texto de um diploma tirado por OCR, olhando para o PDF

Cada linha de `lote-NN.jsonl` é um diploma do Diário do Governo (1910 a 1959) com:
- `id`, `titulo` e `numero`;
- `pdf`: o PDF oficial (as páginas do Diário em que o diploma vem publicado, quase sempre com outros diplomas);
- `rascunho`: o texto que o OCR tirou do PDF, já cortado (pode ter letras e números errados, linhas em falta, pedaços fora do sítio, ou texto de outro diploma no princípio ou no fim);
- `saida`: onde gravar o texto corrigido.

O texto certo é **só este diploma**: do que vem logo a seguir ao título («Decreto-Lei n.º …») até à última linha dele (a assinatura, ou «Para ser publicado…»), sem o título, sem o cabeçalho do ministério e sem nada de outro diploma.

Para cada diploma:
1. Abre o PDF (lê as páginas como imagem, com a ferramenta Read e o parâmetro `pages`) e encontra o diploma pelo título.
2. Lê o rascunho e corrige-o contra a imagem, linha a linha: letras, números, datas, valores (o cifrão «$» do escudo, os «:» dos milhares como em «20:619»), linhas e palavras em falta, partes fora de ordem, texto a mais ou a menos no princípio e no fim.
3. Escreve exatamente o que está impresso: a ortografia da época («Govêrno», «sôbre», «acção»), a pontuação, «n.º», «§ único». Não modernizes, não corrijas erros do próprio Diário, não resumas, não acrescentes nada que não esteja na página.
4. Parágrafos separados por uma linha em branco; as palavras partidas no fim da linha juntam-se («De-» + «creto» = «Decreto»).
5. Quadros e mapas: transcreve cada linha do quadro numa linha, com as colunas separadas por « | ». Se uma parte não se lê na imagem, escreve «[ilegível]» nesse sítio, sem adivinhar.

Grava em `saida`, para cada diploma, um ficheiro com:

```
# <titulo>

> Texto obtido por OCR do PDF oficial: pode ter erros de reconhecimento. [Ver documento original](<url>)

<o texto corrigido>
```

(o cabeçalho `#` e a linha `>` copiam-se do rascunho tal como estão). Não abras outros ficheiros além do lote, dos PDF e dos rascunhos indicados. Temporários só na pasta indicada no pedido.
