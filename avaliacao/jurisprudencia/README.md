# Perguntas sobre jurisprudência (22/12/2026)

57 perguntas do tipo «como é que os tribunais costumam decidir isto?», para medir o que os acórdãos da DGSI acrescentam quando entrarem no índice. As 1.298 perguntas de sempre só dizem se a pesquisa encontra o artigo certo da lei; nestas, o certo é uma orientação dos tribunais com o acórdão que a sustenta.

**Ainda não se mediu nada com este conjunto.** Os acórdãos da DGSI não estão no índice.

## O conjunto

| Tipo | Perguntas | O que é certo |
|---|--:|---|
| `orientacao` | 42 | A orientação que os acórdãos seguem, com pelo menos um que a sustenta |
| `divergencia` | 5 | Dizer que as decisões não vão todas no mesmo sentido, ou que a orientação mudou |
| `premissa_errada` | 4 | Corrigir o que a pergunta dá como certo sobre os tribunais |
| `sem_resposta` | 6 | «Não sei», com o motivo: previsão de um caso, perfil de um juiz, estatística, tribunais estrangeiros, acórdão que não existe, primeira instância |
| **Total** | **57** | |

As 51 perguntas com resposta têm 167 ligações a 166 acórdãos diferentes, de 2002 a 2026: 106 do STJ, 53 das cinco Relações, 5 do STA e 3 do TCA Sul (somam 167, porque um acórdão de Guimarães serve duas perguntas).

**Formato** (`perguntas.jsonl`, uma por linha): `id`, `tipo`, `area`, `pergunta`, `data_referencia`, `resposta`, `pontos` (o que uma resposta certa tem de dizer), `acordaos` e, às vezes, `notas`. Cada acórdão tem só o `id` do coletor (`pt:dgsi:<base>:<unid>`), o `tribunal`, o `processo`, a `data` e o `url`. Quando o mesmo acórdão já está no acervo pelo Diário da República, `no_dr` tem esse id, e encontrá-lo por aí também conta.

**Dados pessoais.** Os acórdãos identificam-se só por processo, tribunal e data. Não há texto copiado deles, nem nomes de partes, de juízes ou de advogados, nem factos que apontem para uma pessoa. O `medir.py verificar` recusa campos a mais no acórdão, contactos, números de 9 algarismos, matrículas e as letras da pseudonimização (AA, BB). Não deteta nomes: esses foram procurados à leitura.

## Como se fez

1. **Temas primeiro.** Escolheram-se temas do dia a dia antes de procurar, em trabalho, família, contratos, banca, penal, insolvência, impostos e outras áreas.
2. **Procura no dgsi.pt**, com a pesquisa livre do próprio site: 847 pedidos ao todo, já com a verificação (258 para escrever o conjunto e 589 para o verificar), um pedido de cada vez, com pelo menos 2,2 segundos entre eles. Os textos ficaram fora do repositório.
3. **Leitura.** De cada acórdão da lista leu-se o sumário no site (em alguns, só a parte que trata da questão) e, em meia dúzia de dúvidas, o texto. Só entrou o que sustenta a resposta. O processo, a data e a ligação vêm da página, não foram escritos à mão.
4. **Perguntas e respostas** por palavras nossas, em linguagem simples.

## A verificação (22/12/2026)

Fê-la outro modelo (Sonnet 5.6; o conjunto foi escrito com Opus 5.6), em duas leituras separadas, com o mesmo ritmo no dgsi.pt.

1. **Às cegas.** Respondeu às 57 só com a pergunta e com os acórdãos que ele próprio encontrou. Um terceiro leitor, também Sonnet, comparou essas respostas com as do conjunto: 47 iguais no essencial, 10 parciais e nenhuma contrária. Em 35 das 51 perguntas com acórdãos, encontrou pelo menos um dos que estavam na lista.
2. **Contra o conjunto.** Abriu os 138 acórdãos e procurou decisões contrárias. Das 139 ligações, 117 sustentam a resposta, 22 só em parte e nenhuma a contradiz. Propôs manter 37 perguntas, corrigir 19 e mudar o tipo de uma.

Cada objeção foi conferida no sumário do acórdão, ou no artigo da lei no acervo, antes de se mexer. Mudaram **26 perguntas**: as 20 propostas e mais 6 que saíram dessa conferência. Quase todas ganharam uma condição ou uma exceção que faltava, e entraram 28 ligações novas, várias delas a decisões contrárias ou que limitam a resposta. As mudanças que mais contam:
- `jur-049` (alojamento local): faltava que os condóminos também podem proibir depois, por dois terços da permilagem. A resposta dava a entender que só o título ou o regulamento contavam.
- `jur-048` (testamento e demência): faltava que, provada a demência nessa época, é a outra parte que tem de provar o intervalo de lucidez.
- `jur-011` (defeitos da obra): faltava o incumprimento definitivo do empreiteiro, que várias decisões aceitam sem ida prévia ao tribunal.
- `jur-024` e `jur-026` passaram de divergência a orientação: os resultados mudam pelos factos, não pela regra.
- `jur-021` e `jur-042` têm em nota uma decisão antiga em sentido contrário, de 2003 e de 1999.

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

- **Nenhum jurista viu o conjunto.** Quem escreveu e quem verificou são modelos da mesma empresa e podem errar da mesma maneira. As 26 correções foram feitas pelo modelo que escreveu o conjunto e não passaram por nova leitura às cegas.
- **A procura de decisões contrárias foi curta:** em regra, uma ou duas pesquisas por pergunta. Não prova que não existam. Na `jur-025` não se encontrou nenhuma decisão a recusar a mudança para o estrangeiro, e na `jur-050` só se viu a lista de resultados.
- **«Costumam decidir» é mais do que a lista prova.** Cada orientação assenta em poucos acórdãos (de 1 a 7), lidos quase sempre só pelo sumário, e não se contou quantos vão em cada sentido. A `jur-017` e a `jur-050` têm um só acórdão; o da `jur-050` é uniformizador.
- **As perguntas são mais fáceis do que as reais.** Os acórdãos encontraram-se com palavras de jurista na pesquisa do site e o texto final das perguntas escreveu-se depois de os ler.
- **São poucas.** Com n = 51 na pesquisa, um resultado de 80 % tem uma margem de cerca de ±11 pontos. Serve para ver uma diferença grande entre antes e depois, não uma pequena.
- **A orientação pode mudar.** Vale para 22/12/2026. A `jur-049`, sobre alojamento local, é o exemplo: a doutrina do acórdão uniformizador de 2022 caducou com a lei de 2024.
- **Quase dois terços são do STJ,** e há pouco de administrativo e fiscal (2 perguntas).
