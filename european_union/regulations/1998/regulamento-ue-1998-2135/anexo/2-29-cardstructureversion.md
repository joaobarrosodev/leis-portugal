#### 2.29. CardStructureVersion

Código que indica a versão da estrutura aplicada num cartão tacográfico.

CardStructureVersion::= OCTET STRING (SIZE(2))

**Comprimento atribuído:′aabb′H:**

′aa′H Índice para alterações da estrutura,

′bb′H Índice para alterações relativas à utilização dos elementos de dados definidos para a estrutura dada pelo byte elevado.
