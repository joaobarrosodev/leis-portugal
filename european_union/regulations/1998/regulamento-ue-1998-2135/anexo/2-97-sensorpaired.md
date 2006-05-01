#### 2.97. SensorPaired

Informação memorizada numa unidade-veículo e relativa à instalação do sensor de movimentos emparelhado com ela (requisito 079).

SensorPaired::= SEQUENCE {

sensorSerialNumber SensorSerialNumber,

sensorApprovalNumber SensorApprovalNumber,

sensorPairingDateFirst SensorPairingDate

}

**sensorSerialNumber** é o número de série do sensor de movimentos actualmente emparelhado com a unidade-veículo.

**sensorApprovalNumber** é o número de homologação do sensor de movimentos actualmente emparelhado com a unidade-veículo.

**sensorPairingDateFirst** é a data em que o sensor de movimentos actualmente emparelhado com a unidade-veículo foi emparelhado pela primeira vez com uma VU.
