## ANEXO XXII — Dispositivo para monitorização a bordo do veículo do consumo de combustível e/ou energia elétrica

1. Introdução

O presente anexo estabelece as definições e os requisitos aplicáveis para os dispositivos para monitorização a bordo do veículo do consumo de combustível e/ou energia elétrica.

2. Definições

«Monitorização do consumo de combustível e/ou de energia a bordo» («dispositivo OBFCM») é qualquer elemento da conceção, software e/ou hardware, que deteta e utiliza os parâmetros do veículo, motor, combustível e/ou energia elétrica para determinar e disponibilizar pelo menos as informações indicadas no ponto 3 e registar os valores do ciclo de vida a bordo do veículo.

O valor de «ciclo de vida» de uma quantidade determinada e registada no momento t será o valor dessa quantidade acumulada desde o final da produção do veículo até ao momento t.

«Caudal do combustível do motor» é a quantidade de combustível injetado para o motor por unidade de tempo. Não inclui o combustível injetado diretamente para o dispositivo de controlo da poluição.

«Caudal do combustível do motor» é a quantidade de combustível injetado para o motor e diretamente para o dispositivo de controlo da poluição por unidade de tempo. Não inclui o combustível utilizado por um aquecedor operado a combustível.

«Combustível total consumido (ciclo de vida)» é a acumulação da quantidade calculada de combustível injetado para o motor e a quantidade calculada de combustível injetado diretamente para o dispositivo de controlo da poluição. Não inclui o combustível utilizado por um aquecedor operado a combustível.

«Distância total percorrida (ciclo de vida)» é a acumulação da distância percorrida utilizando a mesma fonte de dados utilizada pelo conta-quilómetros do veículo.

«Energia da rede» é, para OVC-HEV, a energia elétrica que flui para a bateria quando se faz a ligação do veículo a uma fonte de alimentação externa e se desliga o motor. Não inclui perdas elétricas entre a fonte de alimentação externa e a bateria.

«Funcionamento em conservação de carga» é, para OVC-HEV, o estado de funcionamento do veículo quando o estado de carga (SOC) do REESS pode variar, mas a intenção do sistema de controlo do veículo é manter, em média, o estado atual de carga.

«Funcionamento em perda de carga» é, para OVC-HEV, o estado de funcionamento do veículo quando o SOC do REESS atual é superior ao valor do SOC de conservação de carga e, embora possa variar, a intenção do sistema de controlo do veículo é descarregar o SOC de um nível mais elevado para o valor SOC de conservação de carga.

«Funcionamento de aumento da carga a selecionar pelo condutor» é, para OVC-HEV, o estado de funcionamento no qual o condutor selecionou um modo de funcionamento, com a intenção de aumentar o SOC do REESS.

3. Informação a determinar, registar e disponibilizar

O dispositivo OBFCM determina, no mínimo, os seguintes parâmetros e regista os valores do ciclo de vida a bordo do veículo. Calculam-se e classificam-se os parâmetros em conformidade com as normas referidas no anexo 11, apêndice 1, ponto 6.5.3, alínea a), ponto 6.5.3.2, do Regulamento n.o 83 da UNECE, entendidas conforme definido no anexo XI, apêndice 1, ponto 2.8 do presente regulamento.

3.1. Para todos os veículos mencionados no artigo 4.o-A, com a exceção dos OVC-HEV:

Combustível total consumido (ciclo de vida) (litros);

Distância percorrida total (ciclo de vida) (quilómetros);

Caudal do combustível do motor (gramas/segundo);

Caudal do combustível do motor (litros/hora);

Caudal do combustível do veículo (gramas/segundo);

Velocidade do veículo (quilómetros/hora).

3.2. Para OVC-HEV:

Combustível total consumido (ciclo de vida) (litros);

Combustível total consumido em funcionamento de perda de carga (ciclo de vida) (litros);

Combustível total consumido em funcionamento de aumento de carga a selecionar pelo condutor (ciclo de vida) (litros);

Distância percorrida total (ciclo de vida) (quilómetros);

Distância total percorrida em funcionamento de perda de carga com o motor desligado (ciclo de vida) (quilómetros);

Distância total percorrida em funcionamento de perda de carga com o motor em funcionamento (ciclo de vida) (quilómetros);

Distância total percorrida em funcionamento de aumento de carga a selecionar pelo condutor (ciclo de vida) (quilómetros);

Caudal do combustível do motor (gramas/segundo);

Caudal do combustível do motor (litros/hora);

Caudal do combustível do veículo (gramas/segundo);

Velocidade do veículo (quilómetros/hora);

Energia de rede total para a bateria (ciclo de vida) (kWh).

4. Exatidão

4.1. No que diz respeito às informações especificadas no ponto 3, o fabricante assegura que o dispositivo OBFCM disponibiliza os valores mais precisos que o sistema de medição e cálculo da unidade de controlo do motor pode fornecer.

4.2 Não obstante o disposto no ponto 4.1, o fabricante assegura que a precisão é superior a – 0,05 e inferior a 0,05, calculada com três casas decimais, através da seguinte fórmula: Em que: Fuel_ConsumedWLTP (litros) é o consumo de combustível determinado no primeiro ensaio realizado em conformidade com o anexo XXI, subanexo 6, ponto 1.2, calculado em conformidade com o subanexo 7, ponto 6, desse anexo, utilizando os resultados das emissões ao longo do ciclo total antes de aplicar as correções; (realização do passo 2 do subanexo 7, quadro A7/1), multiplicado pela distância real percorrida e dividido por 100. Fuel_ConsumedOBFCM (litros) é o consumo de combustível determinado para o mesmo ensaio utilizando os diferenciais do parâmetro «Combustível total consumido (ciclo de vida)» conforme previsto pelo dispositivo OBFCM. Para OVC-HEV, utiliza-se o ensaio de tipo 1 em modo de conservação de carga. 4.2.1 Se não se cumprirem os requisitos de precisão definidos no ponto 4.2, calcula-se novamente a precisão para os ensaios de tipo 1 subsequentes realizados em conformidade com o subanexo 6, ponto 1.2, em conformidade com as fórmulas previstas no ponto 4.2, utilizando o combustível consumido determinado e acumulado ao longo de todos os ensaios realizados. Considera-se que foi cumprido o requisito de precisão quando esta for superior a – 0,05 e inferior a 0,05. 4.2.2 Se não se cumprirem os requisitos de precisão definidos no ponto 4.2.1 após os ensaios subsequentes previstos no presente ponto, poderão realizar-se ensaios adicionais para determinar a precisão. No entanto, o número total de ensaios não deve ultrapassar os três ensaios para um veículo ensaiado sem a utilização do método de interpolação (veículo H) e seis ensaios para um veículo ensaiado utilizando o método de interpolação (três ensaios para o veículo H e três ensaios para o veículo L). Calcula-se a precisão para os ensaios do tipo 1 subsequentes adicionais em conformidade com as fórmulas previstas no ponto 4.2, utilizando o combustível consumido, determinado e acumulado ao longo de todos os ensaios realizados. Considera-se que foi cumprido o requisito quando a precisão esta for superior a – 0,05 e inferior a 0,05. Quando os ensaios tiverem sido realizados apenas com o objetivo de determinar a precisão do dispositivo OBFCM, não se consideram os resultados dos ensaios adicionais para quaisquer outros fins.

Fuel_ConsumedWLTP (litros) é o consumo de combustível determinado no primeiro ensaio realizado em conformidade com o anexo XXI, subanexo 6, ponto 1.2, calculado em conformidade com o subanexo 7, ponto 6, desse anexo, utilizando os resultados das emissões ao longo do ciclo total antes de aplicar as correções; (realização do passo 2 do subanexo 7, quadro A7/1), multiplicado pela distância real percorrida e dividido por 100.

Fuel_ConsumedOBFCM (litros) é o consumo de combustível determinado para o mesmo ensaio utilizando os diferenciais do parâmetro «Combustível total consumido (ciclo de vida)» conforme previsto pelo dispositivo OBFCM.

4.2.1 Se não se cumprirem os requisitos de precisão definidos no ponto 4.2, calcula-se novamente a precisão para os ensaios de tipo 1 subsequentes realizados em conformidade com o subanexo 6, ponto 1.2, em conformidade com as fórmulas previstas no ponto 4.2, utilizando o combustível consumido determinado e acumulado ao longo de todos os ensaios realizados. Considera-se que foi cumprido o requisito de precisão quando esta for superior a – 0,05 e inferior a 0,05.

4.2.2 Se não se cumprirem os requisitos de precisão definidos no ponto 4.2.1 após os ensaios subsequentes previstos no presente ponto, poderão realizar-se ensaios adicionais para determinar a precisão. No entanto, o número total de ensaios não deve ultrapassar os três ensaios para um veículo ensaiado sem a utilização do método de interpolação (veículo H) e seis ensaios para um veículo ensaiado utilizando o método de interpolação (três ensaios para o veículo H e três ensaios para o veículo L). Calcula-se a precisão para os ensaios do tipo 1 subsequentes adicionais em conformidade com as fórmulas previstas no ponto 4.2, utilizando o combustível consumido, determinado e acumulado ao longo de todos os ensaios realizados. Considera-se que foi cumprido o requisito quando a precisão esta for superior a – 0,05 e inferior a 0,05. Quando os ensaios tiverem sido realizados apenas com o objetivo de determinar a precisão do dispositivo OBFCM, não se consideram os resultados dos ensaios adicionais para quaisquer outros fins.

5. Acesso a informações disponibilizadas pelo dispositivo OBFCM

5.1 O dispositivo OBFCM deve permitir o acesso normalizado e sem restrições às informações especificadas no ponto 3 e deve estar em conformidade com as normas referidas nos pontos 6.5.3.1, alínea a), e 6.5.3.2, alínea a), do anexo 11, apêndice 1, ponto 6.5.3, do Regulamento n.o 83 da UNECE, entendido como se estabelece no anexo XI, apêndice 1, ponto 2.8, do presente regulamento.

5.2. Em derrogação das condições de reposição especificadas nas normas referidas no ponto 5.1 e não obstante os pontos 5.3 e 5.4, quando o veículo entrar em circulação, os valores dos contadores do ciclo de vida serão preservados.

5.3 É possível repor os valores dos contadores do ciclo de vida apenas para os veículos para os quais o tipo de memória da unidade de controlo do motor não é capaz de preservar os dados quando não for alimentado por eletricidade. Para tais veículos, apenas é possível repor os valores simultaneamente quando a bateria é desligada do veículo. A obrigação de preservar os valores dos contadores do ciclo de vida deve, neste caso, aplicar-se a novas homologações o mais tardar a partir de 1 de janeiro de 2022 e a novos veículos a partir de 1 de janeiro de 2023.

5.4. Em caso de avaria que afete os valores dos contadores do ciclo de vida ou de substituição da unidade de controlo do motor, é possível repor os contadores simultaneamente para garantir que os valores permanecem totalmente sincronizados.

([1](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0001)) Regulamento n.o 83 da Comissão Económica para a Europa da Organização das Nações Unidas (UNECE) — Prescrições uniformes relativas à homologação de veículos no que respeita à emissão de poluentes em conformidade com as exigências do motor em matéria de combustível [2015/1038] (JO L 172 de 3.7.2015, p. 1).

([2](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0002)) Regulamento n.o 85 da Comissão Económica das Nações Unidas para a Europa (UNECE) — Prescrições uniformes relativas à homologação de motores de combustão interna ou de unidades de tração elétricas destinadas à propulsão dos veículos a motor das categorias «M» e «N» no que diz respeito à medição da potência útil e da potência máxima de 30 minutos de unidades de tração elétricas (JO L 323 de 7.11.2014, p. 52).

([3](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0003)) Regulamento n.o 103 da Comissão Económica das Nações Unidas para a Europa (UNECE) — Disposições uniformes relativas à homologação de catalisadores de substituição para veículos a motor (JO L 158 de 19.6.2007, p. 106).

([4](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0004)) Regulamento (UE) 2018/1832, de 5 de novembro de 2018, que altera a Diretiva 2007/46/CE, o Regulamento (CE) n.o 692/2008 da Comissão e o Regulamento (UE) 2017/1151 da Comissão com o objetivo de melhorar os ensaios e procedimentos de homologação no que respeita às emissões dos veículos ligeiros de passageiros e comerciais, incluindo os que dizem respeito à conformidade em circulação e às emissões reais de condução, e de introduzir dispositivos para a monitorização do consumo de combustível e energia elétrica (JO L 301 de 27.11.2018, p. 1).

([*1](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0005)) Regulamento de Execução (UE) 2017/1152 da Comissão, de 2 de junho de 2017, que estabelece uma metodologia para determinar os parâmetros de correlação necessários para refletir a mudança no procedimento de ensaio regulamentar respeitante a veículos comerciais ligeiros e que altera o Regulamento (UE) n.o 293/2012 (ver página 644 do presente Jornal Oficial).

([*2](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0006)) Regulamento de Execução (UE) 2017/1153 da Comissão, de 2 de junho de 2017, que estabelece uma metodologia para determinar os parâmetros de correlação necessários para refletir a mudança no procedimento de ensaio regulamentar e que altera o Regulamento (UE) n.o 1014/2010 (ver página 679 do presente Jornal Oficial).»

([5](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0007)) Regulamento (UE) n.o 1230/2012 da Comissão, de 12 de dezembro de 2012, que dá execução ao Regulamento (CE) n.o 661/2009 do Parlamento Europeu e do Conselho no que respeita aos requisitos de homologação para massas e dimensões dos veículos a motor e seus reboques e altera a Diretiva 2007/46/CE do Parlamento Europeu e do Conselho (JO L 353 de 21.12.2012, p. 31).

([6](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0014)) Documento ECE/TRANS/WP.19/1121 que se encontra no sítio que se segue: https://ec.europa.eu/docsroom/documents/31821

([7](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0015)) Riscar o que não interessa (há casos em que nada precisa de ser suprimido, quando for aplicável mais de uma entrada).

([8](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0016)) Tipo de pneu nos termos do Regulamento n.o 117 da UNECE.

([9](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0019)) Para veículos com motor de ignição comandada.

([10](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0020)) Para veículos com motor de ignição por compressão.

([11](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0021)) Medido ao longo do ciclo combinado.

([12](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0022)) Repetir o quadro para cada combustível de referência ensaiado.

([13](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0023)) Se necessário, acrescentar ao quadro tantas linhas quantas as ecoinovações.

([14](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0024)) O código geral das ecoinovações deve consistir nos seguintes elementos separados por um espaço:

(Por exemplo, o código geral de três ecoinovações instaladas num veículo certificado pela entidade homologadora alemã, aprovado por ordem cronológica enquanto 10, 15 e 16, deve ser: «e1 10 15 16».)

([15](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0037)) JO L 140 de 5.6.2009, p. 88.

([16](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0038)) Diretiva 98/70/CE do Parlamento Europeu e do Conselho, de 13 de outubro de 1998, relativa à qualidade da gasolina e do combustível para motores diesel e que altera a Diretiva 93/12/CEE do Conselho (JO L 350, p. 58).

([*3](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0041)) Regulamento (UE) n.o 1230/2012 da Comissão, de 12 de dezembro de 2012, que dá execução ao Regulamento (CE) n.o 661/2009 do Parlamento Europeu e do Conselho no que respeita aos requisitos de homologação para massas e dimensões dos veículos a motor e seus reboques e altera a Diretiva 2007/46/CE do Parlamento Europeu e do Conselho (JO L 353 de 21.12.2012, p. 31).

([*4](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0042)) Regulamento (CEE, Euratom) n.o 1182/71 do Conselho, de 3 de junho de 1971, relativo à determinação das regras aplicáveis aos prazos, às datas e aos termos (JO L 124 de 8.6.1971, p. 1).

([17](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0071)) 1 para a Alemanha; 2 para a França; 3 para a Itália; 4 para os Países Baixos; 5 para a Suécia; 6 para a Bélgica; 7 para a Hungria; 8 para a República Checa; 9 para a Espanha; 11 para o Reino Unido; 12 para a Áustria; 13 para o Luxemburgo; 17 para a Finlândia; 18 para a Dinamarca; 19 para a Roménia, 20 para a Polónia; 21 para Portugal; 23 para a Grécia; 24 para a Irlanda; 25 para a Croácia; 26 para a Eslovénia; 27 para a Eslováquia; 29 para a Estónia; 32 para a Letónia; 34 para a Bulgária; 36 para a Lituânia; 49 para Chipre; 50 para Malta

([18](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0083)) JO L 326 de 24.11.2006

([19](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0139)) Riscar o que não interessar.

([20](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0140)) Riscar o que não interessar.

([21](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0141)) Riscar o que não interessar.

([22](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0142)) Riscar o que não interessar.

([23](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0143)) Riscar o que não interessar.

([24](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0144)) Riscar o que não interessar.

([25](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0145)) Se os meios de identificação do modelo/tipo contiverem caracteres não relevantes para a descrição dos modelos/tipos de veículo, componente ou unidade técnica abrangidos por este certificado de homologação, tais caracteres devem ser representados no documento por meio do símbolo «?» (por exemplo, ABC??123??).

([26](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0146)) Riscar o que não interessar.

([27](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0147)) Disponível em: http://www.oasis-open.org/committees/download.php/2412/Draft%20Committee%20Specification.pdf

([28](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0148)) Disponível em: http://lists.oasis-open.org/archives/autorepair/200302/pdf00005.pdf

([29](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0149)) JO L 323 de 7.11.2014, p. 91

([*5](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0150)) JO L 145 de 31.5.2011, p. 1.»

([30](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0151)) Sempre que as restrições impostas ao combustível sejam aplicáveis, indicar tais restrições (por exemplo: como para o gás natural, as gamas H ou L).

([31](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0152)) Para os veículos bicombustível, o quadro deve ser repetido para ambos os combustíveis.

([32](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0153)) Para os veículos multicombustível, se o ensaio tiver de ser efetuado para ambos os combustíveis, em conformidade com a figura I.2.4. do anexo I do Regulamento (CE) n.o 1151/2017, e para veículos a GPL ou GN/biometano, monocombustível ou bicombustível, há que repetir o quadro para os diferentes gases de referência utilizados no ensaio, sendo necessário apresentar os piores resultados num quadro suplementar. Se aplicável, em conformidade com o anexo 12, ponto 3.1.4, do Regulamento n.o 83 da UNECE, deve indicar-se se os resultados são medidos ou calculados.

([33](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0154)) Para os veículos bicombustível, o quadro deve ser repetido para ambos os combustíveis.

([34](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0155)) Para os veículos multicombustível, se o ensaio tiver de ser efetuado para ambos os combustíveis, em conformidade com a figura I.2.4. do anexo I do Regulamento (CE) n.o 1151/2017, e para veículos a GPL ou GN/biometano, monocombustível ou bicombustível, há que repetir o quadro para os diferentes gases de referência utilizados no ensaio, sendo necessário apresentar os piores resultados num quadro suplementar. Se aplicável, em conformidade com o anexo 12, ponto 3.1.4, do Regulamento n.o 83 da UNECE, deve indicar-se se os resultados são medidos ou calculados.

([35](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0156)) Riscar o que não interessa.

([36](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0157)) Riscar o que não interessa.

([37](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0158)) Sempre que as restrições impostas ao combustível sejam aplicáveis, indicar tais restrições (por exemplo: como para o gás natural, as gamas H ou L).

([38](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0159)) Se aplicável.

([39](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0160)) No caso das normas Euro VI, o ensaio ESC deve ser entendido como WHSC e o ensaio ETC como WHTC.

([40](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0161)) No caso das normas Euro VI, se forem ensaiados motores alimentados a GNC e GPL com combustíveis de referência diferentes, deve ser elaborado um quadro para cada combustível de referência ensaiado.

([41](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0162)) Se aplicável.

([42](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0163)) No caso das normas Euro VI, o ensaio ESC deve ser entendido como WHSC e o ensaio ETC como WHTC.

([43](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0164)) No caso das normas Euro VI, se forem ensaiados motores alimentados a GNC e GPL com combustíveis de referência diferentes, deve ser elaborado um quadro para cada combustível de referência ensaiado.

([44](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0165)) Se aplicável.

([45](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0166)) Se aplicável.

([46](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0167)) Repetir o quadro para cada combustível de referência ensaiado.

([47](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0173)) Se aplicável.

([48](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0174)) Se aplicável.

([49](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0175)) Se aplicável.

([50](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0176))

(h1) Repetir o quadro para cada variante/versão.

([51](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0177))

(h2) Repetir o quadro para cada combustível de referência ensaiado.

([52](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0178))

(h3) Se necessário, acrescentar ao quadro tantas linhas quantas as ecoinovações.

([53](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0187))

(h8) O código geral das ecoinovações deve consistir nos seguintes elementos separados por um espaço:

([54](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0188)) Indicar o código de identificação —

([55](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0189)) Indicar se o veículo é adequado para circular à direita, à esquerda ou se é adequado para ambos os tipos de circulação.

([56](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0190)) Indicar se o indicador de velocidade e/ou o conta-quilómetros instalados utiliza unidades do sistema métrico ou se utiliza ambos os sistemas métrico e imperial.

([57](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0191)) Esta declaração não restringe o direito dos Estados-Membros de exigirem adaptações técnicas a fim de autorizar a matrícula de um veículo num Estado-Membro diferente daquele a que o veículo se destina quando a circulação se faz pelo lado oposto da estrada.

([58](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0192)) Riscar o que não interessar.

([59](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0193)) As entradas 4 e 4.1 devem ser preenchidas em conformidade com as definições 25 (distância entre eixos) e 26 (espaçamento dos eixos) do Regulamento (UE) n.o 1230/2012, respetivamente

([60](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0194)) Para os veículos híbridos elétricos, indicar ambas as potências.

([61](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0195)) Caso haja mais de um motor elétrico, indicar o efeito consolidado de todos os motores.»

([62](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0196)) O equipamento opcional pode ser indicado na rubrica «Observações».

([63](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0197)) Devem ser usados os códigos descritos no anexo II, letra C.

([64](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0198)) Indicar apenas a(s) cor(es) de base: branca, amarela, laranja, vermelha, violeta, azul, verde, cinzenta, castanha ou preta.

([65](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0199)) Excluindo lugares designados exclusivamente para utilização com o veículo imobilizado e o número de espaços para cadeiras de rodas.

Para autocarros pertencentes à categoria de veículos M3, o número de tripulantes é incluído no número de passageiros.

([66](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0200)) Acrescentar o número da norma Euro e o caráter correspondentes às disposições utilizadas para homologação.

([67](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0201)) Repetir para os vários combustíveis que podem ser utilizados. Os veículos que possam ser alimentados tanto a gasolina como a um combustível gasoso, mas em que o sistema a gasolina se destine unicamente a situações de emergência ou ao arranque e em que o reservatório de gasolina tenha uma capacidade máxima de 15 litros, serão considerados como veículos alimentados exclusivamente a combustível gasoso.

([68](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0202)) No caso de veículos e motores com duplo combustível EURO VI, repetir conforme necessário.

([69](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0203)) Apenas devem ser indicadas as emissões avaliadas em conformidade com o ato ou atos regulamentar(es) aplicável(eis).

([70](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0204)) Aplicável apenas se o veículo for homologado nos termos do Regulamento (CE) n.o 715/2007

([71](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0205)) O código geral das ecoinovações consiste nos seguintes elementos separados por um espaço:

([72](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0206)) Soma das reduções de emissões de CO2 de cada ecoinovação.

([73](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0207)) Se o veículo estiver equipado com equipamentos de radar de curto alcance na banda dos 24 GHz nos termos da Decisão 2005/50/CE da Comissão (JO L 21 de 25.1.2005, p. 15), o fabricante deve mencionar aqui: «Veículo equipado com equipamentos de radar de curto alcance na banda dos 24 GHz».

([74](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0208)) O fabricante pode completar estas rubricas para o tráfego internacional, o tráfego nacional ou ambos.

Para o tráfego nacional, deve mencionar-se o código do país em que o veículo se destina a ser matriculado. O código deve seguir a norma ISO 3166-1:2006.

Para o tráfego internacional, deve referir-se o número da diretiva (por exemplo, «96/53/CE» para a Diretiva 96/53/CE do Conselho).

([75](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0209)) No caso de veículos completados da categoria N1 abrangidos pelo âmbito de aplicação do Regulamento (CE) n.o 715/2007.

([76](http://publications.europa.eu/resource/cellar/521eb5a6-46c0-11e9-a8ed-01aa75ed71a1.0018.03/DOC_1#src.E0210)) JO L 326 de 24.11.2006, p. 55.
