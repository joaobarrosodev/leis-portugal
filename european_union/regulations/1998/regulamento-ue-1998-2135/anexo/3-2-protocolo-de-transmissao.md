#### 3.2. Protocolo de transmissão

O protocolo de transmissão deve cumprir a norma ISO/CEI 7816-3. Em particular, a VU deve reconhecer extensões de tempo de espera enviadas pelo cartão.

O cartão deve proporcionar quer o protocolo T=0 quer o protocolo T=1.

T=0 é o protocolo por defeito, pelo que é necessário um comando PTS para o passar a T=1.

Em ambos os protocolos haverá dispositivos de apoio a direct convention: a «convenção directa» é, pois, obrigatória para o cartão.

O byte de information field size card (cartão da dimensão do campo de informação) deve ser apresentado na ATR em carácter TA3. Este valor será, pelo menos, ′F0h′ (= 240 bytes).

Aos protocolos aplicam-se as seguintes restrições:

— O dispositivo de interface deve suportar uma resposta em I/O depois da elevação do sinal em RST a partir de 400 cc.

— O dispositivo de interface deve poder ler caracteres separados de 12 etu.

— O dispositivo de interface deve ler um carácter errado e a sua repetição quando separados de 13 etu. Se for detectado um carácter errado, o sinal Error em I/O pode ocorrer entre 1 etu e 2 etu. O dispositivo deve suportar um atraso de 1 etu.

— O dispositivo de interface deve aceitar uma ATR de 33 bytes (TS+32).

— Se na ATR estiver presente TC1, o tempo suplementar de guarda deve estar presente para caracteres enviados pelo dispositivo de interface, embora os caracteres enviados pelo cartão possam estar ainda separados de 12 etu. O mesmo se verifica relativamente ao carácter ACK enviado pelo cartão depois de um carácter P3 emitido pelo dispositivo de interface.

— O dispositivo de interface deve ter em conta um carácter NUL emitido pelo cartão.

— O dispositivo de interface deve aceitar o modo complementar para ACK.

— O comando GET RESPONSE («obter resposta») não pode ser utilizado em modo de encadeamento para obter um dado com comprimento susceptível de exceder 255 bytes.

— Byte NAD: não utilizado (NAD deve ser colocado no valor ′00′).

— ABORT no bloco-S: não utilizado.

— Erro de estado do VPP no bloco-S: não utilizado.

— O comprimento total de encadeamento para um campo de dados não deve exceder 255 bytes (a garantir pelo IFD).

— O dispositivo de dimensão do campo de informação (IFSD) deve ser indicado pelo IFD imediatamente a seguir à ATR: o IFD transmite o pedido de IFS do bloco-S a seguir à ATR, e o cartão devolve o IFS do bloco-S. O valor recomendado para o IFSD é de 254 bytes.

— O cartão não pede reajustamento da IFS.

O dispositivo verifica os bytes da ATR, em conformidade com a norma ISO/CEI 7816-3. Não é feita qualquer verificação aos caracteres históricos da ATR.

| Carácter | Valor | Observações |
| --- | --- | --- |
| TS | ′3Bh′ | Indica convenção directa |
| T0 | ′85h′ | TD1 presente; presentes 5 bytes históricos |
| TD1 | ′80h′ | TD2 presente; T=0 a utilizar |
| TD2 | ′11h′ | TA3 presente; T=1 a utilizar |
| TA3 | ′XXh′ (pelo menos ′F0h′) | Cartão da dimensão do campo de informação (IFSC) |
| TH1 a TH5 | ′XXh′ | Caracteres históricos |
| TCK | ′XXh′ | Verificar carácter (exclusivo OR) |

Depois da resposta à reinicialização (ATR), o ficheiro principal (MF) é implicitamente seleccionado, tornando-se o directório em curso.

O protocolo por defeito é T=0. Para obter o protocolo T=1, o dispositivo deve enviar ao cartão uma PTS (também conhecida como PPS).

Como ambos os protocolos T=0 e T=1 são obrigatórios para o cartão, a PTS de base para a mudança de protocolo é também obrigatória para o cartão.

Tal como indica a norma ISO/CEI 7816-3, a PTS pode ser utilizada para passar a báudios mais elevados do que o de defeito, eventualmente proposto pelo cartão na ATR [byte TA(1)].

Báudios mais elevados são opcionais para o cartão.

Se somente o báudio de defeito for suportado (ou se o báudio seleccionado não for suportado), o cartão responderá correctamente à PTS, em conformidade com ISO/CEI 7816-3, omitindo o byte PPS1.

Exemplos de PTS de base para selecção de protocolo:

| Carácter | Valor | Observações |
| --- | --- | --- |
| PPSS | ′FFh′ | Iniciar carácter. |
| PPS0 | ′00h′ ou ′01h′ | PPS1 a PPS3 não presentes; ′00h′ para seleccionar T0, ′01h′ para seleccionar T1. |
| PK | ′XXh′ | Verificar carácter: ′XXh′ = ′FFh′ se PPS0 = ′00h′, ′XXh′ = ′FEh′ se PPS0 = ′01h′. |
