#### 3.3. Condições de acesso (AC)

As condições de acesso (AC) para os comandos UPDATE BINARY e READ BINARY são definidas relativamente a cada ficheiro elementar.

As AC do ficheiro em curso devem ser cumpridas antes do acesso ao ficheiro por intermédio destes comandos.

Definição das condições de acesso existentes:

ALW: a acção é sempre possível e pode ser executada sem qualquer restrição.

NEV: a acção nunca é possível.

AUT: os direitos correspondentes a uma autenticação externa bem sucedida devem ser abertos (o que é feito pelo comando EXTERNAL AUTHENTICATE).

PRO SM: o comando deve ser transmitido com uma soma criptográfica de teste, utilizando o envio seguro de mensagens (ver apêndice 11).

AUT y PRO SM (em combinação).

Relativamente aos comandos de processamento (UPDATE BINARY e READ BINARY), podem ser fixadas no cartão as seguintes condições de acesso:

|  | UPDATE BINARY | READ BINARY |
| --- | --- | --- |
| ALW | Sim | Sim |
| NEV | Sim | Sim |
| AUT |  | Sim |
| PRO SM | Sim | Não |
| AUT y PRO SM | Sim | Não |

A condição de acesso PRO SM não é disponível para o comando READ BINARY, o que significa que a presença de uma soma criptográfica de teste para um comando READ nunca é obrigatória. Contudo, utilizando o valor ′OC′ para a classe, é possível utilizar o comando READ BINARY com envio seguro de mensagens, conforme se refere no ponto 3.6.2.
