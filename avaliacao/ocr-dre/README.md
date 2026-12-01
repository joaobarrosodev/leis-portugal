# OCR das leis do DRE só com PDF: verificação cega

`amostra-2026-12-01.jsonl` tem 70 diplomas em vigor sorteados (semente 20261201) entre os 10.514 que o DRE só tem em PDF. Ficaram de fora os vistos no piloto e na afinação. Para cada um há o caminho do registo, o PDF oficial e o veredicto de um verificador cego, que comparou o texto do OCR com o PDF segundo `INSTRUCOES.md`. Os 7 sem veredicto são os rejeitados pelo próprio corte (`rejeitado: true`).

Uma mudança no OCR mede-se com estes 70: corre-se o OCR, corta-se com `leis_portugal.sources.dre.ocr` e entregam-se os textos a verificadores cegos com as mesmas instruções. Os 128 do piloto de 30/11 serviram para afinar e não confirmam nada.

Resultado de 1/12 (código do commit que trouxe este ficheiro): 63 com texto, 13 totalmente certos, 36 com erros graves. O resumo está em `PENDENTE.md`.

`amostra-2026-12-01-tesseract.jsonl` tem os veredictos de uma segunda verificação cega dos mesmos 63, feita por verificadores novos: o texto vem do Tesseract (`scripts/ocr/tesseract_caixas.py`) e, nos 10 em que o Tesseract não encontra o diploma, do Vision (`motor`). Resultado: 15 totalmente certos, 32 com erros graves e 6 com texto em falta a meio, contra 19 no Vision.
