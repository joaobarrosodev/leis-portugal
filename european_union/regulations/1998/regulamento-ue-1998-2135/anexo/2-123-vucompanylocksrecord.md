#### 2.123. VuCompanyLocksRecord

Informação memorizada numa VU e relativa a um bloqueio de uma empresa (requisito 104).

VuCompanyLocksRecord::= SEQUENCE {

lockInTime TimeReal,

lockOutTime TimeReal,

companyName Name,

companyAddress Address,

companyCardNumber FullCardNumber

}

**lockInTime, lockOutTime,** são a data e a hora de iniciação (lock-in) e de cessação (lock-out) do bloqueio.

**companyName, companyAddress,** são o nome e o endereço da empresa relacionada com a iniciação do bloqueio (lock-in).

**companyCardNumber** identifica o cartão utilizado na iniciação do bloqueio (lock-in).
