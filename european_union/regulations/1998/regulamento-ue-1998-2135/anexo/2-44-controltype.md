#### 2.44. ControlType

Código que indica as actividades executadas durante um controlo. Este tipo de dado tem a ver com os requisitos 102, 210 e 225.

ControlType::= OCTET STRING (SIZE(1))

**Comprimento atribuído — Alinhamento de octetos:**′cvpdxxxx′B (8 bits)

′c′B descarregamento do cartão: ′0′B: cartão não descarregado durante esta actividade de controlo, ′1′B: cartão descarregado durante esta actividade de controlo

′v′B descarregamento da VU: ′0′B: VU não descarregada durante esta actividade de controlo, ′1′B: VU descarregada durante esta actividade de controlo

′p′B impressão («printing»): ′0′B: não efectuada impressão durante esta actividade de controlo, ′1′B: efectuada impressão durante esta actividade de controlo

′d′B visualização («display»): ′0′B: não utilizada visualização durante esta actividade de controlo, ′1′B: utilizada visualização durante esta actividade de controlo

′xxxx′B Não utilizado.
