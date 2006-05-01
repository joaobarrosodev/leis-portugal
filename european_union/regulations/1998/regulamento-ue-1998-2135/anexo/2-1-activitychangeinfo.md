#### 2.1. ActivityChangeInfo

Este tipo de dado permite codificar, numa palavra de dois bytes, uma situação de ranhura às 00h00 e/ou uma situação de condutor às 00h00 e/ou alterações (mudanças) na actividade e/ou alterações na situação da condução e/ou alterações na situação do cartão, quer para o condutor principal quer para o ajudante. Este tipo de dado está relacionado com os requisitos 084, 109a, 199 e 219.

ActivityChangeInfo::= OCTET STRING (SIZE(2))

**Comprimento atribuído — Alinhamento de octetos:**′scpaattttttttttt′B (16 bits)

Para registos na memória de dados:

′s′B Ranhura: ′0′B: DRIVER, ′1′B: 2. CO-DRIVER,

′c′B Situação da condução: ′0′B: SINGLE, ′1′B: CREW,

′p′B Situação do cartão de condutor (ou de centro de ensaio) na ranhura pertinente: ′0′B: INSERTED, está inserido um cartão, ′1′B: NOT INSERTED, não está inserido nenhum cartão (ou foi retirado um),

′aa′B Actividade: ′00′B: BREAK/REST, ′01′B: AVAILABILITY, ′10′B: WORK, ′11′B: DRIVING,

′ttttttttttt′B Momento da mudança: quantidade de minutos desde as 00h00 no dia em questão.

Para registos no cartão de condutor (ou de centro de ensaio):

′s′B Ranhura (não pertinente quando ′p′ = 1, excepto nota **infra**): ′0′B: DRIVER, ′1′B: CO-DRIVER,

′c′B Situação da condução (caso ′p′ = 0) ou cf. situação da actividade (caso ′p′ = 1): ′0′B: SINGLE, ′0′B: UNKNOWN ′1′B: CREW, ′1′B: KNOWN (= entrada manual)

Situação da condução (caso ′p′ = 0) ou cf. situação da actividade (caso ′p′ = 1):

′0′B: SINGLE, ′0′B: UNKNOWN

′1′B: CREW, ′1′B: KNOWN (= entrada manual)

′p′B Situação do cartão: ′0′B: INSERTED, o cartão está inserido num aparelho de controlo, ′1′B: NOT INSERTED, o cartão não está inserido (ou foi retirado),

′aa′B Actividade (não pertinente quando ′p′ = 1 e ′c′ = 0, excepto nota **infra**): ′00′B: BREAK/REST, ′01′B: AVAILABILITY, ′10′B: WORK, ′11′B: DRIVING,

′ttttttttttt′B Momento da mudança: quantidade de minutos desde as 00h00 no dia em questão.
