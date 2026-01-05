import os
os.system("cls")
#Área do subalgorítimo
def menu()->None:
    print(
    """ 1 - Nomear arquivo
        2 - Sobrescrever o arquivo (w)
        3 - Editar o arquivo (a)
        4 - Criar um novo arquivo (x)
        5 - Exibir o conteúdo do arquivo (r)
        0 - SAIR""")
def nomear_arquivo()->str:
    try:
        nome=input("Digite o nome do arquivo: ")
        return nome
    except:
        print("ERRO!")
def sobrescrever(nome:str)->None:
    try:
        arquivo=open(nome+".txt","w",encoding="utf-8")
        arquivo.write(input("Digite o que quer sobrescrever o arquivo: "))
        arquivo.close()
        print("Arquivo sobrescrito com sucesso!")
    except:
        print("ERRO!")
def editar(nome:str)->None:
    try:
        arquivo=open(nome+".txt","a",encoding="utf-8")
        arquivo.write(input("Digite o que quer editar o arquivo: "))
        arquivo.close()
        print("Arquivo editado com sucesso!")
    except:
        print("ERRO!")
def novo_arquivo(nome:str)->str:
    try:
        arquivo=open(nome+".txt","x",encoding="utf-8")
        arquivo.close()
        print("Novo arquivo criado com sucesso!")
    except:
        print("ERRO!")
        
def exibir(nome:str)->None:
    try:
        arquivo=open(nome+".txt","r",encoding="utf-8")
        conteudo=arquivo.read()
        print(f"Conteúdo do arquivo: {conteudo}")
        arquivo.close()
    except:
        print("ERRO!")
#Programa principal
while True:
    menu()
    escolha=input("Escolha: ")
    if escolha=="1":
        nome=nomear_arquivo()
        input("Aperte enter para continuar: ")
    elif escolha=="2":
        sobrescrever(nome)
        input("Aperte enter para continuar: ")
    elif escolha=="3":
        editar(nome)
        input("Aperte enter para continuar: ")
    elif escolha=="4":
        nome2=nomear_arquivo()
        novo_arquivo(nome2)
        input("Aperte enter para continuar: ")
    elif escolha=="5":
        exibir(input("Nome do arquivo que quer exibir: "))
        input("Aperte enter para continuar: ")
    else:
        print("ESCOLHA UMA OPÇÂO COERENTE!")
        continue

