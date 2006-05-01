#### 2.157. WorkshopCardCalibrationRecord

Informação memorizada num cartão de centro de ensaio e relativa a uma calibração executada com esse cartão (requisito 227).

WorkshopCardCalibrationRecord::= SEQUENCE {

calibrationPurpose CalibrationPurpose,

vehicleIdentificationNumber VehicleIdentificationNumber,

vehicleRegistration VehicleRegistrationIdentification,

wVehicleCharacteristicConstant W-VehicleCharacteristicConstant,

kConstantOfRecordingEquipment K-ConstantOfRecordingEquipment,

lTyreCircumference L-TyreCircumference,

tyreSize TyreSize,

authorisedSpeed SpeedAuthorised,

oldOdometerValue OdometerShort,

newOdometerValue OdometerShort,

oldTimeValue TimeReal,

newTimeValue TimeReal,

nextCalibrationDate TimeReal,

vuPartNumber VuPartNumber,

vuSerialNumber VuSerialNumber,

sensorSerialNumber SensorSerialNumber

}

**calibrationPurpose** é o objectivo da calibração.

**vehicleIdentificationNumber** é o NIV.

**vehicleRegistration** contém o VRN e o Estado-Membro de registo.

**wVehicleCharacteristicConstant** é o coeficiente característico do veículo.

**kConstantOfRecordingEquipment** é a constante do aparelho de controlo.

**lTyreCircumference** é o perímetro efectivo dos pneus das rodas.

**tyreSize** é a designação das dimensões dos pneus montados no veículo.

**authorisedSpeed** é a velocidade máxima autorizada para o veículo.

**oldOdometerValue, newOdometerValue**, são os valores antigo e novo do odómetro.

**oldTimeValue, newTimeValue**, são os valores antigo e novo da data e da hora.

**nextCalibrationDate** é a data da próxima calibração do tipo especificado em CalibrationPurpose, a efectuar pela autoridade responsável pela inspecção.

**vuPartNumber, vuSerialNumber and sensorSerialNumber**, são os elementos de dados relativos à identificação do aparelho de controlo.
