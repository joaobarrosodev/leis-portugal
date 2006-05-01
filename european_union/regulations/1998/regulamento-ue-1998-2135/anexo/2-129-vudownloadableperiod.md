#### 2.129. VuDownloadablePeriod

Datas mais antiga e mais recente relativamente às quais uma VU detém dados referentes às actividades dos condutores (requisitos 081, 084 ou 087).

VuDownloadablePeriod::= SEQUENCE {

minDownloadableTime TimeReal

maxDownloadableTime TimeReal

}

**minDownloadableTime** é a mais antiga data e hora de inserção do cartão, de mudança de actividade ou de entrada de um local, memorizada na VU.

**maxDownloadableTime** é a mais recente data e hora de retirada do cartão, de mudança de actividade ou de entrada de um local, memorizada na VU.
