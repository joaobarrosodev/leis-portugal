#### 2.4. CalibrationPurpose

Código que explica por que foi registado um conjunto de parâmetros de calibração. Este tipo de dado está relacionado com os requisitos 097 e 098.

CalibrationPurpose::= OCTET STRING (SIZE(1))

**Comprimento atribuído:**

′00′H valor reservado,

′01′H activação: registo de parâmetros de calibração conhecidos, no momento da activação da VU,

′02′H primeira instalação: primeira calibração da VU depois de activada,

′03′H instalação: primeira calibração da VU no veículo actual,

′04′H inspecção periódica.
