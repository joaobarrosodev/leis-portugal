### Parte B: Capacidades dos transponders de radar de vigilância secundário a que se referem o artigo 4.º, n.º 3, o artigo 5.º, n.º 5, alínea b), o artigo 5.º, n.º 7, o artigo 7.º, n.º 2, e o artigo 8.º, n.^os^ 2 e 3

1. A capacidade mínima do *transponder* de radar de vigilância secundário deve ser o Modo S, nível 2es, certificado em conformidade com o anexo 10, secções 2.1.5.1.2, 2.1.5.1.6, 2.1.5.1.7 e 3.1.2.10, da Convenção de Chicago, volume IV (4.ª edição, incluindo todas as emendas até ao n.º 85).

2. Cada registo de *transponder* criado deve cumprir o disposto na secção correspondente do documento 9871 da ICAO (2.ª edição).

3. Os *transponders* devem dispor dos seguintes elementos de dados, a transmitir por estes através do Protocolo ADS-B de emissão não solicitada alargada (*extended squitter - ES)*, versão 2, nos formatos especificados no documento 9871 da ICAO (2.ª edição):

a) Endereço ICAO de 24 bits da aeronave;

b) Identificação da aeronave;

c) Código do Modo A;

d) Indicação de posição especial (SPI) utilizando a fonte que foi utilizada para o mesmo parâmetro especificado na parte A;

e) Categoria da emergência (emergência geral, ausência de comunicações, interferência ilícita), utilizando a fonte que foi utilizada para o mesmo parâmetro especificado na parte A;

f) Número da versão do ADS-B (igual a 2);

g) Categoria do emissor ADS-B;

h) Posição geodésica horizontal de acordo com a latitude e longitude segundo o sistema geodésico mundial, revisão de 1984 (WGS84), em voo ou em terra;

i) Indicadores de qualidade da posição geodésica horizontal [correspondente ao limite de contenção da integridade (*integrity containment bound* - NIC), categoria de exactidão da navegação de 95 % em relação à posição (NACp), nível de integridade da fonte (SIL) e nível de garantia da concepção do sistema (SDA)];

j) Altitude barométrica utilizando a fonte que foi utilizada para o mesmo parâmetro especificado na parte A;

k) Altitude geométrica de acordo com o sistema geodésico mundial, revisão de 1984 (WGS84), fornecida a título complementar e codificada como uma diferença em relação à altitude barométrica;

l) Exactidão vertical geométrica (GVA);

m) Velocidade sobre o solo, tanto em voo (velocidade Este/Oeste e Norte/Sul) como em terra (rumo à superfície/rota no solo e movimento).

n) Indicador de qualidade da velocidade correspondente à categoria de exactidão da navegação para a velocidade (NACv);

o) Comprimento e largura codificados da aeronave;

p) Desvio da antena do Sistema Global de Navegação por Satélite (GNSS);

q) Variação vertical: variação vertical barométrica utilizando a fonte que foi utilizada para o mesmo parâmetro especificado no elemento de dados da parte C, ponto 2, alínea g), quando a aeronave deva e possa transmitir esse elemento de dados através do Protocolo Modo S, ou variação vertical dada pelo Sistema Global de Navegação por Satélite (GNSS);

r) Altitude seleccionada no painel de controlo do modo/unidade de controlo de voo (MCP/FCU) utilizando a fonte que foi utilizada para o mesmo parâmetro especificado na parte C, quando a aeronave deva e possa transmitir esse elemento de dados através do Protocolo Modo S;

s) Regulação da pressão barométrica (menos 800 hectopascais) utilizando a fonte que foi utilizada para o mesmo parâmetro especificado na parte C, quando a aeronave deva e possa transmitir esse elemento de dados através do Protocolo Modo S;

t) Avisos de resolução activos ACAS quando a aeronave está equipada com TCAS II utilizando a fonte que foi utilizada para o mesmo parâmetro especificado na parte A.

4. Os elementos de dados de vigilância (elementos de dados indicados no ponto 3, alíneas h), k) e m)) e os seus elementos de dados indicadores de qualidade (elementos de dados indicados no ponto 3, alíneas i), l) e n)), devem ser fornecidos aos *transponders* na mesma interface física.

5. A fonte de dados ligada ao *transponder* e que fornece os elementos de dados indicados no ponto 3, alíneas h) e i), deve satisfazer os seguintes requisitos de integridade dos dados:

a) O nível de integridade da fonte (SIL, expresso em relação ao NIC) da posição horizontal [elemento de dados indicado no ponto 3, alínea h)] deve ser igual ou inferior a 10^-7^ por hora de voo;

b) O prazo para alerta de integridade de posição horizontal [elemento de dados indicado no ponto 3, alínea h)] (que conduz à alteração do indicador de qualidade NIC), caso seja necessária monitorização de bordo para atingir o nível de integridade da fonte de posição horizontal, deve ser igual ou inferior a 10 segundos.

6. A principal fonte de dados que fornece os elementos de dados indicados no ponto 3, alíneas h) e i), deve ser compatível, no mínimo, com os receptores GNSS de monitorização da integridade autónoma do receptor (RAIM) e de detecção e eliminação de falhas (FDE), bem como com o fornecimento de informação sobre a situação das medições correspondentes e com indicações sobre o limite de contenção da integridade e o limite de exactidão de 95 %.

7. O nível de integridade do sistema das fontes de dados que fornecem os elementos de dados indicados no ponto 3, alíneas f), g) e k) a p), deve ser igual ou inferior a 10^-5^ por hora de voo.

8. A informação dos indicadores de qualidade (NIC, NACp, SIL, SDA, NACv e GVA), (elementos de dados indicados no ponto 3, alíneas i), l) e n)) deve incluir o desempenho real da fonte de dados seleccionada como válida no momento da aplicabilidade da medição dos elementos de dados indicados no ponto 3, alíneas h), k) e m).

9. No que respeita ao processamento dos elementos de dados indicados no ponto 3, alíneas a) a t), o nível de integridade do sistema de *transponders* para o Protocolo ADS-B de emissão não solicitada alargada, incluindo eventual aviónica de interconexão com o *transponder*, deve ser igual ou inferior a 10^-5^ por hora de voo.

10. A latência total dos dados de posição horizontal (elementos de dados indicados no ponto 3, alíneas h) e i)) deve ser igual ou inferior a 1,5 segundos em 95 % das transmissões.

11. A latência não compensada dos dados de posição horizontal (elemento de dados indicado no ponto 3, alínea h)) deve ser igual ou inferior a 0,6 segundos em 95 % dos casos e igual ou inferior a 1,0 segundos em 99,9 % das transmissões.

12. A latência total dos elementos de dados de velocidade em relação ao solo [elementos de dados indicados no ponto 3, alíneas m) e n)] deve ser igual ou inferior a 1,5 segundos em 95 % das transmissões.

13. Se o *transponder* estiver programado para usar um código de conspicuidade Modo A de 1000, nesse caso deve ser bloqueada a difusão de informação de código Modo A através do Protocolo ADS-B de emissão não solicitada alargada.

14. É possível disponibilizar outros elementos de dados ao *transponder*.

15. Com excepção dos formatos reservados a aplicações militares, os elementos de dados a que se refere o ponto 14 só devem ser transmitidos pelo *transponder* através do Protocolo ADS-B de emissão não solicitada alargada se o processo de certificação da aeronave e dos equipamentos abranger a transmissão desses elementos de dados através do referido protocolo.

16. A continuidade da funcionalidade do *transponder* que suporta o protocolo ADS-B deve ser igual ou inferior a 2. 10^-4^ por hora de voo (ou seja, um intervalo médio entre falhas igual ou superior a 5 000 horas de voo).
