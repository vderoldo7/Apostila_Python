import os
os.system("cls")


# SETS -> conjuntos
# < - verifica se o subconjunto da esquerda está na direita
os.system("cls")
planetas1 = {"terra","venus","mercurio","marte"}
planetas2 = {"terra","venus","mercurio","marte", "jupiter"}
print(planetas1 < planetas2)
print(planetas1 > planetas2)

# - ou difference - a diferença entre dois conjuntos. Um conjunto contendo os 
# elementosda esquerda que não estao no conjunto da direita
os.system("cls")
planetas1 = {"venus","mercurio","terra","netuno","marte"}
planetas2 = {"terra","jupiter","urano","saturno", "marte"}
print(planetas1 - planetas2)
print(planetas1.difference(planetas2))

# ^ ou .simetric_difference = diferença simétrica - compara um com outro e vice-versa
os.system("cls")
planetas1 = {"venus","mercurio","terra","netuno","marte"}
planetas2 = {"terra","jupiter","urano","saturno", "marte"}
print(planetas1 ^ planetas2)
print(planetas1.symmetric_difference(planetas2))

# isdisjoint - Disjuntos, não possuem elementos em comum
os.system("cls")
planetas1 = {"venus","mercurio","terra","netuno","marte"}
planetas2 = {"terra","jupiter","urano","saturno", "marte"}
planetas3 = {"jupiter", "urano", "saturno"}
print(planetas1.isdisjoint(planetas2))
print(planetas1.isdisjoint(planetas3))
print(planetas2.isdisjoint(planetas3))

# |= - faz a união com ordem aleatória
os.system("cls")
planetas1 = {"venus","mercurio","terra","netuno","marte"}
planetas2 = {"terra","jupiter","urano","saturno", "marte"}
print(planetas1)
print(planetas2)
planetas1 |= planetas2
print(planetas1)
print(planetas2)

# copy()
os.system("cls")
planetasx = {"venus","mercurio","terra","netuno","marte"}
planetasy = planetasx.copy()
print("x", planetasx)
print("y", planetasy)
planetasx.add("lua")
print("x", planetasx)
print("y", planetasy)

# pop() - remove um elemento aleatorio
os.system("cls")
planetas = {"venus","mercurio","terra","netuno","marte"}
print(planetas)
removido = planetas.pop()
print(planetas)
print(removido)

# casting
os.system("cls")
lista = [5,8,5,4,5,7,6,8,9,0]
print(lista)
conj = set(lista)
print(conj)
lista = list(conj)
print(lista)


"""
=====================================EXERCÍCIO========================================
Escolha e apresente 5 frutas diferentes e coloque em um set.
Faça uma rotina que peça para o usuário adivinhar a fruta que foi sorteada.
Dê duas tentativas a ele. Caso ele acerte, exiba 
"Acertou na X tentativa a fruta sorteada".
Caso ele não acerte, informe: "Você não acertou, a fruta sorteada foi XXXXXXXX".

"""
st={"maçã","banana","melão","melancia","morango"}
adivinha=""
contador=0

def validacao(c:int,a:str,s:str)->bool:
    if a==s:
        return True
    else:
        return False
    
def sortear(s:set)->str:
    return s.pop()


def adivinhar()->None:
    return input("Adivinhe a fruta sorteada: ")

def exibir_set(s:set)->None:
    for i in s:
        print(i)
def menu(s:set,c:int)->None:  
    print("Rotina, adivinhe a fruta que foi sorteada!\n"+("-"*42))
    print("Futas disponíveis:")
    exibir_set(st)
    while True:
        c=c+1
        print(f"{c}° tentativa")
        adivinha=adivinhar()
        sorteio=sortear(st)
        if validacao(contador,adivinha,sorteio)==True:
            print(f"Acertou na {c}° tentativaa fruta sorteada")
            break
        if c==2:
            break
    if validacao(c,adivinha,sorteio)==False:
        print(f"Você não acertou, a fruta sorteada foi {sorteio}")
#=========================================================================================
menu(st,contador)
            


