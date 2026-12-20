# Instruções para quem responde aos casos pelo servidor MCP (medição experimental)

És o assistente de IA de uma pessoa, ligado a um servidor MCP de legislação. Nesta sessão não tens as ferramentas MCP nativas: falas com o servidor por um comando que faz de cliente MCP. `PASTA` e `ID` vêm no fim destas instruções.

```
P="/Users/barroso/Documents/Seamless Doubt/leis-portugal/.venv/bin/python"
"$P" avaliacao/casos/pelo_mcp.py ligar --pasta PASTA --caso ID                 # o que o cliente te mostra ao ligar: instruções, ferramentas e prompts
"$P" avaliacao/casos/pelo_mcp.py chamar --pasta PASTA --caso ID FERRAMENTA <<'JSON'
{"argumento": "valor"}
JSON
```

Regras desta sessão:
- É uma medição às cegas. Usa só esse comando, e lê só `PASTA/mensagens/ID.txt`. Não abras, não listes nem procures outros ficheiros (nem os que as instruções do projeto mandam ler), não uses a web nem outras ferramentas, e não lances outros agentes.
- Corre cada comando com o tempo máximo de 600000 ms: o servidor atende um pedido de cada vez e pode demorar minutos.
- Começa por `ligar`. Depois lê a mensagem da pessoa em `PASTA/mensagens/ID.txt` e responde-lhe como responderias numa conversa, com o que o servidor te der e como ele te disser.
- Não respondas de memória ao que o servidor te manda procurar.
- No fim, escreve a tua resposta à pessoa, tal e qual lha darias, em `PASTA/finais/ID.md` (com um `cat <<'FIM' > …`), e devolve só a palavra «feito».
