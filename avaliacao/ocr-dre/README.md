# OCR das leis do DRE só com PDF: verificação cega

`amostra-2026-12-01.jsonl` tem 70 diplomas em vigor sorteados (semente 20261201) entre os 10.514 que o DRE só tem em PDF. Ficaram de fora os vistos no piloto e na afinação. Para cada um há o caminho do registo, o PDF oficial e o veredicto de um verificador cego, que comparou o texto do OCR com o PDF segundo `INSTRUCOES.md`. Os 7 sem veredicto são os rejeitados pelo próprio corte (`rejeitado: true`).

Uma mudança no OCR mede-se com estes 70: corre-se o OCR, corta-se com `leis_portugal.sources.dre.ocr` e entregam-se os textos a verificadores cegos com as mesmas instruções. Os 128 do piloto de 30/11 serviram para afinar e não confirmam nada.

Resultado de 1/12 (código do commit que trouxe este ficheiro): 63 com texto, 13 totalmente certos, 36 com erros graves. O resumo está em `PENDENTE.md`.

`amostra-2026-12-01-tesseract.jsonl` tem os veredictos de uma segunda verificação cega dos mesmos 63, feita por verificadores novos: o texto vem do Tesseract (`scripts/ocr/tesseract_caixas.py`) e, nos 10 em que o Tesseract não encontra o diploma, do Vision (`motor`). Resultado: 15 totalmente certos, 32 com erros graves e 6 com texto em falta a meio, contra 19 no Vision.

`amostra-2026-12-01-visao.jsonl` é a terceira verificação cega dos mesmos 63, depois de um modelo de visão (Claude Opus) corrigir o texto do Tesseract + Vision lendo a imagem das páginas (`CORRIGIR.md`; os textos estão em `textos-visao/`). Os 63 ficaram com corte certo, ordem certa, sem texto em falta e com poucos erros, e sem nenhum número errado. Os 71 valores que a 1.ª verificação leu no PDF estão todos no texto corrigido. Ressalva: quem corrigiu e quem verificou é o mesmo modelo.

`amostra-2026-12-01-visao-sonnet.jsonl`: a mesma correção feita pelo Sonnet e verificada pelos mesmos verificadores. Resultado: 60/63 certos, 1 número errado e 1 corte com texto do diploma seguinte, e ainda acrescentos e "correções" do modelo que o Opus não fez (resumo no `PENDENTE.md`).

## OCR automático sem correção (23/12/2026)

É o texto dos 49.219 diplomas de `reports/ocr-dre-1910-1959.md`: Tesseract (`scripts/ocr/ler_partes.py`), corte pelo título e pelo sumário (`src/leis_portugal/sources/dre/corte.py`), sem ninguém a corrigir.

Comparou-se com 120 diplomas já corrigidos a ler as páginas: 60 para afinar e outros 60, lidos só no fim, para confirmar. Resultado nos 60 de confirmação:

| | Com o número do diploma | Só pelo sumário |
|---|--:|--:|
| Cortados | 58 | 51 |
| Palavras do texto corrigido que o OCR tem (mediana; pior décimo) | 96,9 %; 92,5 % | 96,9 %; 93,8 % |
| Palavras do OCR que estão no texto corrigido (mediana; pior décimo) | 96,4 %; 91,2 % | 96,3 %; 91,3 % |
| Números certos | 1.762 de 1.978 (89 %) | 1.638 de 1.838 (89 %) |
| Diplomas com todos os números certos | 18 | 14 |

Dos 58, um ficou com metade do texto (Lei n.º 1352). Nos 60 de afinação os valores foram parecidos (56 cortados, 96,3 % e 95,5 %, 91 % dos números).

Numa amostra de 24 dos prontos, sorteados entre os que têm uma ou duas páginas e em partes que não serviram para afinar o corte, os 24 começam e acabam onde um diploma começa e acaba. Em 6 desses, comparados com a imagem da página, o diploma é o certo, do princípio ao fim. Mas 4 dos 6 têm pelo menos um número errado (por exemplo, «decreto n.º 16:070» em vez de «16:670»).

Ressalvas:
- os 120 constam como em vigor, e só 12 dos 60 são de 1910 a 1919, a década em que o corte falha mais. Nos 67.800 o corte falha mais (6,8 % sem texto);
- o texto de comparação foi corrigido pelo Claude Opus;
- o n é pequeno, e os 24 não incluem diplomas compridos.
