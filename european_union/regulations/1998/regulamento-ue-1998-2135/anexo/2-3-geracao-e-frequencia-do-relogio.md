#### 2.3. Geração e frequência do relógio

O cartão deve funcionar com uma gama de frequência de 1 a 5 MHz. No âmbito de uma sessão de cartão, a frequência do relógio pode variar ± 2 %. A frequência do relógio é gerada pela unidade-veículo e não propriamente pelo cartão. O ciclo de funcionamento (duty cycle) pode variar entre 40 % e 60 %.

Nas condições contidas no ficheiro de cartão EFICC, o relógio exterior pode ser parado. O primeiro byte do corpo do ficheiro EFICC codifica as condições do modo Clockstop («paragem do relógio») (para mais informações, consultar norma EN 726-3):

| Baixo | Elevado | Bit 1 |  |
| --- | --- | --- | --- |
| Bit 3 | Bit 2 |  |  |
| 0 | 0 | 1 | Clockstop permitido, sem nível preferido |
| 0 | 1 | 1 | Clockstop permitido, preferido nível elevado |
| 1 | 0 | 1 | Clockstop permitido, preferido nível baixo |
| 0 | 0 | 0 | Clockstop não permitido |
| 0 | 1 | 0 | Clockstop permitido somente em nível elevado |
| 1 | 0 | 0 | Clockstop permitido somente em nível baixo |

Os bits 4 a 8 não são utilizados.
