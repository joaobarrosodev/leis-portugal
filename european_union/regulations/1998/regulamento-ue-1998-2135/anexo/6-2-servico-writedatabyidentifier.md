#### 6.2. Serviço WriteDataByIdentifier

O serviço WriteDataByIdentifier é utilizado pelo cliente para escrever valores de registo de dados num servidor. Os dados são identificados por um recordDataIdentifier. Compete ao fabricante da VU assegurar o respeito das condições do servidor aquando da execução deste serviço. Para actualizar os parâmetros constantes do quadro 28, a VU deve estar em modo CALIBRATION.

Os formatos das mensagens para as primitivas WriteDataByIdentifier figuram nas tabelas seguintes:

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | EE | TGT |
| #3 | Byte de endereço-fonte | tt | SRC |
| #4 | Byte adicional de comprimento | m+3 | LEN |
| #5 | WriteDataByIdentifier Request Service Id | 2E | WDBI |
| #6 a #7 | recordDataIdentifier = [um valor do quadro 28] | xxxx | RDI_ … |
| #8 a #m+7 | dataRecord[] = [data#1: data#m] | xx: xx | DREC_DATA1: DREC_DATAm |
| #m+8 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 03 | LEN |
| #5 | WriteDataByIdentifier Positive Response Service Id | 6E | WDBIPR |
| #6 a #7 | recordDataIdentifier = [mesmo valor que bytes 6 e 7 quadro 29] | xxxx | RDI_ … |
| #8 | Soma de teste | 00-FF | CS |

| N.º do byte | Nome do parâmetro | Valor hex | Mnemónica |
| --- | --- | --- | --- |
| #1 | Byte de formato — endereçamento físico | 80 | FMT |
| #2 | Byte de endereço-alvo | tt | TGT |
| #3 | Byte de endereço-fonte | EE | SRC |
| #4 | Byte adicional de comprimento | 03 | LEN |
| #5 | NegativeResponse Service Id | 7F | NR |
| #6 | WriteDataByIdentifier Request Service Id | 2E | WDBI |
| #7 | ResponseCode = [requestOutOfRange incorrectMessageLength conditionsNotCorrect] | 31 13 22 | RC_ROOR RC_IML RC_CNC |
| #8 | Soma de teste | 00-FF | CS |

O parâmetro recordDataIdentifier (RDI_) é definido no quadro 28.

O parâmetro dataRecord (DREC_) é utilizado pela mensagem WriteDataByIdentifier para fornecer ao servidor (VU) os valores de registo de dados identificados pelo recordDataIdentifier. Os formatos dos dados são especificados na secção 8.
