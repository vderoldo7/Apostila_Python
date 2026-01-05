import os
os.system("cls")
"""
# Conceito de vetor
venda1 = 98.9
venda2 = 34.5
venda3 = 33.2

# VARIÁVEL VETOR (array): na mesma variavel guardamos várias informações.

#         0     1     2     3     4      5 <=== índice positivo
venda = [98.9, 34.5, 33.2, 45.8, 21.5, 67.9]
#         -6    -5    -4    -3    -2    -1    <=== índice negativo


# Exibe o vetor inteiro
print(venda)

# Exibe o dado da posição 2
print(venda[2])

# Exibe 2 dados a partir do zero
print(venda[0:2])

# Utilizando o índice negativo
print(venda[-1])

# Mudar o conteúdo de um elemento
os.system("cls")
print(venda)
venda[0] = 5
print(venda)
#venda[1] = int(input("Digite: "))
print(venda)

indice = int(input("Indice: "))
if indice < -6 or indice > 5:
    print("Erro! indice inexistente!")
else:
    dado = int(input("Dado: "))
    venda[indice] = dado

print(venda)
"""
#Exercícios
os.system("cls")
#Ex.1 
v=[0,0,0,0,0]
for i in range(0,5,1):
    v[i]=int(input(f"Dado{[i]}: "))
print(v)

#Ex.2
soma=0
for i in range(0,5,1):
    soma=soma+v[i]
print(f"Soma: {soma}")
#Ex.3
media=soma/5
print(f"Média: {media}")
#Ex.4
cont=0
for i in range(0,5,1):
    if v[i]<media:
        cont=cont+1
print(f"Valores abaixo da média: {cont}")
#Ex.5
cont_neg=0
for i in range(0,5,1):
    if v[i]<0:
        cont_neg=cont_neg+1
print(f"Negativos: {cont_neg}")
