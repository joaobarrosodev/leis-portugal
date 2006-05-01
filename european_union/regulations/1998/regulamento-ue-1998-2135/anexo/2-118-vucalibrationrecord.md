#### 2.118. VuCalibrationRecord

Informação memorizada numa VU e relativa a uma calibração do aparelho de controlo (requisito 098).

VuCalibrationRecord::= SEQUENCE {

calibrationPurpose CalibrationPurpose,

workshopName Name,

workshopAddress Address,

workshopCardNumber FullCardNumber,

workshopCardExpiryDate TimeReal,

vehicleIdentificationNumber VehicleIdentificationNumber,

vehicleRegistrationIdentification VehicleRegistrationIdentification,

wVehicleCharacteristicConstant W-VehicleCharacteristicConstant,

kConstantOfRecordingEquipment K-ConstantOfRecordingEquipment,

lTyreCircumference L-TyreCircumference,

tyreSize TyreSize,

authorisedSpeed SpeedAuthorised,

oldOdometerValue OdometerShort,

newOdometerValue OdometerShort,

oldTimeValue TimeReal,

newTimeValue TimeReal,

nextCalibrationDate TimeReal

}

**calibrationPurpose** é o objectivo (motivo, finalidade) da calibração.

**workshopName, workshopAddress**, são o nome e o endereço do centro de ensaio.

**workshopCardNumber** identifica o cartão de centro de ensaio utilizado durante a calibração.

**workshopCardExpiryDate** é a data-limite de validade do cartão.

**vehicleIdentificationNumber** é o NIV.

**vehicleRegistrationIdentification** contém o VRN e o Estado-Membro de registo.

**wVehicleCharacteristicConstant** é o coeficiente característico do veículo.

**kConstantOfRecordingEquipment** é a constante do aparelho de controlo.

**lTyreCircumference** é o perímetro efectivo dos pneus das rodas.

**tyreSize** é a designação das dimensões dos pneus montados no veículo.

**authorisedSpeed** é a velocidade autorizada para o veículo.

**oldOdometerValue, newOdometerValue** são os valores antigo e novo do odómetro.

**oldTimeValue, newTimeValue**, são os valores antigo e novo da data e da hora.

**nextCalibrationDate** é a data da próxima calibração do tipo especificado em CalibrationPurpose, a efectuar pela autoridade responsável pela inspecção.
