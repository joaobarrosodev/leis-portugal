#### 19. Transmissão ou saída (output) de dados para dispositivos externos adicionais

Se não possuir funções de visualização da velocidade e/ou dos elementos odométricos, o aparelho de controlo deve permitir sinais de saída para a visualização da velocidade do veículo (velocímetro) e/ou da distância total percorrida por ele (odómetro).

Para permitir o seu processamento por outras unidades electrónicas instaladas no veículo, a unidade-veículo deve igualmente poder transmitir os seguintes dados, utilizando uma competente ligação dedicada em série, independente de uma ligação opcional CAN a autocarro (ISO 11898 Road Vehicles — Interchange of digital information — Controller Area Network-CAN for high speed communication):

— data e hora UTC actuais,

— velocidade do veículo,

— distância total percorrida pelo veículo (odómetro),

— actividade do condutor e do ajudante seleccionada no momento,

— informação quanto a um cartão tacográfico estar no momento inserido na ranhura do condutor e na ranhura do ajudante e (se for caso disso) dados identificativos dos cartões (número e Estado-Membro emissor).

Adicionalmente a esta lista, podem ser transmitidos outros dados.

Estando ligada a ignição do veículo (ignition ON), estes dados devem ser transmitidos permanentemente. Com a ignição desligada (ignition OFF), pelo menos uma mudança na actividade do condutor ou do ajudante e/ou uma inserção ou retirada de um cartão tacográfico deve gerar a saída (transmissão) dos correspondentes dados. Na eventualidade de a saída de dados ter sido suspensa enquanto a ignição se mantém desligada, os mesmos devem ser disponibilizados logo que a ignição volte a ser ligada.
