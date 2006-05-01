#### 3.5. Descrição de comandos e códigos de erro

Os comandos e a organização dos ficheiros são deduzidos da norma ISO/CEI 7816-4, à qual devem, ademais, obedecer.

A presente secção incide nos seguintes pares comando-resposta de APDU:

Comando INS

SELECT FILE A4

READ BINARY B0

UPDATE BINARY D6

GET CHALLENGE 84

VERIFY 20

GET RESPONSE C0

PERFORM SECURITY OPERATION: VERIFY CERTIFICATE COMPUTE DIGITAL SIGNATURE VERIFY DIGITAL SIGNATURE HASH 2A

INTERNAL AUTHENTICATE 88

EXTERNAL AUTHENTICATE 82

MANAGE SECURITY ENVIRONMENT: SETTING A KEY 22

PERFORM HASH OF FILE 2A

As palavras de estatuto ou situação SW1 e SW2 são emitidas nas mensagens de resposta e denotam o estado de processamento do comando.

| SW1 | SW2 | Significado |
| --- | --- | --- |
| 90 | 00 | Processamento normal |
| 61 | XX | Processamento normal. XX = número de bytes de resposta disponíveis |
| 62 | 81 | Processamento de alerta. Possível corrupção de parte dos dados devolvidos |
| 63 | CX | CHV (PIN) errado. Contador de tentativas remanescentes fornecido por ′X′ |
| 64 | 00 | Erro de execução — Estado de memória não-viva inalterado. Erro de integridade |
| 65 | 00 | Erro de execução — Estado de memória não-viva alterado |
| 65 | 81 | Erro de execução — Estado de memória não-viva alterado — Falha de memória |
| 66 | 88 | Erro de segurança: soma criptográfica de teste errada (durante envio seguro de mensagens) ou certificate errado (durante a sua verificação) ou criptograma errado (durante autenticação externa) ou assinatura errada (durante a sua verificação) |
| 67 | 00 | Comprimento errado (Lc ou Le errados) |
| 69 | 00 | Comando proibido (não há resposta disponível em T=0) |
| 69 | 82 | Estatuto de segurança não satisfeito |
| 69 | 83 | Método de autenticação bloqueado |
| 69 | 85 | Condições de utilização não satisfeitas |
| 69 | 86 | Comando não permitido (nenhum EF em curso) |
| 69 | 87 | Faltam os objectos esperados do envio seguro de mensagens |
| 69 | 88 | Objectos incorrectos no envio seguro de mensagens |
| 6A | 82 | Ficheiro não encontrado |
| 6A | 86 | Parâmetros P1-P2 errados |
| 6A | 88 | Dados referenciados não encontrados |
| 6B | 00 | Dados referenciados não encontrados |
| 6C | XX | Comprimento errado; SW2 indica comp. exacto; não devolvido campo de dados |
| 6D | 00 | Código de instrução não suportado ou inválido |
| 6E | 00 | Classe não suportada |
| 6F | 00 | Outros erros de verificação |
