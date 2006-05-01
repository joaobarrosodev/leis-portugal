#### 2.3. Memorização de ficheiros ESM

Se uma sessão de descarregamento tiver incluído uma transferência de dados da VU, o IDE memoriza no espaço de um ficheiro físico todos os dados recebidos da VU durante a sessão dentro de mensagens Positive Response Transfer Data. Os dados memorizados não incluem cabeçalhos de mensagens, contadores de sub-mensagens, sub-mensagens vazias e somas de teste, mas incluem o SID e o TREP (da primeira sub-mensagem apenas, se houver várias sub-mensagens).
