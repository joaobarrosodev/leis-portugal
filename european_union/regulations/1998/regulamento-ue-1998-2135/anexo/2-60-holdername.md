#### 2.60. HolderName

Apelido e nome próprio do titular de um cartão.

HolderName::= SEQUENCE {

holderSurname Name,

holderFirstNames Name

}

**holderSurname** é o apelido (nome de família) do titular. Não inclui títulos.

**Comprimento atribuído:** Se o cartão não for pessoal, holderSurname («apelido do titular») contém a mesma informação que companyName («nome ou designação da empresa»), workshopName («nome ou designação do centro de ensaio») ou controlBodyName («nome ou designação do organismo de controlo»).

**holderFirstNames** é o nome próprio, eventualmente composto e com iniciais, do titular.
