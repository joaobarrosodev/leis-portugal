#### 8. Síntese lógica

As matrizes que se seguem contêm uma síntese lógica das SEF, indicando:

— as SEF ou os meios e as correspondentes ameaças a que se contrapõem

— as SEF e os correspondentes objectivos de segurança IT por elas cumpridos.

|  | Ameaças | Objectivos IT |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T.Access | T.Identification | T.Faults | T.Tests | T.Design | T.Calibration_Parameters | T.Card_Data_Exchange | T.Clock | T.Environment | T.Fake_Devices | T.Hardware | T.Motion_Data | T.Non_Activated | T.Output_Data | T.Power_Supply | T.Saturation | T.Security_Data | T.Security_Data | T.Stored_Data | O.Access | O.Accountability | O.Audit | O.Authentication | O.Integrity | O.Output | O.Processing | O.Reliability | O.Secured_Data_Exchange |  |
| Meios físicos, humanos ou processuais |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Desenvolvimento |  |  | x | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Fabrico |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Entrega |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Activação | x |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Geração de dados de segurança |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  |
| Transporte de dados de segurança |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  |
| Disponibilidade do cartão |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Cartão de um só condutor |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Rastreabilidade do cartão |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Centros de ensaio homologados |  |  |  |  |  | x |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Inspecção/calibração regular |  |  |  |  |  | x |  | x |  |  |  | x | x |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  |
| Centros de ensaio de confiança |  |  |  |  |  | x |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Condutores de confiança |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Controlos de aplicação da lei |  | x |  |  |  | x | x |  | x |  | x |  | x |  | x |  |  | x | x |  |  |  |  |  |  |  |  |  |
| Actualizações do software |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |
| Funções de concretização da segurança |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Identificação e autenticação |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| UIA_201 Identificação do sensor |  |  |  |  |  |  |  |  |  | x |  | x |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  | x |
| UIA_202 Identidade do sensor |  |  |  |  |  |  |  |  |  | x |  | x |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  | x |
| UIA_203 Autenticação do sensor |  |  |  |  |  |  |  |  |  | x |  | x |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  | x |
| UIA_204 Reidentificação e reautenticação do sensor |  |  |  |  |  |  |  |  |  | x |  | x |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  | x |
| UIA_205 Autenticação infalsificável |  |  |  |  |  |  |  |  |  | x |  | x |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |
| UIA_206 Falha da autenticação |  |  |  |  |  |  |  |  |  | x |  | x |  |  |  |  |  |  |  |  |  | x |  |  |  |  | x |  |
| UIA_207 Identificação do utilizador | x | x |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  | x |
| UIA_208 Identidade do utilizador | x | x |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  | x |
| UIA_209 Autenticação do utilizador | x | x |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  | x |  | x |  |  |  |  |  | x |
| UIA_210 Reautenticação do utilizador | x | x |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  | x |
| UIA_211 Meios de autenticação | x | x |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  |  |
| UIA_212 Verificações do PIN | x | x |  |  |  | x |  | x |  |  |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  |  |
| UIA_213 Autenticação infalsificável | x | x |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  |  |
| UIA_214 Falha da autenticação | x | x |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |
| UIA_215 Identificação de utilizador à distância | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  | x |
| UIA_216 Identidade de utilizador à distância | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  |  |
| UIA_217 Autenticação de utilizador à distância | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  | x |
| UIA_218 Meios de autenticação | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  |  |
| UIA_219 Autenticação infalsificável | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  |  |
| UIA_220 Falha da autenticação | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| UIA_221 Identificação de dispositivo de gestão | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  |  |
| UIA_222 Autenticação de dispositivo de gestão | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  |  |
| UIA_223 Autenticação infalsificável | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  |  |
| Controlo do acesso |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| ACC_201 Política de controlo do acesso | x |  |  |  |  | x |  | x |  |  |  |  |  |  |  |  | x |  | x | x |  |  |  |  |  |  |  |  |
| ACC_202 Direitos de acesso a funções | x |  |  |  |  | x |  | x |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |
| ACC_203 Direitos de acesso a funções | x |  |  |  |  | x |  | x |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |
| ACC_204 ID da VU |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |
| ACC_205 ID do sensor conectado |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |
| ACC_206 Dados de calibração | x |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |
| ACC_207 Dados de calibração |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |
| ACC_208 Dados ajustamento tempo |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |
| ACC_209 Dados ajustamento tempo |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  | x | x |  |  |  |  |  |  |  |  |
| ACC_210 Dados de segurança |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  | x | x |  |  |  |  |  |  |  |  |
| ACC_211 Estrutura do ficheiro e condições de acesso | x |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  | x |  | x | x |  |  |  |  |  |  |  |  |
| Responsabilização |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| ACT_201 Responsabilização de condutores |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |
| ACT_202 Dados de ID da VU |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x | x |  |  |  |  |  |  |
| ACT_203 Responsabilização de centros de ensaio |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |
| ACT_204 Responsabilização de controladores |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |
| ACT_205 Responsabilização do movimento do veículo |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |
| ACT_206 Modificação de dados de responsabilização |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  | x |  |  | x |  |
| ACT_207 Modificação de dados de responsabilização |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  | x |  |  | x |  |
| Auditoria |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| AUD_201 Registos de auditoria |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |
| AUD_202 Lista de incidentes de auditoria | x |  |  |  |  |  | x |  |  |  | x | x |  | x | x |  |  |  | x |  |  | x |  |  |  |  |  |  |
| AUD_203 Regras de memorização de registos de auditoria |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |
| AUD_204 Registo de auditoria do sensor |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |
| AUD_205 Instrumentos de auditoria |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |
| Reutilização |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| REU_201 Reutilização |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  | x | x |  |
| Precisão |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| ACR_201 Política de controlo do fluxo de informação |  |  |  |  |  | x |  |  | x |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x | x |  |
| ACR_202 Transferências internas |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  | x | x | x |  |
| ACR_203 Transferências internas |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  | x |  |  |  |  |  |  |
| ACR_204 Integridade de dados memorizados |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  | x |  |  | x |  |
| ACR_205 Integridade de dados memorizados |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  | x |  |  |  |  |  |  |
| Fiabilidade |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| RLB_201 Ensaios de fabrico |  |  |  | x | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |
| RLB_202 Auto-ensaios |  |  | x |  |  |  |  |  |  |  | x |  |  |  | x |  |  | x |  |  |  |  |  |  |  |  | x |  |
| RLB_203 Auto-ensaios |  |  |  |  |  |  |  |  |  |  | x |  |  |  | x |  |  | x |  |  |  | x |  |  |  |  |  |  |
| RLB_204 Análise do software |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  | x |  |
| RLB_205 Input de software |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  | x | x | x |  |
| RLB_206 Abertura da caixa |  |  |  |  | x |  |  |  | x |  | x |  |  | x |  |  | x | x | x |  |  |  |  |  | x |  | x |  |
| RLB_207 Sabotagem do hardware |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |
| RLB_208 Sabotagem do hardware |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |
| RLB_209 Interrupções da alimentação energética |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  | x |  |
| RLB_210 Interrupções da alimentação energética |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  | x |  |  |  |  |  |  |
| RLB_211 Restabelecimento (reset) |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |
| RLB_212 Disponibilidade de dados |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x | x |  |
| RLB_213 Libertação do cartão |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |
| RLB_214 Sessão de cartão incorrectamente encerrada |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |
| RLB_215 Aplicações múltiplas |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |
| Intercâmbio de dados |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| DEX_201 Importação segura de dados de movimento |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |
| DEX_202 Importação segura de dados de movimento |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |
| DEX_203 Importação segura de dados de cartão |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| DEX_204 Importação segura de dados de cartão |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |  |  |  |  |  |  |
| DEX_205 Exportação segura de dados para cartões |  |  |  |  |  |  | x |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x |
| DEX_206 Prova de origem |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x | x |  |  |  |
| DEX_207 Prova de origem |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x | x |  |  |  |
| DEX_208 Exportação segura para meios externos |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x | x |  |  |  |
| Apoio criptográfico |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| CSP_201 Algoritmos |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x | x |
| CSP_202 Geração de chaves |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x | x |
| CSP_203 Distribuição de chaves |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x | x |
| CSP_204 Acesso a chaves |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x | x |
| CSP_205 Destruição de chaves |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | x | x |
