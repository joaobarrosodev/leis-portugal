#### 2.115. VuActivityDailyData

Informação memorizada numa VU e relativa a mudanças na actividade e/ou na situação da condução e/ou na situação do cartão num determinado dia de calendário (requisito 084) e/ou na situação das ranhuras às 00h00 desse dia.

VuActivityDailyData::= SEQUENCE {

noOfActivityChanges INTEGER SIZE(0..1 440 ),

activityChangeInfos SET SIZE(noOfActivityChanges) OF ActivityChangeInfo

}

**noOfActivityChanges** é o número de palavras ActivityChangeInfo no conjunto activityChangeInfos.

**activityChangeInfos** é o conjunto de palavras ActivityChangeInfo memorizadas na VU relativamente ao dia em questão. Inclui sempre duas palavras ActivityChangeInfo que dão a situação das duas ranhuras às 00h00 desse dia.
