#### 2.54. EventFaultType

Código que qualifica um incidente ou uma falha.

EventFaultType::= OCTET STRING (SIZE(1))

**Comprimento atribuído:**

′0x′H Incidentes gerais,

′00′H Sem mais pormenores,

′01′H Inserção de cartão não-válido,

′02′H Conflito de cartões,

′03′H Sobreposição de tempos,

′04′H Condução sem cartão adequado,

′05′H Inserção de cartão durante a condução,

′06′H Última sessão de cartão encerrada incorrectamente,

′07′H Excesso de velocidade,

′08′H Interrupção da alimentação energética,

′09′H Erro nos dados de movimento,

′0A′H.. ′0F′H RFU («ready for use», i.e., em situação operacional)

′1x′H Incidentes de tentativa de violação da segurança relativos à VU,

′10′H Sem mais pormenores,

′11′H Falha da autenticação do sensor de movimentos,

′12′H Falha da autenticação do cartão tacográfico,

′13′H Mudança não-autorizada de sensor de movimentos,

′14′H Erro de integridade na entrada de dados relativos ao cartão,

′15′H Erro de integridade nos dados de utilização memorizados,

′16′H Erro na transferência interna de dados,

′17′H Abertura não-autorizada da caixa,

′18′H Sabotagem do equipamento informático (i.e., do hardware),

′19′H.. ′1F′H RFU

′2x′H Incidentes de tentativa de violação da segurança relativos ao sensor,

′20′H Sem mais pormenores,

′21′H Falha de autenticação,

′22′H Erro de integridade em dados memorizados,

′23′H Erro na transferência interna de dados,

′24′H Abertura não-autorizada da caixa,

′25′H Sabotagem do hardware,

′26′H.. ′2F′H RFU,

′3x′H Falhas do aparelho de controlo,

′30′H Sem mais pormenores,

′31′H Falha interna da VU,

′32′H Falha da impressora,

′33′H Falha da visualização,

′34′H Falha do descarregamento,

′35′H Falha do sensor,

′36′H.. ′3F′H RFU,

′4x′H Falhas do cartão,

′40′H Sem mais pormenores,

′41′H.. ′4F′H RFU,

′50′H.. ′7F′HRFU,

′80′H.. ′FF′HEspecífico do fabricante.
