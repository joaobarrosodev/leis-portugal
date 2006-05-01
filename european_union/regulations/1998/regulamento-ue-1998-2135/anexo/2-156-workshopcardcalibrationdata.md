#### 2.156. WorkshopCardCalibrationData

Informação memorizada num cartão de centro de ensaio e relativa à actividade desse centro executada com o cartão (requisitos 227 e 229).

WorkshopCardCalibrationData::= SEQUENCE {

calibrationTotalNumber INTEGER(0..2^16^-1),

calibrationPointerNewestRecord INTEGER(0..NoOfCalibrationRecords-1),

calibrationRecords SET SIZE(NoOfCalibrationRecords) OF WorkshopCardCalibrationRecord

}

**calibrationTotalNumber** é o número total de calibrações efectuadas com o cartão.

**calibrationPointerNewestRecord** é o índice do último registo actualizado de calibração.

**Comprimento atribuído:** Comprimento atribuído: Número correspondente ao numerador do registo de calibração, começando por ′0′ à primeira ocorrência de registos de calibração na estrutura.

**calibrationRecords** é o conjunto de registos que contêm informação relativa a calibração e/ou a ajustamento do tempo.
