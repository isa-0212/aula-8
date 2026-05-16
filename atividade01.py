# #quantidade máxima permitida de peixes por dia é de 100 quilos. 
# # ultrapassado - multa de R$ 4,00 por quilo excedente.

def valor_multa (x):
    ul = x - 100           # ul = x * 4
    multa = ul * 4

    #print(multa)
    
    return  multa
    
# Receba o peso total de peixes pescados no dia 
peso=float(input('Digite aqui o peso dos peixes: '))
print(f'São {peso} de peixe/kg.')

# Verifique se houve excesso 
if peso > 100:
    
    multa= valor_multa(peso)
    #print(f'A quantidade de peixe/kg é: {peso}')
    print(f'A multa é de: {multa}')
else:
    print('Não há multa')
    # Calcule e retorne o valor da multa, se houver 

# Mostre a mensagem correspondente na tela 