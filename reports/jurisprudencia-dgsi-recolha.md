# Recolha da DGSI e condições de cinco fontes (19/12/2026)

A lexifina/portugal-law tem mais de 330 mil decisões do dgsi.pt e recolhe também do Tribunal de Contas, do Parlamento, dos avisos do Banco de Portugal e do JORAM, sem autorização documentada: invoca o artigo 8.º do CDADC e a Lei n.º 26/2016. Os nossos pedidos de autorização (IGFEJ e CSM a 23/11, lembrete a 18/12) continuam sem resposta.

**Decisão do João (19/12/2026):** avançar com as recolhas sem esperar pela resposta, exceto a da ANACOM, que fica à espera da resposta ao pedido.

**Base legal (decisão do João, 19/12/2026):** a mesma que a lexifina invoca, mais as regras próprias de cada fonte:

- **artigo 8.º, n.º 1, do CDADC:** os textos das decisões dos tribunais e de outros órgãos públicos não são protegidos pelo direito de autor;
- **Lei n.º 26/2016:** o regime de acesso e reutilização dos documentos administrativos, que admite a reutilização da informação do setor público;
- **as normas de cada fonte:** os dados abertos da AR (menção da fonte), as regras de reutilização do BdP (citar a fonte, não alterar nem desvirtuar), o `robots.txt` de cada site.

Ressalvas, a confirmar por um jurista: o direito do fabricante sobre a base de dados (Decreto-Lei n.º 122/2000) é outro regime e não é afastado pelo artigo 8.º; e se as decisões judiciais são «documentos administrativos» para a Lei n.º 26/2016 não é claro. Os pedidos de autorização ao IGFEJ e ao CSM continuam em aberto. A ANACOM fica à espera da resposta. Este relatório lê as condições das cinco fontes e prepara o coletor da DGSI. **Não se recolheu nada para o `data/`, não se publicou nada e o índice não mudou.**

## Condições das cinco fontes

Lidas a 19/12/2026, com o User-Agent do projeto.

| Fonte | `robots.txt` | Termos de uso | Leitura |
|---|---|---|---|
| **dgsi.pt** (IGFEJ) | não existe (404) | não há termos, aviso legal nem licença na página inicial | Sem regra escrita. Os acórdãos não têm direito de autor (art. 8.º CDADC); a base é do IGFEJ (DL 122/2000). Pedido de autorização sem resposta. |
| **Tribunal de Contas** (tcontas.pt) | não existe (404) | não se encontrou aviso legal: o rodapé do site (SharePoint) carrega por JavaScript e não se leu | Como a DGSI: decisões sem direito de autor, sem regra escrita sobre a recolha. O acervo já tem os 4 acórdãos do TdC publicados na 1.ª Série do DR. |
| **Parlamento** (parlamento.pt) | 403 para o nosso pedido (a 1/12 dava 404) | a página dos dados abertos permite a reutilização livre, com a menção da fonte | **Permite.** Já recolhido: 13.756 iniciativas em `data/parlamento/` (`reports/parlamento-e-anacom.md`). |
| **Banco de Portugal** (bportugal.pt) | não se leu: o site responde com uma verificação anti-robôs («A verificar se a ligação é segura») | as [regras sobre o acesso e a reutilização](https://www.bportugal.pt/sites/default/files/anexos/documentos-relacionados/regras_sobre_o_acesso_e_a_reutilizacao.pdf) dizem que o acesso a um documento envolve, em princípio, autorização para a reutilização, citando a fonte e sem alterar nem desvirtuar a informação | **Permite a reutilização**, mas a verificação anti-robôs impede a recolha automática pelo site. Os avisos do BdP publicados no DR já estão no acervo (87 em `data/portugal/avisos-banco-portugal/`), pelo coletor do DRE. |
| **JORAM** (joram.madeira.gov.pt) | `User-agent: *` sem nenhum `Disallow`: permite tudo | não se encontraram termos; o site é uma listagem de PDF por série e ano | **Permite** a recolha pelo `robots.txt`. O texto é oficial (art. 8.º CDADC). O acervo já tem 3.628 atos da Madeira publicados no DR; o JORAM acrescenta o que só sai no jornal regional (portarias e despachos regionais, 2.ª a 4.ª séries). |

**Resumo:** o Parlamento e o JORAM permitem; o BdP permite a reutilização, mas não deixa recolher do site (e o que interessa já vem do DR); a DGSI e o Tribunal de Contas não dizem nada, e é aí que entra a decisão do João.

## DGSI: volume, formato e tempo

### Volume (contado a 19/12/2026)

Contado com `leis-portugal collect dgsi --contar --tribunais todas`, um pedido por base (`toplevelentries` da vista):

| Base | Tribunal | Acórdãos |
|---|---|--:|
| `jstj` | Supremo Tribunal de Justiça | 74.141 |
| `jtrp` | Relação do Porto | 64.821 |
| `jtrl` | Relação de Lisboa | 62.857 |
| `jtrc` | Relação de Coimbra | 17.047 |
| `jtrg` | Relação de Guimarães | 16.326 |
| `jtre` | Relação de Évora | 19.023 |
| `jsta` | Supremo Tribunal Administrativo | 90.699 |
| `jtca` | TCA Sul | 31.767 |
| `jtcn` | TCA Norte | 21.034 |
| `jcon` | Tribunal dos Conflitos | 1.272 |
| `cajp` | Julgados de Paz | 7.322 |
| | **STJ e Relações (por omissão)** | **254.215** |
| | **Todas** | **406.309** |

Nem todos têm texto integral: os antigos têm muitas vezes só o sumário (campo «Texto Integral: N»). A proporção não se contou.

### Formato

O site é Lotus Domino, em ISO-8859-1, sem API. Há uma forma de listar muito mais leve do que a usada no relatório de 20/11:

- **Listagem:** `<base>.nsf/<vista>?ReadViewEntries&Start=N&Count=1000` devolve XML com 1.000 acórdãos por pedido (o `unid`, a data, o processo, o relator e os descritores), cerca de 600 KB e 1,5 s. O STJ inteiro lista-se em 75 pedidos; as 11 bases, em cerca de 410.
- **Acórdão:** `<base>.nsf/<vista>/<unid>?OpenDocument`, uma tabela de «Campo:» e valor. Em 9 páginas medidas (n = 9, de 6 bases e de 1990 a 2026), o HTML teve entre 6 e 142 KB e cerca de 1 s de resposta.
- **Campos:** processo, n.º convencional, relator, descritores, data (mês/dia/ano), votação, texto integral (S/N), meio processual, decisão, indicações eventuais (a secção), tribunal recorrido, legislação nacional, jurisprudência nacional, sumário e o texto integral. O campo **Legislação Nacional** (por exemplo «CPC67 ART801 ART812») liga o acórdão ao artigo sem ser preciso lê-lo do sumário.
- **ECLI:** o dgsi.pt não mostra o ECLI. O portal do CSM (jurisprudencia.csm.org.pt) tem-no, para os acórdãos que indexa; fica como passo seguinte, para o juntar pelo número do processo.

### Tempo

A um pedido a cada 5 segundos (o mais educado dos coletores do projeto; o servidor é antigo e partilhado):

| Âmbito | Pedidos | Tempo contínuo |
|---|--:|--:|
| Piloto: um tribunal desde uma data (`--desde`) | algumas centenas | menos de 1 hora |
| STJ | ~74.200 | ~103 h (4,3 dias) |
| STJ e as cinco Relações | ~254.500 | ~353 h (14,7 dias) |
| Todas as bases | ~406.700 | ~565 h (23,5 dias) |

A 2 segundos por pedido os tempos descem para 40 %: 5,9 dias para o STJ e as Relações. Não se recomenda menos sem resposta do IGFEJ. A recolha retoma onde parou, por isso pode correr em várias noites.

**Espaço:** o texto dos 9 acórdãos medidos teve em média ~35 mil caracteres (de 0 a 99 mil; n = 9). Para os 254 mil do STJ e das Relações isso daria uns 5 a 9 GB de JSONL. É uma estimativa com uma amostra pequena: mede-se no piloto.

## O coletor

`leis-portugal collect dgsi` (`src/leis_portugal/sources/dgsi.py`, testes em `tests/test_dgsi.py`):

```
leis-portugal collect dgsi --contar --tribunais todas      # só contar
leis-portugal collect dgsi --tribunais jstj --desde 2020-01-01 --limit 500   # piloto
leis-portugal collect dgsi                                   # o STJ e as Relações, tudo
```

- **Onde grava:** `recolhas/dgsi/<base>.jsonl`, um acórdão por linha, **fora do `data/` e fora do git** (`/recolhas/` está no `.gitignore`). As falhas vão para `recolhas/dgsi/<base>.falhas.jsonl`. `--saida` muda a pasta.
- **Retoma:** lê os `unid` já gravados e salta-os; uma linha cortada por uma interrupção recolhe-se outra vez.
- **Ritmo:** `HttpClient(min_interval=5.0)`, com o User-Agent do projeto e as novas tentativas do cliente comum; `--intervalo` muda o ritmo, nunca abaixo de 1 s.
- **Ordem:** do mais recente para o mais antigo; `--desde` pára na data.
- **Piloto de 19/12:** 3 acórdãos da Relação de Guimarães, de dezembro de 2026, numa pasta temporária fora do repositório: os 3 com texto integral, 0 falhas, 0 alertas de dados pessoais.

### Dados pessoais (RGPD)

- **Os acórdãos vêm pseudonimizados** pelos tribunais (AA, BB…; critérios do CSM). O coletor guarda o texto como vem e não reidentifica nem cruza ninguém.
- **Os campos das partes não se guardam.** As páginas antigas do STA trazem os nomes nos campos «Recorrente» e «Recorrido» (visto numa página de 1990). O coletor deita fora esses campos e regista só o nome do campo em `campos_omitidos`.
- **Alertas:** cada acórdão leva em `alertas_dados_pessoais` a contagem do que parece ter escapado à pseudonimização no sumário e no texto: NIF, correio eletrónico, telefone, matrícula e cartão de cidadão. Só assinala; não muda o texto. Os nomes próprios não se detetam com uma regra destas.
- **Minimização:** não se guarda o HTML, só os campos e o texto, com o `sha256` da página para provar a origem.

## O que fica público: proposta (decisão do João)

| Onde | O quê |
|---|---|
| **GitHub** | o código do coletor, os testes e este relatório. Nenhum acórdão. |
| **Hugging Face** (proposta) | os metadados (tribunal, processo, data, relator, descritores, meio processual, decisão, legislação nacional, ligação ao dgsi.pt) e o sumário de cada acórdão. |
| **Só no computador de cada pessoa** | o texto integral, recolhido pelo próprio coletor ou descarregado à parte, e o índice que o usa. |

Porquê esta divisão:

- o sumário e os metadados chegam para ligar cada artigo aos acórdãos que o aplicaram e para mostrar o sentido da decisão, que é o que o fluxo de caso precisa;
- o texto integral é onde estão as falhas de pseudonimização, e publicá-lo em bloco faz do projeto quem as difunde. O RAG cita sempre a ligação ao acórdão no dgsi.pt;
- **alternativa** (sugerida no chat): publicar no HF também o texto integral, depois de uma passagem de anonimização (NER) que mascare nomes, moradas, NIF e matrículas. Dá mais trabalho e precisa de uma medição da passagem (quantos nomes escapam numa amostra lida à mão) antes de publicar;
- em qualquer dos casos, os acórdãos com alertas ficam fora do que se publica até serem revistos.

## Por fazer

1. **Decisão do João:** o que vai para o HF (só metadados e sumário, ou também o texto anonimizado) e o ritmo (5 ou 2 segundos).
2. **Piloto:** `--tribunais jstj --desde 2020-01-01`, para medir o tamanho, a proporção com texto integral, os alertas e uma amostra lida à mão.
3. **Recolha completa** do STJ e das Relações, em várias corridas.
4. **Ligação aos artigos:** o campo «Legislação Nacional» e o sumário, com `rag.jurisprudencia.normas` e o resolvedor de `rag.uniformizacao`; medir a precisão numa amostra antes de entrar no índice.
5. **ECLI** pelo portal do CSM.
6. **JORAM:** coletor próprio (PDF por série e ano), quando se decidir.

## Fontes consultadas

- [dgsi.pt](https://www.dgsi.pt/): página inicial, `robots.txt` (404), as páginas `?OpenDatabase` das 11 bases, a listagem em XML e 9 acórdãos.
- `https://www.tcontas.pt/robots.txt` (404) e a página inicial.
- `https://www.parlamento.pt/robots.txt` (403) e `reports/parlamento-e-anacom.md`.
- `https://www.bportugal.pt/robots.txt` (verificação anti-robôs) e as [regras sobre o acesso e a reutilização do BdP](https://www.bportugal.pt/sites/default/files/anexos/documentos-relacionados/regras_sobre_o_acesso_e_a_reutilizacao.pdf).
- `https://joram.madeira.gov.pt/robots.txt` e a página `/joram/`.
- `reports/jurisprudencia-tribunais-comuns.md` (20/11/2026), para o enquadramento.
