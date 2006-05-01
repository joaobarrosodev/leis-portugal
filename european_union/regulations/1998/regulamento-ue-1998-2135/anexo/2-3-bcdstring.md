#### 2.3. BCDString

BCDString aplica-se na representação de Binary Code Decimal («código binário decimal» ou BCD). Este tipo de dado é utilizado para representar um algarismo decimal num semi-octeto (4 bits). BCDString baseia-se em «CharacterStringType» da norma ISO/CEI 8824-1.

BCDString::= CHARACTER STRING (WITH COMPONENTS {

identification ( WITH COMPONENTS {

fixed PRESENT }) })

BCDString utiliza uma notação «hstring». O algarismo hexadecimal mais à esquerda deve ser o semi-octeto mais significativo do primeiro octeto. Para produzir um múltiplo de octetos, devem ser inseridos os necessários semi-octetos de zeros à direita, a partir da posição de semi-octeto mais à esquerda no primeiro octeto.

Algarismos autorziados: 0, 1, … 9.
