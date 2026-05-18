#função cálculo de descont
def calculo_desconto(x):
    d = x *0.16
    t = x - d
    # print(d)
    # print(t)
    return d,t

#compras acima de 250 ==== 16% de desconto
#solicitar o valor da compra
v =float(input('Digite o valor da compra: '))

if v >250:
    #desconto
   
    d,t = calculo_desconto(v)

    print(f'O desconto é de: {d}')
    print(f'O valor da compra com desconto é de: {t}')
else:
    print(f'Valor da compra: {v}')
    print('Não há desconto')
#informar o valor final 