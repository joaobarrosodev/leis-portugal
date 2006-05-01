#### 2.31. CardVehiclesUsed

Informação memorizada num cartão de condutor ou de centro de ensaio e relativa aos veículos utilizados pelo titular do cartão (requisitos 197 e 217).

CardVehiclesUsed:= SEQUENCE {

vehiclePointerNewestRecord INTEGER(0..NoOfCardVehicleRecords-1),

cardVehicleRecords SET SIZE(NoOfCardVehicleRecords) OF CardVehicleRecord

}

**vehiclePointerNewestRecord** é o índice do último registo actualizado do veículo.

**Comprimento atribuído:** número correspondente ao numerador do registo do veículo, começando por ′0′ à primeira ocorrência de registos do veículo na estrutura.

**cardVehicleRecords** é o conjunto dos registos que contêm informação acerca dos veículos utilizados.
