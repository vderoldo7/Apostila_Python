import os
os.system("cls")

#somar números até que seja digitado zero
soma=0
while True:
    numero=int(input("Número: "))
    if numero==0:
        print("Digite um número maior que zero")
        break
    else:
        soma=soma+numero
        continue
print(f"Soma: {soma}")    




"""
while True:  #repetição que repete primeiro e depois "avalia"
    num=int(input("Número: "))
    if not num.isnumeric(): #método que diz true ao número e false à string
        #não é um número
        print("Você não digitou um  número!")
        continue
    else:
        #é um número
        num=int(num)
        break
#fora do laço
print("Digitou um número!")
print(num, type(num))
"""
print("Votação:\n1 - Huguinho\n2 - Zezinho\n3 - Luizinho\n0 - SAIR")
huguinho=0
zezinho=0    
luizinho=0

while True:
    votos=int(input("Seu Voto: ")) 
    
    if votos!=0:
        if votos==1:
            huguinho=huguinho+1
        elif votos==2:
            zezinho=zezinho+1
        elif votos==3:
            luizinho=luizinho+1
    else:
        break
        
print(f"\nResultado:\nHuguinho: {huguinho}\nZezinho: {zezinho}\nLuizinho: {luizinho}")

