#### 6.1. Serviço ReadDataByIdentifier

O serviço ReadDataByIdentifier é utilizado pelo cliente para pedir valores de registo de dados a um servidor. Os dados são identificados por um recordDataIdentifier. É da responsabilidade do fabricante da VU as condições do servidor serem cumpridas aquando da execução deste serviço.

Os formatos das messagens para as primitivas ReadDaTaByIdentifier figuram nas tabelas seguintes:

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | EE | TGT |
| #3 | Byte de endereço-fonte | tt | SRC |
| #4 | Byte adicional de comprimento | 03 | LEN |
| #5 | ReadDataByIdentifier Request Service Id | 22 | RDBI |
| #6 bis #7 | recordDataIdentifier = [um valor do quadro 28] | xxxx | RDI_ … |
| #8 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | m+3 | LEN |
| #5 | ReadDataByIdentifier Positive Response Service Id | 62 | RDBIPR |
| #6 y #7 | recordDataIdentifier = [mesmo valor que bytes 6 e 7 do quadro 25] | xxxx | RDI_ … |
| #8 a #m+7 | dataRecord[] = [data#1: data#m] | xx: xx | DREC_DATA1: DREC_DATAm |
| #m+8 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 03 | LEN |
| #5 | Negative Response Service Id | 7F | NR |
| 6 | ReadDataByIdentifier Request Service Id | 22 | RDBI |
| #7 | ResponseCode = [requestOutOfRange incorrectMessageLength conditionsNotCorrect] | 31 13 22 | RC_ROOR RC_IML RC_CNC |
| #8 | Soma de teste | 00-FF | CS |

O parâmetro recordDataIdentifier (RDI_), na mensagem de pedido readDataByIdentifier, identifica um registo de dados.

Os valores recordDataIdentifier definidos pelo presente documento figuram no quadro infra.

O quadro recordDataIdentifier consiste em quatro colunas e múltiplas linhas;

— A 1.ª coluna (Hex) inclui o «valor hex» atribuído ao recordDataIdentifier especificado na 3.ª coluna.

— A 2.ª coluna (Elemento de dado) especifica o elemento do apêndice 1 no qual se baseia o recordDataIdentifier (é por vezes necessária transcodificação).

— A 3.ª coluna (Descrição) especifica o nome do recordDataIdentifier.

— A 4.ª coluna (Mnemónica) especifica a mnemónica deste recordDataIdentifier.

| Hex | Elemento de dado | Nome do recordDataIdentifier (v. formato na secção 8.2) | Mnemónica |
| --- | --- | --- | --- |
| F90B | CurrentDateTime | TimeDate | RDI_TD |
| F912 | HighResOdometer | HighResolutionTotalVehicleDistance | RDI_HRTVD |
| F918 | K-ConstantOfRecordingEquipment | Kfactor | RDI_KF |
| F91C | L-TyreCircumference | LfactorTyreCircumference | RDI_LF |
| F91D | W-VehicleCharacteristicConstant | WvehicleCharacteristicFactor | RDI_WVCF |
| F921 | TyreSize | TyreSize | RDI_TS |
| F922 | nextCalibrationDate | NextCalibrationDate | RDI_NCD |
| F92C | SpeedAuthorised | SpeedAuthorised | RDI_SA |
| F97D | vehicleRegistrationNation | RegisteringMemberState | RDI_RMS |
| F97E | VehicleRegistrationNumber | VehicleRegistrationNumber | RDI_VRN |
| F190 | VehicleIdentificationNumber | VIN | RDI_VIN |

O parâmetro dataRecord (DREC_) é utilizado pela mensagem de resposta positiva a readDataByIdentifier para fornecer ao cliente (dispositivo de teste) o valor de registo de dado identificado pelo recordDataIdentifier. Os formatos dos dados são especificados na secção 8. Outros dataRecords (registos de dados) opcionais do utilizador, incluindo dados de entrada, internos e de saída específicos da VU, podem ser adicionalmente aplicados, mas não são definidos no presente documento.
