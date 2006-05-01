#### 2.70. Name

Um nome.

Name::= SEQUENCE {

codePage INTEGER (0..255),

name OCTET STRING (SIZE(35))

}

**codePage** especifica a parte da norma ISO/CEI 8859 utilizada para codificar o nome.

**name** é um nome codificado em conformidade com a norma ISO/CEI 8859-codePage.
