#### 2.94. SensorInstallation

Informação memorizada num sensor de movimentos e relativa à instalação do mesmo (requisito 099).

SensorInstallation::= SEQUENCE {

sensorPairingDateFirst SensorPairingDate,

firstVuApprovalNumber VuApprovalNumber,

firstVuSerialNumber VuSerialNumber,

sensorPairingDateCurrent SensorPairingDate,

currentVuApprovalNumber VuApprovalNumber,

currentVUSerialNumber VuSerialNumber

}

**sensorPairingDateFirst** é a data do primeiro emparelhamento do sensor de movimentos com uma VU.

**firstVuApprovalNumber** é o número de homologação da primeira unidade-veículo emparelhada com o sensor de movimentos.

**firstVuSerialNumber** é o número de série da primeira unidade-veículo emparelhada com o sensor de movimentos.

**sensorPairingDateCurrent** é a data do actual emparelhamento do sensor de movimentos com a VU.

**currentVuApprovalNumber** é o número de homologação da unidade-veículo actualmente emparelhada com o sensor de movimentos.

**currentVUSerialNumber** é o número de série da unidade-veículo actualmente emparelhada com o sensor de movimentos.
