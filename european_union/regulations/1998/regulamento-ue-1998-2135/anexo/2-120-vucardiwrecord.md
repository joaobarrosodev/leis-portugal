#### 2.120. VuCardIWRecord

Informação memorizada numa VU e relativa a um ciclo de inserção e retirada de um cartão de condutor ou de centro de ensaio nessa VU (requisito 081).

VuCardIWRecord::= SEQUENCE {

cardHolderName HolderName,

fullCardNumber FullCardNumber,

cardExpiryDate TimeReal,

cardInsertionTime TimeReal,

vehicleOdometerValueAtInsertion OdometerShort,

cardSlotNumber CardSlotNumber,

cardWithdrawalTime TimeReal,

vehicleOdometerValueAtWithdrawal OdometerShort,

previousVehicleInfo PreviousVehicleInfo

manualInputFlag ManualInputFlag

}

**cardHolderName** é o apelido e o nome próprio do titular do cartão de condutor ou de centro de ensaio, memorizados no mesmo.

**fullCardNumber** é o tipo, o Estado-Membro emissor e o número do cartão, nele memorizados.

**cardExpiryDate** é o prazo de validade do cartão, nele memorizado.

**cardInsertionTime** é a data e a hora a que o cartão foi inserido.

**vehicleOdometerValueAtInsertion** é o valor odométrico do veículo no momento da inserção do cartão.

**cardSlotNumber** é a ranhura na qual o cartão foi inserido.

**cardWithdrawalTime** é a data e a hora a que o cartão foi retirado.

**vehicleOdometerValueAtWithdrawal** é o valor odométrico do veículo no momento da retirada do cartão.

**previousVehicleInfo** contém informação, memorizada no cartão, acerca do anterior veículo utilizado pelo condutor.

**manualInputFlag** é uma bandeira que identifica se o titular do cartão introduziu manualmente actividades de condutor no momento da inserção do cartão.
