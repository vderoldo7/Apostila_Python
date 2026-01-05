#INTEGRANTES:
#Vitor Viana Carneiro Deroldo RM: 565537  |  Pedro Henrique de Freitas e Brandão RM: 563644

# apaga a Tela 
import os 
os.system("cls") 
#=======================Funções/Procedimentos
def preenche_lista(l: list) -> None:
    while True:
        elem=input("Digite um elemento: ")
        if elem != '.':
            l.append(elem)
        else:
            break
    

def isint(s: str) -> bool: 
    digito = "0123456789" 
    valido = True  
    if s[0] in "+-" or s[0] in digito: 
        for i in range (1, len(s)): 
            if s[i] not in digito: 
                valido = False  
                break 
    else: 
        valido = False 
    return valido  

def isfloat(v: str) -> bool: 
    if v[0] == '-' or v[0] == '+': 
        v = v.replace('-','',1) 
    v = v.replace('.','',1) 
    return v.isdigit()

def soma_elementos(l:list)->float:
    soma=0
    for i in l:
        if isint(i) or isfloat(i):
            num=float(i)
            soma=soma+num
    return soma
def conta_num(l:list) -> int:
    qtd=0
    for elem in l:
        if isint(elem) or isfloat(elem):
            qtd=qtd+1
    return qtd

def conta_str(l:list) -> int:
    return len(l) - conta_num(l)

def inverte_frase(f:str) -> None:
    print(f[::-1])

def conta_vogais(f:str) -> int:
    vogais="aeiouAEIOU"
    nvog=0
    for i in f:
        if i in vogais:
            nvog=nvog+1
    return nvog

def exibe_junto(f:str) -> str:
    return f.replace(" ","",1)

#=======================Programa Principal

# Efetua a repetição de cada exercício executado 
escolha = 1
lista=[]
while escolha != 0:
     # Exibir o menu com os exercícios escolhidos. Ao digitar zero na escolha, finaliza o programa. 
    print("0 - SAIR") 
    print("SOBRE LISTAS \n1 - Digitar o conteúdo da lista") 
    print("2 - Somar os elementos numéricos da lista ") 
    print("3 - Contar quantos elementos str tem na lista ") 
    print("SOBRE STRINGS \n4 - Digitar a frase ") 
    print("5 - Inverter a frase ") 
    print("6 - Contar as vogais da frase") 
    print("7 - Exibir junto ") 
    # Pede para o usuário digitar o número do exercício 
    escolha = int(input("Escolha: ")) 
        
    # Executa o exercício escolhido pelo usuário 
    match escolha: 
        case 0: 
            print("Atividade finalizada!")
            break
        case 1: 
            preenche_lista(lista)
        case 2: 
            print(soma_elementos(lista))
        case 3: 
            print(conta_str(lista)) 
        case 4: 
            frase=input("Digite a frase: ")
        case 5: 
            inverte_frase(frase)
        case 6: 
            print(conta_vogais(frase))
        case 7:
            print(exibe_junto(frase))
    input("Pressione alguma tecla para continuar . . .")