#### 2.32. Certificate

Certificado de uma chave pública emitida por uma autoridade certificadora.

Certificate::= OCTET STRING (SIZE(194))

*Comprimento atribuído:* assinatura digital com recuperação parcial de um CertificateContent (conteúdo de certificado) em conformidade com os Mecanismos comuns de segurança (apêndice 11): assinatura (128 bytes) || remanescente da chave pública (58 bytes) || referência da autoridade certificadora (8 bytes).
