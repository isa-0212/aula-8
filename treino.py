def calcular_frete(x):
    # print(frete)


#frete grátis acima de 150
#pedir valor da compra
v=float(input('Digite o valor da sua compra: '))


#função para calcular o frete
# compra menor ou igual a 150 === 20 de frete
if v >150:
    total = x
  
    frete = calcular_frete(v)
    print(f'Valor da compra é: {v}')
    print(f'O valor total é: {total}')
    print(f'O valor da compra com frete grátis é: {frete}')
    
else:
    total = x + 20
    print('Não há frete grtátis')


#senão frete grátis 
#final mostrar valor da compra, valor do frete, valor total