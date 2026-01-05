import os
from openpyxl import Workbook, load_workbook
import pandas as pd
os.system("cls")
def cria_excel(nome_arquivo,titulo)->None:
    wb = Workbook() #Cria um arquivo excel
    ws=wb.active #Ativa a primeira página do excel
    ws.title= titulo

    print("Insira os dados da planilha")
    coluna01,coluna02=input("Coluna 1 (Título): "), input("Coluna 2 (Título): ")
    ws.append([coluna01,coluna02])
    while True:
        os.system("cls")
        c01,c02=input("Coluna 1: "), input("Coluna 2: ")
        ws.append([c01,c02])
        print("Colunas cadastradas! Digite 0 para sair e enter para continuar cadastrando mais colunas!")
        escolha=input("Escolha: ")
        if escolha=="0":
            break
    wb.save(nome_arquivo+".xlsx")
    print(f"Arquivo '{nome_arquivo}' criado com sucesso!")
    
def lista_excel(nome_arquivo):
    caminho=nome_arquivo+".xlsx"
    try:
        excel=pd.read_excel(caminho)
        print(excel)
    except FileNotFoundError:
        print("Arquivo inexistente! Coloque o nome de um arquivo existente!")


while True:
    os.system("cls")
    print("===Criador de arquivos de planilhas com apenas duas (2) colunas, escolha uma opção===\n1 - Criar planilha\n2 - Ler planilha")
    escolha=input("Escolha: ")
    if escolha=="1":
        os.system("cls")
        cria_excel(input("Digite o nome do arquivo: "),input("Digite o título da planilha principal: "))
        input("Aperte enter para voltar ao menu principal")
    elif escolha=="2":
        os.system("cls")
        lista_excel(input("Digite o nome do arquivo que quer listar: "))
        input("Aperte enter para voltar ao menu principal")
    else:
        print("Escolha um das opções adequadas")

