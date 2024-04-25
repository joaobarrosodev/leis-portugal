#### 3. Condições técnicas para o intercâmbio de dados

A aplicação Eucaris liga todos os Estados-Membros participantes numa rede malhada em que cada Estado-Membro comunica directamente com outro Estado-Membro. Não é necessária nenhum componente central para estabelecer a comunicação. A aplicação Eucaris assegura a comunicação segura para os outros Estados-Membros e comunica com os sistemas *back-end* herdados dos Estados-Membros que utilizam a XML. A seguinte imagem ilustra esta arquitectura.

Os Estados-Membros trocam mensagens directamente enviando-as ao destinatário. A central de dados de cada Estado-Membro está ligada à rede utilizada para o intercâmbio de mensagens (TESTA). Para aceder à rede TESTA, os Estados-Membros estabelecem a ligação através da sua porta nacional. Deve ser utilizada um corta-fogo para a ligação à rede e um encaminhador estabelece a ligação da aplicação Eucrais ao corta-fogo. Em função da opção escolhida para proteger as mensagens, é utilizado um certificado pelo encaminhador ou pela aplicação Eucaris.

É fornecida uma aplicação-cliente que pode ser utilizada no interior do Estado-Membro para efectuar buscas no próprio registo ou nos registos de outros Estados-Membros. A aplicação-cliente estabelece a ligação à Eucaris. Os clientes serão identificados mediante a identificação do utilizador/senha ou um certificado de cliente. A conexão a utilizadores numa organização externa (p.ex. polícia) pode ser cifrada, mas cabe a cada Estado-Membro tomar as medidas necessárias.

O sistema Eucaris está limitado aos processos envolvidos no intercâmbio de informações entre as autoridades de registo nos Estados-Membros e à apresentação básica dessas informações. Os procedimentos e processos automatizados da utilização da informação não são abrangidos pelo âmbito do sistema.

Os Estados-Membros podem optar por utilizar a funcionalidade cliente Eucaris ou criar a sua própria aplicação cliente adaptada. O quadro que se segue ilustra os aspectos obrigatórios do sistema Eucaris e/ou os aspectos facultativos e/ou que podem ser determinados pelos Estados-Membros.

| Eucaris aspects | M/O [()](http://publications.europa.eu/resource/cellar/5d8353f1-0878-11ef-a251-01aa75ed71a1.0019.02/DOC_1#E0009) | Remark |
| --- | --- | --- |
| Network concept | M | The concept is an «any-to-any» communication. |
| Physical network | M | TESTA |
| Core application | M | The core application of Eucaris has to be used to connect to the other Member States. The following functionality is offered by the core: — Encrypting and signing of the messages; — Checking of the identity of the sender; — Authorisation of Member States and local users; — Routing of messages; — Queuing of asynchronous messages if the recipient service is temporally unavailable; — Multiple country inquiry functionality; — Logging of the exchange of messages; — Storage of incoming messages |
| Client application | O | In addition to the core application the Eucaris II client application can be used by a Member State. When applicable, the core and client application are modified under auspices of the Eucaris organisation. |
| Security concept | M | The concept is based on XML-signing by means of client certificates and SSL-encryption by means of service certificates. |
| Message specifications | M | Every Member State has to comply with the message specifications as set by the Eucaris organisation and this Council Decision. The specifications can only be changed by the Eucaris organisation in consultation with the Member States. |
| Operation and Support | M | The acceptance of new Member States or a new functionality is under auspices of the Eucaris organisation. Monitoring and help desk functions are managed centrally by an appointed Member State. |
| (^1^) M = uso ou cumprimento obrigatório O = uso ou cumprimento facultativo. |  |  |

Esta secção descreve as principais funções genéricas em termos gerais.

N.º Descrição

1. O sistema permite às autoridades de registo dos Estados-Membros trocar mensagens de pedidos e respostas de uma forma interactiva.

2. O sistema integra uma aplicação-cliente que permite aos utilizadores finais enviar os seus pedidos e a informação da resposta para efeitos de tratamento manual.

3. O sistema facilita a difusão, permitindo que um Estado-Membro possa enviar um pedido a todos os outros Estados-Membros. As respostas recebidas são consolidadas pela aplicação central numa mensagem de resposta à aplicação de cliente (esta funcionalidade é designada «*Multiple Country Inquiry*»)

4. O sistema pode lidar com diferentes tipos de mensagens. Os papéis dos utilizadores, a autorização, o encaminhamento, a assinatura e o acesso são todos definidos por cada serviço específico.

5. O sistema permite aos Estados-Membros trocar lotes de mensagens ou mensagens que contenham um grande número de pedidos ou respostas. Estas mensagens são tratadas de modo assíncrono.

6. O sistema coloca as mensagens assíncronas em lista de espera se o Estado-Membro destinatário estiver temporariamente indisponível e garante a entrega logo que o destinatário volte a ser disponível.

7. O sistema armazena mensagens assíncronas até que possam ser tratadas.

8. O sistema apenas dá acesso às aplicações Eucaris de outros Estados-Membros e não a serviços nesses Estados-Membros, ou seja, cada autoridade de registo desempenha o papel de passarela única entre os respectivos utilizadores finais nacionais e as autoridades congéneres nos outros Estados-Membros.

9. É possível definir os utilizadores de diferentes Estados-Membros num servidor Eucaris e autorizá-los de acordo com os direitos desse Estado-Membro.

10. As mensagens incluem informações relativas ao Estado-Membro requerente, o serviço e o utilizador final.

11. O sistema permite registar o intercâmbio de mensagens entre os diferentes Estados-Membros e entre a aplicação central e os sistemas de registo nacionais.

12. O sistema permite que um secretário, ou seja, uma organização ou um Estado-Membro explicitamente designado para o efeito, recolha informações registadas sobre mensagens enviadas/recebidas por todos os Estados-Membros participantes para elaborar relatórios estatísticos.

13. Cada Estado-Membro assinala a informação registada que é disponibilizada ao secretário com classificação «privado».

14. Este sistema permite aos administradores nacionais de cada Estado-Membro extrair estatísticas sobre a utilização.

15. O sistema permite acrescentar novos Estados-Membros através de processos administrativos simples.

N.º Descrição

16. O sistema fornece uma interface de tratamento automatizado de mensagens graças a sistemas *back-end*/herdados e permite a integração interface do utilizador nesses sistemas (interface personalizada do utilizador).

17. É fácil aprender a utilização do sistema que é convivial e fornece texto de apoio.

18. O sistema inclui documentação para ajudar os Estados-Membros no que respeita a integração, actividades operacionais e manutenção futura (nomeadamente, manuais de referência, documentação funcional/técnica, manual operacional,…).

19. A interface do utilizador é multilingue e permite ao utilizador final escolher a língua preferida.

20. A interface do utilizador permite ao administrador local traduzir os elementos do ecrã e informações codificadas para a língua nacional.

N.º Descrição

21. O sistema é robusto e o seu funcionamento é fiável, tolera erros dos operadores e recupera sem problemas de cortes de energia ou outros incidentes. Deve ser possível relançar o sistema sem perda ou apenas com perdas mínimas de dados.

22. O sistema deve produzir resultados estáveis e reproduzíveis.

23. O sistema foi concebido para garantir a fiabilidade de funcionamento. É possível implementar o sistema numa configuração que garante uma disponibilidade de 98 % (por redundância, utilização de servidores de salvaguarda) em cada comunicação bilateral.

24. É possível utilizar parte do sistema, mesmo com falha de alguns componentes (se o Estado-Membro não estiver operacional, os Estados-Membros A e B continuam a poder comunicar). O número de pontos de falhas na cadeia de informação deve ser reduzido ao mínimo.

25. O tempo de recuperação após uma falha grave deve ser inferior a um dia. Deve ser possível minimizar a duração da inoperacionalidade mediante apoio remoto, nomeadamente um posto de serviço central.

N.º Descrição

26. O sistema pode ser utilizado 24 horas por dia, sete dias por semana. Esta disponibilidade (24x7) deve, por conseguinte, ser garantida também pelos sistemas herdados dos Estados-Membros.

27. O sistema responde rapidamente a pedidos dos utilizadores independentemente de outras tarefas. É portanto necessário que os sistemas herdados das partes assegurem um tempo de resposta aceitável. Um tempo de resposta global de 10 segundos no máximo por pedido é aceitável.

28. O sistema foi concebido como um sistema para múltiplos utilizadores e permite que possam continuar a ser desempenhadas tarefas de segundo plano enquanto o utilizador está ocupado com tarefas de primeira linha.

29. O sistema foi concebido para suportar o aumento potencial do número de mensagens na eventualidade de serem acrescentadas novas funcionalidades ou novas organizações ou Estados-Membros.

N.º Descrição

30. O sistema presta-se (graças às suas medidas de segurança) ao intercâmbio de mensagens que contenham dados pessoais sensíveis em termos de privacidade e que tenham a classificação «restrita» da União Europeia (p. ex. proprietários/detentores de veículos).

31. A manutenção do sistema processa-se de molde a impedir o acesso não autorizado aos dados.

32. O sistema inclui um serviço de gestão dos direitos e autorizações dos utilizadores finais nacionais.

33. Os Estados-Membros podem verificar a identidade do remetente (a nível do Estado-Membro) graças à assinatura XML.

34. Os Estados-Membros devem dar uma autorização explícita a outros Estados-Membros para poderem pedir informações específicas.

35. O sistema está dotado a nível da aplicação de um dispositivo pleno de segurança e de cifragem compatível com o nível de segurança exigido nestas circunstâncias. A exclusividade e a integridade da informação são garantidas graças à assinatura XML e à cifragem através do encaminhamento SSL.

36. Todos os intercâmbios de mensagens podem ser reconstituídos através de registos.

37. Existem seguranças contra tentativas de apagamento (apagamento por terceiros) e reprodução ou aditamento (reprodução ou aditamento por terceiros).

38. O sistema recorre a certificados de Terceira Parte de Confiança (TTP — *Trusted Third Party*).

39. O sistema pode suportar diferentes certificados dos Estados-Membros em função do tipo de mensagem ou serviço.

40. As medidas de segurança a nível da aplicação são suficientes para permitir a utilização de redes não autorizadas.

41. O sistema pode utilizar técnicas de segurança novas como um corta-fogo XML.

N.º Descrição

42. Graças ao desenvolvimento central de componentes da aplicação, o sistema pode ser expandido e incluir novas mensagens e funcionalidades com custos de adaptação mínimos.

43. Os Estados-Membros podem definir novos tipos de mensagens para fins bilaterais. Os Estados-Membros não são obrigados a suportar todos os tipos de mensagens.

N.º Descrição

44. O sistema inclui funções de monitorização atribuídas a um posto de serviço central e/ou operadores para a rede e os servidores nos diferentes Estados-Membros.

45. O sistema permite o apoio remoto a partir de um posto de serviço central.

46. O sistema inclui funcionalidades de análise de problemas.

47. O sistema pode ser alargado a novos Estados-Membros.

48. A aplicação pode ser instalada facilmente por pessoal dotado de um mínimo de qualificações e experiência IT. O processo de instalação é tanto quanto possível automatizado.

49. O sistema inclui um ambiente permanente de testes e aceitação.

50. Os custos anuais de manutenção e apoio foram reduzidos ao mínimo graças à utilização de normas de mercado e à concepção do sistema que exige um mínimo de apoio de um posto de serviço central.

N.º Descrição

51. O sistema foi concebido e está documentado para uma duração operacional de muitos anos.

52. O sistema foi concebido por forma a torná-lo independente do prestador de serviços de rede.

53. O sistema é compatível com os sistemas HW/SW nos Estados-Membros, utilizando uma tecnologia de rede aberta compatível com estes sistemas de registo (nomeadamente, XML, XSD, SOAP, WSDL, HTTP(s), serviços *web,* WSS, X.509).

N.º Descrição

54. O sistema é compatível com a protecção de dados conforme estabelecida no Regulamento (CE) 45/2001 (artigos 21.º, 22.º e 23.º) e na Directiva 95/46/CE.

55. O sistema obedece às normas IDA.

56. O sistema suporta caracteres UTF8.
