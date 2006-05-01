#### 2.135. VuIdentification

Informação memorizada numa VU e relativa à sua identificação (requisito 075).

VuIdentification::= SEQUENCE {

vuManufacturerName VuManufacturerName,

vuManufacturerAddress VuManufacturerAddress,

vuPartNumber VuPartNumber,

vuSerialNumber VuSerialNumber,

vuSoftwareIdentification VuSoftwareIdentification,

vuManufacturingDate VuManufacturingDate,

vuApprovalNumber VuApprovalNumber

}

**vuManufacturerName** é o nome do fabricante da VU.

**vuManufacturerAddress** é o endereço do fabricante da VU.

**vuPartNumber** é o número de peça da VU.

**vuSerialNumber** é o número de série da VU.

**vuSoftwareIdentification** identifica o suporte lógico implantado na VU.

**vuManufacturingDate** é a data de fabrico da VU.

**vuApprovalNumber** é o número de homologação de tipo da VU.
