### NOTAS INTRODUTÓRIAS

(1) Os formatos, códigos e, se for caso disso, a estrutura dos elementos de dados incluídos no presente anexo são aplicáveis em relação aos requisitos em matéria de dados para declarações, notificações e prova do estatuto aduaneiro de mercadorias UE, previstos no anexo B do Regulamento Delegado (UE) 2015/2446.

(2) Os formatos, códigos e, se for caso disso, a estrutura dos elementos de dados definidos no presente anexo são aplicáveis às declarações, notificações e prova do estatuto aduaneiro de mercadorias UE efetuados utilizando uma técnica eletrónica de tratamento de dados.

(3) A cardinalidade ao nível do cabeçalho da declaração (D) incluído no quadro do título I do presente anexo indica o número de vezes que o elemento de dados pode ser utilizado ao nível do cabeçalho da declaração numa declaração, notificação ou prova do estatuto aduaneiro de mercadorias UE.

(4) A cardinalidade ao nível da remessa *master* (MC) incluída no quadro do título I do presente anexo indica o número de vezes que o elemento de dados pode ser utilizado ao nível da remessa *master*.

(5) A cardinalidade ao nível da adição de mercadorias da remessa *master* (MI) incluída no quadro do título I do presente anexo indica o número de vezes que o elemento de dados pode ser utilizado ao nível da adição de mercadorias da remessa *master*.

(6) A cardinalidade ao nível da remessa *house* (HC) incluída no quadro do título I do presente anexo indica o número de vezes que o elemento de dados pode ser utilizado ao nível da remessa *house*.

(7) A cardinalidade ao nível da adição de mercadorias da remessa *house* (HI) incluída no quadro do título I do presente anexo indica o número de vezes que o elemento de dados pode ser utilizado ao nível da adição de mercadorias da remessa *house*.

(8) A cardinalidade ao nível da expedição de mercadorias (GS) incluída no quadro do título I do presente anexo indica o número de vezes que o elemento de dados pode ser utilizado ao nível da expedição de mercadorias.

(9) A cardinalidade ao nível da adição de mercadorias (SI) incluída no quadro do título I do presente anexo indica o número de vezes que o elemento de dados pode ser utilizado ao nível da expedição de mercadorias.

(10) Sempre que as informações constantes de uma declaração, notificação ou prova do estatuto aduaneiro de mercadorias UE tratadas no anexo B do Regulamento Delegado (UE) 2015/2446 assumem a forma de códigos, deve ser aplicada a lista de códigos prevista no título II ou os códigos nacionais, quando previstos.

(11) Os códigos nacionais podem ser utilizados pelos Estados-Membros para os elementos de dados 11 10 000 000 Regime adicional, 12 01 000 000 Documento precedente (subelemento 12 01 002 000 Tipo e subelemento 12 01 005 000 Unidade de medida e qualificador), 12 02 000 000 Informações adicionais (subelemento 12 02 008 000 Código), 12 03 000 000 Documento de suporte (subelementos 12 03 002 000 Tipo e 12 03 005 000 Unidade de medida e qualificador), 12 04 000 000 Referência adicional (subelemento 12 04 002 000 Tipo), 14 03 000 000 Direitos e imposições (subelemento 14 03 039 000 Tipo de imposição e subelemento 14 03 040 005 Unidade de medida e qualificador), 18 09 000 000 Código das mercadorias (subelemento 18 09 060 000 Código adicional nacional), 16 04 000 000 Região de destino e 16 10 000 000 Região de expedição. Os Estados-Membros comunicam à Comissão a lista dos códigos nacionais utilizados para estes elementos de dados. A Comissão publica a lista desses códigos.

(12) O termo «tipo/comprimento» na explicação relativa a um atributo indica os requisitos quanto ao tipo de dados e ao comprimento dos dados. Os códigos relativos aos tipos de dados são os seguintes:

a alfabético

n numérico

an alfanumérico

a1 1 caráter alfabético, comprimento fixo

n2 2 caracteres numéricos, comprimento fixo

an3 3 caracteres alfanuméricos, comprimento fixo

a..4 até 4 caracteres alfabéticos

n..5 até 5 caracteres numéricos

an..6 até 6 caracteres alfanuméricos

n..7,2 até 7 caracteres numéricos, incluindo um máximo de 2 casas decimais, podendo um delimitador mudar de lugar

(13) São utilizadas as seguintes referências a listas de códigos definidas em normas internacionais ou em atos jurídicos da UE:

| N.º | Nome abreviado | Fonte | Definição |
| --- | --- | --- | --- |
| 1 | Código de tipo de volume | Recomendação n.º 21 da UNECE | Código de tipo de volume, tal como definido na última versão do anexo IV da Recomendação n.º 21 da UNECE. |
| 2 | Código da Moeda | ISO 4217 | Código alfabético de três letras definido pela norma internacional ISO 4217 |
| 3 | Código GEONOM | Regulamento de Execução (UE) 2020/1470 da Comissão relativo à nomenclatura dos países e territórios para as estatísticas europeias sobre o comércio internacional de mercadorias e à discriminação geográfica de outras estatísticas das empresas | Os códigos alfabéticos da União para os países e territórios baseiam-se nos atuais códigos ISO alfa 2 (a2), na medida em que sejam compatíveis com os requisitos do Regulamento de Execução (UE) 2020/1470 da Comissão, de 12 de outubro de 2020, relativo à nomenclatura dos países e territórios para as estatísticas europeias sobre o comércio internacional de mercadorias e à discriminação geográfica de outras estatísticas das empresas (JO L 334 de 13.10.2020, p. 2). No contexto de operações de trânsito e da declaração sumária de entrada, deve ser utilizado o código do país ISO 3166 — alfa-2 e deve ser utilizado o código «XI» para a Irlanda do Norte, se for caso disso. |
| 4 | UN/LOCODE | Recomendação n.º 16 da UNECE | UN/LOCODE tal como definido na Recomendação n.º 16 da UNECE |
| 5 | Número ONU | Acordo ADR | Número ONU, tal como estabelecido no anexo A, parte 3, quadro A (lista de mercadorias perigosas) do Acordo Europeu relativo ao Transporte Internacional de Mercadorias Perigosas por Estrada |
| 6 | Código para os tipos de meios de transporte | Recomendação n.º 28 da UNECE | Código para os tipos de meios de transporte, conforme definido na Recomendação n.º 28 da UNECE |
| 7 | Código para a natureza da transação | Regulamento de Execução (UE) 2020/1197 da Comissão que estabelece especificações técnicas e as modalidades de execução nos termos do Regulamento (UE) 2019/2152 do Parlamento Europeu e do Conselho relativo às estatísticas europeias das empresas. | Código para a natureza da transação, tal como definido no quadro 1 do anexo I, parte C, do Regulamento de Execução (UE) 2020/1197 da Comissão (JO L 271 de 18.8.2020, p. 1). |
| 8 | Códigos que indicam a natureza da adição UPU | Lista de códigos 136 das normas da UPU | Códigos que indicam a natureza da adição UPU (União Postal Universal), tal como especificado na lista de códigos 136 das normas da UPU |
| 9 | Códigos CUS | ECICS (Inventário Aduaneiro Europeu de Substâncias Químicas) | Número Estatístico e da União Aduaneira (CUS) atribuído no âmbito do Inventário Aduaneiro Europeu de Substâncias Químicas (ECICS) principalmente a substâncias e preparações químicas. |

(14) Os símbolos que se seguem são utilizados nos títulos I e II em que a aplicabilidade de uma disposição é diferida:

Símbolo Descrição do símbolo

* É aplicável a partir de 22 de janeiro de 2025

*** É aplicável a partir de 1 de março de 2027

**** É aplicável a partir de 1 de março de 2028

° É suprimido a partir de 22 de janeiro de 2025

°°° É suprimido a partir de 1 de março de 2027

°°°° É suprimido a partir de 1 de março de 2028
