import os
os.system("cls")
"""
EXERCÍCIO
Crie um dicionário com (quaisquer) 5 campos e crie o seguinte menu:

0 - sair
0.5 - Criar dicionário
1 - Exibir o dicionário
2 - Alterar valor(value)
3 - Acrescentar chave (key)
4 - Remover um item
5 - Remover todos os itens
"""
#Área das funçoes ou procedimentos
def criaDicionario(d:dict)->dict:
    d={}
    for i in range(0,5,1):
        d[input("Digite a chave: ")]=input("Digite o valor: ")
        
    return d
def exibeDicionario(d:dict)->None:
    print(d)
def alteraValor(d:dict)->dict:
    novo_valor=input("Digite o novo valor: ")
    chave=input("Digite a chave que irá alterar o valor: ")
    if chave in d:
        d[chave]=novo_valor
        return d
    else:
        print("Essa chave não existe!")
def criaNovaChave (d:dict)->dict:
    d[input("Chave nova: ")]=input("Valor novo: ")
    return d
def removeChave(d:dict)->dict:
    chave=input("Digite a chave que será excluída: ")
    if chave in d:
        d.pop(chave)
        return d
    else:
        print("Essa chave não existe!")
def apagaTudo(d:dict)->dict:
    d.clear()
    return d
#Programa principal
dicionario={}
while True:
    print("====MENU====\n0 - Sair\n1 - Exibir dicionário\n2 - Alterar valor\n3 - Acrescentar chave\n4 - Remover um item\n5 - Remover todos os itens\n6 - Criar dicionário")
    escolha=int(input("Escolha a opção: "))
    if escolha==0:
        print("Obrigado por usar este programa!")
        break
    elif escolha==6:
        dicionario=criaDicionario(dicionario)
        input("Aperte algo para voltar... ")
    elif escolha==1:
        exibeDicionario(dicionario)
        input("Aperte algo para voltar... ")
    elif escolha==2:
        alteraValor(dicionario)
        print(dicionario)
        input("Aperte algo para voltar... ")
    elif escolha==3:
        criaNovaChave(dicionario)
        input("Aperte algo para voltar... ")
    elif escolha==4:
        removeChave(dicionario)
        input("Aperte algo para voltar... ")
    elif escolha==5:
        apagaTudo(dicionario)
        input("Aperte algo para voltar... ")
    else:
        print("Escolha uma das opções!")
        continue
    