#### 2.86. PublicKey

Uma chave pública RSA.

PublicKey::= SEQUENCE {

rsaKeyModulus RSAKeyModulus,

rsaKeyPublicExponent RSAKeyPublicExponent

}

**rsaKeyModulus** é o módulo do par de chaves.

**rsaKeyPublicExponent** é o expoente público do par de chaves.
