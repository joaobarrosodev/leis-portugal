#### 8.1. Gamas de parâmetros transmitidos

O quadro 38 define as gamas utilizadas para determinar a validade de um parâmetro transmitido.

Os valores da gama «error indicator» (indicador de erro) servem para a unidade-veículo indicar imediatamente que não estão de momento disponíveis dados paramétricos válidos, devido a erro de algum tipo no aparelho de controlo.

Os valores da gama «not available» (indisponível) servem para a unidade-veículo transmitir uma mensagem contendo um parâmetro não disponível ou não suportado no módulo em questão. Os valores da gama «not requested» (não pedido) servem para um dispositivo transmitir uma mensagem de comando e identificar esses parâmetros quando não for esperada resposta do dispositivo receptor.

Se a falha de um componente impedir a transmissão de dados válidos relativos a um parâmetro, deve ser utilizado o indicador de erro descrito no quadro 38 em vez dos dados relativos a esse parâmetro. No entanto, se o dado medido ou calculado tiver produzido um valor válido mas excedendo a gama definida para o parâmetro, não deve utilizar-se o indicador de erro. Os dados serão transmitidos utilizando o valor adequado, mínimo ou máximo, do parâmetro.

| Nome da gama | 1 byte (valor hex) | 2 bytes (valor hex) | 4 bytes (valor hex) | ASCII |
| --- | --- | --- | --- | --- |
| Sinal válido | de 00 a FA | de 0000 a FAFF | de 00000000 a FAFFFFFF | 1 a 254de 1 a 254 |
| Indicador específico do parâmetro | FB | de FB00 a FBFF | de FB000000 a FBFFFFFF | nenhum |
| Gama reservada para futuros bits de indicador | de FC a FD | de FC00 a FDFF | de FC000000 a FDFFFFFF | nenhum |
| Indicador de erro | FE | de FE00 a FEFF | de FE000000 a FEFFFFFF | 0 |
| Indisponível ou não pedido | FF | de FF00 a FFFF | de FF000000 a FFFFFFFF | FF |

No caso dos parâmetros codificados em ASCII, o carácter «*» é reservado como delimitador.
