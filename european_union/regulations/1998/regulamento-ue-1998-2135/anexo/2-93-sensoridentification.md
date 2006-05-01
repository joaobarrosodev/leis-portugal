#### 2.93. SensorIdentification

Informação memorizada num sensor de movimentos e relativa à identificação do mesmo (requisito 077).

SensorIdentification::= SEQUENCE {

sensorSerialNumber SensorSerialNumber,

sensorApprovalNumber SensorApprovalNumber,

sensorSCIdentifier SensorSCIdentifier,

sensorOSIdentifier SensorOSIdentifier

}

**sensorSerialNumber** é o número de série alargado do sensor de movimentos (inclui número da peça e código do fabricante).

**sensorApprovalNumber** é o número de homologação do sensor de movimentos.

**sensorSCIdentifier** é o identificador do componente de segurança do sensor de movimentos.

**sensorOSIdentifier** é o identificador do sistema operacional do sensor de movimentos.
