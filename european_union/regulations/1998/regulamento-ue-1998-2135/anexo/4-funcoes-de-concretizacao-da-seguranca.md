#### 4. Funções de concretização da segurança

O sensor de movimentos deve poder estabelecer, em qualquer interacção, a identidade de uma entidade à qual esteja conectado (isto é, ligado).

A identidade de uma entidade conectada deve consistir em:

— grupo da entidade:

— VU

— dispositivo de gestão

— outros

— ID da entidade (somente VU).

O ID de uma VU conectada deve consistir no número de homologação e no número de série dessa VU.

O sensor de movimentos deve poder autenticar qualquer VU ou dispositivo de gestão a que esteja ligado:

— ao ser efectuada a ligação da entidade

— ao ser restabelecida a alimentação energética.

O sensor de movimentos deve poder reautenticar periodicamente a VU a que esteja ligado.

O sensor de movimentos deve detectar e impedir a utilização de dados de autenticação que tenham sido copiados e reproduzidos.

Logo que sejam detectadas (TBD pelo fabricante, mas não mais de 20) tentativas consecutivas de autenticação infrutífera, a SEF deve:

— gerar um registo de auditoria do incidente,

— avisar (alertar) a entidade,

— continuar a exportar dados de movimento em modo não securizado.

Os controlos do acesso asseguram que a informação seja lida do TOE, criada no TOE ou modificada para o TOE apenas por agente devidamente autorizado.

O sensor de movimentos deve controlar os direitos de acesso a funções e dados.

O sensor de movimentos deve garantir que os dados da sua identificação possam ser escritos somente uma vez (requisito 078).

O sensor de movimentos deve aceitar e/ou memorizar dados de utilização provenientes somente de entidades autenticadas.

O sensor de movimentos deve facultar os devidos direitos de acesso (leitura e escrita) a dados de segurança.

A estrutura dos ficheiros de dados de aplicação e as condições de acesso devem ser criadas durante o processo de fabrico, bloqueando-se em seguida a possibilidade de quaisquer modificações ou apagamento subsequentes.

O sensor de movimentos deve guardar na sua memória os dados da sua identificação (requisito 077).

O sensor de movimentos deve guardar na sua memória os dados da instalação (requisito 099).

O sensor de movimentos deve poder transmitir (output) dados de responsabilização (accountability data) a entidades autenticadas, a pedido destas.

O sensor de movimentos deve gerar registos de auditoria de incidentes que ponham em causa a sua segurança.

Incidentes susceptíveis de afectar a segurança do sensor de movimentos:

— tentativas de violação da segurança:

— falha da autenticação

— erro de integridade de dados memorizados

— erro de transferência interna de dados

— abertura não autorizada da caixa

— sabotagem do equipamento informático (ou seja, do hardware)

— falha do sensor.

Os registos de auditoria devem incluir os seguintes dados:

— data e hora do incidente,

— tipo de incidente,

— identidade da entidade conectada.

Se os dados requeridos não estiverem disponíveis, deve ser dada por defeito uma indicação adequada (TBD pelo fabricante).

No momento da geração dos registos de auditoria, o sensor de movimentos deve enviá-los para a VU, podendo também armazená-los na sua memória (isto é, memorizá-los).

Caso memorize registos de auditoria, o sensor de movimentos deve assegurar que 20 deles se mantenham indemnes ao esgotamento da capacidade de memorização, e deve igualmente poder transmitir (output) registos de auditoria memorizados a entidades autenticadas, a pedido destas.

O sensor de movimentos deve assegurar que os dados de movimento só possam ser processados e derivados a partir de entradas (input) mecânicas no sensor.

O disposto nesta secção aplica-se somente se o sensor de movimentos for composto por peças fisicamente separadas.

Se forem transferidos entre peças do sensor de movimentos fisicamente separadas, os dados devem ser protegidos contra o risco de modificação.

Se se detectar algum erro durante uma transferência interna de dados, a transmissão deve ser repetida e a SEF gerará um registo de auditoria do incidente.

O sensor de movimentos deve verificar a ocorrência de erros de integridade nos dados de utilização armazenados na sua memória.

Se detectar algum erro de integridade nos dados de utilização memorizados, a SEF deve gerar um registo de auditoria.

Os comandos, acções e pontos de teste específicos dos requisitos de ensaio na fase de fabrico devem ser todos desactivados ou removidos antes de terminar essa fase, não devendo ser possível restaurá-los para posterior reutilização.

O sensor de movimentos deve executar auto-ensaios de funcionamento correcto quer durante o arranque quer durante o funcionamento normal. Os auto-ensaios do sensor de movimentos incluirão uma verificação da integridade dos dados de segurança e uma verificação da integridade do código executável memorizado (se não estiver na ROM).

Se for detectada alguma falha interna no decurso dos auto-ensaios, a SEF deve gerar um registo de auditoria (falha do sensor).

Não deve haver possibilidade de analisar ou esmiuçar (debug) o suporte lógico (software) do sensor de movimentos no campo.

As entradas (inputs) de fontes externas não devem ser aceites como código executável.

Se tiver sido projectado de modo a poder ser aberto, o sensor de movimentos deve detectar qualquer abertura da caixa, mesmo sem alimentação energética externa durante um mínimo de 6 meses. Neste caso, a SEF gerará um registo de auditoria do incidente (é aceitável que o registo de auditoria seja gerado e memorizado após o restabelecimento da alimentação energética).

Se por concepção não puder ser aberto, o sensor de movimentos deve ser projectado de modo a poderem ser facilmente detectadas (por inspecção visual, por exemplo) tentativas de fraude física.

O sensor de movimentos deve detectar sabotagens (TBD pelo fabricante) do hardware ou equipamento informático.

No caso *supra*, a SEF deve gerar um registo de auditoria e o sensor de movimentos deve: (TBD pelo fabricante).

O sensor de movimentos deve preservar um estado de segurança durante cortes ou variações da alimentação energética.

Na eventualidade de interrupção na alimentação energética ou de paragem prematura de uma transacção, ou ainda em quaisquer situações de restabelecimento (reset conditions), o sensor de movimentos deve ser restaurado ou restabelecido (reset) sem choque.

O sensor de movimentos deve assegurar o acesso, sempre que requerido, aos recursos, e que os recursos não sejam requeridos nem retidos desnecessariamente.

Se o sensor de movimentos proporcionar aplicações para além da aplicação tacográfica, todas elas devem ser física e/ou logicamente separadas umas das outras. Estas aplicações não devem partilhar dados de segurança. Em cada momento, estará activada uma só função.

O sensor de movimentos deve exportar dados de movimento para a VU com atributos de segurança associados, de modo a que a VU possa verificar as suas integridade e autenticidade.

O disposto nesta secção aplica-se somente quando necessário, dependendo dos mecanismos de segurança utilizados e das soluções do fabricante.

As operações criptográficas executadas pelo sensor de movimentos devem obedecer a um algoritmo especificado e a uma dimensão especificada de chave criptográfica.

A eventual geração de chaves criptográficas pelo sensor de movimentos deve obedecer a algoritmos especificados de geração e a dimensões especificadas das chaves.

A eventual distribuição de chaves criptográficas pelo sensor de movimentos deve obedecer a métodos especificados de distribuição das chaves.

O eventual acesso a chaves criptográficas pelo sensor de movimentos deve obedecer a métodos especificados de acesso às chaves.

A eventual destruição de chaves criptográficas pelo sensor de movimentos deve obedecer a métodos especificados de destruição das chaves.
