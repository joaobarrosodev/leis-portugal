#### 2.102. SimilarEventsNumber

Número de incidentes similares num dia determinado (requisito 094).

SimilarEventsNumber::= INTEGER(0..255)

**Comprimento atribuído:** 0 não é utilizado, 1 significa que, no dia em questão, somente um incidente deste tipo foi memorizado, 2 significa que ocorreram dois incidentes do tipo (memorizado somente um), … 255 significa que ocorreram 255 ou mais incidentes.
