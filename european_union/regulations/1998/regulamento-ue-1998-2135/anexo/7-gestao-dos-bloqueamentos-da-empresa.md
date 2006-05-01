#### 7. Gestão dos bloqueamentos da empresa

Esta função deve permitir que a gestão dos bloqueamentos efectuados por uma empresa restrinja a si o acesso aos dados em modo de empresa.

Os bloqueamentos da empresa compreendem uma data/hora de início (lock-in) e uma data/hora de cessação (lock-out), associadas à identificação da empresa por intermédio do número do seu cartão (no lock-in).

Os bloqueamentos só em tempo real podem ser desencadeados (lock-in) ou cessados (lock-out).

A cessação do bloqueamento (lock-out) só será possível à empresa que o tiver desencadeado (lock-in) (identificada pelos primeiros 13 algarismos do número do respectivo cartão de empresa).

O bloqueamento cessará automaticamente (lock-out) se outra empresa desencadear um bloqueamento (lock-in).

No caso de uma empresa desencadear um bloqueamento (lock-in) quando o bloqueamento anterior era para a mesma empresa, assumir-se-á então que o bloqueamento anterior não foi «cessado» e ainda está «desencadeado».
