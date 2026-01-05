#importar e exportar de excel
from openpyxl import Workbook, load_workbook  # 'pip install openpyxl' Importa classes para criar e abrir arquivos Excel
from openpyxl.styles import Font, Alignment, numbers  # Importa estilos de formatação
import pandas as pd # 'pip install pandas'
# Procedimento: cria um arquivo Excel
def criar_excel():
    nome_arquivo = "alunos.xlsx"
    
    wb = Workbook()  # Cria um novo arquivo Excel em branco (workbook)
    ws = wb.active   # Seleciona a planilha ativa (primeira por padrão)
    ws.title = "Alunos"  # Define o nome da planilha como "Alunos"
    
    ws.append(["Nome", "Idade", "Curso"])  # Adiciona uma linha com os cabeçalhos
    
    # Adicionando algumas linhas de exemplo
    ws.append(["Ana", 20, "Engenharia de Software"])  
    ws.append(["Carlos", 22, "Sistemas de Informação"])
    ws.append(["Beatriz", 19, "Ciência da Computação"])
    
    wb.save(nome_arquivo)  # Salva o arquivo Excel com o nome definido
    print(f"Arquivo '{nome_arquivo}' criado com sucesso!")

# Função: lê os dados do Excel e retorna como lista
def ler_excel():
    nome_arquivo = "alunos.xlsx"
    dados = []
    
    try:
        wb = load_workbook(nome_arquivo)  # Abre um arquivo Excel existente
        ws = wb.active                    # Seleciona a planilha ativa
        
        # Percorre as linhas da planilha
        for linha in ws.iter_rows(values_only=True):  
            # iter_rows percorre cada linha da planilha
            # values_only=True retorna apenas os valores das células, sem objetos ou formatações
            dados.append(linha)
    except FileNotFoundError:
        print("Arquivo não encontrado. Crie o Excel primeiro.")
    
    return dados
# Procedimento: cria um arquivo Excel
def criar_excel2() -> None: # cria a planilha com formatações
    nome_arquivo = "alunos2.xlsx"
    
    wb = Workbook()              # Cria um novo arquivo Excel
    ws = wb.active               # Seleciona a planilha ativa
    ws.title = "Alunos"          # Define o título da planilha
    
    # Cabeçalho com negrito
    cabecalho = ["Nome", "Idade", "Curso"]
    ws.append(cabecalho)  # Adiciona o cabeçalho na linha 1 (indice 0)
    
    for celula in ws[1]:  # ws[1] = primeira linha
        celula.font = Font(bold=True)  # Define negrito
    
    # Dados
    ws.append(["Ana", 20, "Engenharia de Software"])
    ws.append(["Carlos", 22, "Sistemas de Informação"])
    ws.append(["Beatriz", 19, "Ciência da Computação"])
    
    # Exemplo de formatação de número (idade com 0 casas decimais)
    for linha in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=2, max_col=2):
        for celula in linha:
            celula.number_format = numbers.FORMAT_NUMBER  # Mostra sem casas decimais
    
    # Alinhamento centralizado
    for linha in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=3):
        for celula in linha:
            celula.alignment = Alignment(horizontal="center")
    
    wb.save(nome_arquivo)  # Salva o arquivo
    print(f"Arquivo '{nome_arquivo}' criado com sucesso com formatação!")
import pandas as pd  # Biblioteca para manipulação de dados em tabelas
def ler_excel_pandas():
    nome_arquivo = "alunos.xlsx"
    try:
        # Lê diretamente o Excel em formato de DataFrame (tabela)
        df = pd.read_excel(nome_arquivo)
        print("\nConteúdo do Excel com Pandas:")
        print(df)  # Mostra os dados formatados como tabela
    except FileNotFoundError:
        print("Arquivo não encontrado. Crie o Excel primeiro.")

# Programa principal com menu
while True:
    print("\n===== MENU =====")
    print("1 - Criar arquivo Excel")
    print("2 - Ler arquivo Excel")
    print("3 - Criar arquivo Excel 2")
    print("4 - Ler arquivo Excel 2")
    
    print("0 - Sair")
    
    opcao = input("Escolha uma opção: ")
    
    match opcao:
        case "1":
            criar_excel()
        case "2":
            conteudo = ler_excel() # conteudo é uma lista herdada da planilha que pode conter dados ou não
            if conteudo: # Se tiver algo na lista
                print("\nConteúdo do Excel:")
                for linha in conteudo:
                    print(linha)
        case "3":
            criar_excel2()
        case "4":
            ler_excel_pandas()
        case "0":
            print("Encerrando programa...")
            break
        case _:
            print("Opção inválida. Tente novamente.")

 
 