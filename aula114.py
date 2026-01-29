# def somar (*args):
#     total = 1
#     for numeros in args:
#         total *= numeros
#     return total

# soma = somar(1,2,3,4,5)
# print(soma)
        

numero = 1000

def descobrir(numero):
    if numero % 2 == 0:
        return "esse numero é Par"

    return "Esse número é ímpar"

par_ou_impar = descobrir(numero)
p = descobrir(80)
a = descobrir(9)
print(par_ou_impar)
print(a)
print(p)