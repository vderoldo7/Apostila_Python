 
import os
os.system("cls")
# ----- DEFINIÇÃO DOS SUBALGORITMOS
def criar_csv() -> None:
    nome_arquivo = "alunos.csv"
    with open(nome_arquivo, mode = 'w',encoding="utf-8") as arquivo:
        # Criando o cabeçalho
        arquivo.write("Nome;idade;Curso\n")
        # dados a serem gravados (poderia vir por input ou parâmetro)
        arquivo.write("Edson;51;TDS\n")
        arquivo.write("Rafael;19;ES\n")
        arquivo.write("José Ricardo;20;MK\n")
    
    print(f"O arquivo {nome_arquivo} foi gravado com sucesso")
        
def ler_csv() -> list:
    nome_arquivo = "alunos.csv"
    dados = []
    try:
        with open(nome_arquivo, mode = 'r',encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip() # remove o \n
                dados.append(linha.strip(";")) # quebra a string pelo ; e clia uma lista de strings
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
 
 