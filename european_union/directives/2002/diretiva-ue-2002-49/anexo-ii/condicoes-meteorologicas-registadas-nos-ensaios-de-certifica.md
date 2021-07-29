### Condições meteorológicas registadas nos ensaios de certificação no domínio do ruído

As curvas representadas na **figura D-1**, calculadas recorrendo ao modelo de atenuação atmosférica normalizada ARP 866A utilizado pelos profissionais do setor, mostram que, na gama de condições experimentais, é de esperar uma variação substancial da absorção de sons de alta frequência (8 kHz). A variação da absorção total seria, porém, bastante menor.

Uma vez que as taxas de atenuação indicadas no **quadro D-1** são médias aritméticas, não é possível associar a série completa de dados a uma determinada atmosfera de referência (isto é, com valores fixos de temperatura e humidade relativa). Apenas podem ser encaradas como estando associadas a uma atmosfera puramente teórica – designada por «atmosfera AIR-1845».

| Frequência central da banda de 1/3 de oitava [Hz] | Taxa de atenuação [dB/100 m] | Frequência central da banda de 1/3 de oitava [Hz] | Taxa de atenuação [dB/100 m] |
| --- | --- | --- | --- |
| 50 | 0,033 | 800 | 0,459 |
| 63 | 0,033 | 1 000 | 0,590 |
| 80 | 0,033 | 1 250 | 0,754 |
| 100 | 0,066 | 1 600 | 0,983 |
| 125 | 0,066 | 2 000 | 1,311 |
| 160 | 0,098 | 2 500 | 1,705 |
| 200 | 0,131 | 3 150 | 2,295 |
| 250 | 0,131 | 4 000 | 3,115 |
| 315 | 0,197 | 5 000 | 3,607 |
| 400 | 0,230 | 6 300 | 5,246 |
| 500 | 0,295 | 8 000 | 7,213 |
| 630 | 0,361 | 10 000 | 9,836 |

Pode considerar-se que os coeficientes de atenuação constantes do **quadro D-1** são válidos em gamas razoáveis de temperatura e humidade. Todavia, para verificar se são necessários ajustamentos, há que utilizar o método ARP-5534 da SAE para calcular os coeficientes médios de absorção atmosférica correspondentes aos valores médios de temperatura, *T*, e de humidade relativa, *RH*, do aeroporto em causa. Se, após comparação dos valores calculados com os constantes do **quadro D-1**, se considerar serem necessários ajustamentos, deve utilizar-se a metodologia a seguir descrita.

A base de dados ANP fornece os seguintes dados NPD para cada regulação de potência:

— nível sonoro máximo em função da distância oblíqua, *Lmax(d)*;

— nível integrado no tempo em função da distância, *LE(d)*, para a velocidade de referência em relação ao ar;

— espetro sonoro de referência não-ponderado para uma distância oblíqua de 305 m (1 000 ft), *Ln,ref(dref)*, em que *n* é a banda de frequências (compreendida entre 1 e 24, para bandas de 1/3 de oitava com frequência central entre 50 Hz e 10 kHz).

Todos os dados estão normalizados em relação à atmosfera AIR-1845.

O ajustamento das curvas NPD às condições *T* e *RH* especificadas pelo utilizador decorre em três etapas:

1. Em primeiro lugar, corrige-se o espetro de referência para remover a atenuação atmosférica α*n,ref* correspondente à atmosfera AIR-1845 da SAE:(D-1)

*Ln(dref) = Ln,ref(dref) + αn,ref · dref* (D-1)

2. Em seguida, ajusta-se o espetro corrigido a cada uma das dez distâncias-padrão NPD, *di*, utilizando num caso (i) as taxas de atenuação correspondentes à atmosfera AIR-1845 da SAE e no outro (ii) as taxas de atenuação correspondentes à atmosfera especificada pelo utilizador (com base no método ARP-5534 da SAE).

i) Caso da atmosfera AIR-1845 da SAE:

*Ln,ref*(*di*) *= Ln*(*dref*)*-20.lg*(*di/dref*) - α*n,ref · di* (D-2)

ii) Caso da atmosfera especificada pelo utilizador:

*Ln,* 5534 *(T,RH,di) = Ln(dref) - 20.lg(di/dref) -* α*n,* 5534 *(T,RH) di* (D-3)

3. Para cada distância NPD, *di*, aplica-se a cada espetro a ponderação A e efetua-se a correspondente soma decibélica, a fim de determinar os níveis com ponderação A resultantes, *LA,5534* e *LA,ref*, que em seguida se subtraem aritmeticamente:

(D-4)

O incremento Δ*L* é a diferença entre os valores NPD correspondentes à atmosfera especificada pelo utilizador e os valores NPD correspondentes à atmosfera de referência. É adicionado ao valor NPD da base de dados ANP, a fim de obter dados NPD ajustados.

O ajustamento com Δ*L* dos valores NPD de *Lmax* e *LE* pressupõe, na realidade, que condições atmosféricas diferentes afetam apenas o espetro de referência, não influenciando a evolução do nível em função do tempo. Esta hipótese pode considerar-se válida para as distâncias de propagação e as condições atmosféricas mais comuns.
