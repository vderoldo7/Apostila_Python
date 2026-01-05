import os
os.system("cls")
"""
#cont é o contador no range: início , fim+1, incremento
for cont in range(1,10,1):
    print(cont, end=(" "))
"""
"""
#calcular a média de 5 números
soma=0
qtd_num=int(input("Quantidade de números: "))
for cont in range(0,qtd_num,1):
    num=int(input("Número: "))
    soma=soma+num
else:
    media=soma/qtd_num
print(f"Média: {media:.0f}")
""" 


print("Votação:\n1-Huguinho\n2-Zezinho\n3-Luizinho\n0-Sair")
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



