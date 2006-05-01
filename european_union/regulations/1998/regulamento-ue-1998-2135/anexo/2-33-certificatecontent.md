#### 2.33. CertificateContent

Conteúdo (claro) do certificado de uma chave pública, em conformidade com os Mecanismos comuns de segurança (apêndice 11).

CertificateContent::= SEQUENCE {

certificateProfileIdentifier INTEGER(0..255),

certificationAuthorityReference KeyIdentifier,

certificateHolderAuthorisation CertificateHolderAuthorisation,

certificateEndOfValidity TimeReal,

certificateHolderReference KeyIdentifier,

publicKey PublicKey

}

**certificateProfileIdentifier** é a versão do correspondente certificado.

**Comprimento atribuído**: ′01h′ para esta versão.

**CertificationAuthorityReference** identifica a autoridade certificadora que emite o certificado. Referencia também a chave pública dessa autoridade.

**certificateHolderAuthorisation** identifica os direitos do titular do certificado.

**certificateEndOfValidity** é a data-limite administrativa de validade do certificado.

**certificateHolderReference** identifica o titular do certificado. Referencia também a chave pública do titular.

**publicKey** é a chave pública certificada por este certificado.
