#função para calcular bônus
def calcular_bonus(x):
    b = x * 0.10
    t = x + b
    # print(bonus)
    # print(total)
    return b,t



#solicitar valor de venda
valor_venda = float(input('Informe a venda: '))
 #vendas acima de 12.000 === bônus de 10%
if valor_venda > 12000:
    #bônus
    calcular_bonus(valor_venda)
    bonus,total = calcular_bonus(valor_venda)
    print(f'\nO valor da venda {valor_venda:.2f}')
    print(f'\nO valor do Bônus  {bonus:.2f}')
    print(f'\nO valor com Bônus  {total:.2f}')
else:
    print(f'Valor da venda {valor_venda:.2f}')
    print('Sem Bônus')


    #print(bonus)


#exibir valor da venda, bônus e total com o bônus
