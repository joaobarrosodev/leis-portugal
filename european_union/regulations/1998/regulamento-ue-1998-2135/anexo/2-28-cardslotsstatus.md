#### 2.28. CardSlotsStatus

Código que indica o tipo dos cartões inseridos nas duas ranhuras da unidade-veículo.

CardSlotsStatus::= OCTET STRING (SIZE(1))

**Comprimento atribuído — Alinhamento de octetos:′ccccdddd′B**:

′cccc′B Identificação do tipo de cartão inserido na ranhura do ajudante,

′dddd′B Identificação do tipo de cartão inserido na ranhura do condutor principal,

com os seguintes códigos de identificação:

′0000′B nenhum cartão inserido,

′0001′B inserido um cartão de condutor,

′0010′B inserido um cartão de centro de ensaio,

′0011′B inserido um cartão de controlo,

′0100′B inserido um cartão de empresa.
