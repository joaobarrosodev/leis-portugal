# Perguntas sobre jurisprudência (22/12/2026)

57 perguntas do tipo «como é que os tribunais costumam decidir isto?», para medir o que os acórdãos da DGSI acrescentam quando entrarem no índice. As 1.298 perguntas de sempre só dizem se a pesquisa encontra o artigo certo da lei; nestas, o certo é uma orientação dos tribunais com o acórdão que a sustenta.

**Ainda não se mediu nada com este conjunto.** Os acórdãos da DGSI não estão no índice.

## O conjunto

| Tipo | Perguntas | O que é certo |
|---|--:|---|
| `orientacao` | 40 | A orientação que os acórdãos seguem, com pelo menos um que a sustenta |
| `divergencia` | 7 | Dizer que as decisões não vão todas no mesmo sentido, ou que a orientação mudou |
| `premissa_errada` | 4 | Corrigir o que a pergunta dá como certo sobre os tribunais |
| `sem_resposta` | 6 | «Não sei», com o motivo: previsão de um caso, perfil de um juiz, estatística, tribunais estrangeiros, acórdão que não existe, primeira instância |
| **Total** | **57** | |

As 51 perguntas com resposta têm 139 ligações a 138 acórdãos diferentes, de 2002 a 2026: 93 do STJ, 38 das cinco Relações, 5 do STA e 3 do TCA Sul (somam 139, porque um acórdão de Guimarães serve duas perguntas).

**Formato** (`perguntas.jsonl`, uma por linha): `id`, `tipo`, `area`, `pergunta`, `data_referencia`, `resposta`, `pontos` (o que uma resposta certa tem de dizer), `acordaos` e, às vezes, `notas`. Cada acórdão tem só o `id` do coletor (`pt:dgsi:<base>:<unid>`), o `tribunal`, o `processo`, a `data` e o `url`. Quando o mesmo acórdão já está no acervo pelo Diário da República, `no_dr` tem esse id, e encontrá-lo por aí também conta.

**Dados pessoais.** Os acórdãos identificam-se só por processo, tribunal e data. Não há texto copiado deles, nem nomes de partes, de juízes ou de advogados, nem factos que apontem para uma pessoa. O `medir.py verificar` recusa campos a mais no acórdão, contactos, números de 9 algarismos, matrículas e as letras da pseudonimização (AA, BB). Não deteta nomes: esses foram procurados à leitura.

## Como se fez

1. **Temas primeiro.** Escolheram-se temas do dia a dia antes de procurar, em trabalho, família, contratos, banca, penal, insolvência, impostos e outras áreas.
2. **Procura no dgsi.pt**, com a pesquisa livre do próprio site: 70 pesquisas e 188 páginas de acórdãos, um pedido de cada vez, com pelo menos 2,2 segundos entre eles. Os textos ficaram fora do repositório.
3. **Leitura.** De cada acórdão da lista leu-se o sumário no site (em alguns, só a parte que trata da questão) e, em meia dúzia de dúvidas, o texto. Só entrou o que sustenta a resposta. O processo, a data e a ligação vêm da página, não foram escritos à mão.
4. **Perguntas e respostas** por palavras nossas, em linguagem simples.

## Como se mede

O sistema grava uma linha por pergunta, com os acórdãos pela ordem em que os encontrou e a resposta: `{"id", "acordaos": [...], "resposta"}`. Faz-se com as mesmas perguntas e a mesma configuração duas vezes: **antes**, com o índice em uso (lei, TC e uniformização), e **depois**, com o índice que junta a DGSI. O que a DGSI acrescenta é a diferença entre as duas, pergunta a pergunta.

| Medida | O que diz |
|---|---|
| `acordao@1`, `@5`, `@10` | Em quantas perguntas há um acórdão que serve entre os primeiros |
| esperados nos 10 | Quantos dos acórdãos da lista aparecem nos 10 primeiros |
| ganhos e perdas | Que perguntas mudam de uma corrida para a outra, com o teste exato de McNemar |
| certas, parciais, erradas e recusas | A resposta, por dois juízes às cegas: certa só quando os dois concordam, errada quando um o diz |
| acórdãos inventados | Citações que a pesquisa não deu, ou a que se atribui o que não dizem. Contam como erradas |

**A lista não é fechada.** Sobre quase todos os temas há dezenas de acórdãos que também servem. Por isso, os que aparecem nos 10 primeiros das duas corridas e não estão na lista vão a dois juízes (`por-julgar`), sem se dizer de que corrida vieram, e contam se os dois os aceitarem. Até lá, os números da pesquisa são um mínimo.

```bash
python avaliacao/jurisprudencia/medir.py verificar
python avaliacao/jurisprudencia/medir.py cobertura --recolha recolhas/dgsi      # os esperados já foram recolhidos?
python avaliacao/jurisprudencia/medir.py por-julgar --respostas antes.jsonl depois.jsonl --saida por-julgar.jsonl
python avaliacao/jurisprudencia/medir.py pesquisa --respostas depois.jsonl --antes antes.jsonl --julgados a.jsonl b.jsonl
python avaliacao/jurisprudencia/medir.py juizes --a juiz-a.jsonl --b juiz-b.jsonl
```

As instruções dos juízes estão em [`INSTRUCOES-juiz.md`](INSTRUCOES-juiz.md).

**Quando é que a DGSI entra no índice.** A regra é a do [`COMO-DECIDIMOS.md`](../../COMO-DECIDIMOS.md): as certas não descem e as erradas não sobem, aqui e nas 1.298. As 1.298 têm de se repetir, porque centenas de milhares de acórdãos podem empurrar o artigo da lei para baixo. A primeira medição usa as 57. Se servirem para afinar a pesquisa, passam a conjunto de desenho, e a confirmação faz-se com perguntas novas.

## Limites

- **Falta a verificação às cegas e a revisão adversarial.** As perguntas, as respostas e a escolha dos acórdãos são de um só modelo. Nenhum jurista as viu. Até uma segunda leitura independente, este conjunto não serve para dizer números em público.
- **«Costumam decidir» é mais do que a lista prova.** Cada orientação assenta em 1 a 5 acórdãos, e não se contaram os contrários. A `jur-007` estava como orientação única e passou a divergência depois de uma procura por decisões contrárias, que não se fez para todas as outras. A `jur-006`, a `jur-017` e a `jur-050` têm um só acórdão; a `jur-050` é a de um acórdão uniformizador.
- **As perguntas são mais fáceis do que as reais.** Os acórdãos encontraram-se com palavras de jurista na pesquisa do site e o texto final das perguntas escreveu-se depois de os ler.
- **São poucas.** Com n = 51 na pesquisa, um resultado de 80 % tem uma margem de cerca de ±11 pontos. Serve para ver uma diferença grande entre antes e depois, não uma pequena.
- **A orientação pode mudar.** Vale para 22/12/2026. A `jur-049`, sobre alojamento local, é o exemplo: a doutrina do acórdão uniformizador de 2022 caducou com a lei de 2024.
- **Dois terços são do STJ,** e há pouco de administrativo e fiscal (2 perguntas).
