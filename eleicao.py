import os
os.system("cls")

print("Votação:\n1 - Huguinho\n2 - Zezinho\n3 - Luizinho\n0 - SAIR\nVoto:")
huguinho=0
zezinho=0    
luizinho=0
#Variável criada para computar cada voto feito
v=0
nulo=0

while True:
    votos=int(input("")) 
    #A cada voto feito, computará na variável v + 1
    v=v+1
    if votos==0:
        break
    elif votos==1:
        huguinho=huguinho+1
    elif votos==2:
        zezinho=zezinho+1
    elif votos==3:
        luizinho=luizinho+1
    else:
        nulo=nulo+1  
    porcentagem_huguinho=(huguinho*100)/v
    porcentagem_zezinho=(zezinho*100)/v
    porcentagem_luizinho=(luizinho*100)/v
    porcentagem_nulo=(nulo*100)/v
               
print(f"\nResultado:\n1-Huguinho: {huguinho} votos - {porcentagem_huguinho:.1f}%\n2-Zezinho:  {zezinho} votos - {porcentagem_zezinho:.1f}%\n3-Luizinho: {luizinho} votos - {porcentagem_luizinho:.1f}%\nNulos:      {nulo} votos - {porcentagem_nulo:.1f}%")
