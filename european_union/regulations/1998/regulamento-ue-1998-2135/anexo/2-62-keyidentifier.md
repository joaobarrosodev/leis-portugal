#### 2.62. KeyIdentifier

Identificador, único, de uma chave pública por ele referenciada e seleccionada. Identifica também o titular da chave.

KeyIdentifier::= CHOICE {

extendedSerialNumber ExtendedSerialNumber,

certificateRequestID CertificateRequestID,

certificationAuthorityKID CertificationAuthorityKID

}

A primeira opção é adequada para referenciar a chave pública de uma unidade-veículo ou de um cartão tacográfico.

A segunda opção é adequada para referenciar a chave pública de uma unidade-veículo (caso o número de série da VU não possa ser conhecido no momento da geração do certificado).

A terceira opção é adequada para referenciar a chave pública de um Estado-Membro.
