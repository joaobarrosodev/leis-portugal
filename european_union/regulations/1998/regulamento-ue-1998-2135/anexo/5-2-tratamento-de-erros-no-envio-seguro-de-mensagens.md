#### 5.2. Tratamento de erros no envio seguro de mensagens

Quando, ao interpretar um comando, o cartão tacográfico reconhece um erro de SM, os bytes de situação («status bytes») devem ser devolvidos sem SM. Nos termos da norma ISO/CEI 7816-4, definem-se os seguintes bytes de situação para indicar erros de SM:

| ′66 88′ | : | Falha na verificação da soma criptográfica de controlo |
| --- | --- | --- |

| ′69 87′ | : | Ausência de objectos de dados SM esperados |
| --- | --- | --- |

| ′69 88′ | : | Incorrecção dos objectos de dados SM. |
| --- | --- | --- |

Se o cartão tacográfico devolver bytes de situação sem DO de SM ou com um DO de SM errado, a sessão deve ser abortada pela VU.
