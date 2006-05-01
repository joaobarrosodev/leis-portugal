#### 2.127. VuDetailedSpeedBlock

Informação memorizada numa VU e relativa à velocidade detalhada do veículo num minuto durante o qual o mesmo esteve em movimento (requisito 093).

VuDetailedSpeedBlock::= SEQUENCE {

speedBlockBeginDate TimeReal,

speedsPerSecond SEQUENCE SIZE(60) OF Speed

}

**speedBlockBeginDate** é a data e a hora do primeiro valor da velocidade no bloco.

**speedsPerSecond** é a sequência cronológica de velocidades medidas em cada segundo durante o minuto que começa em speedBlockBeginDate (inclusive).
