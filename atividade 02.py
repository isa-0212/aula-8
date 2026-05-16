def imc (peso,altura):
    imc = peso/(altura * altura)
    print(imc)
   




#onde eles possam inserir os dados de altura e peso de uma ou mais pessoa


altura = float(input('Digite sua altura: '))
peso = float(input('Digite seu peso: '))
 
# fosse possível o programa calcular o IMC (Índice de Massa Corporal).
imc
#ela gostaria que também fosse informado a classificação correspondente de cada pessoa
match imc:
    
    case 1  <= 16.9:
        print('Muito abaixo do peso')
    case 2  >= 17 or 18.4:
        print('Abaixo do peso')
    case 3 >=18.5 or 24.9:
        print('Peso normal')
    case 4 >= 25 or 29.9:
        print('Acima do peso')
    case 5 >= 30 or 34.9:
        print('Obesidade grau I')
    case 6 >= 35 or 40:
        print('Obesidade grau II')
    case _:
        print('Obesidade grau III')    