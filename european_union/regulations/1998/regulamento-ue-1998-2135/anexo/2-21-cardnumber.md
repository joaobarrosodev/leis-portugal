#### 2.21. CardNumber

Um número de cartão, em conformidade com a definição g do presente anexo I(B).

CardNumber::= CHOICE {

SEQUENCE {

driverIdentification IA5String(SIZE(14)),

cardReplacementIndex CardReplacementIndex,

cardRenewalIndex CardRenewalIndex

}

SEQUENCE {

ownerIdentification IA5String(SIZE(13)),

cardConsecutiveIndex CardConsecutiveIndex,

cardReplacementIndex CardReplacementIndex,

cardRenewalIndex CardRenewalIndex

}

}

**driverIdentification** é a identificação, única, de um condutor num Estado-Membro.

**ownerIdentification** é a identificação, única, de uma empresa, de um centro de ensaio ou de um organismo de controlo num Estado-Membro.

**cardConsecutiveIndex** é o índice de série do cartão.

**cardReplacementIndex** é o índice de substituição do cartão.

**cardRenewalIndex** é o índice de renovação do cartão.

A primeira sequência da escolha é adequada para codificar o número de cartão de um condutor; a segunda é adequada para codificar os números de cartão de um centro de ensaio, de um organismo de controlo ou de uma empresa.
