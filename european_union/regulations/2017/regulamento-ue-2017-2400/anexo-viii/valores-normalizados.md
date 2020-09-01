### Valores normalizados

1. Os valores normalizados da resistência aerodinâmica declarada *Cd · Adeclared* são definidos de acordo com o quadro 18. Se forem aplicados valores normalizados, não devem ser introduzidos na ferramenta de simulação dados de entrada sobre a resistência aerodinâmica. Neste caso, os valores normalizados são automaticamente atribuídos pela ferramenta de simulação.

Grupo de veículos Valor normalizado *Cd* · *Adeclared* [m^2^]

**1** 7,1

**2** 7,2

**3** 7,4

**4** 8,4

**5** 8,7

**9** 8,5

**10** 8,8

**11** 8,5

**12** 8,8

**16** 9,0

2. Para as configurações de veículos «camião rígido + reboque», a resistência aerodinâmica do conjunto é calculada pela ferramenta de simulação, adicionando os valores delta normalizados correspondentes à influência do reboque, tal como especificado no quadro 19, ao valor *Cd · Adeclared* do camião rígido.

Reboque Valores delta normalizados da resistência aerodinâmica correspondentes à influência do reboque [m^2^]

**T1** 1,3

**T2** 1,5

3. Para as configurações de veículos EMS, o valor da resistência aerodinâmica da configuração geral do veículo é calculado pela ferramenta de simulação, adicionando os valores delta normalizados correspondentes à influência do EMS, tal como especificado no quadro 20, ao valor da resistência aerodinâmica para a configuração do veículo de referência.

Configuração EMS Valores delta normalizados da resistência aerodinâmica correspondentes à influência do EMS [m^2^]

**(Trator da classe 5 + ST1) + T2** 1,5

**(Camião da classe 9/11) + dóli + ST 1** 2,1

**(Trator da classe 10/12 + ST1) + T2** 1,5
