#### 4. Funções de concretização da segurança

A VU deve poder estabelecer, em qualquer interacção, a identidade do sensor de movimentos ao qual esteja conectada.

A identidade do sensor de movimentos conectado consiste nos seus números de homologação e de série.

A VU deve autenticar o sensor de movimentos a que esteja ligada:

— ao ser efectuada a ligação do sensor,

— a cada calibração do aparelho de controlo,

— ao ser restabelecida a alimentação energética.

A autenticação deve ser mútua e despoletada pela VU.

A VU deve periodicamente (periodicidade TBD pelo fabricante, mas superior a uma vez por hora) reidentificar e reautenticar o sensor de movimentos a que esteja conectada e assegurar que o sensor identificado durante a última calibração do aparelho de controlo não foi alterado.

A VU deve detectar e impedir a utilização de dados de autenticação que tenham sido copiados e reproduzidos.

Se forem detectadas (TBD pelo fabricante, mas não mais de 20) tentativas consecutivas de autenticação infrutífera, e/ou se se detectar que a identidade do sensor de movimentos foi alterada em contexto não autorizado (isto é, fora de uma calibração do aparelho de controlo), a SEF deve:

— gerar um registo de auditoria do incidente,

— avisar (alertar) o utilizador,

— continuar a aceitar e a utilizar dados de movimento não securizados enviados pelo sensor de movimentos.

A VU deve seguir permanente e selectivamente a identidade de dois utilizadores, acompanhando os cartões tacográficos inseridos no aparelho de controlo, respectivamente na ranhura do condutor e na ranhura do ajudante.

A identidade do utilizador consiste em:

— grupo do utilizador:

— DRIVER (cartão de condutor)

— CONTROLLER (cartão de controlo)

— WORKSHOP (cartão de centro de ensaio)

— COMPANY (cartão de empresa)

— UNKNOWN (nenhum cartão inserido)

— ID do utilizador, composta de:

— código do Estado-Membro emissor do cartão e número do cartão

— UNKNOWN, se o grupo do utilizador for UNKNOWN (desconhecido).

As identidades UNKNOWN podem ser conhecidas implícita ou explicitamente.

A VU deve autenticar os seus utilizadores ao serem inseridos os respectivos cartões.

A VU deve reautenticar os seus utilizadores:

— ao ser restabelecida a alimentação energética,

— periodicamente ou após a ocorrência de incidentes específicos (periodicidade TBD pelos fabricantes, mas superior a uma vez por dia).

A autenticação deve ser efectuada por comprovação em como o cartão inserido é um cartão tacográfico válido, detentor de dados de segurança que somente o sistema poderia distribuir. A autenticação deve ser mútua e despoletada pela VU.

Para além do supradisposto, os centros de ensaio devem ser autenticados com êxito mediante uma verificação do PIN. Os PIN devem ter um mínimo de 4 caracteres de comprimento.

Nota: caso o PIN seja transferido para a VU a partir de um aparelho externo localizado nas vizinhanças da VU, a sua confidencialidade não carece de protecção durante a transferência.

A VU deve detectar e impedir a utilização de dados de autenticação que tenham sido copiados e reproduzidos.

Logo que sejam detectadas 5 tentativas consecutivas de autenticação infrutífera, a SEF deve:

— gerar um registo de auditoria do incidente,

— avisar (alertar) o utilizador,

— considerar que o utilizador é UNKNOWN e o cartão não válido (definição z no anexo I B e requisito 007).

A capacidade de ligar uma empresa à distância é opcional. Por conseguinte, a presente secção aplica-se somente se tal opção for concretizada.

Em cada interacção com uma empresa ligada à distância, a VU deve poder estabelecer a identidade da empresa.

A identidade da empresa conectada à distância deve consistir no código do Estado-Membro emissor do cartão da empresa e no número deste cartão.

Antes de permitir a exportação de quaisquer dados para uma empresa conectada à distância, a VU deve autenticar a empresa com êxito.

A autenticação deve ser efectuada por comprovação em como a empresa é titular de um cartão válido, detentor de dados de segurança que somente o sistema poderia distribuir.

A VU deve detectar e impedir a utilização de dados de autenticação que tenham sido copiados e reproduzidos.

Logo que sejam detectadas 5 tentativas consecutivas de autenticação infrutífera, a VU deve:

— avisar (alertar) a empresa conectada à distância.

Os fabricantes de unidades-veículo podem prever dispositivos dedicados para funções adicionais de gestão das VU (por exemplo, reclassificação ou actualização do suporte lógico, recarga dos dados de segurança, etc.). Por conseguinte, a presente secção aplica-se somente se tal opção for concretizada.

Em cada interacção com um dispositivo de gestão, a VU deve poder estabelecer a identidade do mesmo.

Antes de permitir qualquer nova interacção, a VU deve autenticar com êxito o dispositivo de gestão.

A VU deve detectar e impedir a utilização de dados de autenticação que tenham sido copiados e reproduzidos.

Os controlos do acesso asseguram que a informação seja lida do TOE, criada no TOE ou modificada para o TOE apenas por agente devidamente autorizado.

De notar que, embora apresentem características de privacidade e sensibilidade comercial, os dados de utilizador registados pela VU não têm natureza confidencial. Por conseguinte, o requisito de funcionamento relacionado com direitos de acesso à leitura de dados (requisito 011) não é objecto de qualquer função de concretização da segurança.

A VU deve gerir e verificar os direitos de acesso a funções e dados.

A VU deve aplicar as regras de selecção do modo de funcionamento (requisitos 006 a 009).

A VU deve utilizar o modo de funcionamento correspondente à aplicação das regras de controlo do acesso às funções (requisito 010).

A VU deve aplicar as regras de acesso à escrita dos dados da sua identificação (requisito 076).

A VU deve aplicar as regras de acesso à escrita dos dados de identificação do sensor de movimentos emparelhado (requisitos 079 e 155).

Uma vez activada, a VU deve garantir que dados de calibração possam ser introduzidos e armazenados na sua memória somente em modo de calibração (requisitos 154 e 156).

Uma vez activada, a VU deve aplicar as regras de acesso à escrita e ao apagamento dos dados de calibração (requisito 097).

Uma vez activada, a VU deve garantir que dados de ajustamento do tempo possam ser introduzidos e armazenados na sua memória somente em modo de calibração (requisito não aplicável a pequenos ajustamentos do tempo autorizados pelos requisitos 157 e 158).

Uma vez activada, a VU deve aplicar as regras de acesso à escrita e ao apagamento dos dados de ajustamento do tempo (requisito 100).

A VU deve aplicar os devidos direitos de acesso à leitura e à escrita de dados de segurança (requisito 080).

A estrutura dos ficheiros de dados de aplicação e as condições de acesso devem ser criadas durante o processo de fabrico, bloqueando-se em seguida a possibilidade de quaisquer modificações ou apagamento subsequentes.

A VU deve assegurar a responsabilização dos condutores pelas suas actividades (requisitos 081, 084, 087, 105a, 105b, 109 e 109a).

A VU deve guardar dados permanentes de identificação (requisito 075).

A VU deve assegurar a responsabilização dos centros de ensaio pelas suas actividades (requisitos 098, 101 e 109).

A VU deve assegurar a responsabilização dos controladores pelas suas actividades (requisitos 102, 103 e 109).

A VU deve registar os dados odométricos (requisito 090) e os dados pormenorizados relativos à velocidade (requisito 093).

A VU deve assegurar que, uma vez registados, os dados de utilização (ou de utilizador) relacionados com os requisitos 081 a 093 e 102 a 105b, inclusive, não sejam modificados, excepto se atingirem antiguidade que justifique a sua substituição por dados novos.

A VU deve assegurar que não modificará dados já memorizados num cartão tacográfico (requisitos 109 e 109a), excepto para substituição de dados antigos por dados novos (requisito 110) ou no caso referido no apêndice 1 (secção 2.1, nota).

A capacidade de auditoria só é exigível em relação a incidentes que possam indicar manipulação ou tentativa de violação da segurança. Não é exigível para o exercício normal de direitos, ainda que com importância na perspectiva da segurança.

A VU deve registar, juntamente com os dados correlatos, os incidentes que ponham em causa a sua segurança (requisitos 094, 096 e 109).

Incidentes susceptíveis de afectar a segurança da VU:

— Tentativas de violação da segurança:

— falha da autenticação do sensor de movimentos

— falha da autenticação do cartão tacográfico

— mudança não autorizada de sensor de movimentos

— erro de integridade na introdução de dados relativos a um cartão

— erro de integridade de dados memorizados relativos a um utilizador

— erro de transferência interna de dados

— abertura não autorizada da caixa

— sabotagem do equipamento informático (hardware),

— Última sessão de cartão incorrectamente encerrada

— Incidente «erro nos dados de movimento»

— Incidente «interrupção da alimentação energética»

— Falha interna da VU.

A VU deve aplicar as regras de memorização dos registos de auditoria (requisitos 094 e 096).

A VU deve armazenar na sua memória (isto é, memorizar) os registos de auditoria gerados pelo sensor de movimentos.

Deve ser possível imprimir, visualizar e descarregar registos de auditoria.

A VU deve assegurar que objectos de memorização temporária possam ser reutilizados sem que tal implique fluxos de informação inadmissíveis.

A VU deve assegurar que os dados de utilização (ou de utilizador) relacionados com os requisitos 081, 084, 087, 090, 093, 102, 104, 105, 105a e 109 só possam ser processados a partir das fontes correctas de entrada (ou seja, de input):

— dados de movimento do veículo,

— relógio de tempo real da VU,

— parâmetros de calibração do aparelho de controlo,

— cartões tacográficos,

— entradas do utilizador.

A VU deve assegurar que os dados de utilização aferentes ao requisito 109a só possam ser introduzidos relativamente ao período «última retirada/actual inserção do cartão» (requisito 050a).

O disposto nesta secção aplica-se somente se a VU for composta por peças fisicamente separadas.

Se forem transferidos entre peças da VU fisicamente separadas, os dados devem ser protegidos contra o risco de modificação.

Se se detectar algum erro durante uma transferência interna de dados, a transmissão deve ser repetida e a SEF gerará um registo de auditoria do incidente.

A VU deve verificar a ocorrência de erros de integridade nos dados de utilização armazenados na sua memória.

Se detectar algum erro de integridade nos dados de utilização memorizados, a SEF deve gerar um registo de auditoria.

Os comandos, acções e pontos de teste específicos dos requisitos de ensaio na fase de fabrico da VU devem ser todos desactivados ou removidos antes da activação da VU, não devendo ser possível restaurá-los para posterior reutilização.

A VU deve executar auto-ensaios de funcionamento correcto quer durante o arranque quer durante o funcionamento normal. Os auto-ensaios da VU incluirão uma verificação da integridade dos dados de segurança e uma verificação da integridade do código executável memorizado (se não estiver na ROM).

Se for detectada alguma falha interna no decurso dos auto-ensaios, a SEF deve:

— gerar um registo de auditoria (falha interna da VU), excepto em modo de calibração

— preservar a integridade dos dados memorizados.

Não deve haver possibilidade de analisar ou esmiuçar (debug) o suporte lógico (software) no campo, depois de activada a VU.

As entradas (inputs) de fontes externas não devem ser aceites como código executável.

Se tiver sido projectada de modo a poder ser aberta, a VU deve detectar qualquer abertura da caixa, excepto em modo de calibração, mesmo sem alimentação energética externa durante um mínimo de 6 meses. Neste caso, a SEF gerará um registo de auditoria do incidente (é aceitável que o registo de auditoria seja gerado e memorizado após o restabelecimento da alimentação energética).

Se por concepção não puder ser aberta, a VU deve ser projectada de modo a poderem ser facilmente detectadas (por exemplo, por inspecção visual) tentativas de fraude física.

Uma vez activada, a VU deve detectar sabotagens (TBD pelo fabricante) do hardware (ou seja, do equipamento informático).

No caso *supra*, a SEF deve gerar um registo de auditoria e a VU deve: (TBD pelo fabricante).

A VU deve detectar desvios dos valores especificados para a alimentação energética, incluindo o corte.

No caso *supra*, a SEF deve:

— gerar um registo de auditoria (excepto em modo de calibração)

— preservar o estado de segurança da VU

— manter as funções de segurança relacionadas com componentes ou processos ainda operacionais,

— preservar a integridade dos dados memorizados.

Na eventualidade de interrupção na alimentação energética ou de paragem prematura de uma transacção, ou ainda em quaisquer situações de restabelecimento (reset conditions), a VU deve ser restaurada ou restabelecida (reset) sem choque.

A VU deve assegurar o acesso, sempre que requerido, aos recursos, e que os recursos não sejam requeridos nem retidos desnecessariamente.

A VU deve assegurar que os cartões não possam ser libertados antes de neles memorizados os dados pertinentes (requisitos 015 e 016).

No caso *supra*, a SEF deve gerar um registo de auditoria do incidente.

Se a VU proporcionar aplicações para além da aplicação tacográfica, todas elas devem ser física e/ou logicamente separadas umas das outras. Estas aplicações não devem partilhar dados de segurança. Em cada momento, estará activada uma só função.

A presente secção incide no intercâmbio de dados entre a VU e dispositivos a ela ligados.

A VU deve verificar a integridade e a autenticidade dos dados de movimento importados do sensor de movimentos.

Ao ser detectado um erro de integridade ou autenticidade nos dados de movimento, a SEF deve:

— gerar um registo de auditoria

— continuar a utilizar os dados importados.

A VU deve verificar a integridade e a autenticidade dos dados de movimento importados dos cartões tacográficos.

Ao ser detectado um erro de integridade ou autenticidade nos dados de um cartão, a SEF deve:

— gerar um registo de auditoria

— rejeitar a utilização dos dados.

A exportação de dados de movimento da VU para um cartão tacográfico inteligente deve ser efectuada com atributos de segurança associados, de modo a que o cartão possa verificar a integridade e a autenticidade desses dados.

A VU deve gerar uma prova de origem dos dados descarregados para meios externos.

A VU deve proporcionar capacidade de verificação da prova de origem dos dados descarregados para o receptor.

O descarregamento de dados da VU para meios externos de memorização deve ser efectuado com atributos de segurança associados, de modo a poderem ser verificadas a integridade e a autenticidade desses dados.

O disposto nesta secção aplica-se somente quando necessário, dependendo dos mecanismos de segurança utilizados e das soluções do fabricante.

As operações criptográficas executadas pela VU devem obedecer a um algoritmo especificado e a uma dimensão especificada de chave criptográfica.

A eventual geração de chaves criptográficas pela VU deve obedecer a algoritmos especificados de geração e a dimensões especificadas das chaves.

A eventual distribuição de chaves criptográficas pela VU deve obedecer a métodos especificados de distribuição das chaves.

O eventual acesso a chaves criptográficas pela VU deve obedecer a métodos especificados de acesso às chaves.

A eventual destruição de chaves criptográficas pela VU deve obedecer a métodos especificados de destruição das chaves.
