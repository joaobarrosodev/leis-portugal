#### 6.1. Criação da assinatura

A criação da assinatura dos dados pelo equipamento deve obedecer ao esquema de assinatura digital com apêndice, definido na referência PKCS1, com a função hash SHA-1:

PS = Cadeia de octetos de enchimento com valor ′FF′ tal que o comprimento é 128.

DER(SHA-1(*M*)) é a codificação do algoritmo ID para a função hash e o valor hash num valor ASN.1 do tipo DigestInfo (regras distintas de codificação):
