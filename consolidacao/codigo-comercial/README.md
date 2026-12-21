# Código Comercial de 1888: texto original e consolidado pelo leis-portugal

**Sem valor oficial.** Não há fonte oficial com o texto consolidado do Código Comercial (ver
[`reports/codigo-comercial-e-bases-soltas.md`](../../reports/codigo-comercial-e-bases-soltas.md)): o DRE só tem a Carta
de Lei de 28/6/1888 que o aprova, sem o articulado. Esta pasta faz o texto em vigor a partir de duas fontes oficiais, a
edição oficial do código e as alterações publicadas no Diário do Governo e no Diário da República, e diz o que falta.
Feito a 20/12/2026, a pedido do João.

## O que está aqui

| Ficheiro | O que é |
|---|---|
| `original-1896.txt` | Transcrição diplomática do código (749 artigos), um parágrafo por linha, com a ortografia de 1888 tal como impressa |
| `decreto-1888-08-23.txt` | O decreto que ordena a publicação oficial (no início da mesma edição) |
| `alteracoes.yaml` | As alterações e revogações, cada uma com uma frase do alterador, e o texto em vigor dos artigos com redação nova, parágrafo a parágrafo, cada um com a fonte |
| `carta-lei-1888-09-06-321492.md` | O registo da Carta de Lei com o código em anexo, já consolidado: é o que entra no `data/` |
| `consolidacao.json` | O estado de cada artigo e a lista dos alteradores aplicados |

Gera-se tudo com `python consolidacao/codigo_comercial.py` (uns segundos; lê o `data/` mas não escreve nele).

## Fontes

- **Texto original:** *Codigo commercial portuguez. Publicação official ordenada por decreto de 23 de agosto de 1888*,
  2.ª ed., Lisboa, Imprensa Nacional, 1896. É a edição oficial que o art. 8.º da Carta de Lei manda fazer («a fim de
  poder proceder á publicação official do mesmo codigo»). Digitalização do Google Livros (id `gg4yAQAAMAAJ`, exemplar
  da Universidade do Minnesota, 176 páginas, só imagem), descarregada a 20/12/2026 com o sim do João. A HathiTrust tem o
  mesmo livro (`njp.32101068915741`), mas as condições de uso proíbem a descarga automatizada. A Biblioteca Nacional Digital continua atrás de uma verificação anti-robô.
- **Alterações:** os 41 diplomas que o DRE lista nas `relationships` da Carta de Lei estão todos no acervo, e mais um que
  o DRE não lista (o Decreto-Lei n.º 57/2021). O script confirma cada frase e cada texto, letra a letra (sem as aspas
  «» e com os espaços normalizados), no texto do acervo de cada alterador. Uma frase que não esteja lá para o script.

Os textos das leis não são protegidos por direito de autor (CDADC, art. 7.º), e a edição é de 1896. A transcrição é
nossa. O Google pede, nos PDF do Google Livros, uso não comercial e que não se façam consultas automatizadas; descarregou-se
um único PDF, à mão, no browser.

## Como se fez

1. **OCR e transcrição.** As páginas passaram por `pdftoppm` a 300 dpi, limpeza do fundo e `tesseract -l por`. O OCR
   tem muito lixo (o papel está manchado), por isso serviu só de apoio: seis agentes transcreveram as 152 páginas do
   código (pp. 15 a 166 do PDF) a partir das imagens, com o OCR ao lado e regras escritas (ortografia como impressa,
   um parágrafo por linha, nada de completar o ilegível). Nenhuma palavra ficou marcada como ilegível no código.
2. **Conferência.** A sequência dos artigos é de 1 a 749 sem falhas, com três gralhas de numeração da edição, que ficam
   no texto como impressas e contam com o número certo: «Art. 366.º» entre o 359.º e o 361.º (é o 360.º), o primeiro de
   dois «Art. 616.º» (é o 615.º) e «Art. 639.» sem «º». Outras gralhas da edição também ficam como estão
   («TILULO XIV», «SECÇÃO IX» depois da X no capítulo das letras, «precripta», «jnros»). Comparou-se, página a página, cada
   palavra da transcrição com o OCR: 209 palavras da transcrição não têm par aproximado no OCR, nenhuma página perdeu
   blocos de texto, e as que vi à mão eram falhas do OCR. Uma página (p. 24 da edição, arts. 98.º a 104.º) foi conferida
   linha a linha contra a imagem, sem diferenças. **Não houve segunda transcrição independente de todo o código.**
3. **Alterações.** `alteracoes.yaml` tem 51 eventos de 39 diplomas. O texto em vigor dos 17 artigos com redação nova
   (10.º, 15.º, 29.º a 31.º, 37.º, 39.º a 43.º, 62.º, 102.º, 246.º, 349.º, 467.º e 578.º) monta-se parágrafo a parágrafo:
   os parágrafos que a alteração não tocou vêm do original, e as renumerações do art. 578.º (DL 8/2009: «4.º [Anterior
   n.º 3.º]») fazem-se trocando só o número. Cada artigo leva as notas «> Alterado/Revogado pelo/a Artigo N.º do/a …»,
   com o artigo do alterador tirado do próprio texto.
4. **Registo.** O código entra como `## Anexo — Código Comercial` no registo da Carta de Lei (`pt:dre:321492`), porque é
   esse o diploma que o aprova («o codigo commercial que faz parte da presente lei»), como o Código Civil no registo do
   DL 47344. O registo passa a `version.kind: consolidated`, com o rótulo «Versão consolidada pelo leis-portugal, sem
   valor oficial…», e a `partially_in_force`. Com `--aplicar`, grava também o histórico com duas versões: a original, de
   1/1/1889 (data em que o código começou a vigorar), e a consolidada, de 11/9/2021 (o último alterador).

## Resultado

| Estado do artigo | Artigos |
|---|--:|
| Revogado (texto «(Revogado.)») | 294 |
| Em vigor, texto original | 237 |
| Em vigor, com redação nova | 17 |
| Revogado só em parte (fica o texto, com a nota do âmbito) | 62 |
| Revogado tacitamente pelo leis-portugal (texto «(Revogado.)», com a nota que diz o que o substituiu) | 139 |
| **Total** | **749** |

As revogações em parte são as do DL 142-A/91 (bolsas de valores e corretores, arts. 64.º a 92.º e 351.º a 360.º) e dos
DL 239/2003 e 57/2021 (transporte rodoviário de mercadorias, arts. 366.º a 393.º), e a do DL 55/72 no art. 169.º.

## Lacunas e ressalvas

- **139 artigos revogados tacitamente, por decisão do João (21/12/2026).** O DRE não dá como revogados o título V do
  livro I (registo comercial, arts. 45.º a 61.º), o capítulo das letras, livranças e cheques (arts. 278.º a 340.º e
  343.º) nem o livro IV (falências, arts. 692.º a 749.º), e o acervo não tem uma norma que os revogue expressamente. Mas
  cada uma destas matérias foi regulada de novo por inteiro (Código do Registo Comercial, Leis Uniformes de Genebra,
  CIRE), o que é revogação tácita (art. 7.º, n.º 2, do Código Civil). Ficam «(Revogado.)», com uma «Nota do
  leis-portugal» em cada artigo que diz que a marcação é nossa e que lei regula hoje a matéria. Não têm data de
  revogação: o histórico mostra-os em vigor na versão de 1889 e revogados na de 2021.
- **A lista do DRE pode não estar completa.** Já se acrescentou o DL 57/2021, que não estava lá. Não se fez uma
  pesquisa sistemática no acervo por outros diplomas que alterem ou revoguem o código, nem se tratam revogações
  genéricas («é revogada a legislação em contrário»).
- **Fora das notas:** o Decreto de 20/2/1894, que estendeu o código ao ultramar, só tem metadados no acervo, e não muda o
  texto.
- **Epígrafe do art. 102.º:** «(Obrigações de juros)» vem do DL 262/83 tal como está no acervo.
- **2.ª edição (1896):** não se comparou com a 1.ª (1888). A edição é a oficial, ordenada pelo mesmo decreto, mas pode
  ter correções de gralhas.
- **Não medido.** Nada disto passou pela pesquisa nem pela medição das 1.298 perguntas. O índice não muda até se medir.

## Como aplicar ao acervo

No checkout principal, depois da revisão: `python consolidacao/codigo_comercial.py --aplicar`. Grava o registo e o
`carta-lei-1888-09-06-321492.versoes.json` em `data/portugal/outros/carta-lei/1888/`. Depois, como para qualquer mudança
no texto: reconstruir o índice à parte, medir, e só trocar se não piorar.
