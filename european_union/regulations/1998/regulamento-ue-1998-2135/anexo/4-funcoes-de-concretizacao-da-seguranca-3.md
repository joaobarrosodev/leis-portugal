#### 4. Funções de concretização da segurança

A presente secção explica algumas das operações permitidas, como a atribuição ou instrução (assignment) e a selecção (selection), da referência ES PP, e apresenta alguns requisitos adicionais para o funcionamento da SEF.

O TOE deve cumprir o disposto na referência IC PP.

O TOE deve cumprir o disposto na referência ES PP, conforme explicação adiante.

O cartão deve identificar a entidade na qual está inserido e saber se se trata ou não de uma VU autenticada. Pode exportar quaisquer dados de utilização independentemente da entidade à qual estiver conectado, excepto se se tratar de um cartão de controlo, que pode exportar dados de identificação do titular unicamente para unidades-veículo autenticadas (de modo a um controlador, vendo o seu nome no visor ou na impressão, poder certificar-se de que a VU não está falsificada).

**Assignment** (FIA_UID.1.1) *Lista de acções mediadas pelo TSF*: nenhuma.

**Assignment** (FIA_ATD.1.1) *Lista de atributos de segurança*:

| USER_GROUP | : | VEHICLE_UNIT, NON_VEHICLE_UNIT, |
| --- | --- | --- |

| USER_ID | : | Número de registo do veículo (VRN) e código do Estado-Membro de registo (USER_ID é conhecido somente quando USER_GROUP = VEHICLE_UNIT). |
| --- | --- | --- |

**Assignment** (FIA_UAU.1.1) Lista de acções mediadas pelo TSF:

— Cartões de condutor e de centro de ensaio: exportação de dados de utilização com atributos de segurança (função de descarregamento de dados do cartão),

— Cartão de controlo: exportação de dados de utilização sem atributos de segurança, com excepção dos dados de identificação do titular.

A autenticação de uma VU deve ser efectuada por comprovação em como a unidade é detentora de dados de segurança que somente o sistema poderia distribuir.

**Selection** (FIA_UAU.3.1 e FIA_UAU.3.2): evitar.

**Assignment** (FIA_UAU.4.1) *Mecanismo(s) identificado(s) de autenticação*: qualquer mecanismo de autenticação.

O cartão de centro de ensaio deve proporcionar um mecanismo adicional de autenticação mediante a verificação de um código PIN (mecanismo destinado a que a VU assegure a identidade do titular do cartão, e não a proteger o conteúdo deste último).

As atribuições ou instruções (assignments) que se seguem descrevem a reacção do cartão a cada falha na autenticação de um utilizador:

**Assignment** (FIA_AFL.1.1) *Número*: 1, *lista de incidentes de autenticação*: autenticação de um dispositivo de interface de cartão.

**Assignment** (FIA_AFL.1.2) Lista de acções:

— avisar (alertar) a entidade conectada,

— considerar o utilizador como NON_VEHICLE_UNIT.

As atribuições ou instruções (assignments) que se seguem descrevem a reacção do cartão em caso de falha do mecanismo adicional de autenticação requerido em UIA_302:

**Assignment** (FIA_AFL.1.1) *Número*: 5, *lista de incidentes de autenticação*: verificações do código PIN (cartão de centro de ensaio).

**Assignment** (FIA_AFL.1.2) Lista de acções:

— avisar (alertar) a entidade conectada,

— bloquear o procedimento de verificação do PIN de modo a falhar qualquer subsequente tentativa de verificação do PIN,

— poder indicar a utilizadores subsequentes a razão do bloqueamento.

Na fase de utilizador final do seu ciclo de vida, o cartão tacográfico é objecto de uma só Security Function Policy («política de função de segurança» ou SFP) para controlo do acesso, designada AC_SFP.

**Assignment** (FDP_ACC.2.1) *SFP de controlo do acesso*: AC_SFP.

**Assignment** (FDP_ACF.1.1) *Controlo do acesso*: AC_SFP.

**Assignment** (FDP_ACF.1.1) *Grupo nomeado de atributos de segurança*: USER_GROUP.

**Assignment** (FDP_ACF.1.2) *Regras de acesso entre sujeitos controlados e objectos controlados que efectuam operações controladas sobre objectos controlados*:

| GENERAL_READ | : | Os dados de utilização podem ser lidos do TOE por qualquer utilizador, com excepção dos dados de identificação do titular do cartão, que só podem ser lidos dos cartões de controlo por VEHICLE_UNIT. |
| --- | --- | --- |

| IDENTIF_WRITE | : | Os dados de identificação só podem ser escritos uma vez e antes da fase 6 do ciclo de vida do cartão. Nenhum utilizador pode escrever ou modificar dados de identificação durante a fase de utilizador final do referido ciclo. |
| --- | --- | --- |

| ACTIVITY_WRITE | : | Os dados de actividade só podem ser escritos no TOE por VEHICLE_UNIT. |
| --- | --- | --- |

| SOFT_UPGRADE | : | Nenhum utilizador pode reformar (upgrade) o suporte lógico (software) do TOE. |
| --- | --- | --- |

| FILE_STRUCTURE | : | A estrutura dos ficheiros e as condições de acesso devem ser criadas antes de terminar a fase 6 do ciclo de vida do TOE, bloqueando-se em seguida a possibilidade de quaisquer modificações ou apagamento subsequentes. |
| --- | --- | --- |

O TOE deve guardar dados permanentes de identificação.

Deve ser dada uma indicação sobre a hora e a data da personalização do TOE. Essa indicação deve permanecer inalterável.

O TOE deve acompanhar (monitor) os incidentes que indiquem potencial violação da sua segurança.

**Assignment** (FAU_SAA.1.2) Subconjunto de incidentes definidos passíveis de auditoria:

— falha na identificação do titular do cartão (5 verificações sucessivas e infrutíferas do PIN),

— erro de auto-ensaio,

— erro de integridade dos dados memorizados,

— erro de integridade dos dados de actividade introduzidos.

**Assignment** (FDP_SDI.2.2) *Acções a empreender*: alertar a entidade conectada.

**Assignment** (FDP_DAU.1.1) *Lista de objectos ou tipos de informação*: Dados de actividade.

**Assignment** (FDP_DAU.1.2) *Lista de sujeitos*: Quaisquer.

**Selection** (FPT_TST.1.1): no arranque e periodicamente durante o funcionamento normal.

«no arranque» significa antes de executado o código (e não necessariamente durante o procedimento Answer To Reset).

Os auto-ensaios do TOE devem incluir a verificação da integridade de todos os códigos informáticos não memorizados na ROM.

Ao detectar um erro de auto-ensaio, a TSF deve alertar a entidade conectada.

Terminado o ensaio do sistema, os comandos e acções específicos de ensaio devem ser todos desactivados ou removidos. Não deve ser possível contornar estes controlos ou restaurá-los para reutilização. Durante uma determinada fase do ciclo de vida, nunca deve ser possível o acesso a um comando associado exclusivamente a outra fase.

Não deve haver possibilidade de analisar, esmiuçar (debug) ou modificar o suporte lógico (software) do TOE no campo.

As entradas (inputs) de fontes externas não devem ser aceites como código executável.

O TOE deve preservar um estado de segurança durante cortes ou variações na alimentação energética.

Na eventualidade de interrupção (ou de variação) na alimentação energética do TOE ou de paragem prematura de uma transacção, ou ainda em quaisquer situações de restabelecimento (reset conditions), o TOE deve ser restaurado ou restabelecido (reset) sem choque.

O TOE deve verificar a integridade e a autenticidade dos dados importados de uma VU.

Ao ser detectado um erro de integridade em dados importados, o TOE deve:

— alertar a entidade conectada,

— renunciar a utilizar os dados.

O TOE deve exportar dados de utilização para a VU com atributos de segurança associados, para que a VU possa verificar a integridade e a autenticidade deles.

O TOE deve gerar uma prova de origem dos dados descarregados para meios externos.

O TOE deve proporcionar capacidade de verificação da prova de origem dos dados descarregados para o receptor.

O descarregamento de dados do TOE para meios externos de memorização deve ser efectuado com atributos de segurança associados, de modo a poder ser verificada a integridade desses dados.

A eventual geração de chaves criptográficas de sessão pela TSF deve obedecer a algoritmos especificados de geração e a dimensões especificadas das chaves. As chaves geradas devem ter um número limitado de utilizações possíveis (TBD pelo fabricante, mas não mais de 240).

A eventual distribuição de chaves criptográficas pela TSF deve obedecer a métodos especificados de distribuição das chaves.
