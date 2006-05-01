#### 3.4. Formato de memorização dos dados

Os dados descarregados têm de ser memorizados, em conformidade com as seguintes condições:

— Os dados são memorizados transparentes, ou seja, na sua transferência do cartão, é mantida a ordem dos bytes, tal como a ordem dos bits dentro de cada byte.

— Todos os ficheiros do cartão descarregados no âmbito de uma sessão de descarregamento são memorizados num ficheiro no ESM.

O formato dos ficheiros é uma concatenação de diversos objectos de TLV.

O marcador ou etiqueta (tag) para um EF é o FID mais o apêndice «00».

O marcador de uma assinatura de EF é o FID do ficheiro mais o apêndice «01».

O comprimento é um valor de dois bytes. O valor define o número de bytes no campo de valor. O valor «FF FF» no campo do comprimento é reservado para utilização posterior.

Se um ficheiro não for descarregado, não é memorizado nada que com ele se relacione (marcador ou comprimento zero).

Uma assinatura é memorizada como o objecto TLV imediatamente a seguir ao objecto TLV que contém os dados do ficheiro.

| Definição | Significado | Comprimento |
| --- | --- | --- |
| FID (2 bytes) \|\| «00» | Marcador para EF (FID) | 3 bytes |
| FID (2 bytes) \|\| «01» | Marcador para assinatura de EF (FID) | 3 bytes |
| xx xx | Comprimento do campo de valor | 2 bytes |

Exemplo dos dados num ficheiro de descarregamento para um ESM:

| Marcador | Comprimento | Valor |
| --- | --- | --- |
| 00 02 00 | 00 11 | Dados do EF ICC |
| C1 00 00 | 00 C2 | Dados do EF Card_Certificate |
|  |  | … |
| 05 05 00 | 0A 2E | Dados do EF Vehicles_Used |
| 05 05 01 | 00 80 | Assinatura do EF Vehicles_Used |
