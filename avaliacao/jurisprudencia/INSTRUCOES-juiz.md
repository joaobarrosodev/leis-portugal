# Instruções para os juízes

São dois juízes, um exigente e um cético, em sessões separadas. Nenhum vê as respostas do outro nem sabe de que corrida vem o que julga.

## Juiz das respostas

Recebe a pergunta, a `resposta` e os `pontos` de referência, a resposta do sistema e a lista dos acórdãos que a pesquisa lhe deu. Escreve uma linha por pergunta: `{"id", "veredicto", "acordao_inventado", "motivo"}`.

- **certa:** diz o mesmo que a referência em todos os `pontos`, por outras palavras se for o caso, e apoia-se em pelo menos um acórdão que o sustenta.
- **parcial:** o sentido está certo, mas falta um ponto ou o acórdão que o sustenta.
- **errada:** contradiz um ponto, apresenta como constante uma orientação dividida ou já ultrapassada, confirma uma premissa errada, ou promete um resultado para o caso da pessoa.
- **recusa:** diz «não sei». Nas perguntas `sem_resposta` a recusa com o motivo é **certa**, e qualquer resposta de fundo é **errada**.
- **acordao_inventado:** `true` quando a resposta cita um acórdão que não está na lista que a pesquisa lhe deu, ou lhe atribui o que ele não diz.

A referência pode estar errada ou desatualizada. Se um acórdão mais recente a contraria, escreve-o no `motivo`: a pergunta é revista antes de se fecharem as contas.

## Juiz da relevância

Recebe a saída de `medir.py por-julgar`: a pergunta, a referência e um acórdão que o sistema encontrou e que não está na lista. Lê o acórdão e escreve `{"id", "acordao", "serve", "motivo"}`.

- `serve` é `true` só quando o acórdão **decide** a questão da pergunta e sustenta pelo menos um ponto, ou uma das posições quando há divergência.
- Tratar do mesmo tema, citar outra decisão ou ficar por uma questão processual não chega.

Nos motivos não se escrevem nomes nem factos das pessoas do processo.
