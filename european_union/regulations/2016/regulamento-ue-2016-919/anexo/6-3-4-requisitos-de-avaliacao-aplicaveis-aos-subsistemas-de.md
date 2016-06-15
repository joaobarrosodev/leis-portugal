### 6.3.4. Requisitos de avaliação aplicáveis aos subsistemas de via

A finalidade das avaliações realizadas no âmbito da presente ETI é verificar se os equipamentos satisfazem os requisitos do capítulo 4.

Contudo, para a conceção da parte ETCS do subsistema de controlo-comando e sinalização de via, são necessárias informações específicas sobre as diversas aplicações. Nessas informações incluem-se:

1. As características da via como rampas, distâncias, posições dos elementos da linha, Eurobalise/Euroloop, posições a proteger, etc.;

2. As informações e regras de sinalização que têm de ser tratadas pelo sistema ETCS.

A presente ETI não abrange as verificações destinadas a avaliar se as informações relativas a aplicações específicas estão corretas.

Independentemente do módulo escolhido:

1. O quadro 6.3 indica as verificações que devem ser realizadas para controlar um subsistema de controlo-comando e sinalização de via e os parâmetros fundamentais que devem ser respeitados.

2. A funcionalidade e o desempenho já controlados ao nível dos componentes de interoperabilidade não necessitam de uma verificação adicional.

| Aspeto | Que avaliar | Elementos comprovativos |
| --- | --- | --- |
| Utilização dos componentes de interoperabilidade | Verificar se todos os componentes de interoperabilidade a integrar no subsistema estão cobertos por uma declaração CE de conformidade e pelo certificado correspondente | Existência e conteúdo dos documentos |
| Verificar as restrições à utilização dos componentes de interoperabilidade relativamente às características do subsistema e do ambiente | Avaliação de impacto por verificação dos documentos |  |
| Verificar se o certificado dos componentes de interoperabilidade certificados com base em versões anteriores da ETI Controlo-Comando e Sinalização ainda garante a conformidade com os requisitos da ETI em vigor | Avaliação de impacto por comparação das especificações referidas na ETI e dos certificados dos componentes de interoperabilidade |  |
| Utilização dos sistemas de deteção de comboios | Verificar se os tipos escolhidos satisfazem os requisitos da ETI Controlo-Comando e Sinalização – parâmetros fundamentais 4.2.10 e 4.2.11 | Verificação dos documentos |
| Integração dos componentes de interoperabilidade no subsistema | Verificar se as interfaces internas do subsistema foram corretamente instaladas e se funcionam de forma adequada – parâmetros fundamentais 4.2.5 e 4.2.7 | Verificações de acordo com as especificações |
| Verificar se as funções adicionais (não especificadas na presente ETI) não afetam as funções obrigatórias | Avaliação de impacto |  |
| Verificar se os valores dos identificadores ETCS estão dentro do intervalo permitido e, se exigido pela presente ETI, têm valores únicos – parâmetro fundamental 4.2.9 | Verificação das especificações de projeto |  |
| Integração com a infraestrutura | Verificar se os equipamentos foram adequadamente instalados – parâmetros fundamentais 4.2.3 e 4.2.4 e condições de instalação especificadas pelo fabricante | Resultados das verificações (de acordo com as especificações referidas nos parâmetros fundamentais e as normas de instalação do fabricante) |
| Verificar se o equipamento do subsistema de controlo-comando e sinalização de via é compatível com o ambiente da via – parâmetro fundamental 4.2.16. | Verificação dos documentos (certificados dos componentes de interoperabilidade e possíveis métodos de integração verificados com base nas características da via) |  |
| Integração com a sinalização instalada na via | Verificar se todas as funções exigidas pela aplicação são implementadas em conformidade com as especificações referidas na presente ETI – parâmetro fundamental 4.2.3 | Verificação dos documentos (especificações do projeto do requerente e certificados dos componentes de interoperabilidade) |
| Verificar a correta configuração dos parâmetros (telegramas Eurobalise, mensagens RBC, posições dos sinais indicadores, etc.) | Verificação dos documentos (valores dos parâmetros verificados com base nas características da via e na sinalização) |  |
| Verificar se as interfaces estão corretamente instaladas e funcionam adequadamente. | Verificação do projeto e ensaios de acordo com as informações fornecidas pelo requerente |  |
| Verificar se o subsistema de controlo-comando e sinalização de via funciona corretamente de acordo com as informações das interfaces com sinalização de via (por exemplo, produção adequada de telegramas Eurobalise por uma LEU ou de mensagens pelos RBC) | Verificação do projeto e ensaios de acordo com as informações fornecidas pelo requerente |  |
| Integração com os subsistemas de controlo-comando e sinalização de bordo e com o material circulante | Verificar a cobertura do GSM-R – parâmetro fundamental 4.2.4 | Medições no local |
| Verificar a conformidade dos sistemas de deteção de comboios com os requisitos da presente ETI – parâmetro fundamental 4.2.10 | Medições no local |  |
| Verificar se os sistemas de deteção de comboios satisfazem os requisitos da presente ETI – parâmetros fundamentais 4.2.10 e 4.2.11 | Verificação dos dados das instalações existentes (para os sistemas já em utilização); realização de ensaios de acordo com as normas para os novos tipos |  |
| Verificar se todas as funções exigidas pela aplicação são implementadas em conformidade com as especificações referidas na presente ETI – parâmetros fundamentais 4.2.3, 4.2.4 e 4.2.5 | Relatórios dos cenários de ensaios operacionais especificados no ponto 6.1.2 com diferentes subsistemas de controlo-comando e sinalização de bordo certificados. Os relatórios devem indicar os cenários operacionais que foram objeto de ensaio, os equipamentos de bordo utilizados e se os ensaios foram realizados em laboratórios, em linhas de ensaio ou em condições reais |  |
| Fiabilidade, disponibilidade, manutenibilidade e segurança (RAMS) | Verificar a conformidade com os requisitos de segurança – parâmetro fundamental 4.2.1 | Aplicação dos procedimentos especificados no método comum de segurança |
| Verificar se os objetivos de fiabilidade quantitativos são respeitados – parâmetro fundamental 4.2.1 | Cálculos |  |
| Verificar o cumprimento dos requisitos relativos à manutenção – ponto 4.5.2 | Verificação dos documentos |  |
| Integração com os subsistemas de controlo-comando e sinalização de bordo e com o material circulante: ensaios em condições de exploração | Submeter o comportamento do subsistema a ensaio, no maior número de condições de exploração diferentes que seja razoavelmente possível (por exemplo, velocidade do comboio, número de comboios na linha, condições atmosféricas). O ensaio deve permitir verificar: 1) o desempenho dos sistemas de deteção de comboios – parâmetros fundamentais 4.2.10 e 4.2.11 2) se o subsistema de controlo-comando e sinalização de via é compatível com o ambiente da via – parâmetro fundamental 4.2.16. Estes ensaios também aumentarão a confiança na inexistência de avarias sistemáticas O âmbito destes ensaios não inclui os ensaios realizados em fases anteriores: devem ser tidos em conta os ensaios dos componentes de interoperabilidade e os ensaios do subsistema em ambiente simulado | Relatórios dos ensaios Indicação no certificado das condições que foram objeto de ensaio e das normas aplicadas As informações constantes do certificado e da documentação de acompanhamento devem ser suficientes para identificar eventuais verificações a realizar antes da utilização do subsistema de bordo numa rota específica Caso sejam realizados ensaios adicionais em condições de exploração para um subsistema que já dispõe de um certificado CE de verificação, a informação correspondente pode ser aditada, a pedido do requerente, como extensão da documentação que acompanha o certificado |
