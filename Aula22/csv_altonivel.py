import os
import csv
os.system("cls")
# ----- DEFINIÇÃO DOS SUBALGORITMOS
def criar_csv() -> None:
    nome_arquivo = "alunos2.csv"
    with open(nome_arquivo, mode = 'w', newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo, delimiter = ";")
        # writer -> é o método que cria um objeto e permite escrever linhas CSV
        # delimiter = ";" ->define o separador entre as colunas (padão é a virgula)
        
        # Cabeçalho
        escritor.writerow(["Nome", "Idade", "Curso"]) # escreve a linha passada por parametro
        # Dados
        escritor.writerow(["Edson", 51, "ADS"])
        escritor.writerow(["Maria", 44, "MKT"])
        escritor.writerow(["Antonia", 22, "ES"])
    
    print(f"O arquivo {nome_arquivo} foi gravado com sucesso")
        
def ler_csv() -> list:
    nome_arquivo = "alunos2.csv"
    dados = []
    try:
        with open(nome_arquivo, mode = 'r',encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo,delimiter=";")
            for linha in leitor:
                dados.append(linha)
    except FileNotFoundError:
        print(f"O arquivo {nome_arquivo} não existe")
              
    return dados
        
# ----- PROGRAMA PRINCIPAL
while True:
    os.system("clear")
    print("---- MENU ----")
    print("0 - SAIR")
    print("1 - Criar arquivo CSV")
    print("2 - Ler arquivo CSV")
    opcao = input("Escolha: ")
    match opcao:
        case "0":
            break
        case "1":
            criar_csv()  # criar o arquivo CSV
        case "2":
            conteudo = ler_csv() # ler o arquivo csv
            if conteudo: # se houver item na lista faça
                print("Conteudo do arquivo CSV")
                for linha in conteudo:
                    print(linha)
                    
            else:
                print(f"O arquivo existe, mas está vazio!")
        case _:
            print("Opção inválida!") # opçao invalida
    input("Pressione algo para continuar . . . ")
 
 