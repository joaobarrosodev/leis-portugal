#### 2.20. CardIdentification

Informação memorizada num cartão e relativa à sua identificação (requisitos 194, 215, 231 e 235).

CardIdentification::= SEQUENCE

cardIssuingMemberState NationNumeric,

cardNumber CardNumber,

cardIssuingAuthorityName Name,

cardIssueDate TimeReal,

cardValidityBegin TimeReal,

cardExpiryDate TimeReal

}

**cardIssuingMemberState** é o código do Estado-Membro que emite o cartão.

**cardNumber** é o número do cartão.

**cardIssuingAuthorityName** é a designação da autoridade que emite o cartão.

**cardIssueDate** é a data de emissão do cartão ao actual titular.

**cardValidityBegin** é a data de início da validade do cartão.

**cardExpiryDate** é a data-limite da validade do cartão.
