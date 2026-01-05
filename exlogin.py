#Vitor Viana Carneiro Deroldo RM: 565537
import os
os.system("cls")

def adiciona_no_arquivo(l:str,s:str)->None:
    with open("RM565537.txt","a",encoding="utf-8")as arq:
        arq.write(f"{login}, {senha}\n")
def exibe_arquivo()->None:
    with open("RM565537.txt","r",encoding="utf-8")as arq:
        for linha in arq:
            l,s=linha.strip().split(", ")
            print(f"{l}, {s}")
def login_senha(le:list)->str:
    while True:
            l=input("Login: ")
            if len(l)==6:
                break
            else:
                print("ERRO! Digite um login válido")
                continue
    while True:
        s=input("Senha: ")
        if len(s)>5 and s[0].lower() in le:
            break
        else:
            print("ERRO! Digite uma senha válida")
            continue
    return l,s
letras=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m",
"n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]

while True:
    os.system("cls")
    print("MENU\n")
    print("\n0-SAIR\n1-Digite as credenciais (Login e Senha)\n2-Exibir o arquivo\n\n")
    escolha=input("Escolha: ")
    if escolha=="1":
        os.system("cls")
        login,senha=login_senha(letras)
        adiciona_no_arquivo(login,senha)
        print("LOGIN E SENHA GRAVADOS COM SUCESSO")
        input("Digite enter para voltar ao menu principal...")
    elif escolha=="2":
        os.system("cls")
        exibe_arquivo()
        input("Digite enter para voltar ao menu principal...")
    elif escolha=="0":
        os.system("cls")
        print("Saindo...")
        break
    else:
        print("Digite uma opção válida!")
        continue