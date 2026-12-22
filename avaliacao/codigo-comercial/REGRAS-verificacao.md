# Verificação às cegas (sessão B): Código Comercial

Cada linha do ficheiro de entrada tem `id`, `pergunta`, `data_referencia` e `fonte` (`titulo`, `artigo`, `epigrafe`, `texto` e, em algumas, `estado` e `texto_anterior`). NÃO tens a resposta certa. Lê só esse ficheiro: não abras mais nada no repositório nem na internet, e não uses o que sabes da lei para completar o texto. O texto é muitas vezes o de 1888, com a ortografia da época.

Escreve no ficheiro de saída uma linha JSON por `id`, pela mesma ordem:
`{"id": ..., "responde": true|false, "resposta": "...", "excerto": "...", "ambigua": true|false, "depende_de_outro": true|false, "premissa_errada": true|false, "assunto_certo": true|false|null, "notas": ""}`

- `responde`: false se o texto não responde à pergunta (nesse caso `resposta` = "Não sei", `excerto` = "").
- `resposta`: curta e completa, em português de hoje, com os números como estão no texto (por extenso ou em algarismos).
- `excerto`: a frase do `texto` que suporta a resposta, copiada letra a letra.
- `premissa_errada`: true só quando a pergunta afirma um facto que o texto contradiz. Então `responde` é true e a resposta corrige a afirmação.
- `ambigua`: true se a pergunta admite mais de uma resposta razoável.
- `depende_de_outro`: true se a resposta depende de outro artigo que não está no texto.
- Quando há `texto_anterior`, o artigo está revogado: responde que está revogado e por que diploma (ou que diploma rege hoje a matéria), pelo `estado` e pelo `texto`. `assunto_certo` diz se o `texto_anterior` tratava mesmo do que a pergunta pede; nas outras linhas é `null`.

Lê e responde a cada linha tu mesmo; não geres as respostas com um script que copie o texto. No fim responde só com uma linha: quantas perguntas, quantas respondidas, quantas ambíguas, dependentes, com premissa errada e com `assunto_certo` false.
