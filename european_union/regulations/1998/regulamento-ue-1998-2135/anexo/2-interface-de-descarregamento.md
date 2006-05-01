### 2. INTERFACE DE DESCARREGAMENTO

A interface de descarregamento deve cumprir as especificações RS232.

A interface de descarregamento deve utilizar 1 bit de início, 8 bits de dados LSB first, 1 bit de paridade par e 1 bit de paragem.

Organização dos bytes de dados

| Start bit (bit de início) | : | um bit com nível lógico 0; |
| --- | --- | --- |

| Data bits (bits de dados) | : | transmitidos com LSB first; |
| --- | --- | --- |

| Parity bit (bit de paridade) | : | paridade par; |
| --- | --- | --- |

| Stop bit (bit de paragem) | : | um bit com nível lógico 1 |
| --- | --- | --- |

Se forem transmitidos dados numéricos compostos por mais de um byte, o byte mais significativo é transmitido em primeiro lugar e o menos significativo em último lugar.

A frequência dos báudios de transmissão deve ser ajustável de 9 600 bps a 115 200 bps. A transmissão deve ser concretizada à velocidade mais elevada possível, fixando-se a frequência em 9 600 bps uma vez iniciada a comunicação.
