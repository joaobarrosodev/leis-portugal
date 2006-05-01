#### 3.3. Certificados

Os certificados de chaves públicas RSA devem ser non self descriptive («não autodescritivos») e card verifiable («verificáveis por cartão») (Ref.: ISO/CEI 7816-8).

Os certificados de chaves públicas devem conter os seguintes dados, pela ordem indicada:

| Dados | Formato | Bytes | Observações |
| --- | --- | --- | --- |
| CPI | INTEIRO | 1 | Identificador de perfil do certificado (′01′ para esta versão) |
| CAR | CADEIA DE OCTETOS | 8 | Referência do organismo certificador |
| CHA | CADEIA DE OCTETOS | 7 | Autorização do titular do certificado |
| EOV | Tempo real | 4 | Prazo de validade do certificado. Opcional. Preenchido com ′FF′ se não for utilizado |
| CHR | CADEIA DE OCTETOS | 8 | Referência do titular do certificado |
| *n* | CADEIA DE OCTETOS | 128 | Chave pública (módulo) |
| *e* | CADEIA DE OCTETOS | 8 | Chave pública (expoente público) |
|  |  | 164 |  |

1. O «identificador de perfil do certificado» (CPI) indica a estrutura exacta de um certificado de autenticação. Pode ser utilizado como identificador interno de equipamento da lista de cabeçalho que descreve a concatenação dos elementos informativos contidos no certificado.

2. A «referência do organismo certificador» (CAR) destina-se a identificar a autoridade emissora do certificado, de modo que o elemento de dado possa ser utilizado ao mesmo tempo como identificador de chave de autoridade para referenciar a chave pública do organismo certificador (relativamente à codificação, ver, adiante, identificador de chave).

3. A «autorização do titular do certificado» (CHA) destina-se a identificar os direitos do titular do certificado. Consiste no ID de aplicação do tacógrafo e no tipo de equipamento a que se refere o certificado (consoante o elemento de dado EquipmentType, «00» para um Estado-Membro).

4. A «referência do titular do certificado» (CHR) destina-se a identificar como único o titular do certificado, de modo que o elemento de dado possa ser utilizado ao mesmo tempo como identificador de chave de sujeito para referenciar a chave pública do titular do certificado.

5. Os identificadores de chave identificam como únicos os titulares de certificados e os organismos certificadores. É a seguinte a sua codificação:

5.1. Equipamento (VU ou cartão):

| Dados | Número de série do equipamento | Data | Tipo | Fabricante |
| --- | --- | --- | --- | --- |
| Comprimento | 4 bytes | 2 bytes | 1 byte | 1 byte |
| Valor | Inteiro | Codificação BCD mm aa | Específico do fabricante | Código do fabricante |

| Dados | Número de série do pedido de certificado | Data | Tipo | Fabricante |
| --- | --- | --- | --- | --- |
| Comprimento | 4 bytes | 2 bytes | 1 byte | 1 byte |
| Valor | Codificação BCD | Codificação BCD mm aa | ′FF′ | Código do fabricante |

5.2. Organismo certificador:

| Dados | Identificação do organismo | Número de série da chave | Dados adicionais | Identificador |
| --- | --- | --- | --- | --- |
| Comprimento | 4 bytes | 1 byte | 2 bytes | 1 byte |
| Valor | 1 byte código numérico nacional | Inteiro | Codificação adicional (específica do CA) | ′01′ |
| 3 bytes código alfanumérico nacional | ′FF FF′ se não houver utilização |  |  |  |

6. Os verificadores de certificados devem saber implicitamente que a chave pública certificada é uma chave RSA destinada a autenticação e a verificação e cifragem da assinatura digital para efeitos de confidencialidade (o certificado não contém qualquer identificador de objecto que o especifique).

O certificado emitido é uma assinatura digital com recuperação parcial do conteúdo do certificado, nos termos da norma ISO/CEI 9796-2, tendo apensa a «referência do organismo certificador».

Conteúdo de certificado

1. Este certificado tem 194 bytes de comprimento.

2. A CAR oculta pela assinatura é também apensa a esta, de modo a que a chave pública do organismo certificador possa ser seleccionada para a verificação do certificado.

3. O verificador deve conhecer implicitamente o algoritmo utilizado pelo organismo certificador para assinar o certificado.

4. É a seguinte a lista de cabeçalho associada a este certificado emitido:

A verificação e a revelação de um certificado consiste em verificar se a assinatura obedece à norma ISO/CEI 9796-2, extraindo o conteúdo do certificado e a chave pública contida (X.PK = X.CA.PKoX.C) e verificando a validade do certificado.

Esta operação inclui os seguintes passos:

— de X.C, extrair Sign, Cn′ e CAR′:

— a partir de CAR′, seleccionar a pertinente chave pública do organismo certificador (se tal não tiver sido feito antes por outros meios)

— abrir Sign com a chave pública do CA: Sr′ = X.CA.PK [Sign]

— verificar se Sr' começa por ′6A′ e termina por ′BC′

— calcular Cr′ e H′ a partir de:

— recuperar o conteúdo do certificado C′ = Cr′ || Cn′

— Verificar *Hash*(C') = H'

— se aplicável, verificar a data de expiração da validade.

— X.PK = *n* || *e*

— X.KID = CHR

— X.CHA = CHA

— X.EOV = EOV
