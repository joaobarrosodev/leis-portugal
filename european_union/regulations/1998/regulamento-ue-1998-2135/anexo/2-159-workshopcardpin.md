#### 2.159. WorkshopCardPIN

Número de identificação pessoal do cartão de centro de ensaio (requisito 213).

WorkshopCardPIN::= IA5String(SIZE(8))

**Comprimento atribuído**: o PIN conhecido pelo titular do cartão, preenchido à direita com bytes ′FF′ até um máximo de 8 bytes.
