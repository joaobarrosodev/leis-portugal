#### Instruções sobre multiplicidade e condições dos elementos de metadados

Os metadados que descrevem um recurso devem incluir, no que diz respeito a um conjunto de dados geográficos ou a uma série de conjuntos de dados geográficos, os elementos de metadados ou grupos de elementos de metadados enumerados no quadro 1 e, no que diz respeito a um serviço de conjunto de dados geográficos, os elementos de metadados ou grupos de elementos de metadados enumerados no quadro 2.

Esses elementos de metadados ou grupos de elementos de metadados devem estar em conformidade com a multiplicidade prevista e as respectivas condições enumeradas nos quadros 1 e 2.

Quando não são indicadas condições para um determinado elemento de metadados, esse elemento é obrigatório.

Os quadros apresentam a seguinte informação:

— A primeira coluna indica a referência ao parágrafo da parte B do anexo que define o elemento de metadados ou o grupo de elementos de metadados;

— A segunda coluna indica o nome do elemento de metadados ou do grupo de elementos de metadados;

— A terceira coluna indica a multiplicidade de um elemento de metadados. A expressão da multiplicidade segue a notação de multiplicidade da linguagem de modelação unificada (*Unified Modelling Language* — UML), na qual:

— 1 significa que só poderá haver uma ocorrência deste elemento de metadados num conjunto de resultados,

— 1..* significa que deve haver, pelo menos, uma ocorrência deste elemento de metadados num conjunto de resultados,

— 0..1 indica que a presença do elemento de metadados num grupo de resultados é condicional, mas pode ocorrer apenas uma vez,

— 0..* indica que a presença do elemento de metadados num conjunto de resultados é condicional, mas que pode haver uma ou mais ocorrências desse elemento,

— quando a multiplicidade é 0..1 ou 0..*, a condição define quando os elementos de metadados são obrigatórios,

— A quarta coluna contém uma declaração condicional se a multiplicidade do elemento não se aplicar a todos os tipos de recursos. Todos os elementos são obrigatórios noutras circunstâncias.

| Referência | Elementos de metadados | Multiplicidade | Condição |
| --- | --- | --- | --- |
| 1.1 | Título do recurso | 1 |  |
| 1.2 | Resumo do recurso | 1 |  |
| 1.3 | Tipo do recurso | 1 |  |
| 1.4 | Localizador do recurso | 0..* | Obrigatório se estiver disponível um URL para obtenção de mais informações sobre o recurso, e/ou serviços de acesso. |
| 1.5 | Identificador único do recurso | 1..* |  |
| 1.7 | Idioma do recurso | 0..* | Obrigatório se o recurso incluir informação textual. |
| 2.1 | Categoria temática | 1..* |  |
| 3 | Palavra-chave | 1..* |  |
| 4.1 | Rectângulo envolvente | 1..* |  |
| 5 | Referência temporal | 1..* |  |
| 6.1 | Histórico | 1 |  |
| 6.2 | Resolução espacial | 0..* | Obrigatório para conjuntos de dados e séries de conjuntos de dados se puder ser especificada uma escala equivalente ou uma resolução. |
| 7 | Conformidade | 1..* |  |
| 8.1 | Condições de acesso e utilização | 1..* |  |
| 8.2 | Restrições ao acesso do público | 1..* |  |
| 9 | Organização responsável | 1..* |  |
| 10.1 | Contacto do responsável pelos metadados | 1..* |  |
| 10.2 | Data dos metadados | 1 |  |
| 10.3 | Idioma dos metadados | 1 |  |

| Referência | Elementos de metadados | Multiplicidade | Condição |
| --- | --- | --- | --- |
| 1.1 | Título do recurso | 1 |  |
| 1.2 | Resumo do recurso | 1 |  |
| 1.3 | Tipo do recurso | 1 |  |
| 1.4 | Localizador do recurso | 0..* | Obrigatório se estiver disponível uma ligação ao serviço. |
| 1.6 | Recurso associado | 0..* | Obrigatório se estiver disponível uma ligação a conjuntos de dados com os quais o serviço funciona. |
| 2.2 | Tipo de serviço de dados geográficos | 1 |  |
| 3 | Palavra-chave | 1..* |  |
| 4.1 | Rectângulo envolvente | 0…* | Obrigatório para serviços com uma extensão geográfica explícita. |
| 5 | Referência temporal | 1..* |  |
| 6.2 | Resolução espacial | 0..* | Obrigatório quando existe uma restrição à resolução espacial neste serviço. |
| 7 | Conformidade | 1..* |  |
| 8.1 | Condições de acesso e utilização | 1..* |  |
| 8.2 | Restrições ao acesso do público | 1..* |  |
| 9 | Organização responsável | 1..* |  |
| 10.1 | Contacto do responsável pelos metadados | 1..* |  |
| 10.2 | Data dos metadados | 1 |  |
| 10.3 | Idioma dos metadados | 1 |  |
