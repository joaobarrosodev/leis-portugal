#### 2.34. CertificateHolderAuthorisation

Identificação dos direitos do titular de um certificado.

CertificateHolderAuthorisation::= SEQUENCE {

tachographApplicationID OCTET STRING(SIZE(6))

equipmentType EquipmentType

}

**tachographApplicationID** é o identificador da aplicação tacográfica.

**Comprimento atribuído**: ′FFh′ ′54h′ ′41h′ ′43h′ ′48h′ ′4Fh′. Este AID é um identificador de aplicação não-registada de proprietário, em conformidade com a norma ISO/CEI 7816-5.

**equipmentType** é a identificação do tipo de equipamento ao qual se refere o certificado.

**Comprimento atribuído**: em conformidade com o tipo de dado EquipmentType. 0 se se tratar do certificado de um Estado-Membro.
