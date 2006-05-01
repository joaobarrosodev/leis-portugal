#### 2.2. Address

Um endereço.

Address::= SEQUENCE {

codePage INTEGER (0..255),

address OCTET STRING (SIZE(35))

}

**codePage** especifica a parte da norma ISO/CEI 8859 utilizada para codificar o endereço,

**address** é um endereço codificado em conformidade com a norma ISO/CEI 8859-codePage.
